"""Contrôle budgétaire (finances publiques) : module sur activation du super admin, moteur de contrôle, pages.

- Le scénario complet (attribution par le super admin, droits, programmes, import, contrôles, réglages, indicateurs,
  cartographie, colonnes à associer, export, cloisonnement) tourne dans un processus séparé sur le faux ORM strict :
  tests/simu_budget.py ;
- le moteur est testé ici directement sur l'export fictif (anomalies placées) ;
- les pages sont rendues avec les résultats réels du moteur (copies dans tests/rendu/)."""
import json
import os
import subprocess
import sys
from datetime import date, datetime
from types import SimpleNamespace as N

import pytest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, 'tests', 'stubs'))
SORTIE = os.path.join(RACINE, 'tests', 'rendu')
os.makedirs(SORTIE, exist_ok=True)
REGIONS = ['DR Abidjan-Nord', 'DR Bouaké', 'DR Korhogo', 'DR San-Pédro']


def controle(credits=None, params=None):
    from egalyx import budget_exemple as bx, budget_moteur as bm
    ent, _l, inf = bm.lire(bx.en_csv(bx.lignes(2026, REGIONS)), 'execution.csv')
    corr = bm.proposer(ent)
    df, qualite = bm.normaliser(ent, inf['lignes_brutes'], corr, inf['premiere_ligne'])
    res = bm.executer(df, list(corr), params, credits, 2026, date(2026, 12, 31))
    return corr, df, qualite, res, bm.synthese(df, res, credits, list(corr), date(2026, 12, 31))


def test_module_sur_activation_et_droits():
    from egalyx import modules_client as mc, permissions_grille as pgr
    assert 'controle_budgetaire' in mc.SUR_ACTIVATION and mc.MODULES['controle_budgetaire'][4] == ('can_view_budget', 'can_manage_budget')
    assert mc.MODULE_DE_PERMISSION['can_manage_budget'] == 'controle_budgetaire'
    assert 'can_manage_budget' in pgr.LIBELLES and pgr.IMPLIQUE['can_manage_budget'] == 'can_view_budget'
    # un client « sans restriction » (aucun choix explicite) n'a PAS le module
    assert not mc.module_sur_activation_actif(N(modules_actifs=None), 'controle_budgetaire')
    assert mc.module_sur_activation_actif(N(modules_actifs={'controle_budgetaire': True}), 'controle_budgetaire')


def test_colonnes_reconnues_et_qualite():
    corr, df, qualite, res, _s = controle()
    from egalyx import budget_moteur as bm
    assert not bm.manquants(corr) and len(corr) == len(bm.champs()) - 1          # toutes sauf « crédit » (absente du fichier)
    assert qualite['lignes'] == len(df) and not qualite['avertissements']


def test_chaque_controle_trouve_son_anomalie_placee():
    _c, _df, _q, res, s = controle(credits={'P01': 2_100_000_000, 'P02': 1_800_000_000, 'P03': 1_430_000_000})
    assert all(r['applicable'] and not r.get('erreur') for r in res.values())
    for code in ('BUD_PAIEMENT_AVANT_ENGAGEMENT', 'BUD_AVANT_SERVICE_FAIT', 'BUD_VISA_TARDIF', 'BUD_DEPASSEMENT', 'BUD_DOUBLE_PAIEMENT',
                 'BUD_FRACTIONNEMENT', 'BUD_RIB_MULTIPLES', 'BUD_ARRIERES', 'BUD_DELAI_PAIEMENT', 'BUD_PAYE_SUP_ENGAGE', 'BUD_FIN_EXERCICE',
                 'BUD_WEEKEND'):
        assert res[code]['nb'] >= 1, code
    assert 'GARAGE DU PLATEAU' in res['BUD_PAIEMENT_AVANT_ENGAGEMENT']['anomalies'][0]['beneficiaire']
    assert 'F-DOUBLE-77' in res['BUD_DOUBLE_PAIEMENT']['anomalies'][0]['detail']
    assert any('ATELIER YAO' in a['detail'] for a in res['BUD_FRACTIONNEMENT']['anomalies'])
    assert res['BUD_DEPASSEMENT']['nb'] == 1 and 'P03' in res['BUD_DEPASSEMENT']['anomalies'][0]['detail']
    assert res['BUD_ARRIERES']['nb'] == 3 and all(a['direction'] == 'DR Korhogo' for a in res['BUD_ARRIERES']['anomalies'])
    # synthèse : la région « faible » concentre les anomalies et les arriérés
    korhogo = next(d for d in s['directions'] if d['code'] == 'DR Korhogo')
    assert korhogo['arrieres'] > 0 and korhogo['anomalies'] == max(d['anomalies'] for d in s['directions'])
    p3 = next(p for p in s['programmes'] if p['code'] == 'P03')
    assert p3['taux_engagement'] > 100 and s['total']['credits'] == 5_330_000_000


def test_reglages_et_determinisme():
    _c, _df, _q, r1, _s = controle()
    _c, _df, _q, r2, _s = controle()
    assert json.dumps(r1, default=str) == json.dumps(r2, default=str), 'même fichier, même résultat'
    _c, _df, _q, r3, _s = controle(params={'BUD_FRACTIONNEMENT': {'seuil': 50_000_000}, 'BUD_WEEKEND': {'feries': ''}})
    assert r3['BUD_FRACTIONNEMENT']['nb'] >= r1['BUD_FRACTIONNEMENT']['nb'] and r3['BUD_FRACTIONNEMENT']['parametres']['seuil'] == 50_000_000


def test_controles_non_applicables_sans_leurs_colonnes():
    from egalyx import budget_moteur as bm
    import pandas as pd
    ent = ['Programme', 'N° engagement', 'Date engagement', 'Montant engagé', 'Bénéficiaire']
    lignes = [['P01', 'E1', '02/03/2026', '1 000 000', 'X'], ['P01', 'E2', 'pas une date', '2 000 000', 'Y']]
    corr = bm.proposer(ent)
    df, q = bm.normaliser(ent, lignes, corr, 2)
    assert q['avertissements'], 'la date illisible est signalée, pas devinée'
    res = bm.executer(df, list(corr))
    assert not res['BUD_VISA_TARDIF']['applicable'] and not res['BUD_RIB_MULTIPLES']['applicable']
    assert res['BUD_FRACTIONNEMENT']['applicable'] and pd.isna(df['date_engagement'].iloc[1])


def test_modele_excel():
    from egalyx import budget_moteur as bm
    from openpyxl import load_workbook
    import io
    wb = load_workbook(io.BytesIO(bm.fichier_modele()))
    entetes = [c.value for c in wb.worksheets[0][1]]
    assert entetes[:5] == ['Programme', 'N° d’engagement', 'Date d’engagement', 'Montant engagé', 'Bénéficiaire']
    ent, _l, inf = bm.lire(bm.fichier_modele(), 'modele.xlsx')
    assert not bm.manquants(bm.proposer(ent)), 'le modèle est reconnu tel quel à l’import'


def test_scenario_complet_sur_les_vrais_champs():
    r = subprocess.run([sys.executable, os.path.join(RACINE, 'tests', 'simu_budget.py')], capture_output=True, text=True, cwd=RACINE, timeout=300)
    assert r.returncode == 0 and 'FIN' in r.stdout, (r.stdout[-3000:], r.stderr[-3000:])


def test_migration_0020():
    src = open(os.path.join(RACINE, 'migrations', 'versions', '20261204_0020_controle_budgetaire.py'), encoding='utf-8').read()
    assert "down_revision = 'egalyx_0019_formation_publics'" in src and "'budget_programmes'" in src and "'budget_imports'" in src


# ====================================================================== pages
@pytest.fixture(scope='module')
def app():
    import models
    from test_v4_parcours import fabriquer_app
    from egalyx import budget, budget_audit, budget_suites, budget_pilotage  # noqa: F401
    a = fabriquer_app()
    a.register_blueprint(budget.bp)
    a.jinja_env.globals.update(budget_fr=budget.fr, budget_visible=lambda: True)
    a.add_url_rule('/cartographie/<int:id>', 'detail_cartographie', lambda id: '')
    models.User._registre.clear()
    models.db.session.add(models.User(id=1, username='admin', email='a@x', role='admin', client_id=1, is_client_admin=True))
    return a


def rendre(app, gabarit, **ctx):
    from flask import render_template, session
    with app.test_request_context('/'):
        session['_uid'] = 1
        html = render_template(gabarit, **ctx)
    with open(os.path.join(SORTIE, 'budget__' + gabarit.replace('/', '__')), 'w', encoding='utf-8') as f:
        f.write(html)
    return html


def _import_rendu():
    from egalyx import budget
    corr, df, q, res, s = controle(credits={'P01': 2_100_000_000, 'P02': 1_800_000_000, 'P03': 1_430_000_000})
    return N(id=7, nom_fichier='execution_2026.csv', exercice=2026, date_extraction=date(2026, 12, 31), statut='analyse', nb_lignes=len(df),
             nb_anomalies=sum(r['nb'] for r in res.values()), resultats=budget._json_sur(res), synthese=budget._json_sur(s),
             parametres={}, created_at=datetime(2026, 12, 31, 9, 0), correspondance=corr)


def test_page_accueil(app):
    from egalyx import budget_donnees as bd, budget_moteur as bm
    imp = _import_rendu()
    progs = [N(id=1, code='P01', libelle='Administration générale et pilotage', credits=2_100_000_000, exercice=2026, responsable_id=1,
               direction_id=None, indicateurs={'taux_execution': 3}, actif=True),
             N(id=2, code='P03', libelle='Services aux usagers en région', credits=1_430_000_000, exercice=2026, responsable_id=None,
               direction_id=None, indicateurs={}, actif=True)]
    h = rendre(app, 'egalyx/budget_accueil.html', imports=[imp], dernier=imp, programmes=progs, users={1: N(id=1, username='admin', nom='Kouassi', prenom='Awa')},
               directions=[N(id=4, nom='DR Bouaké')], carto=None, gerer=True, nom_personne=lambda u: f'{u.prenom} {u.nom}', TESTS=bm.TESTS,
               RISQUES=bd.RISQUES, annee=2026, symbole='FCFA', synth=imp.synthese, nb_dernier=imp.nb_anomalies, perim=None,
               reglages={'controles_actifs': True, 'controles': None, 'filtrage': False}, choisis=None)
    assert 'Contrôle budgétaire' in h and 'execution_2026.csv' in h and 'Créer la cartographie des risques budgétaires' in h
    assert 'Réglages du module' in h
    assert 'Administration générale et pilotage' in h and '2 100 000 000' in h and 'Importer et contrôler' in h


def test_page_resultat(app):
    from egalyx import budget_moteur as bm
    imp = _import_rendu()
    progs = {'P01': N(code='P01', libelle='Administration générale et pilotage')}
    choisi = imp.resultats['BUD_FRACTIONNEMENT']
    h = rendre(app, 'egalyx/budget_resultat.html', imp=imp, s=imp.synthese, res=imp.resultats, choisi=choisi, progs=progs, gerer=True,
               risques={'BUD-06': 'Fractionnement de la commande publique'}, TESTS=bm.TESTS, NIVEAUX=bm.NIVEAUX, symbole='FCFA',
               perim=None, nb_anomalies=imp.nb_anomalies, controles_actifs=True)
    assert 'Par programme' in h and 'Par direction ou région' in h and 'DR Korhogo' in h and 'ATELIER YAO MEUBLES' in h
    assert 'Fractionnement de la commande publique' in h and 'Relancer les contrôles' in h and 'Alimenter les indicateurs' in h
    assert 'Engagements supérieurs aux crédits' in h


def test_page_colonnes(app):
    from egalyx import budget_moteur as bm
    imp = N(id=8, nom_fichier='libre.csv', exercice=2026)
    h = rendre(app, 'egalyx/budget_colonnes.html', imp=imp, entetes=['Prog', 'Ref', 'Le', 'Combien', 'Qui'], champs=bm.champs(),
               corr={'programme': 'Prog'}, manquants=bm.manquants({'programme': 'Prog'}))
    assert 'Associer les colonnes' in h and 'N° d’engagement' in h and 'value="Prog" selected' in h


def test_gabarits_compiles(app):
    for g in ('base.html', 'egalyx/_budget_programme_form.html'):
        app.jinja_env.get_template(g)


def test_page_resultat_vue_limitee_et_sans_controles(app):
    from egalyx import budget_moteur as bm
    imp = _import_rendu()
    h = rendre(app, 'egalyx/budget_resultat.html', imp=imp, s=imp.synthese, res=imp.resultats, choisi=None, progs={}, gerer=False,
               risques={}, TESTS=bm.TESTS, NIVEAUX=bm.NIVEAUX, symbole='FCFA', perim={'libelle': 'Direction régionale de Korhogo', 'valeurs': {'DR Korhogo'}},
               nb_anomalies=0, controles_actifs=False)
    assert 'Vue limitée à votre périmètre' in h and 'Direction régionale de Korhogo' in h
    assert 'Contrôles de la chaîne de la dépense' not in h and 'Réglages des contrôles' not in h and 'Alimenter les indicateurs' not in h
    assert 'Par programme' in h


def test_page_reglages(app):
    from egalyx import budget_moteur as bm
    dirs = [N(id=4, nom='Direction régionale de Bouaké'), N(id=5, nom='Direction régionale de Korhogo')]
    h = rendre(app, 'egalyx/budget_reglages.html', r={'controles_actifs': True, 'controles': ['BUD_ARRIERES'], 'filtrage': True, 'correspondance': {}},
               choisis={'BUD_ARRIERES'}, TESTS=bm.TESTS, NIVEAUX=bm.NIVEAUX, directions=dirs, valeurs=['DR Bouaké', 'DR Korhogo'],
               proposition={4: ['DR Bouaké'], 5: ['DR Korhogo']}, auto={4: True, 5: True})
    assert 'Utiliser les contrôles automatiques' in h and 'id="ctl_BUD_ARRIERES" name="ctl_BUD_ARRIERES" value="1" checked' in h
    assert 'id="ctl_BUD_WEEKEND" name="ctl_BUD_WEEKEND" value="1" >' in h
    assert 'Chacun ne voit que l’exécution de sa direction' in h and 'id="dir_4_1" name="dir_4" value="DR Bouaké" checked' in h
    assert 'id="dir_4_2" name="dir_4" value="DR Korhogo" >' in h


def test_correspondance_automatique_des_directions():
    from egalyx.budget import correspond
    assert correspond('Direction régionale de Bouaké', 'DR Bouaké') and correspond('Direction régionale d’Abidjan-Nord', 'DR Abidjan-Nord')
    assert correspond('Direction régionale de Korhogo', 'Direction régionale de Korhogo')
    assert not correspond('Direction régionale de Bouaké', 'DR Korhogo') and not correspond('Direction régionale de Daloa', '')


def test_page_resultat_avec_pont_vers_l_audit(app):
    from egalyx import budget_moteur as bm
    imp = _import_rendu()
    choisi = imp.resultats['BUD_ARRIERES']
    h = rendre(app, 'egalyx/budget_resultat.html', imp=imp, s=imp.synthese, res=imp.resultats, choisi=choisi, progs={}, gerer=True,
               risques={'BUD-08': 'Arriérés et retards de paiement'}, TESTS=bm.TESTS, NIVEAUX=bm.NIVEAUX, symbole='FCFA', perim=None,
               nb_anomalies=imp.nb_anomalies, controles_actifs=True, pont=True,
               missions=[N(id=3, reference='AUD-2026-0001', titre='Inspection de la DR de Korhogo')])
    assert 'Préparer une mission' in h and 'name="direction" value="DR Korhogo"' in h
    assert 'Créer les constats des anomalies cochées' in h and 'AUD-2026-0001 — Inspection de la DR de Korhogo' in h
    assert 'name="anomalie" value="BUD_ARRIERES:' in h


def test_page_options_egalyx(app):
    from egalyx import options_client as oc
    if 'options_client' not in app.blueprints:
        app.register_blueprint(oc.bp)
    app.add_url_rule('/super-admin/client/<int:id>', 'super_admin_client_detail', lambda id: '')
    if 'modules_client' not in app.blueprints:
        from egalyx import modules_client as mc
        app.register_blueprint(mc.bp)
    noms = {'controle_budgetaire': 'Contrôle budgétaire', 'audit': 'Audit', 'analyse_donnees': 'Analyse de données',
            'incidents': 'Incidents', 'formation_conformite': 'E-learning'}
    lignes = [{'code': c, 'libelle': lib, 'description': d, 'modules': [noms[x] for x in mods],
               'manquants': ['Analyse de données'] if c == 'budget_tests_missions' else [], 'coche': c == 'budget_pont_audit'}
              for c, lib, d, mods in oc.OPTIONS]
    h = rendre(app, 'egalyx/options_client.html', client=N(id=3, nom='Ministère du Budget (démonstration)'), lignes=lignes)
    assert 'Options Egalyx de Ministère du Budget' in h and 'id="opt-budget_pont_audit" name="budget_pont_audit" value="1" checked' in h
    assert 'Vocabulaire « Inspection »' in h and 'Sans effet tant que ce module n’est pas attribué à ce client : Analyse de données' in h
    for c in ('budget_pilotage', 'budget_incidents', 'budget_formation', 'budget_notifications', 'budget_assistant'):
        assert f'name="{c}"' in h
    h = rendre(app, 'egalyx/options_vue_generale.html', OPTIONS=oc.OPTIONS,
               lignes=[{'client': N(id=3, nom='Ministère'), 'nb': 1, 'etats': {o[0]: ('oui' if o[0] == 'budget_pilotage' else
                        'sans_effet' if o[0] == 'budget_incidents' else 'non') for o in oc.OPTIONS}}])
    assert 'Ministère' in h and 'Régler' in h


def test_page_resultat_incidents_et_former(app):
    from egalyx import budget_moteur as bm
    if 'formation_conformite.campagne_form' not in app.view_functions:
        app.add_url_rule('/formation/campagne/nouvelle', 'formation_conformite.campagne_form', lambda: '')
    imp = _import_rendu()
    choisi = imp.resultats['BUD_DOUBLE_PAIEMENT']
    h = rendre(app, 'egalyx/budget_resultat.html', imp=imp, s=imp.synthese, res=imp.resultats, choisi=choisi, progs={}, gerer=True,
               risques={}, TESTS=bm.TESTS, NIVEAUX=bm.NIVEAUX, symbole='FCFA', perim=None, nb_anomalies=imp.nb_anomalies,
               controles_actifs=True, pont=False, vers_incidents=True, former=True, missions=[])
    assert 'Déclarer en incidents' in h and 'name="anomalie" value="BUD_DOUBLE_PAIEMENT:' in h
    assert 'action="/controle-budgetaire/import/7/incidents"' in h and 'Créer les constats' not in h
    assert 'origine=budget:7@DR' in h.replace('%3A', ':').replace('%40', '@') and 'Préparer une mission' not in h
    h = rendre(app, 'egalyx/budget_resultat.html', imp=imp, s=imp.synthese, res=imp.resultats, choisi=choisi, progs={}, gerer=True,
               risques={}, TESTS=bm.TESTS, NIVEAUX=bm.NIVEAUX, symbole='FCFA', perim=None, nb_anomalies=imp.nb_anomalies,
               controles_actifs=True, pont=False, vers_incidents=False, former=False, missions=[])
    assert 'Déclarer en incidents' not in h and 'Former' not in h and 'name="anomalie"' not in h


def test_carte_tableau_de_bord_et_section_comite(app):
    from egalyx import budget_pilotage as bp_
    imp = _import_rendu()
    r = bp_.resumer(imp, imp.resultats, imp.synthese)
    assert r['nb'] == imp.nb_anomalies and r['eleves'] > 0 and r['decisions'] and 'Exécution budgétaire 2026' in r['phrase']
    assert any('arriérés' in d for d in r['decisions'])
    app.jinja_env.globals['budget_tableau_de_bord'] = lambda: dict(r, perim={'libelle': 'DR Korhogo'})
    h = rendre(app, 'egalyx/_budget_carte_pilotage.html')
    assert 'Exécution budgétaire 2026' in h and 'Votre périmètre : DR Korhogo' in h and 'plan d’apurement' in h
    app.jinja_env.globals['budget_tableau_de_bord'] = lambda: None
    assert 'Exécution budgétaire' not in rendre(app, 'egalyx/_budget_carte_pilotage.html')


def test_vocabulaire_html():
    from egalyx.options_client import vocabulaire_html as v
    h = v('<h1 title="Audit">Audit interne</h1><script>let audit = "Audit";</script><input value="Audit"><p>Un audit · Comité d’audit · les audités</p>')
    assert '<h1 title="Audit">Inspection</h1>' in h and 'let audit = "Audit";' in h and 'value="Audit"' in h
    assert 'Une inspection · Comité d’audit · les audités' in h
    assert v('<a>Audit continu (analyses programmées)</a>') == '<a>Inspection continue (analyses programmées)</a>'


def test_menu_audit_continu_dans_audit_interne(app):
    """« Audit continu » (module Analyse de données) est rangé dans la section Audit interne du menu, plus dans Contrôle interne."""
    from egalyx import options_client as oc
    if 'options_client' not in app.blueprints:
        app.register_blueprint(oc.bp)
    if 'analyse_sources.programmes' not in app.view_functions:
        app.add_url_rule('/analyse-donnees/programmes', 'analyse_sources.programmes', lambda: '')
    app.jinja_env.globals.update(analyse_programmes_visible=lambda: True)
    try:
        h = rendre(app, 'egalyx/options_client.html', client=N(id=3, nom='Essai'), lignes=[])
    finally:
        app.jinja_env.globals.pop('analyse_programmes_visible', None)
    i = h.index('Audit continu (analyses programmées)')
    debut_audit = h.find('Audit Interne</h6>')
    assert h.count('Audit continu (analyses programmées)') == 1 and 0 < debut_audit < i
    ci = h.find('Contrôle Interne</h6>')
    assert ci == -1 or not (ci < i < debut_audit)
