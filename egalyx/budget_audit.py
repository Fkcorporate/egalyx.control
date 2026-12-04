"""
egalyx/budget_audit.py — pont « contrôle budgétaire → audit » (option du super admin « budget_pont_audit »).

Sur les résultats d'un contrôle budgétaire :
  - « Créer des constats » : les anomalies cochées deviennent des constatations (à analyser) dans une mission ouverte,
    avec le fait, le critère, la conséquence, une recommandation, le risque budgétaire lié (si la cartographie existe)
    et la référence au fichier contrôlé (nom, empreinte SHA-256, ligne) ; une anomalie n'est jamais reprise deux fois
    dans la même mission ;
  - « Préparer une mission » pour une direction : mission d'inspection planifiée, ses anomalies reprises comme
    constatations à vérifier.
Droits : gérer le contrôle budgétaire ET gérer les audits (ou administrateur de l'organisation).
"""
from datetime import date, timedelta

from flask import abort, flash, redirect, request, url_for
from flask_login import current_user, login_required

from egalyx import budget, budget_donnees as bd
from egalyx.commun import journaliser

bp = budget.bp
OPTION = 'budget_pont_audit'
GRAVITE = {'eleve': 'majeure', 'moyen': 'moyenne', 'faible': 'mineure'}
CRITERES = {
    'BUD_PAIEMENT_AVANT_ENGAGEMENT': 'La dépense suit la chaîne engagement, liquidation, ordonnancement, paiement ; aucun paiement sans engagement préalable.',
    'BUD_AVANT_SERVICE_FAIT': 'La liquidation constate le service fait : aucune liquidation ni aucun paiement avant la réception du bien ou de la prestation.',
    'BUD_VISA_TARDIF': 'L’engagement est soumis au visa préalable du contrôle financier.',
    'BUD_DEPASSEMENT': 'Les engagements ne peuvent excéder les crédits ouverts.',
    'BUD_DOUBLE_PAIEMENT': 'Une dépense n’est payée qu’une seule fois.',
    'BUD_FRACTIONNEMENT': 'Un besoin ne peut être fractionné pour échapper au seuil de mise en concurrence (code des marchés publics).',
    'BUD_RIB_MULTIPLES': 'Le paiement est fait sur le compte vérifié du créancier ; tout changement de coordonnées bancaires est contrôlé.',
    'BUD_ARRIERES': 'Les dépenses liquidées sont payées dans les délais réglementaires.',
    'BUD_DELAI_PAIEMENT': 'Les dépenses liquidées sont payées dans les délais réglementaires.',
    'BUD_PAYE_SUP_ENGAGE': 'Le montant payé n’excède ni le montant liquidé ni le montant engagé.',
    'BUD_FIN_EXERCICE': 'Les engagements respectent le calendrier d’exécution et la date limite d’engagement de l’exercice.',
    'BUD_WEEKEND': 'Les opérations de paiement sont validées aux jours et heures de service, sous contrôle hiérarchique.',
}
CLOS = ('termine', 'terminee', 'cloture', 'cloturee', 'clos', 'close', 'annule', 'annulee', 'archive')


def _m():
    import models
    return models


def disponible(cid, u=None):
    """L'option est activée pour l'organisation et la personne peut gérer le budget et les audits."""
    from egalyx.options_client import active
    u = u or current_user
    if not active(cid, OPTION) or not budget.peut_gerer(u, cid):
        return False
    return budget.est_super_admin(u) or budget._admin_org(u) or u.has_permission('can_manage_audit')


def missions_ouvertes(cid):
    m = _m()
    q = m.Audit.query.filter(m.Audit.client_id == cid)
    return [a for a in q.order_by(m.Audit.id.desc()).all()
            if not a.is_archived and (a.statut or '').lower() not in CLOS and (getattr(a, 'etat_rapport', None) or '') != 'definitif']


def _risques_budgetaires(cid):
    """{code BUD-xx: id du risque} dans la cartographie « Risques budgétaires » de l'organisation."""
    m = _m()
    out = {}
    for c in m.Cartographie.query.filter(m.Cartographie.client_id == cid, m.Cartographie.nom.ilike('Risques budgétaires%')).all():
        for r in m.Risque.query.filter_by(cartographie_id=c.id).all():
            code = (r.reference or '')[:6]
            if code.startswith('BUD-'):
                out.setdefault(code, r.id)
    return out


def _marque(imp, code, ligne):
    return f'[budget:{imp.id}:{code}:{ligne}]'


def creer_constat(imp, audit, r_test, a, risques, auteur_id):
    """Constatation « à analyser » à partir d'une anomalie. None si déjà reprise dans cette mission."""
    m = _m()
    marque = _marque(imp, r_test['code'], a['ligne'])
    if m.Constatation.query.filter(m.Constatation.audit_id == audit.id, m.Constatation.commentaires.ilike(f'%{marque}%')).first():
        return None
    risque = next((x for x in bd.RISQUES if x[0] == r_test['risque']), None)
    dernier = m.Constatation.query.filter_by(audit_id=audit.id).order_by(m.Constatation.id.desc()).first()
    ref = f"CON-{audit.reference}-{(dernier.id + 1) if dernier else 1:03d}"
    montant = budget.fr(a.get('montant')) if a.get('montant') is not None else '—'
    fait = (f'{r_test["titre"]} — engagement {a["engagement"] or "—"}, bénéficiaire {a["beneficiaire"] or "—"}, programme {a["programme"] or "—"}'
            + (f', {a["direction"]}' if a.get('direction') else '') + f', montant {montant}. {a["detail"]}')
    c = m.Constatation(
        reference=ref, description=fait, type_constatation='non_conformite',
        gravite=GRAVITE.get(r_test['niveau'], 'moyenne'), criticite=GRAVITE.get(r_test['niveau'], 'moyenne'),
        processus_concerne='Exécution budgétaire (chaîne de la dépense)',
        critere=CRITERES.get(r_test['code']), consequence=risque[4] if risque else None,
        cause_racine=risque[3] if risque else None,
        recommandations_immediates=('Mettre en place ou renforcer : ' + ' ; '.join(x[0] for x in risque[7]) + '.') if risque and risque[7] else None,
        documents_justificatifs=f'Contrôle budgétaire — {imp.nom_fichier} (SHA-256 {(imp.empreinte or "")[:16]}…), ligne {a["ligne"]} du fichier.',
        commentaires=f'Issu du contrôle budgétaire (exercice {imp.exercice or "—"}). Cas à confirmer par les pièces justificatives. {marque}',
        statut='a_analyser', audit_id=audit.id, risque_id=risques.get(r_test['risque']), created_by=auteur_id, client_id=audit.client_id)
    m.db.session.add(c)
    m.db.session.flush()
    return c


def _anomalies_choisies(imp, cles):
    """cles : ['CODE:ligne', …] → [(résultat du test, anomalie)]."""
    res = imp.resultats or {}
    out = []
    for k in cles:
        code, _, ligne = str(k).partition(':')
        r = res.get(code)
        if not r or r.get('desactive') or not ligne.isdigit():
            continue
        a = next((x for x in r.get('anomalies') or [] if x['ligne'] == int(ligne)), None)
        if a is not None:
            out.append((r, a))
    return out


@bp.route('/import/<int:imp_id>/constats', methods=['POST'])
@login_required
def creer_constats(imp_id):
    cid = budget._cid(gestion=True)
    if not disponible(cid):
        abort(404)
    imp = budget._import(cid, imp_id)
    m = _m()
    audit = m.db.session.get(m.Audit, request.form.get('audit_id', type=int) or 0)
    if audit is None or audit.client_id != cid or audit not in missions_ouvertes(cid):
        flash('Choisissez une mission ouverte.', 'warning')
        return redirect(request.referrer or url_for('budget.resultat', imp_id=imp.id))
    choix = _anomalies_choisies(imp, request.form.getlist('anomalie'))
    if not choix:
        flash('Cochez au moins une anomalie.', 'warning')
        return redirect(request.referrer or url_for('budget.resultat', imp_id=imp.id))
    risques = _risques_budgetaires(cid)
    crees = [c for c in (creer_constat(imp, audit, r, a, risques, current_user.id) for r, a in choix) if c is not None]
    journaliser('budget_constats', {'import': imp.id, 'audit': audit.id, 'constats': [c.reference for c in crees]}, client_id=cid)
    m.db.session.commit()
    deja = len(choix) - len(crees)
    flash(f'{len(crees)} constat(s) créé(s) dans « {audit.titre} »' + (f' ({deja} déjà repris dans cette mission)' if deja else '') + '.', 'success')
    return redirect(_vers_mission(audit) or url_for('budget.resultat', imp_id=imp.id))


def _vers_mission(audit):
    try:
        return url_for('detail_audit', id=audit.id)
    except Exception:  # noqa: BLE001
        return None


@bp.route('/import/<int:imp_id>/mission', methods=['POST'])
@login_required
def preparer_mission(imp_id):
    cid = budget._cid(gestion=True)
    if not disponible(cid):
        abort(404)
    imp = budget._import(cid, imp_id)
    m = _m()
    direction = (request.form.get('direction') or '').strip()
    anomalies = [(r, a) for r in (imp.resultats or {}).values() if not r.get('desactive')
                 for a in r.get('anomalies') or [] if (a.get('direction') or '') == direction]
    if not direction:
        abort(400)
    synth = next((x for x in (imp.synthese or {}).get('directions', []) if x['code'] == direction), None)
    # direction de la structure correspondante (pour l'univers d'audit et les filtres)
    reg = budget.reglages_org(cid)
    valeurs = budget.valeurs_du_fichier(cid)
    dirs = [d for d in m.Direction.query.filter_by(client_id=cid).all() if direction in budget.valeurs_de_la_direction(reg, d, valeurs)]
    annee = date.today().year
    n = m.Audit.query.filter_by(client_id=cid).count() + 1
    ref = f'AUD-{annee}-{n:04d}'
    while m.Audit.query.filter_by(client_id=cid, reference=ref).first():
        n += 1
        ref = f'AUD-{annee}-{n:04d}'
    par_test = {}
    for r, _a in anomalies:
        par_test[r['titre']] = par_test.get(r['titre'], 0) + 1
    audit = m.Audit(
        reference=ref, titre=f'Inspection de l’exécution budgétaire {imp.exercice or ""} — {direction}'[:200], type_audit='interne',
        statut='planifie', client_id=cid, created_by=current_user.id, responsable_id=current_user.id,
        date_debut_prevue=date.today() + timedelta(days=14), date_fin_prevue=date.today() + timedelta(days=44),
        processus_concerne='Exécution budgétaire (chaîne de la dépense)',
        portee=f'Exécution budgétaire de l’exercice {imp.exercice or "—"} — {direction}'
               + (f' ({synth["lignes"]} engagements, {budget.fr(synth["engage"])} engagés)' if synth else '') + '.',
        objectifs='Vérifier sur pièces les anomalies relevées par le contrôle budgétaire ; apprécier la régularité de la chaîne de la '
                  'dépense (engagement, service fait, liquidation, mandatement, paiement) et le respect des délais de paiement.',
        criteres='Règles de la comptabilité publique et des lois de finances ; code des marchés publics ; procédures internes.',
        description=f'Mission préparée depuis le contrôle budgétaire « {imp.nom_fichier} » : {len(anomalies)} anomalie(s) à vérifier'
                    + (' — ' + ', '.join(f'{k} ({v})' for k, v in sorted(par_test.items(), key=lambda x: -x[1])) if par_test else '') + '.')
    m.db.session.add(audit)
    m.db.session.flush()
    risques = _risques_budgetaires(cid)
    crees = [c for c in (creer_constat(imp, audit, r, a, risques, current_user.id) for r, a in anomalies[:60]) if c is not None]
    journaliser('budget_mission', {'import': imp.id, 'audit': audit.id, 'direction': direction, 'constats': len(crees),
                                   'directions_structure': [d.id for d in dirs]}, client_id=cid)
    m.db.session.commit()
    flash(f'Mission « {audit.titre} » préparée ({audit.reference}) avec {len(crees)} constat(s) à vérifier. '
          'Complétez l’équipe et la lettre de mission.', 'success')
    return redirect(_vers_mission(audit) or url_for('budget.resultat', imp_id=imp.id))
