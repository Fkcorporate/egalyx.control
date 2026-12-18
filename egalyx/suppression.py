"""
Suppression définitive d'un élément de l'organigramme (direction, service), seulement s'il n'est plus utilisé.

Avant : « Supprimer » faisait la même chose qu'« Archiver » (l'élément passait dans les archives), et dans les
archives « Supprimer définitivement » ne supprimait rien. En cas de refus, le message d'erreur s'affichait sans
couleur de fond : on ne le voyait pas.

Maintenant :
  - on cherche dans TOUTES les tables les lignes qui pointent vers l'élément (clés étrangères déclarées), plus les
    utilisateurs rattachés (colonnes direction_id / service_id sans clé étrangère) ;
  - s'il reste des liens, on refuse et on dit lesquels (« 2 cartographies, 1 processus… ») en proposant l'archivage ;
  - sinon on supprime vraiment (les services de la direction d'abord, s'ils ne sont plus utilisés eux non plus).
"""
LIBELLES = {
    'cartographie': ('cartographie', 'cartographies'), 'processus': ('processus', 'processus'),
    'processus_activite': ('processus', 'processus'), 'processus_metier_directions': ('processus métier', 'processus métier'),
    'campagne_controle': ('campagne de contrôle', 'campagnes de contrôle'),
    'dispositif_maitrise': ('dispositif de maîtrise', 'dispositifs de maîtrise'),
    'mission_controle': ('mission de contrôle', 'missions de contrôle'), 'programme_audit': ('programme d\'audit', 'programmes d\'audit'),
    'veille_reglementaire': ('texte de veille', 'textes de veille'), 'service': ('service', 'services'),
    'risque': ('risque', 'risques'), 'incident': ('incident', 'incidents'), 'user': ('utilisateur', 'utilisateurs'),
}


def _libelle(table, n):
    un, plusieurs = LIBELLES.get(table, (table.replace('_', ' '), table.replace('_', ' ')))
    return f"{n} {un if n == 1 else plusieurs}"


def compter(db, table, colonne, ident):
    """Nombre de lignes de « table » dont « colonne » vaut ident (0 si la table n'existe pas en base)."""
    from sqlalchemy import func, select
    try:
        return db.session.execute(select(func.count()).select_from(table).where(colonne == ident)).scalar() or 0
    except Exception:  # noqa: BLE001
        db.session.rollback()
        return 0


def liens(db, table_cible, ident, ignorer=()):
    """[(table, nombre)] des lignes qui pointent encore vers table_cible.id == ident."""
    compte = {}
    for t in db.metadata.sorted_tables:
        if t.name in ignorer:
            continue
        for col in t.columns:
            for fk in col.foreign_keys:
                try:
                    cible = fk.column.table.name
                except Exception:  # noqa: BLE001 — table référencée absente du modèle
                    continue
                if cible != table_cible:
                    continue
                n = compter(db, t, col, ident)
                if n:
                    compte[t.name] = compte.get(t.name, 0) + n
    return sorted(compte.items())


def utilisateurs_rattaches(db, colonne, ident):
    from models import User
    try:
        return User.query.filter(getattr(User, colonne) == ident).count()
    except Exception:  # noqa: BLE001
        db.session.rollback()
        return 0


def message_refus(nom, blocages):
    detail = ', '.join(_libelle(t, n) for t, n in blocages)
    return (f"« {nom} » ne peut pas être supprimée définitivement : elle est encore utilisée ({detail}). "
            f"Archivez-la (elle disparaît des listes, l'historique est conservé) ou retirez d'abord ces liens.")


def supprimer_service(db, service):
    """Renvoie (True, message) ou (False, raison)."""
    blocages = liens(db, 'service', service.id)
    n = utilisateurs_rattaches(db, 'service_id', service.id)
    if n:
        blocages.append(('user', n))
    if blocages:
        return False, message_refus(service.nom, blocages).replace('supprimée', 'supprimé').replace('Archivez-la', 'Archivez-le')
    db.session.delete(service)
    return True, f"Service « {service.nom} » supprimé définitivement."


def supprimer_direction(db, direction):
    from models import Service
    services = Service.query.filter_by(direction_id=direction.id).all()
    blocages = liens(db, 'direction', direction.id, ignorer=('service',))
    n = utilisateurs_rattaches(db, 'direction_id', direction.id)
    if n:
        blocages.append(('user', n))
    for s in services:                       # ce qui pointe vers ses services bloque aussi la direction
        for t, k in liens(db, 'service', s.id):
            blocages.append((t, k))
        k = utilisateurs_rattaches(db, 'service_id', s.id)
        if k:
            blocages.append(('user', k))
    if blocages:
        fusion = {}
        for t, k in blocages:
            fusion[t] = fusion.get(t, 0) + k
        return False, message_refus(direction.nom, sorted(fusion.items()))
    for s in services:
        db.session.delete(s)
    db.session.flush()
    db.session.delete(direction)
    suffixe = f" avec ses {len(services)} service(s)" if services else ''
    return True, f"Direction « {direction.nom} » supprimée définitivement{suffixe}."
