"""
egalyx/budget_pilotage.py — l'exécution budgétaire dans le pilotage (option du super admin « budget_pilotage ») :
section du rapport au comité (chiffres, programmes, anomalies, décisions attendues, une phrase de synthèse) et carte du
tableau de bord stratégique. Mêmes règles que le rapport au comité : phrases produites par des règles à partir des chiffres
(pas d'IA), donc reproductibles. Le rapport au comité montre toute l'organisation ; la carte du tableau de bord respecte
le périmètre de la personne si l'option de filtrage du module est active.
"""
from egalyx import budget

OPTION = 'budget_pilotage'


def _m():
    import models
    return models


def option_active(cid):
    from egalyx.options_client import active
    return active(cid, OPTION)


def dernier_controle(cid):
    m = _m()
    return m.ImportExecutionBudgetaire.query.filter_by(client_id=cid, statut='analyse').order_by(m.ImportExecutionBudgetaire.id.desc()).first()


def resumer(imp, res, synth, symbole='FCFA'):
    """Chiffres, contrôles en anomalie, programmes et directions à surveiller, phrase de synthèse, décisions attendues."""
    t = synth.get('total') or {}
    tests = sorted((r for r in res.values() if r.get('nb') and not r.get('desactive')),
                   key=lambda r: ({'eleve': 0, 'moyen': 1, 'faible': 2}.get(r['niveau'], 3), -r['nb']))
    eleves = sum(r['nb'] for r in tests if r['niveau'] == 'eleve')
    nb = sum(r['nb'] for r in tests)
    programmes = sorted(synth.get('programmes') or [], key=lambda x: (-(x.get('anomalies') or 0), x['code']))
    sous_exec = [p for p in programmes if p.get('taux_execution') is not None and p['taux_execution'] < 50]
    depasse = [p for p in programmes if p.get('taux_engagement') is not None and p['taux_engagement'] > 100]
    directions = sorted(synth.get('directions') or [], key=lambda x: (-(x.get('anomalies') or 0), -(x.get('arrieres') or 0)))[:3]
    f = budget.fr
    phrase = (f"Exécution budgétaire {imp.exercice or ''} (extraction du {imp.date_extraction.strftime('%d/%m/%Y') if imp.date_extraction else '—'}) : "
              + (f"{f(t.get('taux_execution'), 1)} % des crédits payés, " if t.get('taux_execution') is not None else '')
              + (f"{nb} anomalie(s) relevée(s) par le contrôle, dont {eleves} de niveau élevé" if nb else 'aucune anomalie relevée par le contrôle')
              + (f" ; arriérés de {f(t.get('arrieres'))} {symbole}" if t.get('arrieres') else '') + '.')
    decisions = []
    if depasse:
        decisions.append('Régulariser les dépassements de crédits des programmes ' + ', '.join(p['code'] for p in depasse) + '.')
    if t.get('arrieres'):
        decisions.append(f"Arrêter un plan d’apurement des arriérés ({f(t['arrieres'])} {symbole} liquidés non payés).")
    if eleves:
        decisions.append(f'Faire vérifier sur pièces les {eleves} anomalie(s) budgétaire(s) de niveau élevé.')
    if sous_exec:
        decisions.append('Analyser la sous-exécution des programmes ' + ', '.join(p['code'] for p in sous_exec) + ' (moins de 50 % payés).')
    return {'imp': imp, 'total': t, 'nb': nb, 'eleves': eleves, 'tests': tests[:6], 'programmes': programmes, 'directions': directions,
            'phrase': phrase, 'decisions': decisions, 'symbole': symbole}


def pour_comite(cid):
    """Section du rapport au comité (toute l'organisation), ou None."""
    if not cid or not option_active(cid):
        return None
    imp = dernier_controle(cid)
    if imp is None:
        return {'imp': None}
    return resumer(imp, imp.resultats or {}, imp.synthese or {}, budget._symbole(cid))


def pour_tableau_de_bord():
    """Carte du tableau de bord stratégique pour la personne connectée (son périmètre), ou None."""
    try:
        from egalyx.commun import client_id_courant
        cid = client_id_courant()
        if not cid or not option_active(cid) or not budget.peut_voir(cid=cid):
            return None
        imp = dernier_controle(cid)
        if imp is None:
            return {'imp': None}
        res, synth, perim = budget.vue(imp, cid)
        r = resumer(imp, res, synth, budget._symbole(cid))
        r['perim'] = perim
        return r
    except Exception:  # noqa: BLE001
        return None


def enregistrer(app):
    app.jinja_env.globals['budget_tableau_de_bord'] = pour_tableau_de_bord
