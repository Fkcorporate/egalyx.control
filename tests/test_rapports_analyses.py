"""Rapports et analyses : calculs sur le faux ORM (simu), exports PDF/Excel, rendu de la page."""
import os
import pickle
import subprocess
import sys

import pytest

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
sys.path.insert(0, ICI)


@pytest.fixture(scope='module')
def donnees():
    r = subprocess.run([sys.executable, os.path.join(ICI, 'simu_rapports.py')], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0 and r.stdout.strip().endswith('FIN'), r.stdout[-3000:] + r.stderr[-3000:]
    return pickle.load(open(os.path.join(ICI, 'rendu', 'rapports_analyses.pkl'), 'rb'))


@pytest.fixture(scope='module')
def app():
    from test_v4_parcours import fabriquer_app
    a = fabriquer_app()
    a.add_url_rule('/rapports', 'rapports', lambda: '')
    return a


def _rendre(app, **ctx):
    from flask import render_template, session
    with app.test_request_context('/rapports'):
        session['_uid'] = 1
        html = render_template('rapports/index.html', **ctx)
    open(os.path.join(ICI, 'rendu', 'rapports__index.html'), 'w', encoding='utf-8').write(html)
    return html


def test_page_complete(app, donnees):
    h = _rendre(app, rapport=donnees['rapport'], organisation='Sahel Finance', peut_exporter=True)
    for t in ('Risques', 'Indicateurs (KRI et KPI)', 'Incidents', "Plans d&#39;action", 'Missions d&#39;audit interne', 'Recommandations',
              'Contrôle interne', 'Veille réglementaire', 'Exporter en PDF', 'Exporter en Excel', 'format=pdf', 'format=xlsx',
              'Écarts de caisse', 'REC-1', 'PA-1', 'INC-1', 'CIRC-01', 'data:image/png;base64,'):
        assert t in h, t
    assert 'en cours de développement' not in h and "[12, 19, 15" not in h, 'plus de bouton factice ni de valeurs inventées'
    assert h.count('<canvas') == 3 and 'g_niveaux' in h and 'g_incidents' in h


def test_sans_droit_export_pas_de_bouton(app, donnees):
    h = _rendre(app, rapport=donnees['rapport'], organisation='', peut_exporter=False)
    assert 'format=pdf' not in h and 'format=xlsx' not in h and 'Exporter les données' in h
    assert 'vos habilitations' in h


def test_module_en_panne_signale(app, donnees):
    h = _rendre(app, rapport=donnees['avec_erreur'], organisation='')
    assert "Ce module n&#39;a pas pu être calculé." in h and 'Le reste du rapport est à jour' in h and 'PA-1' in h


def test_route_branchee():
    src = open(os.path.join(RACINE, 'app.py'), encoding='utf-8').read()
    i = src.index("def rapports():")
    bloc = src[i:i + 2000]
    assert 'ra.collecter(current_user, filtre' in bloc and "fmt == 'xlsx'" in bloc and "fmt == 'pdf'" in bloc
    assert "render_template('rapports/index.html', rapport=rapport" in bloc
    # l'export est contrôlé AVANT tout calcul, et la page elle-même exige can_view_reports (check_permissions)
    assert bloc.index('ra.peut_exporter(current_user)') < bloc.index('ra.collecter(')
    assert "'rapports': 'can_view_reports'" in src


def test_recherche_audit_reservee_aux_auditeurs():
    from egalyx import recherche
    assert 'can_view_reports' not in recherche.PERMISSIONS['Audit']
