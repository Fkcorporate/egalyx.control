"""
egalyx/budget_performance.py — performance des programmes (option du super admin « budget_performance », en plus du
module « Contrôle budgétaire »). Sans l'option : ni lien, ni page (introuvable).

Le budget-programme demande de rendre compte de l'argent dépensé ET des résultats obtenus. Ici, pour chaque programme :
  - ses objectifs et leurs indicateurs de performance : valeur de référence, cible de l'exercice, réalisé, source,
    commentaire sur l'écart (ce que demande le rapport annuel de performance) ;
  - le taux d'atteinte de chaque indicateur (sens « hausse » ou « baisse » respecté, progression mesurée depuis la
    référence quand elle existe) ;
  - la lecture croisée avec le contrôle budgétaire du même exercice : taux d'exécution, arriérés, anomalies, et une phrase
    de diagnostic produite par des règles explicites (pas d'IA : même données, même phrase) ;
  - un projet de rapport annuel de performance en Word et un export Excel ;
  - un exemple chargeable (programmes P01 à P03 de l'export fictif) pour les démonstrations.
"""
import io
from datetime import date

from flask import abort, flash, redirect, render_template, request, send_file, url_for
from flask_login import current_user, login_required

from egalyx import budget
from egalyx.commun import journaliser

bp = budget.bp
OPTION = 'budget_performance'
EXEC_HAUT, EXEC_BAS, PERF_HAUT, PERF_BAS = 75, 50, 75, 50
STATUTS = {'atteint': 'Atteint', 'partiel': 'Partiellement atteint', 'non_atteint': 'Non atteint', 'non_renseigne': 'Non renseigné'}


def _m():
    import models
    return models


def option_active(cid):
    from egalyx.options_client import active
    return bool(cid) and active(cid, OPTION)


def visible(cid=None):
    from egalyx.commun import client_id_courant
    cid = cid or client_id_courant()
    try:
        return bool(cid) and budget.module_actif(cid) and option_active(cid) and budget.peut_voir(cid=cid)
    except Exception:  # noqa: BLE001
        return False


def _cid(gestion=False):
    cid = budget._cid(gestion)
    if not option_active(cid):
        abort(404)
    return cid


# ====================================================================== calculs (purs)
def progression(ind):
    """Taux d'atteinte en % (None si cible ou réalisé manquent). Depuis la référence si elle existe et diffère de la cible,
    sinon rapport réalisé / cible (ou cible / réalisé quand l'indicateur doit baisser)."""
    cible, realise, ref = ind.cible, ind.realise, ind.valeur_reference
    if cible is None or realise is None:
        return None
    if ref is not None and cible != ref:
        return round(100 * (realise - ref) / (cible - ref), 1)
    if (ind.sens or 'hausse') == 'baisse':
        return round(100 * cible / realise, 1) if realise else None
    return round(100 * realise / cible, 1) if cible else None


def statut(p):
    if p is None:
        return 'non_renseigne'
    return 'atteint' if p >= 100 else ('partiel' if p >= 50 else 'non_atteint')


def diagnostic(execution, perf, anomalies=0, arrieres=0):
    """Phrase de lecture croisée, par règles. execution : % des crédits payés ; perf : taux d'atteinte moyen (%)."""
    if perf is None:
        return ('gris', "Performance non mesurée : renseignez le réalisé des indicateurs pour juger l'efficacité de la dépense.")
    if execution is None:
        base = ('Exécution financière inconnue (aucun contrôle budgétaire importé pour cet exercice) : '
                + ('objectifs globalement atteints.' if perf >= PERF_HAUT else 'objectifs en retrait.'))
        return ('vert' if perf >= PERF_HAUT else 'orange', base)
    if execution >= EXEC_HAUT and perf >= PERF_HAUT:
        ton, txt = 'vert', 'Programme efficient : crédits consommés et objectifs atteints.'
    elif execution >= EXEC_HAUT and perf < PERF_BAS:
        ton, txt = 'rouge', ('Dépense sans résultat suffisant : les crédits sont consommés mais la plupart des cibles ne sont pas atteintes. '
                             'À examiner en priorité (pertinence des actions, qualité de la dépense).')
    elif execution < EXEC_BAS and perf >= PERF_HAUT:
        ton, txt = 'bleu', ('Résultats atteints avec une sous-consommation des crédits : dotation peut-être surévaluée, '
                            'marge possible de redéploiement.')
    elif execution < EXEC_BAS and perf < PERF_BAS:
        ton, txt = 'rouge', 'Retard global : exécution financière et résultats en retrait. Vérifier les blocages (passation, trésorerie, capacités).'
    else:
        ton, txt = 'orange', 'Situation intermédiaire : à suivre au prochain point d’étape.'
    extra = []
    if anomalies:
        extra.append(f'{anomalies} anomalie(s) relevée(s) par le contrôle de la chaîne de la dépense')
    if arrieres:
        extra.append('des arriérés de paiement')
    if extra:
        txt += ' À noter : ' + ' et '.join(extra) + '.'
        if ton == 'vert':
            ton = 'orange'
    return ton, txt


def _derniere_execution(cid, exercice):
    m = _m()
    imp = m.ImportExecutionBudgetaire.query.filter_by(client_id=cid, statut='analyse', exercice=exercice) \
        .order_by(m.ImportExecutionBudgetaire.id.desc()).first()
    if imp is None:
        return None, {}
    return imp, {x['code']: x for x in ((imp.synthese or {}).get('programmes') or [])}


def exercices_disponibles(cid):
    m = _m()
    ans = {o.exercice for o in m.ObjectifPerformance.query.filter_by(client_id=cid).all() if o.exercice}
    ans |= {i.exercice for i in m.ImportExecutionBudgetaire.query.filter_by(client_id=cid, statut='analyse').all() if i.exercice}
    return sorted(ans, reverse=True)


def tableau(cid, exercice):
    """Tout ce qu'affichent la page et les exports pour un exercice."""
    m = _m()
    progs = [p for p in budget._programmes(cid) if p.actif is not False]
    objectifs = m.ObjectifPerformance.query.filter_by(client_id=cid, exercice=exercice).all()
    ids_obj = {o.id for o in objectifs}
    inds = [i for i in m.IndicateurPerformance.query.filter_by(client_id=cid).all() if i.objectif_id in ids_obj]
    imp, execs = _derniere_execution(cid, exercice)
    lignes = []
    for p in progs:
        objs = sorted([o for o in objectifs if o.programme_id == p.id], key=lambda o: (o.ordre or 0, o.numero or '', o.id))
        blocs, progs_ind = [], []
        for o in objs:
            li = []
            for i in sorted([i for i in inds if i.objectif_id == o.id], key=lambda i: (i.ordre or 0, i.code or '', i.id)):
                pr = progression(i)
                li.append({'ind': i, 'progression': pr, 'statut': statut(pr)})
                progs_ind.append(pr)
            blocs.append({'objectif': o, 'indicateurs': li})
        mesures = [x for x in progs_ind if x is not None]
        perf = round(sum(max(0.0, min(x, 100.0)) for x in mesures) / len(mesures), 1) if mesures else None
        x = execs.get(p.code) or {}
        execution = x.get('taux_execution')
        ton, txt = diagnostic(execution, perf, x.get('anomalies') or 0, x.get('arrieres') or 0)
        lignes.append({'programme': p, 'objectifs': blocs, 'perf': perf, 'nb_ind': len(progs_ind),
                       'nb_atteints': sum(1 for v in progs_ind if statut(v) == 'atteint'),
                       'nb_renseignes': len(mesures), 'execution': execution, 'engagement': x.get('taux_engagement'),
                       'credits': x.get('credits') or p.credits, 'paye': x.get('paye'), 'anomalies': x.get('anomalies'),
                       'arrieres': x.get('arrieres'), 'ton': ton, 'diagnostic': txt})
    tous = [v for l in lignes for b in l['objectifs'] for v in (d['progression'] for d in b['indicateurs'])]
    renseignes = [v for v in tous if v is not None]
    total = {'programmes': len(lignes), 'objectifs': len(objectifs), 'indicateurs': len(tous), 'renseignes': len(renseignes),
             'atteints': sum(1 for v in tous if statut(v) == 'atteint'),
             'perf': round(sum(max(0.0, min(v, 100.0)) for v in renseignes) / len(renseignes), 1) if renseignes else None,
             'a_examiner': sum(1 for l in lignes if l['ton'] == 'rouge')}
    return {'lignes': lignes, 'total': total, 'import': imp, 'exercice': exercice}


def svg_croise(lignes):
    """Graphique « exécution financière × performance » (SVG autonome, lisible à l'écran comme à l'impression)."""
    L, H, g, d, h_, b = 560, 380, 56, 20, 20, 44
    W, Hh = L - g - d, H - h_ - b
    X = lambda v: g + W * max(0, min(v, 120)) / 120          # noqa: E731
    Y = lambda v: h_ + Hh * (1 - max(0, min(v, 120)) / 120)  # noqa: E731
    o = [f'<svg viewBox="0 0 {L} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Exécution financière et performance par programme" '
         'style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">']
    zones = [(0, EXEC_BAS, PERF_HAUT, 120, '#E8F1FB', 'Sous-consommation'), (EXEC_HAUT, 120, PERF_HAUT, 120, '#E6F4EA', 'Efficient'),
             (0, EXEC_BAS, 0, PERF_BAS, '#FDECEC', 'Retard global'), (EXEC_HAUT, 120, 0, PERF_BAS, '#FDECEC', 'Dépense sans résultat')]
    for x0, x1, y0, y1, c, t in zones:
        o.append(f'<rect x="{X(x0):.1f}" y="{Y(y1):.1f}" width="{X(x1) - X(x0):.1f}" height="{Y(y0) - Y(y1):.1f}" fill="{c}"/>')
        tx, ty = (X(x0) + 6, Y(y1) + 14)
        o.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="10.5" fill="#475569" font-weight="600">{t}</text>')
    for v in (0, 25, 50, 75, 100, 120):
        o.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{h_}" y2="{h_ + Hh}" stroke="#E2E8F0"/>'
                 f'<text x="{X(v):.1f}" y="{h_ + Hh + 16}" font-size="10" text-anchor="middle" fill="#64748B">{v} %</text>')
        o.append(f'<line x1="{g}" x2="{g + W}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#E2E8F0"/>'
                 f'<text x="{g - 6}" y="{Y(v) + 3:.1f}" font-size="10" text-anchor="end" fill="#64748B">{v} %</text>')
    o.append(f'<text x="{g + W / 2:.1f}" y="{H - 6}" font-size="11" text-anchor="middle" fill="#0F172A" font-weight="600">'
             'Exécution financière (crédits payés)</text>')
    o.append(f'<text transform="translate(14,{h_ + Hh / 2:.1f}) rotate(-90)" font-size="11" text-anchor="middle" fill="#0F172A" '
             'font-weight="600">Performance (taux d’atteinte)</text>')
    couleurs = {'vert': '#15803D', 'orange': '#B45309', 'rouge': '#B91C1C', 'bleu': '#1D4ED8', 'gris': '#64748B'}
    places = []
    for l in sorted([l for l in lignes if l['execution'] is not None and l['perf'] is not None], key=lambda l: (l['execution'], l['perf'])):
        cx, cy = X(l['execution']), Y(l['perf'])
        c = couleurs.get(l['ton'], '#334155')
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" fill="{c}" fill-opacity=".9" stroke="#fff" stroke-width="2"/>')
        # étiquette à droite ; si un point voisin l'occupe déjà, au-dessus, puis en dessous
        for dx, dy, ancre in ((13, 4, 'start'), (0, -14, 'middle'), (0, 22, 'middle'), (-13, 4, 'end')):
            tx, ty = cx + dx, cy + dy
            if all(abs(tx - px) > 34 or abs(ty - py) > 14 for px, py in places) and \
                    all(abs(tx - qx) > 16 or abs(ty - qy) > 12 for qx, qy in [(X(m['execution']), Y(m['perf'])) for m in lignes
                                                                              if m is not l and m['execution'] is not None and m['perf'] is not None]):
                break
        places.append((tx, ty))
        o.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="12" font-weight="700" text-anchor="{ancre}" fill="#0F172A">{l["programme"].code}</text>')
    o.append('</svg>')
    return ''.join(o)


# ====================================================================== exemple de démonstration
EXEMPLE = {
    'P01': [('OS 1', 'Améliorer le pilotage et la gestion des ressources de l’administration', [
                ('1.1', 'Taux de réalisation du plan de travail annuel', '%', 'hausse', 72, 85, 88, 'Rapports trimestriels de suivi'),
                ('1.2', 'Délai moyen de traitement des dossiers administratifs', 'jours', 'baisse', 21, 12, 13, 'Registre courrier'),
                ('1.3', 'Part des agents ayant suivi au moins une formation', '%', 'hausse', 40, 60, 66, 'Plan de formation')])],
    'P02': [('OS 1', 'Renforcer la qualité de l’exécution budgétaire', [
                ('1.1', 'Délai moyen de paiement des fournisseurs', 'jours', 'baisse', 75, 45, 69, 'Système d’exécution budgétaire'),
                ('1.2', 'Part des dépenses payées sans anomalie du contrôle', '%', 'hausse', 82, 97, 85, 'Contrôle budgétaire Egalyx'),
                ('1.3', 'Taux de recommandations d’audit mises en œuvre', '%', 'hausse', 35, 70, 41, 'Suivi des recommandations')]),
            ('OS 2', 'Assurer la transparence budgétaire', [
                ('2.1', 'Rapports d’exécution publiés dans les délais', 'nb', 'hausse', 1, 4, 2, 'Site du ministère')])],
    'P03': [('OS 1', 'Rapprocher les services des usagers en région', [
                ('1.1', 'Délai de délivrance des actes en région', 'jours', 'baisse', 18, 10, 14, 'Registres régionaux'),
                ('1.2', 'Taux de satisfaction des usagers', '%', 'hausse', 68, 80, 74, 'Enquête annuelle'),
                ('1.3', 'Nombre de guichets régionaux opérationnels', 'nb', 'hausse', 8, 12, 12, 'Direction des services régionaux')])],
}
COMMENTAIRES = {
    ('P02', '1.1'): 'Écart dû aux tensions de trésorerie du second semestre et aux dossiers de liquidation incomplets.',
    ('P02', '1.3'): 'Plusieurs recommandations reportées faute de responsable désigné ; plan de rattrapage au T1.',
    ('P03', '1.1'): 'Délais toujours élevés à Korhogo (effectifs réduits au guichet) ; les autres régions sont proches de la cible.',
}


def charger_exemple(cid, exercice, auteur_id=None):
    """Objectifs et indicateurs fictifs pour les programmes P01 à P03 (ceux de l'export d'exemple). Ne touche pas aux
    programmes qui ont déjà des objectifs pour cet exercice. Renvoie le nombre d'indicateurs créés."""
    m = _m()
    deja = {o.programme_id for o in m.ObjectifPerformance.query.filter_by(client_id=cid, exercice=exercice).all()}
    n = 0
    for p in budget._programmes(cid):
        if p.code not in EXEMPLE or p.id in deja or p.actif is False:
            continue
        for k, (num, lib, inds) in enumerate(EXEMPLE[p.code], 1):
            o = m.ObjectifPerformance(client_id=cid, programme_id=p.id, exercice=exercice, numero=num, libelle=lib, ordre=k, created_by=auteur_id)
            m.db.session.add(o)
            m.db.session.flush()
            for j, (code, libi, unite, sens, ref, cible, realise, source) in enumerate(inds, 1):
                m.db.session.add(m.IndicateurPerformance(
                    client_id=cid, objectif_id=o.id, programme_id=p.id, code=code, libelle=libi, unite=unite, sens=sens,
                    annee_reference=exercice - 1, valeur_reference=ref, cible=cible, realise=realise, realise_le=date(exercice, 12, 31),
                    source=source, commentaire=COMMENTAIRES.get((p.code, code)), ordre=j, created_by=auteur_id))
                n += 1
    return n


# ====================================================================== pages
def _exercice(cid):
    ex = request.values.get('exercice', type=int)
    if ex:
        return ex
    dispo = exercices_disponibles(cid)
    return dispo[0] if dispo else date.today().year


def _nombre(v):
    if v in (None, ''):
        return None
    try:
        return float(str(v).replace(' ', '').replace('\u202f', '').replace('\xa0', '').replace(',', '.'))
    except ValueError:
        return 'ERREUR'


@bp.route('/performance')
@login_required
def performance():
    cid = _cid()
    ex = _exercice(cid)
    t = tableau(cid, ex)
    return render_template('egalyx/budget_performance.html', tb=t, exercice=ex, exercices=sorted(set(exercices_disponibles(cid)) | {ex}, reverse=True),
                           gerer=budget.peut_gerer(cid=cid), svg=svg_croise(t['lignes']), STATUTS=STATUTS, symbole=budget._symbole(cid),
                           exemple_possible=any(p.code in EXEMPLE for p in budget._programmes(cid)))


def _retour(ex, ancre=''):
    return redirect(url_for('budget.performance', exercice=ex) + ancre)


@bp.route('/performance/objectif', methods=['POST'])
@login_required
def performance_objectif():
    cid = _cid(gestion=True)
    m = _m()
    f = request.form
    ex = f.get('exercice', type=int) or date.today().year
    o = m.db.session.get(m.ObjectifPerformance, f.get('objectif_id', type=int)) if f.get('objectif_id', type=int) else None
    if o is not None and o.client_id != cid:
        abort(404)
    if f.get('action') == 'supprimer' and o is not None:
        for i in m.IndicateurPerformance.query.filter_by(objectif_id=o.id).all():
            m.db.session.delete(i)
        m.db.session.delete(o)
        m.db.session.commit()
        flash('Objectif supprimé avec ses indicateurs.', 'success')
        return _retour(ex)
    p = m.db.session.get(m.ProgrammeBudgetaire, f.get('programme_id', type=int)) if f.get('programme_id', type=int) else None
    libelle = (f.get('libelle') or '').strip()[:400]
    if p is None or p.client_id != cid or not libelle:
        flash('Choisissez le programme et écrivez l’objectif.', 'warning')
        return _retour(ex)
    if o is None:
        o = m.ObjectifPerformance(client_id=cid, created_by=current_user.id)
        m.db.session.add(o)
    o.programme_id, o.exercice, o.libelle = p.id, ex, libelle
    o.numero = (f.get('numero') or '').strip()[:20] or None
    o.ordre = f.get('ordre', type=int) or 0
    journaliser('budget_objectif_performance', {'programme': p.code, 'exercice': ex}, client_id=cid)
    m.db.session.commit()
    flash(f'Objectif enregistré pour le programme {p.code}.', 'success')
    return _retour(ex, f'#prog-{p.id}')


@bp.route('/performance/indicateur', methods=['POST'])
@login_required
def performance_indicateur():
    cid = _cid(gestion=True)
    m = _m()
    f = request.form
    ex = f.get('exercice', type=int) or date.today().year
    i = m.db.session.get(m.IndicateurPerformance, f.get('indicateur_id', type=int)) if f.get('indicateur_id', type=int) else None
    if i is not None and i.client_id != cid:
        abort(404)
    if f.get('action') == 'supprimer' and i is not None:
        m.db.session.delete(i)
        m.db.session.commit()
        flash('Indicateur supprimé.', 'success')
        return _retour(ex)
    o = m.db.session.get(m.ObjectifPerformance, f.get('objectif_id', type=int)) if f.get('objectif_id', type=int) else None
    libelle = (f.get('libelle') or '').strip()[:400]
    if o is None or o.client_id != cid or not libelle:
        flash('Choisissez l’objectif et écrivez l’indicateur.', 'warning')
        return _retour(ex)
    valeurs = {k: _nombre(f.get(k)) for k in ('valeur_reference', 'cible', 'realise')}
    if 'ERREUR' in valeurs.values():
        flash('Une valeur (référence, cible ou réalisé) est illisible : utilisez des chiffres.', 'warning')
        return _retour(ex, f'#prog-{o.programme_id}')
    if i is None:
        i = m.IndicateurPerformance(client_id=cid, created_by=current_user.id)
        m.db.session.add(i)
    i.objectif_id, i.programme_id, i.libelle = o.id, o.programme_id, libelle
    i.code = (f.get('code') or '').strip()[:20] or None
    i.unite = (f.get('unite') or '').strip()[:40] or None
    i.sens = 'baisse' if f.get('sens') == 'baisse' else 'hausse'
    i.annee_reference = f.get('annee_reference', type=int)
    i.valeur_reference, i.cible, i.realise = valeurs['valeur_reference'], valeurs['cible'], valeurs['realise']
    i.realise_le = date.today() if i.realise is not None else None
    i.source = (f.get('source') or '').strip()[:400] or None
    i.commentaire = (f.get('commentaire') or '').strip() or None
    i.ordre = f.get('ordre', type=int) or 0
    m.db.session.commit()
    flash('Indicateur enregistré.', 'success')
    return _retour(ex, f'#prog-{o.programme_id}')


@bp.route('/performance/exemple', methods=['POST'])
@login_required
def performance_exemple():
    cid = _cid(gestion=True)
    ex = request.form.get('exercice', type=int) or date.today().year
    n = charger_exemple(cid, ex, current_user.id)
    _m().db.session.commit()
    flash(f'Exemple chargé : {n} indicateurs fictifs sur les programmes P01 à P03 (à remplacer par les vôtres).' if n else
          'Rien à charger : les programmes P01 à P03 n’existent pas ou ont déjà des objectifs pour cet exercice.', 'success' if n else 'info')
    return _retour(ex)


# ====================================================================== exports
def _fr(v, d=0):
    return budget.fr(v, d) if v is not None else '—'


def _val(v, unite=None):
    if v is None:
        return '—'
    s = budget.fr(v, 0 if float(v).is_integer() else 1)
    return f'{s} {unite}' if unite and unite != 'nb' else s


@bp.route('/performance/export.xlsx')
@login_required
def performance_excel():
    cid = _cid()
    ex = _exercice(cid)
    t = tableau(cid, ex)
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = 'Synthèse'
    gras, ent = Font(bold=True), PatternFill('solid', fgColor='E2E8F0')
    ws.append([f'Performance des programmes — exercice {ex}'])
    ws['A1'].font = Font(bold=True, size=14)
    ws.append([])
    ws.append(['Programme', 'Crédits', 'Exécution (payé / crédits, %)', 'Anomalies', 'Indicateurs', 'Atteints', 'Taux d’atteinte moyen (%)', 'Diagnostic'])
    for c in ws[3]:
        c.font, c.fill = gras, ent
    for l in t['lignes']:
        p = l['programme']
        ws.append([f'{p.code} — {p.libelle}', l['credits'], l['execution'], l['anomalies'], l['nb_ind'], l['nb_atteints'], l['perf'], l['diagnostic']])
    d = wb.create_sheet('Indicateurs')
    d.append(['Programme', 'Objectif', 'Code', 'Indicateur', 'Unité', 'Sens', 'Année de référence', 'Référence', 'Cible', 'Réalisé',
              'Taux d’atteinte (%)', 'Statut', 'Source', 'Commentaire'])
    for c in d[1]:
        c.font, c.fill = gras, ent
    for l in t['lignes']:
        for b in l['objectifs']:
            for x in b['indicateurs']:
                i = x['ind']
                d.append([l['programme'].code, f"{b['objectif'].numero or ''} {b['objectif'].libelle}".strip(), i.code, i.libelle, i.unite,
                          'à la baisse' if i.sens == 'baisse' else 'à la hausse', i.annee_reference, i.valeur_reference, i.cible, i.realise,
                          x['progression'], STATUTS[x['statut']], i.source, i.commentaire])
    for f in (ws, d):
        for col in f.columns:
            f.column_dimensions[col[0].column_letter].width = min(60, max(10, max(len(str(c.value or '')) for c in col) + 2))
            for c in col:
                c.alignment = Alignment(wrap_text=True, vertical='top')
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return send_file(buf, as_attachment=True, download_name=f'performance_programmes_{ex}.xlsx',
                     mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')


def _largeurs(table, cms):
    from docx.shared import Cm
    table.autofit = False
    for col, w in zip(table.columns, cms):
        col.width = Cm(w)
    for row in table.rows:
        for c, w in zip(row.cells, cms):
            c.width = Cm(w)


def document_rap(t, organisation='', symbole='FCFA'):
    """Projet de rapport annuel de performance (Word) : un chapitre par programme."""
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Pt, RGBColor
    doc = Document()
    st = doc.styles['Normal']
    st.font.name, st.font.size = 'Calibri', Pt(10.5)
    ex = t['exercice']
    doc.add_heading(f'Rapport annuel de performance — exercice {ex}', 0)
    p = doc.add_paragraph(f"{organisation + ' · ' if organisation else ''}Projet préparé avec Egalyx le {date.today():%d/%m/%Y}. "
                          "Les commentaires sur les écarts et l'appréciation d'ensemble restent à compléter et à valider.")
    p.runs[0].italic = True
    tot = t['total']
    doc.add_heading('Synthèse', 1)
    doc.add_paragraph(f"{tot['programmes']} programme(s), {tot['objectifs']} objectif(s), {tot['indicateurs']} indicateur(s) dont "
                      f"{tot['renseignes']} renseigné(s) ; {tot['atteints']} cible(s) atteinte(s)"
                      + (f" ; taux d'atteinte moyen : {_fr(tot['perf'], 1)} %." if tot['perf'] is not None else '.'))
    tab = doc.add_table(rows=1, cols=5)
    tab.style = 'Light Grid Accent 1'
    for c, txt in zip(tab.rows[0].cells, ('Programme', 'Exécution', 'Taux d’atteinte', 'Cibles atteintes', 'Lecture')):
        c.text = txt
    for l in t['lignes']:
        r = tab.add_row().cells
        r[0].text = f"{l['programme'].code} — {l['programme'].libelle}"
        r[1].text = f"{_fr(l['execution'], 1)} %" if l['execution'] is not None else '—'
        r[2].text = f"{_fr(l['perf'], 1)} %" if l['perf'] is not None else '—'
        r[3].text = f"{l['nb_atteints']} / {l['nb_ind']}"
        r[4].text = l['diagnostic']
    _largeurs(tab, (4.2, 2.0, 2.2, 2.0, 6.6))
    for l in t['lignes']:
        pr = l['programme']
        doc.add_page_break()
        doc.add_heading(f'Programme {pr.code} — {pr.libelle}', 1)
        doc.add_heading('Exécution financière', 2)
        doc.add_paragraph(f"Crédits : {_fr(l['credits'])} {symbole} · payé : {_fr(l['paye'])} {symbole} · taux d'exécution : "
                          f"{(_fr(l['execution'], 1) + ' %') if l['execution'] is not None else '—'} · anomalies relevées : "
                          f"{l['anomalies'] if l['anomalies'] is not None else '—'}.")
        doc.add_heading('Résultats obtenus', 2)
        for b in l['objectifs']:
            o = b['objectif']
            doc.add_paragraph(f"{o.numero + ' — ' if o.numero else ''}{o.libelle}", style='List Bullet').runs[0].bold = True
            ti = doc.add_table(rows=1, cols=6)
            ti.style = 'Light Grid Accent 1'
            for c, txt in zip(ti.rows[0].cells, ('Indicateur', 'Référence', 'Cible', 'Réalisé', 'Atteinte', 'Commentaire')):
                c.text = txt
            for x in b['indicateurs']:
                i = x['ind']
                r = ti.add_row().cells
                r[0].text = f"{i.code + ' ' if i.code else ''}{i.libelle}" + (f' ({i.unite})' if i.unite else '')
                r[1].text = _val(i.valeur_reference) + (f' ({i.annee_reference})' if i.annee_reference and i.valeur_reference is not None else '')
                r[2].text, r[3].text = _val(i.cible), _val(i.realise)
                r[4].text = (f"{_fr(x['progression'], 0)} % — " if x['progression'] is not None else '') + STATUTS[x['statut']]
                r[5].text = i.commentaire or ('À compléter : expliquer l’écart.' if x['statut'] in ('partiel', 'non_atteint') else '')
            _largeurs(ti, (5.0, 2.0, 1.6, 1.6, 2.6, 4.2))
        if not l['objectifs']:
            doc.add_paragraph('Aucun objectif saisi pour cet exercice.')
        doc.add_heading('Analyse', 2)
        para = doc.add_paragraph(l['diagnostic'])
        para.runs[0].font.color.rgb = RGBColor(0x33, 0x41, 0x55)
        doc.add_paragraph('Mesures envisagées : à compléter.').alignment = WD_ALIGN_PARAGRAPH.LEFT
    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()


@bp.route('/performance/rap.docx')
@login_required
def performance_word():
    cid = _cid()
    ex = _exercice(cid)
    m = _m()
    client = m.db.session.get(m.Client, cid)
    octets = document_rap(tableau(cid, ex), getattr(client, 'nom', '') or '', budget._symbole(cid))
    return send_file(io.BytesIO(octets), as_attachment=True, download_name=f'rapport_annuel_performance_{ex}.docx',
                     mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document')


def enregistrer(app):
    app.jinja_env.globals['budget_performance_visible'] = visible
    with app.app_context():
        try:
            m = _m()
            for t in (m.ObjectifPerformance, m.IndicateurPerformance):
                t.__table__.create(m.db.engine, checkfirst=True)
        except Exception:  # noqa: BLE001
            pass
