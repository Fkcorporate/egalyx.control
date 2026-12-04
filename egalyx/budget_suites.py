"""
egalyx/budget_suites.py — suites données au contrôle budgétaire, chacune activée par le super admin pour une organisation :

  - « budget_incidents »     : les anomalies cochées deviennent des incidents (registre des incidents), reliés au risque
                               budgétaire de la cartographie s'il existe ; une anomalie n'est jamais déclarée deux fois ;
  - « budget_formation »     : bouton « Former » sur une direction en anomalie → campagne e-learning préremplie
                               (direction cochée, module « Chaîne de la dépense » choisi s'il est installé) ;
  - « budget_notifications » : à la fin d'un contrôle, les gestionnaires du contrôle budgétaire et les responsables de
                               programme sont prévenus (sauf l'auteur du contrôle).
Sans l'option, rien n'apparaît et les adresses répondent « introuvable ».
"""
import logging
from datetime import datetime

from flask import abort, flash, redirect, request, url_for
from flask_login import current_user, login_required

from egalyx import budget
from egalyx.commun import journaliser

journal = logging.getLogger(__name__)
bp = budget.bp

GRAVITE_INCIDENT = {'eleve': 'elevee', 'moyen': 'moyenne', 'faible': 'mineure'}
# contrôles qui signalent un risque de fraude (incident « opérationnel ») ; les autres sont des écarts de conformité
FRAUDE = {'BUD_DOUBLE_PAIEMENT', 'BUD_RIB_MULTIPLES', 'BUD_FRACTIONNEMENT', 'BUD_PAYE_SUP_ENGAGE'}
MODULE_FORMATION = 'fp_chaine_depense'
MAX_INCIDENTS = 50


def _m():
    import models
    return models


def _active(cid, code):
    from egalyx.options_client import active
    return bool(cid) and active(cid, code)


# ====================================================================== anomalies → incidents
def incidents_disponibles(cid, u=None):
    """Option active, personne qui gère le contrôle budgétaire et peut déclarer des incidents."""
    u = u or current_user
    if not _active(cid, 'budget_incidents') or not budget.peut_gerer(u, cid):
        return False
    try:
        from egalyx import incidents
        return incidents.peut('gerer', u)
    except Exception:  # noqa: BLE001
        return budget._admin_org(u)


def _marque(imp, code, ligne):
    return f'[budget:{imp.id}:{code}:{ligne}]'


def _reference(inc):
    try:
        return inc.generer_reference()
    except Exception:  # noqa: BLE001
        m = _m()
        an = datetime.utcnow().year
        n = m.Incident.query.filter(m.Incident.client_id == inc.client_id).count() + 1
        return f'INC-{an}-{n:03d}'


def creer_incident(imp, r_test, a, risques, auteur_id):
    """Incident « ouvert » à partir d'une anomalie ; None si elle a déjà été déclarée."""
    m = _m()
    marque = _marque(imp, r_test['code'], a['ligne'])
    if m.Incident.query.filter(m.Incident.client_id == imp.client_id, m.Incident.description.ilike(f'%{marque}%')).first():
        return None
    montant = budget.fr(a.get('montant')) if a.get('montant') is not None else '—'
    desc = (f'{r_test["titre"]} — engagement {a.get("engagement") or "—"}, bénéficiaire {a.get("beneficiaire") or "—"}, '
            f'programme {a.get("programme") or "—"}' + (f', {a["direction"]}' if a.get('direction') else '') + f', montant {montant}.\n'
            f'{a.get("detail") or ""}\n\nDétecté par le contrôle de l’exécution budgétaire (exercice {imp.exercice or "—"}, '
            f'fichier « {imp.nom_fichier} », ligne {a["ligne"]}). Cas à confirmer par les pièces justificatives. {marque}')
    maintenant = datetime.utcnow()
    occ = imp.date_extraction
    inc = m.Incident(
        titre=f'{r_test["titre"]} — {a.get("engagement") or a.get("beneficiaire") or "ligne " + str(a["ligne"])}'[:200],
        description=desc, gravite=GRAVITE_INCIDENT.get(r_test['niveau'], 'moyenne'),
        type_incident='operationnel' if r_test['code'] in FRAUDE else 'conformite', statut='ouvert',
        direction_associee=(a.get('direction') or None), source='controle_budgetaire',
        cout_estime=float(a.get('montant') or 0) if r_test['code'] in FRAUDE else 0.0,
        date_occurrence=datetime(occ.year, occ.month, occ.day) if occ else maintenant, date_detection=maintenant,
        risque_id=risques.get(r_test['risque']), declare_par_id=auteur_id, created_by=auteur_id, client_id=imp.client_id)
    inc.reference = _reference(inc)
    m.db.session.add(inc)
    m.db.session.flush()
    return inc


@bp.route('/import/<int:imp_id>/incidents', methods=['POST'])
@login_required
def declarer_incidents(imp_id):
    cid = budget._cid(gestion=True)
    if not incidents_disponibles(cid):
        abort(404)
    imp = budget._import(cid, imp_id)
    from egalyx import budget_audit
    choix = budget_audit._anomalies_choisies(imp, request.form.getlist('anomalie'))
    retour = url_for('budget.resultat', imp_id=imp.id, test=request.form.get('test') or None) + '#anomalies'
    if not choix:
        flash('Cochez au moins une anomalie.', 'warning')
        return redirect(retour)
    risques = budget_audit._risques_budgetaires(cid)
    crees = [i for i in (creer_incident(imp, r, a, risques, current_user.id) for r, a in choix[:MAX_INCIDENTS]) if i is not None]
    journaliser('budget_incidents', {'import': imp.id, 'incidents': [i.reference for i in crees]}, client_id=cid)
    budget._m().db.session.commit()
    deja = min(len(choix), MAX_INCIDENTS) - len(crees)
    flash(f'{len(crees)} incident(s) déclaré(s)' + (f' ({deja} déjà déclaré(s))' if deja else '')
          + (f' ; au plus {MAX_INCIDENTS} à la fois' if len(choix) > MAX_INCIDENTS else '') + '.', 'success')
    if len(crees) == 1:
        try:
            return redirect(url_for('detail_incident', id=crees[0].id))
        except Exception:  # noqa: BLE001
            pass
    return redirect(retour)


# ====================================================================== anomalies → formation
def formation_disponible(cid, u=None):
    if not _active(cid, 'budget_formation'):
        return False
    try:
        from egalyx import formation_conformite as fc
        return bool(fc.module_actif(cid) and fc.peut_gerer(u or current_user, cid=cid))
    except Exception:  # noqa: BLE001
        return False


def origine_formation(cid, valeur):
    """« id_import@direction » → origine d'une campagne (voir formation_lot3.origine), ou None."""
    if not _active(cid, 'budget_formation'):
        return None
    imp_id, _, direction = str(valeur or '').partition('@')
    if not imp_id.isdigit():
        return None
    m = _m()
    imp = m.db.session.get(m.ImportExecutionBudgetaire, int(imp_id))
    if imp is None or imp.client_id != cid:
        return None
    direction = direction.strip()
    synth = next((x for x in (imp.synthese or {}).get('directions') or [] if x['code'] == direction), None) if direction else None
    if direction and synth is None:
        return None
    reg = budget.reglages_org(cid)
    valeurs = budget.valeurs_du_fichier(cid)
    dirs = [d.id for d in m.Direction.query.filter_by(client_id=cid).all()
            if direction and direction in budget.valeurs_de_la_direction(reg, d, valeurs)] if direction else []
    tests = {}
    for r in (imp.resultats or {}).values():
        n = sum(1 for a in r.get('anomalies') or [] if not direction or (a.get('direction') or '') == direction)
        if n and not r.get('desactive'):
            tests[r['titre']] = n
    detail = ', '.join(f'{k} ({v})' for k, v in sorted(tests.items(), key=lambda x: -x[1])[:5])
    mod = m.ModuleFormationConformite.query.filter_by(client_id=cid, origine=MODULE_FORMATION, statut='publie').first() \
        if hasattr(m, 'ModuleFormationConformite') else None
    return {'type': 'budget', 'id': imp.id, 'cle': f'{imp.id}@{direction}', 'libelle': 'Contrôle budgétaire',
            'article': 'le contrôle budgétaire', 'suite': 'au contrôle budgétaire', 'reference': f'{imp.exercice or ""} — {direction}'.strip(' —') if direction else str(imp.exercice or ''),
            'titre': (f'{synth["anomalies"]} anomalie(s) relevée(s) pour {direction}' if synth else imp.nom_fichier) + (f' : {detail}' if detail else ''),
            'url': url_for('budget.resultat', imp_id=imp.id), 'directions': dirs, 'detail': detail,
            'module_id': mod.id if mod else None}


def lien_former(cid, imp, direction):
    """Adresse du formulaire de campagne préremplie pour une direction, ou None si l'option est fermée."""
    if not formation_disponible(cid):
        return None
    return url_for('formation_conformite.campagne_form', origine=f'budget:{imp.id}@{direction}')


# ====================================================================== notifications après un contrôle
def destinataires(cid, imp):
    """{id utilisateur: [codes des programmes dont il est responsable]} ; [] = gestionnaire du contrôle budgétaire."""
    m = _m()
    out = {}
    for u in m.User.query.filter_by(client_id=cid).all():
        if not getattr(u, 'is_active', True) or getattr(u, 'role', None) == 'super_admin':
            continue
        try:
            if budget._admin_org(u) or u.has_permission(budget.PERM_GERER):
                out.setdefault(u.id, [])
        except Exception:  # noqa: BLE001
            continue
    for p in budget._programmes(cid):
        rid = getattr(p, 'responsable_id', None)
        if rid:
            out.setdefault(rid, []).append(p.code)
    return out


def notifier_controle(imp, auteur_id=None):
    """Prévient les personnes concernées à la fin d'un contrôle (option « budget_notifications »). Renvoie le nombre de notifications."""
    cid = imp.client_id
    if not _active(cid, 'budget_notifications') or imp.statut != 'analyse':
        return 0
    m = _m()
    synth = imp.synthese or {}
    t = synth.get('total') or {}
    par_prog = {p['code']: p for p in synth.get('programmes') or []}
    try:
        url = url_for('budget.resultat', imp_id=imp.id)
    except Exception:  # noqa: BLE001
        url = None
    n = 0
    for uid, progs in destinataires(cid, imp).items():
        if uid == auteur_id:
            continue
        if progs:
            lignes = [f'{c} : {par_prog[c]["anomalies"]} anomalie(s)' + (f', {budget.fr(par_prog[c]["taux_execution"], 1)} % exécuté'
                      if par_prog[c].get('taux_execution') is not None else '') for c in progs if c in par_prog]
            if not lignes:
                continue
            msg = 'Votre programme : ' + ' ; '.join(lignes) + '.'
            urgence = 'important' if any(par_prog[c]['anomalies'] for c in progs if c in par_prog) else 'normal'
        else:
            msg = (f'{t.get("anomalies") or 0} anomalie(s) relevée(s)'
                   + (f', {budget.fr(t["taux_execution"], 1)} % des crédits payés' if t.get('taux_execution') is not None else '')
                   + (f', arriérés de {budget.fr(t["arrieres"])}' if t.get('arrieres') else '') + '.')
            urgence = 'important' if t.get('anomalies') else 'normal'
        m.db.session.add(m.Notification(
            type_notification='warning' if urgence == 'important' else 'info', titre=f'Contrôle budgétaire {imp.exercice or ""} terminé'.strip(),
            message=msg[:1000], destinataire_id=uid, entite_type='budget_import', entite_id=imp.id, urgence=urgence,
            est_lue=False, created_at=datetime.utcnow(), donnees_supplementaires={'url': url} if url else None, client_id=cid))
        n += 1
    return n


def enregistrer(app):
    app.jinja_env.globals['budget_lien_former'] = lien_former
