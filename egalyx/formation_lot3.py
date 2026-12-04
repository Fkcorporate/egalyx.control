"""
egalyx/formation_lot3.py — Formation à la conformité (e-learning), lot 3.

  - Public visé (encadrement, agents, fonctions de contrôle) : champ « publics » des modules (formation_bibliotheque.PUBLICS) ;
    au lancement, une campagne peut viser « selon la fonction », et un parcours peut adapter la cible module par module ;
  - Inscription automatique : une campagne peut ajouter chaque heure les nouvelles personnes qui correspondent à sa cible
    (nouvel arrivant, changement de direction) ; appelée par formation_conformite_lot2.relancer_automatiquement ;
  - « Former » depuis une non-conformité qualité ou un incident : campagne préremplie (titre, message, direction concernée),
    reliée à son origine et rappelée sur la fiche d'origine ;
  - Pilotage e-learning (super admin) : par organisation, activation du module, secteur d'activité, formations recommandées
    installées en un clic, mises à jour disponibles, campagnes, taux de validation et retards.
"""
import logging
from datetime import date

from flask import abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from egalyx import formation_bibliotheque as fb
from egalyx import formation_conformite as fc
from egalyx.commun import est_super_admin, journaliser

bp = fc.bp
journal = logging.getLogger(__name__)
TYPES_ORIGINE = {'non_conformite': 'Non-conformité', 'incident': 'Incident'}
AVEC_ARTICLE = {'non_conformite': 'la non-conformité', 'incident': 'l’incident'}


def _m():
    import models
    return models


def _url(endpoint, **kw):
    try:
        return url_for(endpoint, **kw)
    except Exception:  # noqa: BLE001
        return None


# ====================================================================== origine d'une campagne (« suite à »)
def _direction_par_nom(cid, nom):
    m = _m()
    if not nom or not hasattr(m, 'Direction'):
        return None
    d = m.Direction.query.filter_by(client_id=cid, nom=nom).first()
    return d.id if d else None


def origine(cid, genre, oid):
    """Fiche d'origine d'une formation : dict(type, id, libelle, reference, titre, url, directions) ou None
    (type inconnu, objet introuvable ou d'une autre organisation)."""
    m = _m()
    try:
        oid = int(oid)
    except (TypeError, ValueError):
        return None
    if genre == 'non_conformite' and hasattr(m, 'NonConformite'):
        o = m.db.session.get(m.NonConformite, oid)
        if o is None or o.client_id != cid:
            return None
        plan = m.db.session.get(m.PlanQualiteFonction, o.plan_qualite_id) if getattr(o, 'plan_qualite_id', None) else None
        dirs = [plan.direction_id] if plan is not None and getattr(plan, 'direction_id', None) else []
        return {'type': genre, 'id': o.id, 'libelle': TYPES_ORIGINE[genre], 'article': AVEC_ARTICLE[genre], 'reference': o.reference, 'titre': o.titre,
                'url': _url('detail_non_conformite', nc_id=o.id), 'directions': dirs,
                'detail': (o.cause_racine or o.description or '')[:600]}
    if genre == 'incident' and hasattr(m, 'Incident'):
        o = m.db.session.get(m.Incident, oid)
        if o is None or o.client_id != cid:
            return None
        dirs = []
        risque = m.db.session.get(m.Risque, o.risque_id) if getattr(o, 'risque_id', None) else None
        carto = m.db.session.get(m.Cartographie, risque.cartographie_id) if risque is not None and getattr(risque, 'cartographie_id', None) else None
        if carto is not None and getattr(carto, 'direction_id', None):
            dirs = [carto.direction_id]
        else:
            d = _direction_par_nom(cid, getattr(o, 'direction_associee', None))
            dirs = [d] if d else []
        return {'type': genre, 'id': o.id, 'libelle': TYPES_ORIGINE[genre], 'article': AVEC_ARTICLE[genre], 'reference': o.reference, 'titre': o.titre,
                'url': _url('detail_incident', id=o.id), 'directions': dirs,
                'detail': (getattr(o, 'description', None) or '')[:600]}
    return None


def lire_origine(valeur, cid):
    """« type:id » (formulaire ou adresse) → origine vérifiée, ou None."""
    if not valeur or ':' not in str(valeur):
        return None
    genre, oid = str(valeur).split(':', 1)
    if genre == 'budget':                         # contrôle budgétaire (option du super admin « budget_formation »)
        try:
            from egalyx import budget_suites
            return budget_suites.origine_formation(cid, oid)
        except Exception as e:  # noqa: BLE001
            journal.debug('origine budget : %r', e)
            return None
    return origine(cid, genre, oid) if genre in TYPES_ORIGINE else None


def preremplissage(orig, directions_existantes):
    """Saisie préremplie du formulaire de campagne pour une formation « suite à » une non-conformité ou un incident."""
    from werkzeug.datastructures import MultiDict
    dirs = [str(d) for d in orig['directions'] if d in {x.id for x in directions_existantes}]
    art = orig.get('article') or AVEC_ARTICLE.get(orig['type'], orig['libelle'].lower())
    valeurs = [('titre', f'Formation suite à {art} {orig["reference"]}'[:200]),
               ('message', f'Cette formation fait suite à {art} {orig["reference"]} — « {orig["titre"]} ». '
                           'Elle rappelle les règles à appliquer pour éviter qu’elle se reproduise.'[:2000]),
               ('cible_type', 'directions' if dirs else 'tous'), ('relances_auto', '1')]
    valeurs += [('cible_directions', d) for d in dirs]
    if orig.get('module_id'):
        valeurs.append(('module_id', str(orig['module_id'])))
    if orig['type'] == 'budget':
        valeurs[0] = ('titre', f'Formation suite au contrôle budgétaire {orig["reference"]}'[:200])
        valeurs[1] = ('message', (f'Cette formation fait suite au contrôle de l’exécution budgétaire {orig["reference"]} : '
                                  f'{orig["titre"]}. Elle rappelle les règles de la chaîne de la dépense pour éviter que ces anomalies se reproduisent.')[:2000])
    return MultiDict(valeurs)


def formation_suite(genre, obj):
    """Pour la fiche d'une non-conformité ou d'un incident : lien « Former » et formations déjà lancées.
    None si l'e-learning n'est pas ouvert à cette organisation ou si la personne ne peut pas lancer de campagne."""
    try:
        cid = getattr(obj, 'client_id', None)
        if genre not in TYPES_ORIGINE or not cid or not getattr(current_user, 'is_authenticated', False) or not fc.peut_gerer(cid=cid):
            return None
        if not fc.module_actif(cid):
            return None
        m = _m()
        camps = m.CampagneFormationConformite.query.filter_by(client_id=cid, origine_type=genre, origine_id=obj.id).all()
        return {'url': url_for('formation_conformite.campagne_form', origine=f'{genre}:{obj.id}'),
                'campagnes': [{'c': c, 'stats': fc.chiffres(c), 'url': url_for('formation_conformite.campagne', kid=c.id)} for c in camps]}
    except Exception as e:  # noqa: BLE001
        journal.debug('formation_suite : %r', e)
        return None


# ====================================================================== inscription automatique
def inscrire_nouveaux(c, jour=None):
    """Campagne active avec inscription automatique, date limite non dépassée : ajoute les nouvelles personnes de la cible.
    Renvoie le nombre ajouté (0 en cas d'échec : la contrainte d'unicité protège des doublons entre serveurs)."""
    m = _m()
    jour = jour or date.today()
    if c.inscription_auto is not True or c.statut != 'active' or (c.date_limite and c.date_limite < jour):
        return 0
    try:
        n = fc.synchroniser(c)
        if n:
            journaliser('formation_inscription_auto', {'campagne_id': c.id, 'ajoutes': n}, client_id=c.client_id)
        m.db.session.commit()
        return n
    except Exception as e:  # noqa: BLE001
        m.db.session.rollback()
        journal.warning('Formation : inscription automatique impossible pour la campagne %s (%r)', c.id, e)
        return 0


# ====================================================================== pilotage (super admin)
def _exiger_super_admin():
    if not est_super_admin(current_user):
        abort(403)


def recommandes(cid):
    """Modules publiés de la bibliothèque qui conviennent à l'organisation (pays et secteur), tous parcours confondus."""
    from egalyx import formation_conformite_lot2 as lot2
    m = _m()
    profil, secteur = lot2._profil_client(cid), lot2._secteur_client(cid)
    return [b for b in m.ModuleBibliothequeFormation.query.filter_by(statut='publie').order_by(
        m.ModuleBibliothequeFormation.parcours, m.ModuleBibliothequeFormation.ordre).all()
        if b.parcours in fb.PARCOURS and lot2.pour_le_client(b, profil, secteur)]


def activer_module(client, actif):
    """Ouvre ou ferme l'e-learning d'une organisation sans toucher à ses autres modules."""
    from egalyx import modules_client as mc
    return mc.activer_module(client, fc.CODE_MODULE, actif)


def tableau(clients):
    """Une ligne par organisation : état de l'e-learning et chiffres de suivi."""
    from egalyx import formation_conformite_lot2 as lot2
    from egalyx.profil_reglementaire import SECTEURS
    m = _m()
    ids = [c.id for c in clients]
    biblio = {b.code: b for b in m.ModuleBibliothequeFormation.query.filter_by(statut='publie').all()}
    mods = m.ModuleFormationConformite.query.filter(m.ModuleFormationConformite.client_id.in_(ids or [-1]),
                                                    m.ModuleFormationConformite.statut != 'archive').all()
    camps = m.CampagneFormationConformite.query.filter(m.CampagneFormationConformite.client_id.in_(ids or [-1])).all()
    affs = m.AffectationFormationConformite.query.filter(m.AffectationFormationConformite.client_id.in_(ids or [-1])).all()
    par_camp = {c.id: c for c in camps}
    jour = date.today()
    lignes = []
    for cl in clients:
        mc_ = [x for x in mods if x.client_id == cl.id]
        origines = {x.origine for x in mc_ if x.origine}
        maj = sum(1 for x in mc_ if x.origine in biblio and (x.origine_version or 0) < (biblio[x.origine].version or 1))
        actives = [c for c in camps if c.client_id == cl.id and c.statut == 'active']
        a_cl = [a for a in affs if a.client_id == cl.id]
        reussi = sum(1 for a in a_cl if a.statut == 'reussi')
        retard = sum(1 for a in a_cl if a.campagne_id in par_camp and fc.statut_effectif(a, par_camp[a.campagne_id], jour) == 'en_retard')
        actif = fc.module_actif(cl.id)
        secteur = lot2._secteur_client(cl.id)
        a_installer = [b for b in recommandes(cl.id) if b.code not in origines] if actif else []
        lignes.append({'client': cl, 'actif': actif, 'secteur': secteur, 'secteur_libelle': SECTEURS[secteur]['libelle'] if secteur else None,
                       'profil': lot2._profil_client(cl.id), 'modules': len(mc_), 'maj': maj, 'a_installer': len(a_installer),
                       'campagnes': len(actives), 'affectations': len(a_cl), 'reussi': reussi, 'retard': retard,
                       'taux': round(100 * reussi / len(a_cl)) if a_cl else None})
    return lignes


@bp.route('/pilotage', methods=['GET', 'POST'])
@login_required
def pilotage():
    """Super admin : l'e-learning de toutes les organisations sur une page."""
    _exiger_super_admin()
    from egalyx import formation_conformite_lot2 as lot2
    from egalyx.profil_reglementaire import SECTEURS, definir_secteur
    m = _m()
    if request.method == 'POST':
        f = request.form
        client = m.db.session.get(m.Client, f.get('client_id', type=int) or 0)
        if client is None:
            abort(404)
        action = f.get('action')
        if action in ('activer', 'desactiver'):
            n = activer_module(client, action == 'activer')
            journaliser('formation_pilotage_module', {'actif': action == 'activer'}, client_id=client.id)
            msg = (f'E-learning ouvert pour {client.nom}.' + (f' Ses administrateurs ({n}) reçoivent les droits de gestion.' if n else '')
                   if action == 'activer' else f'E-learning fermé pour {client.nom} : les données sont conservées.')
        elif action == 'secteur':
            code = f.get('secteur') or ''
            if code and code not in SECTEURS:
                abort(400)
            definir_secteur(client.id, code)
            journaliser('secteur_activite', {'secteur': code or None, 'par': 'super_admin'}, client_id=client.id)
            msg = f'{client.nom} : secteur « {SECTEURS[code]["libelle"]} ».' if code else f'{client.nom} : secteur retiré.'
        elif action == 'installer':
            if not fc.module_actif(client.id):
                flash('Ouvrez d’abord l’e-learning pour cette organisation.', 'warning')
                return redirect(url_for('formation_conformite.pilotage'))
            n = 0
            for b in recommandes(client.id):
                deja = m.ModuleFormationConformite.query.filter(m.ModuleFormationConformite.client_id == client.id,
                                                                m.ModuleFormationConformite.origine == b.code,
                                                                m.ModuleFormationConformite.statut != 'archive').first()
                if deja is None:
                    mod = m.ModuleFormationConformite(client_id=client.id, statut='publie', version=1, created_by=current_user.id)
                    lot2._copier(b, mod, client.id)
                    m.db.session.add(mod)
                    n += 1
            journaliser('formation_pilotage_installation', {'modules': n}, client_id=client.id)
            msg = (f'{n} formation(s) installée(s) chez {client.nom}, publiées et prêtes à être lancées.' if n
                   else f'{client.nom} a déjà toutes les formations recommandées.')
        else:
            abort(400)
        m.db.session.commit()
        flash(msg, 'success')
        return redirect(url_for('formation_conformite.pilotage') + f'#client-{client.id}')
    clients = m.Client.query.order_by(m.Client.nom).all()
    lignes = tableau(clients)
    biblio = m.ModuleBibliothequeFormation.query.filter_by(statut='publie').all()
    par_secteur = {code: sum(1 for b in biblio if code in lot2.secteurs_du_module(b)) for code in SECTEURS}
    totaux = {'ouverts': sum(1 for x in lignes if x['actif']), 'modules': len(biblio),
              'affectations': sum(x['affectations'] for x in lignes), 'reussi': sum(x['reussi'] for x in lignes),
              'retard': sum(x['retard'] for x in lignes), 'campagnes': sum(x['campagnes'] for x in lignes)}
    totaux['taux'] = round(100 * totaux['reussi'] / totaux['affectations']) if totaux['affectations'] else None
    return render_template('egalyx/formation_pilotage.html', lignes=lignes, totaux=totaux, SECTEURS=SECTEURS,
                           par_secteur=par_secteur, PARCOURS=fb.PARCOURS, PROFILS=lot2.PROFILS,
                           nb_parcours={code: sum(1 for b in biblio if b.parcours == code) for code in fb.PARCOURS})


def enregistrer(app):
    app.jinja_env.globals['formation_suite'] = formation_suite
    app.jinja_env.globals['formation_publics'] = lambda: fb.PUBLICS
    app.jinja_env.globals['formation_publics_du_module'] = fb.publics_du_module
