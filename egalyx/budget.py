"""
egalyx/budget.py — module « Contrôle budgétaire » (finances publiques), activé organisation par organisation par le
super admin (module « sur activation » : modules_client.SUR_ACTIVATION). Une organisation sans ce module ne voit rien :
ni menu, ni pages, ni risques ou indicateurs budgétaires.

  - Programmes budgétaires : code (celui de l'export), libellé, responsable de programme, direction, crédits ouverts ;
  - Import de l'export d'exécution budgétaire (Excel ou CSV, une ligne par engagement) : colonnes reconnues
    automatiquement, sinon à associer ; empreinte SHA-256 ; données chiffrées si EGALYX_CLE_CHIFFREMENT ;
  - 12 tests sur la chaîne de la dépense (budget_moteur.TESTS), réglables (seuils, délais) et relançables ;
  - Synthèse par programme et par direction / région : crédits, engagé, liquidé, mandaté, payé, taux, délai, arriérés ;
  - Indicateurs types créés par programme (KRI) et alimentés à chaque import ;
  - Cartographie « Risques budgétaires » : 13 risques types avec leurs contrôles, reliés aux tests.

Droits : « Voir le contrôle budgétaire » (can_view_budget), « Gérer le contrôle budgétaire » (can_manage_budget) ;
l'administrateur de l'organisation a les deux dès que le module est activé.
"""
import hashlib
import io
import json
import logging
from datetime import date, datetime

from flask import Blueprint, abort, flash, redirect, render_template, request, send_file, url_for
from flask_login import current_user, login_required

from egalyx import budget_donnees as bd
from egalyx.commun import client_id_courant, est_super_admin, journaliser, nom_personne

bp = Blueprint('budget', __name__, url_prefix='/controle-budgetaire')
journal = logging.getLogger(__name__)
CODE_MODULE = 'controle_budgetaire'
PERM_VOIR, PERM_GERER = 'can_view_budget', 'can_manage_budget'
PREFIXE_CHIFFRE = b'EGXB1:'
TAILLE_MAX = 25 * 1024 * 1024


def _m():
    import models
    return models


def _bm():
    from egalyx import budget_moteur
    return budget_moteur


# ====================================================================== droits
def module_actif(cid):
    from egalyx.modules_client import module_sur_activation_actif
    m = _m()
    client = m.db.session.get(m.Client, cid) if cid else None
    return module_sur_activation_actif(client, CODE_MODULE)


def _admin_org(u):
    return getattr(u, 'role', None) == 'admin' or bool(getattr(u, 'is_client_admin', False))


def peut_gerer(u=None, cid=None):
    u = u or current_user
    if not getattr(u, 'is_authenticated', False):
        return False
    cid = cid or getattr(u, 'client_id', None)
    if est_super_admin(u):
        return bool(cid) and module_actif(cid)
    return module_actif(cid) and (_admin_org(u) or u.has_permission(PERM_GERER))


def peut_voir(u=None, cid=None):
    u = u or current_user
    if peut_gerer(u, cid):
        return True
    cid = cid or getattr(u, 'client_id', None)
    return bool(getattr(u, 'is_authenticated', False) and not est_super_admin(u) and module_actif(cid) and u.has_permission(PERM_VOIR))


def _cid(gestion=False):
    cid = client_id_courant()
    if not cid:
        abort(404)
    if not module_actif(cid):
        abort(404)                 # module non attribué : la page n'existe pas pour cette organisation
    if not (peut_gerer(cid=cid) if gestion else peut_voir(cid=cid)):
        abort(403)
    return cid


# ====================================================================== stockage
def _chiffrer(octets):
    if octets is None:
        return None
    f = _m()._fernet() if hasattr(_m(), '_fernet') else None
    return PREFIXE_CHIFFRE + f.encrypt(octets) if f is not None else octets


def _dechiffrer(donnees):
    if donnees is None:
        return None
    donnees = bytes(donnees)
    if donnees.startswith(PREFIXE_CHIFFRE):
        f = _m()._fernet()
        if f is None:
            return None
        return f.decrypt(donnees[len(PREFIXE_CHIFFRE):])
    return donnees


def _json_sur(x):
    """Valeurs compatibles JSON (dates, NaN)."""
    return json.loads(json.dumps(x, default=lambda v: v.isoformat() if hasattr(v, 'isoformat') else None).replace('NaN', 'null'))


# ====================================================================== réglages de l'organisation (options)
# Rangés dans ClientConfiguration.preferences['controle_budgetaire'] :
#   controles_actifs : les contrôles automatiques sont-ils utilisés ? (False : seulement la synthèse de l'exécution)
#   controles        : codes des contrôles choisis (None = tous)
#   filtrage         : chacun ne voit que sa direction / son pôle (selon son périmètre d'accès), au lieu de tout le budget
#   correspondance   : {id de direction: [valeurs de la colonne « Direction / région » du fichier]}
DEFAUT_REGLAGES = {'controles_actifs': True, 'controles': None, 'filtrage': False, 'correspondance': {}, 'seuil_maitrise': 15,
                   'source_id': None, 'source_emplacement': ''}


def reglages_org(cid):
    m = _m()
    conf = m.ClientConfiguration.query.filter_by(client_id=cid).first() if cid else None
    r = dict(DEFAUT_REGLAGES)
    r.update(((conf.preferences or {}) if conf else {}).get('controle_budgetaire') or {})
    return r


def enregistrer_reglages_org(cid, r):
    m = _m()
    conf = m.ClientConfiguration.query.filter_by(client_id=cid).first()
    if conf is None:
        conf = m.ClientConfiguration(client_id=cid, couleurs={}, preferences={})
        m.db.session.add(conf)
    prefs = dict(conf.preferences or {})
    prefs['controle_budgetaire'] = {k: r.get(k, v) for k, v in DEFAUT_REGLAGES.items()}
    conf.preferences = prefs
    try:
        m.marquer_json_modifie(conf, 'preferences')
    except Exception:  # noqa: BLE001
        pass


def controles_choisis(r):
    """None = tous les contrôles ; ensemble (éventuellement vide) = seulement ceux-là."""
    if r.get('controles_actifs') is False:
        return set()
    return set(r['controles']) if r.get('controles') is not None else None


def _mots(nom):
    import re
    from egalyx.budget_moteur import _cle
    mots = [_cle(x) for x in re.split(r'[^0-9A-Za-zÀ-ÿ]+', nom or '') if x]
    return [w for w in mots if w]


def correspond(nom_direction, valeur):
    """La valeur du fichier désigne-t-elle cette direction ? (même nom, ou son dernier mot / ses deux derniers mots, ex. « Bouaké »,
    « Abidjan-Nord »). Proposition automatique, corrigeable dans les réglages."""
    from egalyx.budget_moteur import _cle
    v, d = _cle(valeur), _cle(nom_direction)
    if not v or not d:
        return False
    if v == d:
        return True
    mots = _mots(nom_direction)
    cles = {mots[-1]} if mots else set()
    if len(mots) >= 2:
        cles.add(mots[-2] + mots[-1])
    return any(len(c) >= 4 and c in v for c in cles)


def valeurs_du_fichier(cid):
    """Valeurs distinctes de la colonne « Direction / région » dans les contrôles de l'organisation."""
    m = _m()
    vals = set()
    for imp in m.ImportExecutionBudgetaire.query.filter_by(client_id=cid, statut='analyse').all():
        vals |= {x['code'] for x in (imp.synthese or {}).get('directions', []) if x.get('code')}
    return sorted(vals)


def valeurs_de_la_direction(r, direction, valeurs):
    choix = (r.get('correspondance') or {}).get(str(direction.id))
    if choix is not None:
        return set(choix)
    return {v for v in valeurs if correspond(direction.nom, v)}


def perimetre_budget(u, cid):
    """None si la personne voit tout le budget ; sinon {'libelle', 'valeurs'} : les lignes du fichier qu'elle peut voir.
    Ne s'applique que si l'organisation a activé l'option de filtrage, et pas à l'administrateur ni au super admin."""
    r = reglages_org(cid)
    if not r.get('filtrage') or est_super_admin(u) or _admin_org(u):
        return None
    per = getattr(u, 'perimetre_acces', None) or 'organisation'
    if per == 'organisation':
        return None
    m = _m()
    did = getattr(u, 'direction_id', None)
    if not did and getattr(u, 'service_id', None) and hasattr(m, 'Service'):
        sv = m.db.session.get(m.Service, u.service_id)
        did = getattr(sv, 'direction_id', None)
    d = m.db.session.get(m.Direction, did) if did else None
    if d is None or d.client_id != cid:
        return {'libelle': 'aucune direction rattachée', 'valeurs': set()}
    dirs = [d]
    if per == 'pole' and getattr(d, 'pole_id', None):
        dirs = m.Direction.query.filter_by(client_id=cid, pole_id=d.pole_id).all()
    valeurs = valeurs_du_fichier(cid)
    vus = set()
    for x in dirs:
        vus |= valeurs_de_la_direction(r, x, valeurs)
    return {'libelle': ', '.join(x.nom for x in dirs), 'valeurs': vus}


def vue(imp, cid, u=None):
    """Résultats et synthèse que la personne peut voir : complets, ou recalculés sur les seules lignes de son périmètre
    (sans les crédits, qui sont votés par programme et non par direction). Renvoie (resultats, synthese, perimetre)."""
    perim = perimetre_budget(u or current_user, cid)
    if perim is None or imp.statut != 'analyse':
        return imp.resultats or {}, imp.synthese or {}, None
    bm = _bm()
    df = bm.depuis_octets(_dechiffrer(imp.donnees))
    cles = {bm._cle(v) for v in perim['valeurs']}
    sous = df[df['direction'].map(bm._cle).isin(cles)] if cles else df.iloc[0:0]
    colonnes = [c for c, v in (imp.correspondance or {}).items() if v]
    res = bm.executer(sous, colonnes, parametres=imp.parametres or {}, exercice=imp.exercice, date_extraction=imp.date_extraction,
                      actifs=controles_choisis(reglages_org(cid)))
    synth = bm.synthese(sous, res, None, colonnes, imp.date_extraction,
                        int(((imp.parametres or {}).get('BUD_ARRIERES') or {}).get('jours') or 90))
    return _json_sur(res), _json_sur(synth), perim


# ====================================================================== objets
def _programmes(cid):
    m = _m()
    return m.ProgrammeBudgetaire.query.filter_by(client_id=cid).order_by(m.ProgrammeBudgetaire.code).all()


def _import(cid, imp_id):
    m = _m()
    imp = m.db.session.get(m.ImportExecutionBudgetaire, imp_id)
    if imp is None or imp.client_id != cid:
        abort(404)
    return imp


def credits_des_programmes(cid, exercice=None):
    return {p.code: p.credits for p in _programmes(cid) if p.credits and p.actif is not False
            and (not exercice or not p.exercice or p.exercice == exercice)}


def analyser(imp, auteur_id=None):
    """Normalise le fichier (brut ou déjà normalisé), lance les tests, calcule la synthèse. Crée les fiches des programmes
    présents dans le fichier qui n'en ont pas. Renvoie le nombre de programmes créés. Ne valide pas la transaction."""
    bm, m = _bm(), _m()
    corr = imp.correspondance or {}
    if imp.brut is not None:
        ent, _lignes, infos = bm.lire(_dechiffrer(imp.brut), imp.nom_fichier or 'fichier.xlsx')
        df, qualite = bm.normaliser(ent, infos['lignes_brutes'], corr, infos['premiere_ligne'])
        imp.qualite = _json_sur(qualite)
        imp.donnees = _chiffrer(bm.vers_octets(df))
        imp.brut = None
    else:
        df = bm.depuis_octets(_dechiffrer(imp.donnees))
    colonnes = [c for c, v in corr.items() if v]
    resultats = bm.executer(df, colonnes, parametres=imp.parametres or {}, credits=credits_des_programmes(imp.client_id, imp.exercice),
                            exercice=imp.exercice, date_extraction=imp.date_extraction,
                            actifs=controles_choisis(reglages_org(imp.client_id)))
    synth = bm.synthese(df, resultats, credits_des_programmes(imp.client_id, imp.exercice), colonnes, imp.date_extraction,
                        int(((imp.parametres or {}).get('BUD_ARRIERES') or {}).get('jours') or 90))
    imp.resultats, imp.synthese = _json_sur(resultats), _json_sur(synth)
    imp.nb_lignes = int(len(df))
    imp.nb_anomalies = int(sum(r['nb'] for r in resultats.values()))
    imp.statut = 'analyse'
    connus = {p.code for p in _programmes(imp.client_id)}
    crees = 0
    for x in synth['programmes']:
        if x['code'] and x['code'] not in connus:
            m.db.session.add(m.ProgrammeBudgetaire(client_id=imp.client_id, code=x['code'][:30], libelle=f'Programme {x["code"]}'[:200],
                                                   exercice=imp.exercice, indicateurs={}, actif=True, created_by=auteur_id))
            crees += 1
    return crees


# ====================================================================== indicateurs et cartographie
def alimenter_indicateurs(imp, auteur_id=None):
    """Crée au besoin les indicateurs types de chaque programme et leur ajoute la mesure de cet import.
    Renvoie (indicateurs créés, mesures ajoutées)."""
    m = _m()
    from egalyx import budget_moteur as bm
    try:
        from egalyx.profil_reglementaire import profil
        symbole = profil(imp.client_id).get('symbole') or 'FCFA'
    except Exception:  # noqa: BLE001
        symbole = 'FCFA'
    par_code = {x['code']: x for x in (imp.synthese or {}).get('programmes', [])}
    crees = mesures = 0
    quand = datetime.combine(imp.date_extraction, datetime.min.time()) if imp.date_extraction else datetime.utcnow()
    for p in _programmes(imp.client_id):
        x = par_code.get(p.code)
        if x is None or p.actif is False:
            continue
        valeurs = bm.valeurs_indicateurs(x)
        liens = dict(p.indicateurs or {})
        for code, libelle, unite, alerte, critique, cible, sens in bd.INDICATEURS:
            v = valeurs.get(code)
            if v is None:
                continue
            kri = m.db.session.get(m.KRI, liens.get(code)) if liens.get(code) else None
            if kri is None or kri.client_id != imp.client_id:
                kri = m.KRI(nom=f'{libelle} — {p.code} {p.libelle}'[:200], unite_mesure=symbole if unite == 'FCFA' else unite,
                            seuil_alerte=alerte, seuil_critique=critique, seuil_cible=cible, sens_evaluation_seuil=sens,
                            frequence_mesure='mensuelle', type_indicateur='kri' if code in ('arrieres', 'anomalies') else 'kpi',
                            est_actif=True, client_id=imp.client_id, responsable_mesure_id=p.responsable_id, created_by=auteur_id,
                            description=f'Indicateur du contrôle budgétaire, alimenté à chaque import de l’exécution (programme {p.code}).')
                m.db.session.add(kri)
                m.db.session.flush()
                liens[code] = kri.id
                crees += 1
            m.db.session.add(m.MesureKRI(kri_id=kri.id, valeur=float(v), date_mesure=quand, client_id=imp.client_id, created_by=auteur_id,
                                         commentaire=f'Import de l’exécution budgétaire « {imp.nom_fichier} » (exercice {imp.exercice or "—"}).'))
            mesures += 1
        p.indicateurs = liens
        try:
            m.marquer_json_modifie(p, 'indicateurs')
        except Exception:  # noqa: BLE001
            pass
    return crees, mesures


def creer_cartographie(cid, auteur_id=None, exercice=None):
    """Cartographie « Risques budgétaires » avec les risques types et leurs contrôles (sans doublon d'intitulé).
    Renvoie (cartographie, risques créés)."""
    m = _m()
    from egalyx.bibliotheque_donnees import IMPACT_TXT, PROBA_TXT
    nom = 'Risques budgétaires' + (f' {exercice}' if exercice else '')
    carto = m.Cartographie.query.filter_by(client_id=cid, nom=nom).first()
    if carto is None:
        carto = m.Cartographie(nom=nom, client_id=cid, created_by=auteur_id,
                               description='Risques de la chaîne de la dépense et des recettes (contrôle budgétaire). '
                                           'Cotations et contrôles types à adapter.')
        m.db.session.add(carto)
        m.db.session.flush()
    existants = {(r.intitule or '').strip().lower() for r in m.Risque.query.filter_by(cartographie_id=carto.id).all()}
    crees = 0
    for code, cat, intitule, cause, csq, imp_, proba, controles, tests in bd.RISQUES:
        if intitule.lower() in existants:
            continue
        ref = f'{code}-{cid}' if m.Risque.query.filter_by(client_id=cid, reference=code).first() else code
        r = m.Risque(reference=ref, intitule=intitule, categorie=cat, cause_racine=cause, consequences=csq,
                     description='Risque type du contrôle budgétaire' + (f' — tests liés : {", ".join(tests)}.' if tests else '.'),
                     impact=IMPACT_TXT[imp_], probabilite=PROBA_TXT[proba], cartographie_id=carto.id, client_id=cid,
                     created_by=auteur_id, statut='actif')
        for meth in ('calculer_score_risque', 'calculer_niveau_criticite'):
            try:
                getattr(r, meth)()
            except Exception:  # noqa: BLE001
                pass
        m.db.session.add(r)
        m.db.session.flush()
        for n, (nom_c, typ, nature, freq) in enumerate(controles, 1):
            m.db.session.add(m.DispositifMaitrise(
                reference=f'DM-{r.reference}-{n:03d}', nom=nom_c, type_dispositif=typ, nature=nature, frequence=freq, statut='actif',
                risque_id=r.id, client_id=cid, created_by=auteur_id,
                description='Contrôle type du contrôle budgétaire : adaptez-le, désignez un responsable et évaluez son efficacité.'))
        crees += 1
    return carto, crees


# ====================================================================== pages
@bp.route('/')
@login_required
def accueil():
    cid = _cid()
    m = _m()
    imports = m.ImportExecutionBudgetaire.query.filter_by(client_id=cid).order_by(m.ImportExecutionBudgetaire.id.desc()).all()
    dernier = next((i for i in imports if i.statut == 'analyse'), None)
    progs = _programmes(cid)
    users = {u.id: u for u in m.User.query.filter_by(client_id=cid).all()}
    directions = m.Direction.query.filter_by(client_id=cid).order_by(m.Direction.nom).all() if hasattr(m, 'Direction') else []
    carto = m.Cartographie.query.filter(m.Cartographie.client_id == cid, m.Cartographie.nom.ilike('Risques budgétaires%')).first()
    synth, nb_dernier, perim = None, None, None
    if dernier is not None:
        res_v, synth, perim = vue(dernier, cid)
        nb_dernier = sum(r.get('nb', 0) for r in res_v.values())
    r = reglages_org(cid)
    return render_template('egalyx/budget_accueil.html', imports=imports, dernier=dernier, synth=synth, nb_dernier=nb_dernier, perim=perim,
                           programmes=progs, users=users, directions=directions, carto=carto, gerer=peut_gerer(cid=cid),
                           nom_personne=nom_personne, TESTS=_bm().TESTS, RISQUES=bd.RISQUES, annee=date.today().year, symbole=_symbole(cid),
                           reglages=r, choisis=controles_choisis(r), cid=cid, lies=modules_lies(cid))


def modules_lies(cid):
    """Modules dans lesquels le contrôle budgétaire écrit : n'y écrire que s'ils sont ouverts pour l'organisation."""
    from egalyx.modules_client import module_ouvert
    return {'kri': module_ouvert(cid, 'kri'), 'cartographie': module_ouvert(cid, 'cartographie')}


def _symbole(cid):
    try:
        from egalyx.profil_reglementaire import profil
        return profil(cid).get('symbole') or 'FCFA'
    except Exception:  # noqa: BLE001
        return 'FCFA'


def _montant(v):
    if v in (None, ''):
        return None
    try:
        return float(str(v).replace(' ', '').replace(' ', '').replace(',', '.'))
    except ValueError:
        return 'ERREUR'


@bp.route('/programmes', methods=['POST'])
@login_required
def programmes():
    cid = _cid(gestion=True)
    m = _m()
    f = request.form
    prog_id = f.get('prog_id', type=int)
    p = m.db.session.get(m.ProgrammeBudgetaire, prog_id) if prog_id else None
    if prog_id and (p is None or p.client_id != cid):
        abort(404)
    if f.get('action') == 'supprimer' and p is not None:
        p.actif = False
        journaliser('budget_programme_retire', {'programme': p.code}, client_id=cid)
        m.db.session.commit()
        flash(f'Programme {p.code} retiré (ses indicateurs sont conservés).', 'success')
        return redirect(url_for('budget.accueil') + '#programmes')
    code = (f.get('code') or '').strip()[:30]
    libelle = (f.get('libelle') or '').strip()[:200]
    credits = _montant(f.get('credits'))
    if not code or not libelle:
        flash('Indiquez le code (tel qu’il figure dans l’export) et le libellé du programme.', 'warning')
        return redirect(url_for('budget.accueil') + '#programmes')
    if credits == 'ERREUR':
        flash('Montant des crédits illisible.', 'warning')
        return redirect(url_for('budget.accueil') + '#programmes')
    doublon = m.ProgrammeBudgetaire.query.filter_by(client_id=cid, code=code).first()
    if doublon is not None and doublon is not p:
        if doublon.actif is False and p is None:
            p = doublon                      # on réactive le programme retiré
        else:
            flash(f'Le programme {code} existe déjà.', 'warning')
            return redirect(url_for('budget.accueil') + '#programmes')
    nouveau = p is None
    if nouveau:
        p = m.ProgrammeBudgetaire(client_id=cid, indicateurs={}, created_by=current_user.id)
        m.db.session.add(p)
    ids_users = {u.id for u in m.User.query.filter_by(client_id=cid).all()}
    ids_dirs = {d.id for d in m.Direction.query.filter_by(client_id=cid).all()} if hasattr(m, 'Direction') else set()
    p.code, p.libelle, p.credits, p.actif = code, libelle, credits, True
    p.exercice = f.get('exercice', type=int) or None
    p.responsable_id = f.get('responsable_id', type=int) if f.get('responsable_id', type=int) in ids_users else None
    p.direction_id = f.get('direction_id', type=int) if f.get('direction_id', type=int) in ids_dirs else None
    m.db.session.flush()
    journaliser('budget_programme_enregistre', {'programme': p.code, 'credits': p.credits}, client_id=cid)
    m.db.session.commit()
    flash(f'Programme {p.code} {"créé" if nouveau else "mis à jour"}.', 'success')
    return redirect(url_for('budget.accueil') + '#programmes')


@bp.route('/importer', methods=['POST'])
@login_required
def importer():
    cid = _cid(gestion=True)
    m, bm = _m(), _bm()
    fichier = request.files.get('fichier')
    if not fichier or not fichier.filename:
        flash('Choisissez le fichier de l’exécution budgétaire (Excel ou CSV).', 'warning')
        return redirect(url_for('budget.accueil'))
    octets = fichier.read(TAILLE_MAX + 1)
    if len(octets) > TAILLE_MAX:
        flash('Fichier trop volumineux (25 Mo au maximum) : découpez-le par trimestre.', 'warning')
        return redirect(url_for('budget.accueil'))
    try:
        imp = creer_import(cid, octets, fichier.filename, request.form.get('exercice', type=int), request.form.get('date_extraction'))
    except ValueError as e:
        flash(str(e), 'danger')
        return redirect(url_for('budget.accueil'))
    if _bm().manquants(imp.correspondance or {}):
        m.db.session.commit()
        flash('Associez les colonnes de votre fichier avant de lancer le contrôle.', 'info')
        return redirect(url_for('budget.colonnes', imp_id=imp.id))
    return _lancer(imp, cid)


def creer_import(cid, octets, nom_fichier, exercice=None, date_extraction=None, origine=None):
    """Enregistre un fichier d'exécution (déposé ou lu par un connecteur) prêt à contrôler. ValueError si illisible."""
    m, bm = _m(), _bm()
    try:
        entetes, _lignes, _infos = bm.lire(octets, nom_fichier)
    except Exception as e:  # noqa: BLE001  — ErreurFichier : message clair pour l'utilisateur
        raise ValueError(str(e) if 'Erreur' in type(e).__name__ else 'Le fichier n’a pas pu être lu.')
    if isinstance(date_extraction, date):
        extraction = date_extraction
    else:
        try:
            extraction = datetime.strptime(date_extraction or '', '%Y-%m-%d').date()
        except ValueError:
            extraction = date.today()
    exercice = exercice or extraction.year
    corr = bm.proposer(entetes)
    imp = m.ImportExecutionBudgetaire(client_id=cid, exercice=exercice, nom_fichier=(nom_fichier or 'execution.csv')[:255],
                                      empreinte=hashlib.sha256(octets).hexdigest(), date_extraction=extraction, statut='a_associer',
                                      entetes=entetes, correspondance=corr, parametres={},
                                      brut=_chiffrer(octets), created_by=getattr(current_user, 'id', None))
    m.db.session.add(imp)
    m.db.session.flush()
    journaliser('budget_import', dict({'import': imp.id, 'fichier': imp.nom_fichier, 'empreinte': imp.empreinte},
                                      **({'source': origine} if origine else {})), client_id=cid)
    return imp


def _lancer(imp, cid):
    m = _m()
    try:
        crees = analyser(imp, current_user.id)
    except Exception as e:  # noqa: BLE001
        m.db.session.rollback()
        journal.warning('Contrôle budgétaire : analyse impossible (%r)', e)
        flash('Le contrôle n’a pas pu être réalisé sur ce fichier. Vérifiez les colonnes associées.', 'danger')
        return redirect(url_for('budget.colonnes', imp_id=imp.id))
    journaliser('budget_controle', {'import': imp.id, 'lignes': imp.nb_lignes, 'anomalies': imp.nb_anomalies}, client_id=cid)
    try:                                    # option du super admin « budget_notifications »
        from egalyx import budget_suites
        budget_suites.notifier_controle(imp, current_user.id)
    except Exception as e:  # noqa: BLE001  — une notification manquée ne bloque pas le contrôle
        journal.warning('Contrôle budgétaire : notifications non envoyées (%r)', e)
    m.db.session.commit()
    flash(f'{imp.nb_lignes} ligne(s) contrôlée(s) : {imp.nb_anomalies} anomalie(s).'
          + (f' {crees} programme(s) ajouté(s) : complétez leur libellé et leurs crédits.' if crees else ''), 'success')
    return redirect(url_for('budget.resultat', imp_id=imp.id))


@bp.route('/import/<int:imp_id>/colonnes', methods=['GET', 'POST'])
@login_required
def colonnes(imp_id):
    cid = _cid(gestion=True)
    imp = _import(cid, imp_id)
    bm = _bm()
    if imp.brut is None:
        flash('Ce fichier a déjà été contrôlé : importez-le à nouveau pour changer les colonnes.', 'info')
        return redirect(url_for('budget.resultat', imp_id=imp.id))
    entetes = imp.entetes or []
    if request.method == 'POST':
        corr = {c[0]: request.form.get('c_' + c[0]) for c in bm.champs() if request.form.get('c_' + c[0]) in entetes}
        if len(set(corr.values())) < len(corr):
            flash('Une même colonne du fichier est associée à deux champs.', 'warning')
        elif bm.manquants(corr):
            flash('Colonnes obligatoires non associées : ' + ', '.join(bm.manquants(corr)) + '.', 'warning')
        else:
            imp.correspondance = corr
            return _lancer(imp, cid)
        corr_aff = corr
    else:
        corr_aff = imp.correspondance or {}
    return render_template('egalyx/budget_colonnes.html', imp=imp, entetes=entetes, champs=bm.champs(), corr=corr_aff,
                           manquants=bm.manquants(corr_aff))


@bp.route('/import/<int:imp_id>')
@login_required
def resultat(imp_id):
    cid = _cid()
    imp = _import(cid, imp_id)
    if imp.statut != 'analyse':
        return redirect(url_for('budget.colonnes', imp_id=imp.id))
    progs = {p.code: p for p in _programmes(cid)}
    test = request.args.get('test')
    res, synth, perim = vue(imp, cid)
    choisi = res.get(test) if test in res and not res[test].get('desactive') else None
    risques = {r[0]: r[2] for r in bd.RISQUES}
    reg = reglages_org(cid)
    from egalyx import budget_audit
    pont = perim is None and budget_audit.disponible(cid)
    from egalyx import budget_suites
    vers_incidents = perim is None and budget_suites.incidents_disponibles(cid)
    former = perim is None and budget_suites.formation_disponible(cid)
    return render_template('egalyx/budget_resultat.html', imp=imp, s=synth, res=res, choisi=choisi, progs=progs, perim=perim,
                           pont=pont, vers_incidents=vers_incidents, former=former, missions=budget_audit.missions_ouvertes(cid) if pont else [], lies=modules_lies(cid),
                           nb_anomalies=sum(r.get('nb', 0) for r in res.values()), controles_actifs=reg.get('controles_actifs') is not False,
                           gerer=peut_gerer(cid=cid) and perim is None, risques=risques, TESTS=_bm().TESTS, NIVEAUX=_bm().NIVEAUX,
                           symbole=_symbole(cid))


@bp.route('/import/<int:imp_id>/reglages', methods=['POST'])
@login_required
def reglages(imp_id):
    cid = _cid(gestion=True)
    imp = _import(cid, imp_id)
    if imp.statut != 'analyse':
        abort(400)
    params = {}
    for t in _bm().TESTS:
        for code, _lib, defaut in t['params']:
            brut = (request.form.get(f'{t["code"]}__{code}') or '').strip()
            if brut == '':
                continue
            if isinstance(defaut, (int, float)):
                v = _montant(brut)
                if v == 'ERREUR' or v is None or v < 0:
                    flash(f'Valeur illisible pour « {_lib} » ({t["titre"]}).', 'warning')
                    return redirect(url_for('budget.resultat', imp_id=imp.id) + '#reglages')
                params.setdefault(t['code'], {})[code] = int(v) if isinstance(defaut, int) else v
            else:
                params.setdefault(t['code'], {})[code] = brut[:300]
    imp.parametres = params
    return _lancer(imp, cid)


@bp.route('/import/<int:imp_id>/indicateurs', methods=['POST'])
@login_required
def indicateurs(imp_id):
    cid = _cid(gestion=True)
    imp = _import(cid, imp_id)
    if imp.statut != 'analyse':
        abort(400)
    if not modules_lies(cid)['kri']:
        flash('Le module « Indicateurs de risque (KRI) » n’est pas ouvert pour votre organisation.', 'warning')
        return redirect(url_for('budget.resultat', imp_id=imp.id))
    crees, mesures = alimenter_indicateurs(imp, current_user.id)
    journaliser('budget_indicateurs', {'import': imp.id, 'crees': crees, 'mesures': mesures}, client_id=cid)
    _m().db.session.commit()
    flash(f'{mesures} mesure(s) enregistrée(s)' + (f', {crees} indicateur(s) créé(s)' if crees else '') + ' dans les indicateurs (KRI).', 'success')
    return redirect(url_for('budget.resultat', imp_id=imp.id))


@bp.route('/import/<int:imp_id>/supprimer', methods=['POST'])
@login_required
def supprimer(imp_id):
    cid = _cid(gestion=True)
    imp = _import(cid, imp_id)
    m = _m()
    journaliser('budget_import_supprime', {'import': imp.id, 'fichier': imp.nom_fichier}, client_id=cid)
    m.db.session.delete(imp)
    m.db.session.commit()
    flash('Import supprimé : il reste restaurable depuis la corbeille pendant sa durée de conservation. '
          'Les mesures déjà enregistrées dans les indicateurs sont conservées.', 'success')
    return redirect(url_for('budget.accueil'))


@bp.route('/import/<int:imp_id>/anomalies.xlsx')
@login_required
def export(imp_id):
    cid = _cid()
    imp = _import(cid, imp_id)
    from openpyxl import Workbook
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = 'Anomalies'
    ws.append(['Test', 'Niveau', 'Ligne du fichier', 'Programme', 'Direction', 'Engagement', 'Bénéficiaire', 'Montant', 'Détail'])
    for c in ws[1]:
        c.font = Font(bold=True)
    res_v, synth_v, perim = vue(imp, cid)
    for r in res_v.values():
        for a in r.get('anomalies') or []:
            ws.append([r['titre'], _bm().NIVEAUX.get(r['niveau'], r['niveau']), a['ligne'], a['programme'], a.get('direction', ''),
                       a['engagement'], a['beneficiaire'], a['montant'], a['detail']])
    s = wb.create_sheet('Programmes')
    s.append(['Programme', 'Crédits', 'Engagé', 'Liquidé', 'Mandaté', 'Payé', 'Taux d’engagement (%)', 'Taux d’exécution (%)',
              'Délai moyen de paiement (j)', 'Arriérés', 'Anomalies'])
    for x in synth_v.get('programmes', []):
        s.append([x['code'], x['credits'], x['engage'], x['liquide'], x['mandate'], x['paye'], x['taux_engagement'], x['taux_execution'],
                  x['delai_paiement'], x['arrieres'], x['anomalies']])
    out = io.BytesIO()
    wb.save(out)
    out.seek(0)
    journaliser('budget_export', {'import': imp.id, 'perimetre': perim['libelle'] if perim else None}, client_id=cid, valider=True)
    return send_file(out, as_attachment=True, download_name=f'controle_budgetaire_{imp.exercice or ""}_{imp.id}.xlsx',
                     mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')


def _seuil_saisi(valeur, precedent):
    """Seuil d'alerte des propositions de note de maîtrise (% d'engagements en anomalie), entre 1 et 100."""
    try:
        v = float(str(valeur).replace(',', '.'))
        return v if 1 <= v <= 100 else (precedent or 15)
    except (TypeError, ValueError):
        return precedent or 15


@bp.route('/reglages', methods=['GET', 'POST'])
@login_required
def reglages_module():
    """Options de l'organisation : contrôles automatiques (oui / non, lesquels) et filtrage par périmètre."""
    cid = _cid(gestion=True)
    m, bm = _m(), _bm()
    r = reglages_org(cid)
    directions = m.Direction.query.filter_by(client_id=cid).order_by(m.Direction.nom).all() if hasattr(m, 'Direction') else []
    valeurs = valeurs_du_fichier(cid)
    if request.method == 'POST':
        f = request.form
        codes = [t['code'] for t in bm.TESTS]
        coches = [c for c in codes if f.get('ctl_' + c) == '1']
        nouveau = {'controles_actifs': f.get('controles_actifs') == '1',
                   # contrôles désactivés : les cases sont grisées (non envoyées) → on garde le choix précédent
                   'controles': (None if len(coches) == len(codes) else coches) if f.get('controles_actifs') == '1' else r.get('controles'),
                   'filtrage': f.get('filtrage') == '1',
                   'correspondance': {str(d.id): [v for v in f.getlist(f'dir_{d.id}') if v in valeurs] for d in directions}
                   if f.get('correspondance_envoyee') == '1' else r.get('correspondance') or {},
                   'seuil_maitrise': _seuil_saisi(f.get('seuil_maitrise'), r.get('seuil_maitrise'))}
        changement_controles = (nouveau['controles_actifs'], nouveau['controles']) != (r.get('controles_actifs') is not False, r.get('controles'))
        enregistrer_reglages_org(cid, nouveau)
        relances = 0
        if changement_controles:                      # les contrôles déjà réalisés sont recalculés avec le nouveau choix
            for imp in m.ImportExecutionBudgetaire.query.filter_by(client_id=cid, statut='analyse').order_by(
                    m.ImportExecutionBudgetaire.id.desc()).limit(20).all():
                try:
                    analyser(imp, current_user.id)
                    relances += 1
                except Exception as e:  # noqa: BLE001
                    journal.warning('Contrôle budgétaire : nouvelle analyse impossible (%r)', e)
        journaliser('budget_reglages', {'controles_actifs': nouveau['controles_actifs'], 'controles': nouveau['controles'],
                                        'filtrage': nouveau['filtrage'], 'imports_recalcules': relances}, client_id=cid)
        m.db.session.commit()
        flash('Réglages enregistrés.' + (f' {relances} contrôle(s) recalculé(s) avec votre choix.' if relances else ''), 'success')
        return redirect(url_for('budget.reglages_module'))
    from egalyx.maitrise_proposee import option_active as _mp_active
    proposition = {d.id: sorted(valeurs_de_la_direction(r, d, valeurs)) for d in directions}
    return render_template('egalyx/budget_reglages.html', r=r, choisis=controles_choisis(r), TESTS=bm.TESTS, NIVEAUX=bm.NIVEAUX,
                           directions=directions, valeurs=valeurs, proposition=proposition,
                           auto={d.id: str(d.id) not in (r.get('correspondance') or {}) for d in directions},
                           maitrise_proposee_active=_mp_active(cid))


@bp.route('/cartographie', methods=['POST'])
@login_required
def cartographie():
    cid = _cid(gestion=True)
    if not modules_lies(cid)['cartographie']:
        flash('Le module « Cartographie des risques » n’est pas ouvert pour votre organisation.', 'warning')
        return redirect(url_for('budget.accueil'))
    carto, n = creer_cartographie(cid, current_user.id, request.form.get('exercice', type=int))
    journaliser('budget_cartographie', {'cartographie': carto.id, 'risques': n}, client_id=cid)
    _m().db.session.commit()
    flash(f'Cartographie « {carto.nom} » : {n} risque(s) ajouté(s) avec leurs contrôles types.' if n
          else f'La cartographie « {carto.nom} » contient déjà tous les risques budgétaires.', 'success')
    return redirect(url_for('budget.accueil') + '#cartographie')


@bp.route('/modele.xlsx')
@login_required
def modele():
    _cid()
    return send_file(io.BytesIO(_bm().fichier_modele()), as_attachment=True, download_name='modele_execution_budgetaire.xlsx',
                     mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')


# ====================================================================== enregistrement
def visible():
    try:
        cid = client_id_courant()
        return bool(cid) and peut_voir(cid=cid)
    except Exception:  # noqa: BLE001
        return False


def fr(x, decimales=0):
    """12 500 000 (espaces fines) ; — si vide."""
    if x is None or x == '':
        return '—'
    try:
        v = float(x)
    except (TypeError, ValueError):
        return str(x)
    if v != v:
        return '—'
    return f'{v:,.{decimales}f}'.replace(',', '\u202f').replace('.', ',')


def enregistrer(app):
    from egalyx import budget_audit, budget_suites, budget_pilotage, budget_connecteur  # noqa: F401  — ajoutent leurs routes au blueprint
    from egalyx import budget_performance       # performance des programmes (option budget_performance)
    from egalyx import budget_missions
    budget_missions.brancher()          # contrôles budgétaires dans l'analyse de données des missions (option)
    app.register_blueprint(bp)
    budget_connecteur.enregistrer_cli(app)
    app.jinja_env.globals['budget_source_contexte'] = budget_connecteur.contexte
    app.jinja_env.globals['budget_visible'] = visible
    app.jinja_env.globals['budget_fr'] = fr
    budget_suites.enregistrer(app)      # bouton « Former » (option budget_formation)
    budget_pilotage.enregistrer(app)    # carte du tableau de bord stratégique (option budget_pilotage)
    budget_performance.enregistrer(app)
    with app.app_context():
        try:
            m = _m()
            for t in (m.ProgrammeBudgetaire, m.ImportExecutionBudgetaire):
                t.__table__.create(m.db.engine, checkfirst=True)
        except Exception:  # noqa: BLE001
            pass


# les routes de la performance des programmes sont posées sur ce blueprint dès son chargement
# (avant tout enregistrement dans une application) ; l'option du super admin décide ensuite si elles répondent.
from egalyx import budget_performance as _budget_performance  # noqa: E402,F401
