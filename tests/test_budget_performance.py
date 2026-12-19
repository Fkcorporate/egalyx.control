"""Performance des programmes (egalyx/budget_performance.py, option « budget_performance ») : calculs, diagnostic, démonstration,
exports, page."""
import os
import pickle
import subprocess
import sys
from types import SimpleNamespace as N

import pytest

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
sys.path.insert(0, ICI)
sys.path.append(os.path.join(ICI, 'stubs'))


def ind(**k):
    base = dict(cible=None, realise=None, valeur_reference=None, sens='hausse')
    base.update(k)
    return N(**base)


def test_taux_d_atteinte():
    from egalyx.budget_performance import progression, statut
    assert progression(ind(cible=80, realise=88)) == 110.0
    assert progression(ind(cible=45, realise=69, valeur_reference=75)) == 20.0, 'délai à faire baisser : 75 → 69 sur un objectif de 45'
    assert progression(ind(cible=10, realise=12, sens='baisse')) == 83.3
    assert progression(ind(cible=97, realise=None)) is None
    assert progression(ind(cible=70, realise=30, valeur_reference=35)) < 0, 'recul par rapport à la référence'
    assert [statut(v) for v in (None, 120, 100, 60, 10, -5)] == ['non_renseigne', 'atteint', 'atteint', 'partiel', 'non_atteint', 'non_atteint']


def test_diagnostic_par_regles():
    from egalyx.budget_performance import diagnostic
    assert diagnostic(90, 90)[0] == 'vert'
    assert diagnostic(90, 20)[0] == 'rouge' and 'Dépense sans résultat' in diagnostic(90, 20)[1]
    assert diagnostic(30, 90)[0] == 'bleu' and 'sous-consommation' in diagnostic(30, 90)[1]
    assert diagnostic(30, 20)[0] == 'rouge' and 'Retard global' in diagnostic(30, 20)[1]
    assert diagnostic(60, 60)[0] == 'orange'
    ton, txt = diagnostic(90, 90, anomalies=5)
    assert ton == 'orange' and '5 anomalie(s)' in txt, 'un programme efficient avec des anomalies passe en orange'
    assert diagnostic(None, 90)[0] == 'vert' and 'Exécution financière inconnue' in diagnostic(None, 90)[1]
    assert diagnostic(80, None)[0] == 'gris'
    assert diagnostic(90, 20) == diagnostic(90, 20), 'reproductible'


def test_option_super_admin_et_route():
    from egalyx import options_client
    o = options_client.PAR_CODE['budget_performance']
    assert o[3] == ('controle_budgetaire',)
    src = open(os.path.join(RACINE, 'egalyx', 'budget_performance.py'), encoding='utf-8').read()
    assert "abort(404)" in src and 'option_active(cid)' in src
    mig = open(os.path.join(RACINE, 'migrations', 'versions', '20261218_0026_performance_programmes.py'), encoding='utf-8').read()
    assert "down_revision = 'egalyx_0025_parametres_site'" in mig and 'alter_table' not in mig


@pytest.fixture(scope='module')
def demo():
    r = subprocess.run([sys.executable, os.path.join(ICI, 'simu_demo_ministere.py')], capture_output=True, text=True, timeout=600)
    assert 'PERF OK' in r.stdout and r.stdout.count('KO 0') == 1, r.stdout[-3000:] + r.stderr[-3000:]
    return pickle.load(open(os.path.join(ICI, 'rendu', 'budget_performance_demo.pkl'), 'rb'))


def _objets(d):
    lignes = []
    for l in d['lignes']:
        objs = [{'objectif': N(**b['objectif']), 'indicateurs': [dict(x, ind=N(**x['ind'])) for x in b['indicateurs']]} for b in l['objectifs']]
        lignes.append(dict(l, programme=N(**l['programme']), objectifs=objs))
    imp = N(**d['import']) if d['import'] else None
    return {'lignes': lignes, 'total': d['total'], 'import': imp, 'exercice': d['exercice']}


@pytest.fixture(scope='module')
def app():
    from test_v4_parcours import fabriquer_app
    from egalyx import budget, budget_performance  # noqa: F401
    a = fabriquer_app()
    a.register_blueprint(budget.bp)
    a.jinja_env.globals.update(budget_fr=budget.fr, budget_visible=lambda: True, budget_performance_visible=lambda: True)
    return a


def rendre(app, gabarit, **ctx):
    from flask import render_template, session
    with app.test_request_context('/'):
        session['_uid'] = 1
        html = render_template(gabarit, **ctx)
    open(os.path.join(ICI, 'rendu', 'budget__' + gabarit.replace('/', '__')), 'w', encoding='utf-8').write(html)
    return html


def test_page_demonstration(app, demo):
    from egalyx.budget_performance import STATUTS
    t = _objets(demo)
    h = rendre(app, 'egalyx/budget_performance.html', tb=t, exercice=demo['exercice'], exercices=[demo['exercice']], gerer=True,
               svg=demo['svg'], STATUTS=STATUTS, symbole='FCFA', exemple_possible=True)
    for x in ('Performance des programmes', 'Exécution financière × performance', 'Dépense sans résultat suffisant',
              'Délai moyen de paiement des fournisseurs', 'Rapport annuel (Word)', 'Partiellement atteint', 'Non atteint',
              'Ajouter un objectif au programme P01', 'tensions de trésorerie', '<svg'):
        assert x in h, x
    assert h.count('class="bp-prog"') == 3 and 'Charger un exemple' not in h, 'exemple proposé seulement sans objectif'


def test_page_vide_et_lecture_seule(app):
    from egalyx.budget_performance import STATUTS
    t = {'lignes': [{'programme': N(id=1, code='P01', libelle='Administration'), 'objectifs': [], 'perf': None, 'nb_ind': 0, 'nb_atteints': 0,
                     'nb_renseignes': 0, 'execution': None, 'engagement': None, 'credits': 1e9, 'paye': None, 'anomalies': None,
                     'arrieres': None, 'ton': 'gris', 'diagnostic': 'Performance non mesurée : renseignez le réalisé.'}],
         'total': {'programmes': 1, 'objectifs': 0, 'indicateurs': 0, 'renseignes': 0, 'atteints': 0, 'perf': None, 'a_examiner': 0},
         'import': None, 'exercice': 2026}
    h = rendre(app, 'egalyx/budget_performance.html', tb=t, exercice=2026, exercices=[2026], gerer=True, svg='', STATUTS=STATUTS,
               symbole='FCFA', exemple_possible=True)
    assert 'Charger un exemple' in h and 'Aucun contrôle budgétaire importé' in h and 'Exécution financière × performance' not in h
    h = rendre(app, 'egalyx/budget_performance.html', tb=t, exercice=2026, exercices=[2026], gerer=False, svg='', STATUTS=STATUTS,
               symbole='FCFA', exemple_possible=True)
    assert 'Ajouter un objectif' not in h and 'Charger un exemple' not in h


def test_rapport_word_de_la_demonstration(demo):
    from docx import Document
    d = Document(os.path.join(ICI, 'rendu', 'rapport_annuel_performance_demo.docx'))
    texte = '\n'.join(p.text for p in d.paragraphs) + '\n'.join(c.text for t in d.tables for r in t.rows for c in r.cells)
    for x in ('Rapport annuel de performance', 'Programme P02', 'Dépense sans résultat', 'Délai moyen de paiement des fournisseurs',
              'À compléter : expliquer l’écart.', 'tensions de trésorerie'):
        assert x in texte, x
