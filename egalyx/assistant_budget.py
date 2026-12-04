"""
egalyx/assistant_budget.py — l'assistant connaît le contrôle budgétaire (option du super admin « budget_assistant »).

Un outil de lecture « controle_budgetaire » (pour l'IA et pour le moteur local sans IA) : synthèse du dernier contrôle,
programmes, directions ou contrôles en anomalie. Mêmes règles que les autres outils : organisation imposée par la session,
refus si l'option n'est pas active pour l'organisation ou si la personne n'a pas accès au contrôle budgétaire, et
périmètre respecté (une direction ne voit que ses lignes si le filtrage du module est actif). Lecture seule.
"""
import re
import sys

OUTIL = 'controle_budgetaire'
OPTION = 'budget_assistant'
VUES = ('synthese', 'programmes', 'directions', 'anomalies')
MOTS = {'budget', 'budgetaire', 'budgetaires', 'execution', 'arrieres', 'arriere', 'engagement', 'engagements', 'credits',
        'mandatement', 'liquidation', 'liquidations', 'depense', 'depenses', 'programme', 'programmes'}


def _norm(t):
    import unicodedata
    t = unicodedata.normalize('NFD', (t or '').lower())
    return ''.join(c for c in t if unicodedata.category(c) != 'Mn')


def installer(A):
    from flask import url_for

    def outil(vue='synthese'):
        from egalyx import budget
        from egalyx.options_client import active
        cid = A._assistant_exiger_client()
        if not active(cid, OPTION) or not budget.peut_voir(cid=cid):
            raise A.AssistantAccesRefuse("Le contrôle budgétaire n'est pas ouvert à cet utilisateur.")
        from egalyx.budget_pilotage import dernier_controle, resumer
        imp = dernier_controle(cid)
        if imp is None:
            return {'total': 0, 'affiches': 0, 'elements': []}
        res, synth, perim = budget.vue(imp, cid)
        r = resumer(imp, res, synth, budget._symbole(cid))
        f, sym = budget.fr, r['symbole']
        lien = url_for('budget.resultat', imp_id=imp.id)
        t = r['total']
        vue = vue if vue in VUES else 'synthese'
        if vue == 'programmes':
            el = [{'titre': f"{p['code']} — {f(p.get('taux_execution'), 1)} % exécuté", 'lien': lien,
                   'sous_titre': f"engagé {f(p.get('engage'))} {sym}, payé {f(p.get('paye'))} {sym}, arriérés {f(p.get('arrieres'))} {sym}",
                   'badge': f"{p.get('anomalies') or 0} anomalie(s)"} for p in r['programmes']]
        elif vue == 'directions':
            el = [{'titre': d['code'], 'lien': lien, 'badge': f"{d.get('anomalies') or 0} anomalie(s)",
                   'sous_titre': f"engagé {f(d.get('engage'))} {sym}, arriérés {f(d.get('arrieres'))} {sym}"}
                  for d in sorted(synth.get('directions') or [], key=lambda x: -(x.get('anomalies') or 0))]
        elif vue == 'anomalies':
            el = [{'titre': x['titre'], 'lien': url_for('budget.resultat', imp_id=imp.id, test=x['code']) + '#anomalies',
                   'sous_titre': f"{f(x.get('montant'))} {sym} concernés", 'badge': {'eleve': 'élevé', 'moyen': 'moyen', 'faible': 'faible'}[x['niveau']]}
                  for x in sorted((v for v in res.values() if v.get('nb') and not v.get('desactive')), key=lambda v: -v['nb'])]
        else:
            el = [{'titre': r['phrase'], 'lien': lien, 'badge': f"exercice {imp.exercice or '—'}",
                   'sous_titre': (f"Périmètre : {perim['libelle']}. " if perim else '')
                   + f"Engagé {f(t.get('engage'))} {sym}, payé {f(t.get('paye'))} {sym} sur {f(t.get('credits'))} {sym} de crédits."}]
            el += [{'titre': d, 'sous_titre': 'Décision attendue', 'badge': 'à décider', 'lien': lien} for d in r['decisions']]
        return {'total': len(el), 'affiches': min(len(el), A.ASSISTANT_MAX_LIGNES), 'elements': el[:A.ASSISTANT_MAX_LIGNES]}

    A.ASSISTANT_FONCTIONS[OUTIL] = outil
    schema = A._assistant_outil(OUTIL, "Exécution budgétaire (finances publiques) d'après le dernier contrôle : synthèse (taux d'exécution, "
                                       "arriérés, décisions attendues), programmes, directions ou contrôles en anomalie.",
                                {'vue': {'type': 'string', 'enum': list(VUES)}}, [])
    A.ASSISTANT_SCHEMAS[:] = [s for s in A.ASSISTANT_SCHEMAS if s['function']['name'] != OUTIL] + [schema]

    origine = A.assistant_moteur_local
    if getattr(origine, '_egalyx_budget', False):
        return

    def moteur(question):
        t = _norm(question)
        mots = set(re.findall(r'[a-z0-9]+', t))
        if mots & MOTS and (mots & {'budget', 'budgetaire', 'budgetaires', 'execution', 'arrieres', 'arriere', 'credits'}):
            vue = ('programmes' if mots & {'programme', 'programmes'} else 'directions' if mots & {'direction', 'directions', 'region', 'regions'}
                   else 'anomalies' if mots & {'anomalie', 'anomalies', 'controle', 'controles'} else 'synthese')
            try:
                from egalyx import budget
                from egalyx.options_client import active
                cid = A._assistant_exiger_client()
                if active(cid, OPTION) and budget.peut_voir(cid=cid):
                    return A._assistant_q_liste(OUTIL, {'vue': vue}, {'synthese': 'Exécution budgétaire',
                                                                      'programmes': '{n} programme(s)',
                                                                      'directions': '{n} direction(s) ou région(s)',
                                                                      'anomalies': '{n} contrôle(s) en anomalie'}[vue],
                                                'Aucun contrôle budgétaire analysé pour l’instant.',
                                                ('Contrôle budgétaire', 'budget.accueil', 'fa-coins'),
                                                ['Quels programmes ont des arriérés ?', 'Quelles directions ont le plus d’anomalies budgétaires ?'],
                                                OUTIL)
            except Exception:  # noqa: BLE001
                pass
        return origine(question)
    moteur._egalyx_budget = True
    A.assistant_moteur_local = moteur


def enregistrer(app):
    A = sys.modules.get(app.import_name)
    if A is None or not hasattr(A, 'ASSISTANT_FONCTIONS') or not hasattr(A, 'assistant_moteur_local') or not hasattr(A, '_assistant_outil'):
        return False
    installer(A)
    return True
