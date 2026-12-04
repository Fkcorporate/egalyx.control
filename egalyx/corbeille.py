"""
egalyx/corbeille.py — corbeille : toute suppression d'un objet important est restaurable pendant N jours (30 par défaut).

Principe : rien n'est changé dans les ~150 endroits du code qui suppriment. La corbeille écoute la base :
  - chaque ligne supprimée par l'ORM (db.session.delete, y compris les suppressions en cascade) ;
  - chaque suppression groupée (Query.delete(), delete(Modele)) ;
  - les lignes supprimées par la base elle-même (clés étrangères ON DELETE CASCADE) ;
est copiée, AVANT la suppression, dans la transaction en cours. Si la transaction supprime au moins un objet
important (cartographie, risque, audit, constat, recommandation, plan d'action, incident, contrôle, processus,
document), une entrée de corbeille est créée dans la MÊME transaction, avec l'objet et tous ses éléments liés
supprimés en même temps (évaluations, KRI, mesures, pièces…). Annulation de la transaction = rien dans la corbeille.

Fichiers joints : quand le code efface un fichier du dossier des pièces jointes (os.remove), le fichier est déplacé
dans <pièces jointes>/.corbeille/ ; il est remis en place à la restauration, effacé pour de bon à l'expiration.

Restauration : les lignes sont réinsérées (parents d'abord), avec leurs identifiants d'origine ; si un identifiant a
été réutilisé entre-temps, un nouvel identifiant est attribué et les liens sont corrigés. Un élément dont le parent
n'existe plus ne peut pas être restauré (message clair) : restaurez d'abord le parent.

Réglages (super admin, /super-admin/corbeille) : par défaut pour toute la plateforme et par organisation —
corbeille active, durée de conservation, restauration par l'administrateur du client, suppression définitive par
l'administrateur du client. Le super admin peut toujours restaurer et supprimer définitivement.
Expiration : l'entrée passe à « effacée » (contenu et fichiers supprimés, trace conservée : qui, quoi, quand).
"""
import base64
import logging
import os
import shutil
import uuid
from datetime import date, datetime, time, timedelta
from decimal import Decimal

from flask import Blueprint, abort, flash, g, has_request_context, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import and_, event, select
from sqlalchemy import inspect as sa_inspect
from sqlalchemy.orm import Session, object_session

journal = logging.getLogger('egalyx.corbeille')
bp = Blueprint('corbeille', __name__)

DUREE_DEFAUT = 30
CLE = 'eg_corbeille'
MAX_LIGNES_GROUPEES = 5000          # au-delà, une suppression groupée n'est pas copiée (tâches de ménage)

# famille : (libellé, icône, classes des objets importants) — l'ordre donne la priorité pour le titre de l'entrée
FAMILLES = {
    'cartographie': ('Cartographies', 'fa-map', ['Cartographie']),
    'audit': ('Audits', 'fa-clipboard-check', ['ProgrammeAudit', 'Audit', 'MissionAudit', 'FeuilleTravail']),
    'controle': ('Contrôles', 'fa-shield-halved', ['ProgrammeControle', 'CampagneControle', 'CampagneEvaluation', 'MissionControle',
                                                   'PlanificationControle', 'ExecutionControle', 'ControleProcessus']),
    'processus': ('Processus', 'fa-diagram-project', ['ProcessusMetier', 'ProcessusActivite']),
    'risque': ('Risques', 'fa-triangle-exclamation', ['Risque', 'KRI', 'DispositifMaitrise']),
    'incident': ('Incidents', 'fa-bolt', ['Incident', 'Signalement']),
    'constat': ('Constats et recommandations', 'fa-magnifying-glass', ['Constatation', 'Recommandation', 'RecommandationGlobale',
                                                                        'RecommandationC2N', 'RecommandationExterne', 'NonConformiteC2N']),
    'plan': ('Plans d’action', 'fa-list-check', ['PlanAction', 'PlanActionAudit', 'PlanActionC2N']),
    'budget': ('Contrôle budgétaire', 'fa-landmark', ['ImportExecutionBudgetaire', 'ProgrammeBudgetaire']),
    'document': ('Documents', 'fa-file-lines', ['DocumentDispositif', 'DocumentPCA', 'FichierRisque', 'FichierKRI', 'FichierRapport',
                                                'FichierPlanAction', 'FichierPlanQualite', 'FichierCampagneControle', 'FichierMetadata',
                                                'VeilleDocument']),
}
# libellés (singulier, pluriel) des objets importants, pour le résumé d'une entrée
NOMS = {
    'Cartographie': ('cartographie', 'cartographies'), 'ProgrammeAudit': ('programme d’audit', 'programmes d’audit'),
    'Audit': ('audit', 'audits'), 'MissionAudit': ('mission', 'missions'), 'FeuilleTravail': ('feuille de travail', 'feuilles de travail'),
    'ProgrammeControle': ('programme de contrôle', 'programmes de contrôle'), 'CampagneControle': ('campagne de contrôle', 'campagnes de contrôle'),
    'CampagneEvaluation': ('campagne d’évaluation', 'campagnes d’évaluation'), 'MissionControle': ('mission de contrôle', 'missions de contrôle'),
    'PlanificationControle': ('contrôle planifié', 'contrôles planifiés'), 'ExecutionControle': ('exécution de contrôle', 'exécutions de contrôle'),
    'ControleProcessus': ('contrôle', 'contrôles'), 'ProcessusMetier': ('processus', 'processus'), 'ProcessusActivite': ('logigramme', 'logigrammes'),
    'Risque': ('risque', 'risques'), 'KRI': ('KRI', 'KRI'), 'DispositifMaitrise': ('dispositif de maîtrise', 'dispositifs de maîtrise'),
    'Incident': ('incident', 'incidents'), 'Signalement': ('signalement', 'signalements'), 'Constatation': ('constat', 'constats'),
    'Recommandation': ('recommandation', 'recommandations'), 'RecommandationGlobale': ('recommandation', 'recommandations'),
    'RecommandationC2N': ('recommandation', 'recommandations'), 'RecommandationExterne': ('recommandation externe', 'recommandations externes'),
    'NonConformiteC2N': ('non-conformité', 'non-conformités'), 'PlanAction': ('plan d’action', 'plans d’action'),
    'PlanActionAudit': ('plan d’action', 'plans d’action'), 'PlanActionC2N': ('plan d’action', 'plans d’action'),
    'ImportExecutionBudgetaire': ('contrôle de l’exécution budgétaire', 'contrôles de l’exécution budgétaire'),
    'ProgrammeBudgetaire': ('programme budgétaire', 'programmes budgétaires'),
}
ORIGINES = {'suppression': 'Suppression', 'reinitialisation': 'Réinitialisation des données', 'suppression_client': 'Suppression de l’organisation'}
_EXCLUES = ('corbeille', 'notification', 'journal_activite', 'system_log', 'user_session', 'sessions', 'push_', 'login_',
            'alembic_version', 'apscheduler')
_LIBELLES = ('titre', 'nom', 'intitule', 'libelle', 'nom_fichier', 'reference', 'numero', 'code', 'description')

_etat = {'principales': {}, 'rang_table': {}, 'cascades': {}, 'colonnes': {}, 'racines': [], 'installe': False}


def _m():
    import models
    return models


# ====================================================================== valeurs <-> JSON
def _ser(v):
    if isinstance(v, datetime):
        return {'$dt': v.isoformat()}
    if isinstance(v, date):
        return {'$d': v.isoformat()}
    if isinstance(v, time):
        return {'$t': v.isoformat()}
    if isinstance(v, Decimal):
        return {'$dec': str(v)}
    if isinstance(v, (bytes, bytearray, memoryview)):
        return {'$b': base64.b64encode(bytes(v)).decode()}
    if isinstance(v, uuid.UUID):
        return str(v)
    if isinstance(v, set):
        return list(v)
    return v


def _deser(v):
    if isinstance(v, dict) and len(v) == 1:
        (k, x), = v.items()
        if k == '$dt':
            return datetime.fromisoformat(x)
        if k == '$d':
            return date.fromisoformat(x)
        if k == '$t':
            return time.fromisoformat(x)
        if k == '$dec':
            return Decimal(x)
        if k == '$b':
            return base64.b64decode(x)
    return v


# ====================================================================== réglages
def reglages(cid):
    """Réglages effectifs pour une organisation : défaut plateforme, puis réglage propre à l'organisation."""
    r = {'actif': True, 'duree_jours': DUREE_DEFAUT, 'admin_peut_restaurer': True, 'admin_peut_supprimer': False, 'propre': False}
    try:
        m = _m()
        for ligne in (m.CorbeilleReglage.query.filter(m.CorbeilleReglage.client_id.is_(None)).first(),
                      m.CorbeilleReglage.query.filter_by(client_id=cid).first() if cid else None):
            if ligne is not None:
                r.update(actif=bool(ligne.actif), duree_jours=max(1, min(3650, ligne.duree_jours or DUREE_DEFAUT)),
                         admin_peut_restaurer=bool(ligne.admin_peut_restaurer), admin_peut_supprimer=bool(ligne.admin_peut_supprimer))
                if ligne.client_id:
                    r['propre'] = True
    except Exception as e:  # noqa: BLE001
        journal.warning('Corbeille : réglages illisibles (%r)', e)
    return r


def _est_admin_org(u=None):
    u = u or current_user
    return getattr(u, 'role', None) == 'admin' or bool(getattr(u, 'is_client_admin', False))


def _super(u=None):
    from egalyx.commun import est_super_admin
    return est_super_admin(u or current_user)


# ====================================================================== capture des suppressions
def _exclue(nom):
    n = (nom or '').lower()
    return any(n.startswith(x) for x in _EXCLUES)


def _colonnes_reelles(conn, table):
    """Colonnes qui existent vraiment dans la base (un modèle peut en déclarer une absente d'une ancienne base)."""
    cache = _etat['colonnes']
    if table.name not in cache:
        try:
            reelles = {c['name'] for c in sa_inspect(conn).get_columns(table.name)}
        except Exception:  # noqa: BLE001
            reelles = {c.name for c in table.c}
        cache[table.name] = [c for c in table.c if c.name in reelles]
    return cache[table.name]


def _info(session):
    info = session.info.get(CLE)
    if info is None:
        info = session.info[CLE] = {'lignes': [], 'cles': set(), 'principaux': [], 'lot': None, 'n_sync': -1,
                                    'f_sync': -1, 'desactive': False, 'fichiers_lot': []}
    return info


def _libelle(table_nom, ligne):
    for k in _LIBELLES:
        v = ligne.get(k)
        if isinstance(v, str) and v.strip():
            v = ' '.join(v.split())
            return v[:120] + ('…' if len(v) > 120 else '')
    return f'{table_nom} n° {ligne.get("id")}'


def _capturer(session, conn, table, ligne, profondeur=0):
    nom = table.name
    if _exclue(nom) or profondeur > 8:
        return
    pk = [c.name for c in table.primary_key.columns]
    cle = (nom, tuple(ligne.get(c) for c in pk)) if pk else (nom, tuple(sorted((k, repr(v)) for k, v in ligne.items())))
    info = _info(session)
    if cle in info['cles']:
        return
    info['cles'].add(cle)
    info['lignes'].append({'t': nom, 'v': {k: _ser(v) for k, v in ligne.items()}})
    famille = _etat['principales'].get(nom)
    if famille and len(pk) == 1:
        info['principaux'].append({'t': nom, 'id': ligne.get(pk[0]), 'famille': famille, 'libelle': _libelle(nom, ligne),
                                   'client_id': ligne.get('client_id')})
    # lignes que la base supprimera d'elle-même (ON DELETE CASCADE) : copiées aussi
    for enfant, col_enfant, col_parent in _etat['cascades'].get(nom, ()):
        valeur = ligne.get(col_parent)
        if valeur is None:
            continue
        cols = _colonnes_reelles(conn, enfant)
        if not any(c.name == col_enfant for c in cols):
            continue
        for r in conn.execute(select(*cols).where(enfant.c[col_enfant] == valeur)).mappings():
            _capturer(session, conn, enfant, dict(r), profondeur + 1)


def _avant_suppression(mapper, connection, target):
    """Événement de l'ORM, pour chaque objet supprimé (y compris en cascade), avant la requête DELETE."""
    s = object_session(target)
    if s is None or s.info.get('corbeille_ignorer') or not _etat['installe']:
        return
    try:
        ident = sa_inspect(target).identity or tuple(getattr(target, c.key, None) for c in mapper.primary_key)
        for table in mapper.tables:
            pk = list(table.primary_key.columns)
            if not pk or len(pk) != len(ident):
                continue
            cols = _colonnes_reelles(connection, table)
            ligne = connection.execute(select(*cols).where(and_(*[c == v for c, v in zip(pk, ident)]))).mappings().first()
            if ligne is not None:
                _capturer(s, connection, table, dict(ligne))
    except Exception as e:  # noqa: BLE001 — la corbeille ne doit jamais empêcher une suppression
        journal.warning('Corbeille : copie impossible avant suppression (%s) : %r', getattr(mapper.class_, '__name__', '?'), e)


def _avant_execution(etat):
    """Suppressions groupées (Query.delete(), delete(Modele), table.delete()) : copie des lignes visées."""
    if not etat.is_delete or not _etat['installe']:
        return
    s = etat.session
    if s.info.get('corbeille_ignorer'):
        return
    try:
        stmt = etat.statement
        table = getattr(stmt, 'table', None)
        if table is None or not hasattr(table, 'primary_key') or _exclue(getattr(table, 'name', '')):
            return
        conn = s.connection()
        cols = _colonnes_reelles(conn, table)
        requete = select(*cols)
        if stmt.whereclause is not None:
            requete = requete.where(stmt.whereclause)
        lignes = conn.execute(requete.limit(MAX_LIGNES_GROUPEES + 1)).mappings().all()
        if len(lignes) > MAX_LIGNES_GROUPEES:
            journal.info('Corbeille : suppression groupée de plus de %s lignes (%s) non copiée', MAX_LIGNES_GROUPEES, table.name)
            return
        for r in lignes:
            _capturer(s, conn, table, dict(r))
    except Exception as e:  # noqa: BLE001
        journal.warning('Corbeille : copie impossible avant suppression groupée : %r', e)


def _client_du_lot(info):
    for p in info['principaux']:
        if p.get('client_id'):
            return p['client_id']
    for l in info['lignes']:
        v = l['v'].get('client_id')
        if isinstance(v, int):
            return v
    if has_request_context():
        try:
            from egalyx.commun import client_id_courant
            return client_id_courant()
        except Exception:  # noqa: BLE001
            return None
    return None


def _titre(principaux):
    rang = {f: i for i, f in enumerate(FAMILLES)}
    tete = sorted(principaux, key=lambda p: (rang.get(p['famille'], 99), _etat['rang_table'].get(p['t'], 99)))[0]
    libelle_famille = FAMILLES[tete['famille']][0]
    autres = len(principaux) - 1
    singulier = {'cartographie': 'Cartographie', 'audit': 'Audit', 'controle': 'Contrôle', 'processus': 'Processus', 'risque': 'Risque',
                 'incident': 'Incident', 'constat': 'Constat', 'plan': 'Plan d’action', 'document': 'Document'}.get(tete['famille'], libelle_famille)
    titre = f'{singulier} « {tete["libelle"]} »'
    if autres:
        titre += f' et {autres} élément{"s" if autres > 1 else ""} lié{"s" if autres > 1 else ""}'
    return titre[:300], tete


def _synchroniser(session, flush_context=None):
    """Après chaque flush : crée ou met à jour l'entrée de corbeille de la transaction (même transaction)."""
    info = session.info.get(CLE)
    if not info or not info['principaux'] or info['desactive']:
        return
    attente = _fichiers_en_attente()
    if len(info['lignes']) == info['n_sync'] and len(attente) == info['f_sync']:
        return
    m = _m()
    with session.no_autoflush:
        cid = _client_du_lot(info)
        r = reglages(cid)
        if not r['actif']:
            info['desactive'] = True
            return
        lot = info['lot']
        if lot is None:
            nom_client = None
            if cid:
                c = session.get(m.Client, cid)
                nom_client = getattr(c, 'nom', None)
            par = current_user if has_request_context() and getattr(current_user, 'is_authenticated', False) else None
            lot = m.CorbeilleElement(client_id=cid, client_nom=nom_client, origine='suppression', statut='corbeille',
                                     supprime_par=getattr(par, 'id', None), supprime_par_nom=_nom(par),
                                     supprime_le=datetime.utcnow(), expire_le=datetime.utcnow() + timedelta(days=r['duree_jours']))
            session.add(lot)
            info['lot'] = lot
        titre, tete = _titre(info['principaux'])
        resume = {}
        for p in info['principaux']:
            resume[p['t']] = resume.get(p['t'], 0) + 1
        lot.titre, lot.famille = titre, tete['famille']
        lot.principal_table, lot.principal_id = tete['t'], tete['id'] if isinstance(tete['id'], int) else None
        lot.resume, lot.lignes, lot.nb_lignes = resume, list(info['lignes']), len(info['lignes'])
        lot.fichiers = [[f['origine'], f['cible']] for f in attente] or None
        info['fichiers_lot'] = list(attente)
        info['n_sync'], info['f_sync'] = len(info['lignes']), len(attente)
        info['titre'], info['duree'] = titre, r['duree_jours']     # pour le message après validation (objet expiré)


def _nom(u):
    if u is None:
        return 'Tâche automatique'
    try:
        from egalyx.commun import nom_personne
        return (nom_personne(u) or u.username)[:150]
    except Exception:  # noqa: BLE001
        return (getattr(u, 'username', None) or '?')[:150]


def _apres_commit(session):
    info = session.info.pop(CLE, None)
    if not info:
        return
    rattaches = info['lot'] is not None and not info['desactive']
    if rattaches:
        for f in info['fichiers_lot']:
            f['rattache'] = True            # le fichier appartient désormais à une entrée de corbeille validée
    if rattaches and has_request_context() and not info.get('silencieux'):
        try:
            flash(f'{info.get("titre")} : placé dans la corbeille, restaurable pendant {info.get("duree")} jours '
                  '(menu « Corbeille » de l’administrateur).', 'info')
        except Exception:  # noqa: BLE001
            pass


def _apres_annulation(session):
    session.info.pop(CLE, None)


def _fichiers_en_attente():
    """Fichiers joints déplacés pendant la requête et pas encore rattachés à une entrée de corbeille validée."""
    if not has_request_context():
        return []
    return [f for f in g.get('_corbeille_fichiers', ()) if not f['rattache']]


def _finir_requete():
    """Fin de requête : un fichier déplacé qui n'appartient à aucune entrée de corbeille validée est effacé
    (comportement d'origine du code qui le supprimait)."""
    for f in _fichiers_en_attente():
        try:
            _os_remove(f['cible'])
        except OSError:
            pass
    if has_request_context():
        g._corbeille_fichiers = []


# ====================================================================== fichiers joints
_os_remove = os.remove
_os_unlink = os.unlink


def _racines():
    if not _etat['racines']:
        try:
            from flask import current_app
            base = current_app.config.get('UPLOAD_FOLDER') or 'uploads'
            racines = {os.path.realpath(base), os.path.realpath('uploads'), os.path.realpath(os.path.join('static', 'uploads')),
                       os.path.realpath(os.path.join(current_app.root_path, 'uploads')),
                       os.path.realpath(os.path.join(current_app.root_path, 'static', 'uploads'))}
            _etat['racines'] = sorted(racines)
            _etat['dossier'] = os.path.join(os.path.realpath(base), '.corbeille')
        except Exception:  # noqa: BLE001
            return []
    return _etat['racines']


def _garder_fichier(chemin):
    """Déplace un fichier joint dans la corbeille au lieu de l'effacer. Renvoie True si c'est fait."""
    if not has_request_context() or not _etat['installe']:
        return False
    try:
        reel = os.path.realpath(os.fspath(chemin))
    except TypeError:
        return False
    racines = _racines()
    dossier = _etat.get('dossier')
    if not dossier or reel.startswith(dossier + os.sep) or not any(reel.startswith(r + os.sep) for r in racines):
        return False
    if not os.path.isfile(reel):
        return False
    from models import db
    if db.session().info.get('corbeille_ignorer'):
        return False
    jour = os.path.join(dossier, datetime.utcnow().strftime('%Y%m%d'))
    os.makedirs(jour, exist_ok=True)
    cible = os.path.join(jour, f'{uuid.uuid4().hex}_{os.path.basename(reel)}')
    shutil.move(reel, cible)
    if '_corbeille_fichiers' not in g:
        g._corbeille_fichiers = []
    g._corbeille_fichiers.append({'origine': reel, 'cible': cible, 'rattache': False})
    return True


def _remove(chemin, *args, **kwargs):
    if not args and not kwargs:
        try:
            if _garder_fichier(chemin):
                return None
        except Exception as e:  # noqa: BLE001
            journal.warning('Corbeille : fichier non gardé (%r)', e)
    return _os_remove(chemin, *args, **kwargs)


def _unlink(chemin, *args, **kwargs):
    if not args and not kwargs:
        try:
            if _garder_fichier(chemin):
                return None
        except Exception as e:  # noqa: BLE001
            journal.warning('Corbeille : fichier non gardé (%r)', e)
    return _os_unlink(chemin, *args, **kwargs)


# ====================================================================== instantané (réinitialisation, suppression d'un client)
def instantane(session, client_id, client_nom, origine, lignes, liens, titre):
    """Entrée de corbeille créée par la réinitialisation ou la suppression d'une organisation (super admin)."""
    m = _m()
    r = reglages(client_id)
    par = current_user if has_request_context() and getattr(current_user, 'is_authenticated', False) else None
    lot = m.CorbeilleElement(client_id=client_id, client_nom=client_nom, origine=origine, statut='corbeille', titre=titre[:300],
                             famille='organisation', resume={}, lignes=lignes, liens=liens or None, nb_lignes=len(lignes),
                             supprime_par=getattr(par, 'id', None), supprime_par_nom=_nom(par), supprime_le=datetime.utcnow(),
                             expire_le=datetime.utcnow() + timedelta(days=max(r['duree_jours'], 7)))
    session.add(lot)
    return lot


# ====================================================================== restauration, effacement
class RestaurationImpossible(Exception):
    pass


def _meta():
    from egalyx.gestion_clients import _meta_reelle
    import warnings
    meta = _meta_reelle()
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        ordre = [t.name for t in meta.sorted_tables]
    return meta, ordre


def restaurer(lot):
    """Réinsère le contenu d'une entrée. Une seule transaction : tout ou rien. Renvoie le nombre de lignes remises."""
    m = _m()
    db = m.db
    if lot.statut != 'corbeille' or not lot.lignes:
        raise RestaurationImpossible('Cet élément n’est plus dans la corbeille.')
    meta, ordre = _meta()
    par_table = {}
    for l in lot.lignes:
        par_table.setdefault(l['t'], []).append({k: _deser(v) for k, v in l['v'].items()})
    if lot.origine == 'suppression':
        for nom, lignes in par_table.items():
            for v in lignes:
                if v.get('client_id') not in (None, lot.client_id):
                    raise RestaurationImpossible('Contenu d’une autre organisation : restauration refusée.')
    dans_lot = {(nom, v.get(_pk(meta.tables[nom]))) for nom, lignes in par_table.items() if nom in meta.tables and _pk(meta.tables[nom])
                for v in lignes}
    remap, inseres, differes, ignorees = {}, set(), [], 0
    s = db.session
    s.info['corbeille_ignorer'] = True
    try:
        for nom in [n for n in ordre if n in par_table] + [n for n in par_table if n not in ordre]:
            t = meta.tables.get(nom)
            if t is None:
                ignorees += len(par_table[nom])
                continue
            pk = _pk(t)
            for v in par_table[nom]:
                vals = {k: x for k, x in v.items() if k in t.c}
                pk_origine = vals.get(pk) if pk else None
                for fk in t.foreign_keys:
                    col = fk.parent.name
                    x = vals.get(col)
                    if x is None:
                        continue
                    parent = fk.column.table.name
                    x = remap.get((parent, x), x)
                    vals[col] = x
                    if (parent, x) in dans_lot or (parent, x) in inseres:
                        if (parent, x) not in inseres and (parent, x) in dans_lot:
                            if fk.parent.nullable:              # parent du lot pas encore remis (boucle) : lien remis à la fin
                                differes.append((t, pk, col, parent, x, pk_origine))
                                vals[col] = None
                        continue
                    existe = s.execute(select(fk.column).where(fk.column == x).limit(1)).first()
                    if existe is None:
                        # parent « important » disparu (cartographie d'un risque…) : refus plutôt qu'un élément orphelin
                        if fk.parent.nullable and parent not in _etat['principales']:
                            vals[col] = None
                        else:
                            raise RestaurationImpossible(
                                f'Un élément dont dépend ce contenu n’existe plus ({_table_lisible(parent)} n° {x}). '
                                'Restaurez-le d’abord s’il est dans la corbeille.')
                if pk and pk_origine is not None:
                    if s.execute(select(t.c[pk]).where(t.c[pk] == pk_origine).limit(1)).first() is not None:
                        vals.pop(pk)
                        nouveau = s.execute(t.insert().values(vals)).inserted_primary_key[0]
                        remap[(nom, pk_origine)] = nouveau
                        inseres.add((nom, nouveau))
                        continue
                    s.execute(t.insert().values(vals))
                    inseres.add((nom, pk_origine))
                else:
                    if s.execute(select(*t.c).where(and_(*[t.c[k] == x for k, x in vals.items() if x is not None])).limit(1)).first() is None:
                        s.execute(t.insert().values(vals))
        for t, pk, col, parent, x, pk_origine in differes:
            if pk and pk_origine is not None:
                s.execute(t.update().where(t.c[pk] == remap.get((t.name, pk_origine), pk_origine)).values({col: remap.get((parent, x), x)}))
        for nom, col_pk, valeur_pk, col, valeur in (lot.liens or []):
            t = meta.tables.get(nom)
            if t is None or col not in t.c or col_pk not in t.c:
                continue
            parent_fk = next((fk for fk in t.c[col].foreign_keys), None)
            if parent_fk is not None:
                valeur = remap.get((parent_fk.column.table.name, valeur), valeur)
            s.execute(t.update().where(and_(t.c[col_pk] == remap.get((nom, valeur_pk), valeur_pk), t.c[col].is_(None))).values({col: valeur}))
        fichiers_remis = 0
        for origine, cible in (lot.fichiers or []):
            if os.path.isfile(cible) and not os.path.exists(origine):
                os.makedirs(os.path.dirname(origine), exist_ok=True)
                shutil.move(cible, origine)
                fichiers_remis += 1
        lot.statut, lot.traite_le, lot.traite_par_nom = 'restaure', datetime.utcnow(), _nom(current_user if has_request_context() else None)
        n = lot.nb_lignes or 0
        lot.lignes, lot.liens = None, None
        s.commit()
    except RestaurationImpossible:
        s.rollback()
        raise
    except Exception as e:
        s.rollback()
        journal.exception('Corbeille : restauration impossible')
        raise RestaurationImpossible(f'Restauration annulée, rien n’a été modifié ({type(e).__name__}).') from e
    finally:
        s.info.pop('corbeille_ignorer', None)
    return n - ignorees


def _pk(t):
    pk = list(t.primary_key.columns)
    return pk[0].name if len(pk) == 1 else None


def _table_lisible(nom):
    return nom.replace('_', ' ')


def effacer(lot, motif):
    """Efface définitivement le contenu d'une entrée (expiration ou décision). La trace (quoi, qui, quand) reste."""
    for _origine, cible in (lot.fichiers or []):
        try:
            _os_remove(cible)
        except OSError:
            pass
    lot.lignes, lot.liens, lot.fichiers = None, None, None
    lot.statut, lot.traite_le, lot.traite_par_nom = 'efface', datetime.utcnow(), motif[:150]


def purger(maintenant=None):
    """Efface les entrées arrivées à expiration. Renvoie leur nombre."""
    m = _m()
    maintenant = maintenant or datetime.utcnow()
    n = 0
    try:
        for lot in m.CorbeilleElement.query.filter(m.CorbeilleElement.statut == 'corbeille', m.CorbeilleElement.expire_le < maintenant).limit(500):
            effacer(lot, 'Effacement automatique (fin de conservation)')
            n += 1
        if n:
            m.db.session.commit()
    except Exception as e:  # noqa: BLE001
        m.db.session.rollback()
        journal.warning('Corbeille : effacement automatique impossible (%r)', e)
    return n


def recalculer_expirations(cid, duree):
    """Après un changement de durée : les éléments en corbeille suivent la nouvelle durée."""
    m = _m()
    q = m.CorbeilleElement.query.filter_by(statut='corbeille')
    q = q.filter(m.CorbeilleElement.client_id == cid) if cid else q
    for lot in q:
        if cid is None and reglages(lot.client_id)['propre']:
            continue
        lot.expire_le = (lot.supprime_le or datetime.utcnow()) + timedelta(days=duree)


# ====================================================================== pages
def _lot(lid):
    m = _m()
    lot = m.db.session.get(m.CorbeilleElement, lid)
    if lot is None:
        abort(404)
    return lot


def resume(lot):
    """« 5 risques », « 1 cartographie »… (pièces jointes : « document »)."""
    out = []
    rang = {f: i for i, f in enumerate(FAMILLES)}
    ordre = sorted((lot.resume or {}).items(), key=lambda x: (rang.get(_etat['principales'].get(x[0]), 99), _etat['rang_table'].get(x[0], 99)))
    for table, n in ordre:
        sing, plur = _etat.get('noms_tables', {}).get(table) or (('document', 'documents') if _etat['principales'].get(table) == 'document'
                                                                  else (table.replace('_', ' '), table.replace('_', ' ')))
        out.append(f'{n} {sing if n == 1 else plur}')
    return out


def visible(u=None):
    u = u or current_user
    return bool(getattr(u, 'is_authenticated', False)) and (_super(u) or _est_admin_org(u))


def _droits_client(cid):
    """(peut_voir, peut_restaurer, peut_supprimer) pour l'utilisateur courant sur cette organisation."""
    if _super():
        return True, True, True
    if not _est_admin_org() or getattr(current_user, 'client_id', None) != cid:
        return False, False, False
    r = reglages(cid)
    return True, r['admin_peut_restaurer'], r['admin_peut_supprimer']


@bp.route('/corbeille')
@login_required
def page():
    from egalyx.commun import client_id_courant
    cid = client_id_courant()
    voir, restaurer_ok, supprimer_ok = _droits_client(cid)
    if not voir or not cid:
        abort(403)
    purger()
    m = _m()
    E = m.CorbeilleElement
    lots = E.query.filter(E.client_id == cid, E.statut == 'corbeille', E.origine == 'suppression').order_by(E.supprime_le.desc()).all()
    historique = E.query.filter(E.client_id == cid, E.statut != 'corbeille', E.origine == 'suppression').order_by(
        E.traite_le.desc()).limit(30).all()
    return render_template('egalyx/corbeille.html', lots=lots, historique=historique, r=reglages(cid), FAMILLES=FAMILLES,
                           restaurer_ok=restaurer_ok, supprimer_ok=supprimer_ok, maintenant=datetime.utcnow(), admin=False)


@bp.route('/corbeille/<int:lid>/restaurer', methods=['POST'])
@login_required
def restaurer_page(lid):
    lot = _lot(lid)
    _voir, ok, _s = _droits_client(lot.client_id)
    if not ok or (lot.origine != 'suppression' and not _super()):
        abort(403)
    try:
        n = restaurer(lot)
    except RestaurationImpossible as e:
        flash(str(e), 'danger')
    else:
        from egalyx.commun import journaliser
        journaliser('corbeille_restauration', {'element': lot.id, 'titre': lot.titre, 'lignes': n}, client_id=lot.client_id, valider=True)
        flash(f'{lot.titre} : restauré ({n} élément{"s" if n > 1 else ""} remis en place).', 'success')
    return redirect(request.form.get('retour') or url_for('corbeille.page'))


@bp.route('/corbeille/<int:lid>/supprimer', methods=['POST'])
@login_required
def supprimer_page(lid):
    lot = _lot(lid)
    _voir, _r, ok = _droits_client(lot.client_id)
    if not ok or lot.statut != 'corbeille':
        abort(403)
    effacer(lot, f'Supprimé définitivement par {_nom(current_user)}')
    from egalyx.commun import journaliser
    journaliser('corbeille_suppression_definitive', {'element': lot.id, 'titre': lot.titre}, client_id=lot.client_id)
    _m().db.session.commit()
    flash(f'{lot.titre} : supprimé définitivement.', 'success')
    return redirect(request.form.get('retour') or url_for('corbeille.page'))


@bp.route('/super-admin/corbeille', methods=['GET', 'POST'])
@login_required
def admin():
    if not _super():
        abort(403)
    m = _m()
    E, R = m.CorbeilleElement, m.CorbeilleReglage
    if request.method == 'POST':
        f = request.form
        cible = f.get('client_id', type=int)
        if f.get('action') == 'retirer' and cible:
            R.query.filter_by(client_id=cible).delete()
            recalculer_expirations(cible, reglages(None)['duree_jours'])
            m.db.session.commit()
            flash('Cette organisation suit de nouveau les réglages par défaut.', 'success')
            return redirect(url_for('corbeille.admin') + '#reglages')
        ligne = R.query.filter_by(client_id=cible).first() if cible else R.query.filter(R.client_id.is_(None)).first()
        if ligne is None:
            ligne = R(client_id=cible)
            m.db.session.add(ligne)
        ligne.actif = bool(f.get('actif'))
        ligne.duree_jours = max(1, min(3650, f.get('duree_jours', type=int) or DUREE_DEFAUT))
        ligne.admin_peut_restaurer = bool(f.get('admin_peut_restaurer'))
        ligne.admin_peut_supprimer = bool(f.get('admin_peut_supprimer'))
        m.db.session.flush()
        recalculer_expirations(cible, ligne.duree_jours)
        from egalyx.commun import journaliser
        journaliser('corbeille_reglages', {'client_id': cible, 'actif': ligne.actif, 'duree': ligne.duree_jours,
                                           'restaurer': ligne.admin_peut_restaurer, 'supprimer': ligne.admin_peut_supprimer},
                    client_id=cible)
        m.db.session.commit()
        flash('Réglages de la corbeille enregistrés.', 'success')
        return redirect(url_for('corbeille.admin') + '#reglages')
    purger()
    filtre = request.args.get('client_id', type=int)
    q = E.query.filter(E.statut == 'corbeille')
    if filtre:
        q = q.filter(E.client_id == filtre)
    lots = q.order_by(E.supprime_le.desc()).limit(300).all()
    historique = E.query.filter(E.statut != 'corbeille').order_by(E.traite_le.desc()).limit(40).all()
    clients = m.Client.query.order_by(m.Client.nom).all()
    propres = {r.client_id: r for r in R.query.filter(R.client_id.isnot(None))}
    stats = {'nb': E.query.filter(E.statut == 'corbeille').count(),
             'restaures': E.query.filter(E.statut == 'restaure', E.traite_le >= datetime.utcnow() - timedelta(days=30)).count(),
             'bientot': E.query.filter(E.statut == 'corbeille', E.expire_le < datetime.utcnow() + timedelta(days=7)).count()}
    return render_template('egalyx/corbeille_admin.html', lots=lots, historique=historique, clients=clients, propres=propres,
                           defaut=reglages(None), reglages_de=reglages, filtre=filtre, stats=stats, FAMILLES=FAMILLES,
                           ORIGINES=ORIGINES, maintenant=datetime.utcnow())


# ====================================================================== installation
def _construire_index():
    m = _m()
    princ, rang = {}, {}
    for famille, (_l, _i, classes) in FAMILLES.items():
        for i, nom in enumerate(classes):
            cls = getattr(m, nom, None)
            t = getattr(cls, '__table__', None)
            if t is not None:
                princ.setdefault(t.name, famille)
                rang.setdefault(t.name, i)
    _etat['principales'], _etat['rang_table'] = princ, rang
    _etat['noms_tables'] = {getattr(getattr(m, c, None), '__tablename__', None): v for c, v in NOMS.items()}
    cascades = {}
    for t in m.db.metadata.sorted_tables:
        for fk in t.foreign_keys:
            if (fk.ondelete or '').upper() == 'CASCADE':
                cascades.setdefault(fk.column.table.name, []).append((t, fk.parent.name, fk.column.name))
    _etat['cascades'] = cascades


def _demarrer(app):
    if os.environ.get('EGALYX_CORBEILLE_PURGE_AUTO', '1') != '1' or app.extensions.get('egalyx_corbeille_planif'):
        return
    try:
        from apscheduler.schedulers.background import BackgroundScheduler
        planif = BackgroundScheduler(daemon=True)

        def tache():
            with app.app_context():
                purger()
        planif.add_job(tache, 'interval', hours=6, id='egalyx_corbeille', replace_existing=True, coalesce=True)
        planif.start()
        app.extensions['egalyx_corbeille_planif'] = planif
    except Exception as e:  # noqa: BLE001
        journal.warning('Corbeille : effacement automatique non planifié (%r)', e)


def enregistrer(app):
    if 'corbeille' not in app.blueprints:
        app.register_blueprint(bp)
    m = _m()
    try:
        with app.app_context():
            m.CorbeilleElement.__table__.create(m.db.engine, checkfirst=True)
            m.CorbeilleReglage.__table__.create(m.db.engine, checkfirst=True)
    except Exception as e:  # noqa: BLE001
        journal.warning('Corbeille : tables non créées (%r)', e)
    _construire_index()
    if os.environ.get('EGALYX_CORBEILLE', '1') == '1' and not _etat['installe']:
        event.listen(m.db.Model, 'before_delete', _avant_suppression, propagate=True)
        event.listen(Session, 'do_orm_execute', _avant_execution)
        event.listen(Session, 'after_flush_postexec', _synchroniser)
        event.listen(Session, 'after_commit', _apres_commit)
        event.listen(Session, 'after_rollback', _apres_annulation)
        os.remove, os.unlink = _remove, _unlink
        _etat['installe'] = True

        @app.teardown_request
        def _fin_requete(_exc):
            try:
                _finir_requete()
            except Exception:  # noqa: BLE001
                pass
    app.jinja_env.globals['corbeille_visible'] = visible
    app.jinja_env.globals['corbeille_resume'] = resume
    _demarrer(app)
