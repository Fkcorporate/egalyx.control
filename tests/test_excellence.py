"""Modules « excellence » (sur activation du super admin) : scénario complet sur les vrais champs, pages rendues,
migration, menu.

- tests/simu_excellence.py : attribution par le super admin, droits, cloisonnement entre organisations, et chaque module
  de bout en bout (chiffrage, objectifs, assurance combinée, rapports, diagnostic express, Teams / Slack, portail tiers,
  relevés terrain) sur le faux ORM strict ;
- ici : rendu réel des pages (copies dans tests/rendu/), migration 0023, menu, catalogue des modules."""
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


def test_scenario_complet_sur_les_vrais_champs():
    r = subprocess.run([sys.executable, os.path.join(RACINE, 'tests', 'simu_excellence.py')], capture_output=True, text=True,
                       cwd=RACINE, timeout=600)
    assert r.returncode == 0 and 'FIN' in r.stdout, (r.stdout[-3000:], r.stderr[-3000:])


def test_catalogue_sur_activation():
    from egalyx import modules_client as mc
    from egalyx.excellence import CODES
    from egalyx.permissions_grille import LIBELLES
    for c in CODES:
        assert c in mc.MODULES and c in mc.SUR_ACTIVATION, c
        for p in mc.MODULES[c][4]:
            assert p in LIBELLES, p


def test_migration_0023():
    src = open(os.path.join(RACINE, 'migrations', 'versions', '20261207_0023_modules_excellence.py'), encoding='utf-8').read()
    assert "down_revision = 'egalyx_0022_configurations_fichier'" in src
    for t in ('quantifications_risque', 'objectifs_strategiques', 'rapports_reglementaires', 'invitations_tiers',
              'pieces_invitation_tiers', 'releves_terrain', 'photos_releve_terrain'):
        assert f"'{t}' not in existantes" in src, t
    assert 'op.alter_table' not in src and 'add_column' not in src, 'aucune table existante modifiée'


# ====================================================================== pages
@pytest.fixture(scope='module')
def app():
    import models
    from test_v4_parcours import fabriquer_app
    from egalyx.excellence import (assurance, chiffrage, diagnostic, messagerie, montant, objectifs, portail_tiers,
                                   rapports, terrain)
    a = fabriquer_app()
    for mod in (chiffrage, objectifs, diagnostic, assurance, rapports, terrain, portail_tiers, messagerie):
        a.register_blueprint(mod.bp)
    a.register_blueprint(portail_tiers.bp_public)
    a.add_url_rule('/risques/<int:id>', 'detail_risque', lambda id: '')
    a.add_url_rule('/conformite/tiers/<int:tid>', 'tiers.detail', lambda tid: '')
    a.add_url_rule('/incidents/<int:id>', 'detail_incident', lambda id: '')
    a.jinja_env.globals.update(excellence_visible=lambda code, *p: True, excellence_montant=montant)
    models.User._registre.clear()
    models.db.session.add(models.User(id=1, username='admin', email='a@x', role='admin', client_id=1, is_client_admin=True))
    return a


def rendre(app, gabarit, **ctx):
    from flask import render_template, session
    with app.test_request_context('/'):
        session['_uid'] = 1
        html = render_template(gabarit, **ctx)
    with open(os.path.join(SORTIE, 'excellence__' + gabarit.replace('/', '__')), 'w', encoding='utf-8') as f:
        f.write(html)
    return html


def test_menu_pilotage_avance(app):
    h = rendre(app, 'egalyx/exc_objectifs.html', cartes=[], exposes=0, couleur=lambda s: '#000', score=lambda r: 0, gerer=True)
    for lib in ('Pilotage avancé', 'Diagnostic express', 'Chiffrage des risques', 'Assurance combinée', 'Rapports réglementaires',
                'Relevés terrain', 'Portail tiers', 'Teams / Slack'):
        assert lib in h, lib


def test_menu_absent_sans_module(app):
    app.jinja_env.globals['excellence_visible'] = lambda code, *p: False
    try:
        h = rendre(app, 'egalyx/exc_objectifs.html', cartes=[], exposes=0, couleur=lambda s: '#000', score=lambda r: 0, gerer=True)
        assert 'Pilotage avancé' not in h
    finally:
        app.jinja_env.globals['excellence_visible'] = lambda code, *p: True


def test_page_chiffrage(app):
    from egalyx.excellence import chiffrage, montant
    params = [{'id': 1, 'intitule': 'R-001 — Fraude au faux fournisseur', 'frequence': 1.2, 'median': 18e6, 'extreme': 60e6},
              {'id': 2, 'intitule': 'R-002 — Rançongiciel', 'frequence': 0.15, 'median': 220e6, 'extreme': 500e6}]
    res = chiffrage.simuler(params, appetence=250e6)
    apres = chiffrage.simuler([dict(params[0], frequence=0.3), params[1]], appetence=250e6)
    et_si = {'risque': params[0], 'avant': res, 'apres': apres, 'delta_moyenne': -17.0, 'delta_p99': -3.0, 'cout': 4e6}
    h = rendre(app, 'egalyx/exc_chiffrage.html', res=None, svg=None, et_si=None, params=[], nb_risques=5, reglages={},
               dev='FCFA', gerer=True, montant=montant, cid=1)
    assert 'Commencer le chiffrage' in h
    h = rendre(app, 'egalyx/exc_chiffrage.html', res=res, svg=chiffrage.svg_histogramme(res, 'FCFA'), et_si=et_si, params=params,
               nb_risques=5, reglages={'appetence': 250e6}, dev='FCFA', gerer=True, montant=montant, cid=1)
    assert 'Très mauvaise année' in h and '<svg' in h and 'Rançongiciel' in h and '-17 %' in h and 'Appétence' in h
    h = rendre(app, 'egalyx/exc_chiffrage_saisie.html', risques=[N(id=1, reference='R-001', intitule='Fraude', categorie='Fraude')],
               qs={1: N(frequence_an=1.2, montant_median=18e6, montant_extreme=None)}, dev='FCFA', reglages={'appetence': None})
    assert 'name="f_1"' in h and 'value="1,2"' in h and 'value="18000000"' in h


def test_pages_objectifs(app):
    from egalyx.excellence import objectifs
    r = N(id=1, reference='R-001', intitule='Fraude', categorie='Fraude', score_risque=16, dernier_score_risque=None)
    o = N(id=3, intitule='Croître de 15 %', axe='Croissance', echeance=date(2027, 12, 31), avancement=72, indicateur='Encours',
          statut='actif', risques_ids=[1], description=None, responsable_id=None)
    h = rendre(app, 'egalyx/exc_objectifs.html', cartes=[{'o': o, 'risques': [r], 'niveau': 'forte'}], exposes=1,
               couleur=objectifs.couleur, score=lambda x: 16, gerer=True)
    assert 'Croître de 15 %' in h and 'criticité 16' in h and 'forte' in h
    h = rendre(app, 'egalyx/exc_objectif_form.html', o=o, risques=[r], users=[N(id=1, prenom='Awa', nom='Koné', username='awa')],
               score=lambda x: 16, couleur=objectifs.couleur)
    assert 'value="1" checked' in h and '2027-12-31' in h


def test_page_assurance(app):
    from egalyx.excellence import assurance
    lignes = [{'famille': "Systèmes d'information", 'nb': 3, 'criticite_max': 15, 'diagnostic': 'trou',
               'niveaux': {'n1': 'partiel', 'n2': 'aucun', 'risques': 'aucun', 'audit': 'aucun'}},
              {'famille': 'Fraude', 'nb': 4, 'criticite_max': 16, 'diagnostic': 'equilibre',
               'niveaux': {'n1': 'fort', 'n2': 'aucun', 'risques': 'fort', 'audit': 'fort'}}]
    h = rendre(app, 'egalyx/exc_assurance.html', lignes=lignes, acteurs=assurance.ACTEURS, trous=lignes[:1], chevauchements=[])
    assert ("trou d&#39;assurance" in h or "trou d'assurance" in h) and 'Contrôle permanent' in h and 'inscrire en priorité' in h


def test_pages_rapports(app):
    from egalyx.excellence import rapports
    f = {'exercice': 2026, 'organisation': 'Sahel Finance', 'nb_risques': 124, 'nb_majeurs': 18, 'categories': ['Crédit', 'Fraude'],
         'nb_evalues': 90, 'nb_controles': 1284, 'nb_anomalies': 37, 'taux_conformite': 96.4, 'nb_missions': 12,
         'nb_missions_terminees': 11, 'nb_recos': 64, 'nb_recos_ouvertes': 20, 'nb_recos_retard': 4, 'nb_incidents': 212,
         'pertes': 41e6, 'nb_incidents_graves': 9, 'nb_ext': 9, 'nb_ext_regulateur': 6, 'nb_ext_cac': 3, 'nb_ext_ouvertes': 4,
         'nb_ext_retard': 2, 'nb_plans': 48, 'nb_plans_retard': 5, 'nb_tiers': 310, 'dev': 'FCFA'}
    r = N(id=1, modele='umoa', exercice=2026, statut='brouillon', valide_le=None, updated_at=datetime(2027, 2, 1),
          sections={c: rapports.texte_auto(c, f) for c in rapports.MODELES['umoa']['sections']})
    secs = rapports._sections(r)
    assert sum(1 for s in secs if s['etat'] == 'complet') == 4
    h = rendre(app, 'egalyx/exc_rapport_edition.html', r=r, modele=rapports.MODELES['umoa'], sections=secs, completes=4, gerer=True,
               peut_rouvrir=False)
    assert '1 284 contrôles' in h.replace(' ', ' ') and 'à compléter' in h and 'Actualiser depuis les données' in h and '41 M FCFA' in h
    h = rendre(app, 'egalyx/exc_rapports.html', rapports=[r], modeles=rapports.MODELES, gerer=True, annee=2027)
    assert 'Rapport annuel sur le contrôle interne' in h and 'value="2026"' in h
    h = rendre(app, 'egalyx/exc_rapport_imprimer.html', r=r, modele=rapports.MODELES['umoa'], sections=secs, organisation='Sahel Finance')
    assert 'Projet — non validé' in h


def test_pages_diagnostic(app):
    from egalyx.excellence import diagnostic
    h = rendre(app, 'egalyx/exc_diagnostic.html', sections=diagnostic.sections(), questions=diagnostic.QUESTIONS,
               rep={'pays': 'ci'}, historique=[{'le': '2025-12-01T09:00', 'cartographie_id': 3, 'nb_risques': 14}],
               manquantes=['especes'], brouillon={'le': '2026-12-06T18:30', 'reponses': {'pays': 'ci'}})
    assert h.count('type="radio"') > 70 and 'Encaissez-vous' in h and 'Où êtes-vous' in h and 'brouillon du 2026-12-06' in h
    assert 'Enregistrer et finir plus tard' in h and 'formnovalidate' in h and 'Informatique et données' in h
    assert 'Les espèces sont la première cible' in h, 'aide affichée'
    rep = {q[0]: q[3][-1][0] for q in diagnostic.QUESTIONS}
    rep['pays'] = 'ci'
    prop = diagnostic.proposer(rep)
    h = rendre(app, 'egalyx/exc_diagnostic_apercu.html', rep=rep, prop=prop, actions=diagnostic.actions_prioritaires(prop),
               questions=diagnostic.QUESTIONS)
    assert 'Créer ma cartographie' in h and 'name="secteur"' in h and 'Responsable proposé' in h and '2013-450' in h
    risques = [N(id=i + 1, reference=f'R-{i + 1:03d}', intitule=o['intitule']) for i, o in enumerate(prop)]
    lignes = [{'o': o, 'risque': risques[i], 'responsable_id': 7 if i == 0 else None} for i, o in enumerate(prop)]
    comp = diagnostic.comparer(prop, diagnostic.proposer(dict(rep, validation='deux', contre_appel='oui', impayes='rarement')))
    comp.update(plans=5, plans_termines=3, le='2025-12-01T09:00')
    h = rendre(app, 'egalyx/exc_diagnostic_synthese.html', carto=N(nom='Diagnostic express du 07/12/2026'), prop=prop,
               lignes=lignes, actions=diagnostic.actions_prioritaires(prop), risques=risques, nb_plans=5, plans_termines=1,
               utilisateurs=[N(id=7, username='awa.kone'), N(id=8, username='jean')], comp=comp, date='2026-12-07T10:00',
               pays="Côte d'Ivoire")
    assert 'Vos risques prioritaires' in h and 'Vos progrès depuis le diagnostic du 2025-12-01' in h and '3 / 5' in h
    assert '<option value="7" selected>awa.kone</option>' in h and 'Qui s’occupe de quoi' in h and "n’est plus signalé" in h


def test_pages_diagnostic_gratuit(app):
    from datetime import datetime as dt
    from egalyx.excellence import diagnostic, diagnostic_public
    for b in (diagnostic_public.bp_public, diagnostic_public.bp_admin):
        if b.name not in app.blueprints:
            app.register_blueprint(b)
    h = rendre(app, 'egalyx/exc_diagnostic_public.html', sections=diagnostic.sections(), questions=diagnostic.QUESTIONS,
               manquantes=[], rep={}, contact={})
    assert 'Diagnostic gratuit de vos risques' in h and 'name="site_web"' in h and 'name="accord"' in h and 'csrf_token' in h
    assert 'Pilotage avancé' not in h, 'page publique : pas de menu de l’application'
    rep = {q[0]: q[3][-1][0] for q in diagnostic.QUESTIONS}
    prop = diagnostic.proposer(rep)
    h = rendre(app, 'egalyx/exc_diagnostic_public_resultat.html', prop=prop, actions=diagnostic.actions_prioritaires(prop),
               nom='Awa Koné', pays="Côte d'Ivoire")
    assert 'Awa Koné, voici votre diagnostic' in h and 'Demander une démonstration' in h and 'noindex' in h
    d = N(id=4, reference='DIAG-20261207-A1B2C3', nom_complet='Awa Koné', societe='Koné Distribution', email='awa@kone.ci',
          telephone='+225 07', created_at=dt(2026, 12, 7, 10, 5), traite=False, traite_le=None, notes=None, ip_address='41.1.1.1',
          message='résumé')
    lignes = [{'d': d, 'secteur': 'Banque', 'pays': "Côte d'Ivoire", 'effectif': '10 à 49', 'prioritaires': 9, 'premier': prop[0]['intitule']}]
    h = rendre(app, 'egalyx/exc_diagnostic_gratuit_admin.html', reglages={'actif': True, 'destinataire': ''}, lignes=lignes,
               kpi={'total': 1, 'semaine': 1, 'a_traiter': 1}, filtre='', lien='https://egalyx.com/diagnostic-gratuit/')
    assert 'Ouverte' in h and 'Koné Distribution' in h and 'checked' in h
    reponses = [(q[1], q[2], 'Oui') for q in diagnostic.QUESTIONS]
    h = rendre(app, 'egalyx/exc_diagnostic_gratuit_detail.html', d=d, prop=prop, actions=diagnostic.actions_prioritaires(prop),
               reponses=reponses, resume='résumé')
    assert 'Notes de suivi' in h and 'mailto:awa@kone.ci' in h and h.count('<tr>') >= 27


def test_migration_0025():
    src = open(os.path.join(RACINE, 'migrations', 'versions', '20261207_0025_parametres_site.py'), encoding='utf-8').read()
    assert "down_revision = 'egalyx_0024_connexions'" in src and "'parametres_site' not in" in src and 'alter_table' not in src


def test_pages_messagerie_portail_terrain(app):
    from egalyx.excellence import messagerie, portail_tiers, terrain
    h = rendre(app, 'egalyx/exc_messagerie.html', reg={'actif': True, 'type': 'teams', 'evenements': ['kri']},
               evenements=messagerie.EVENEMENTS, url_renseignee=True)
    assert 'Workflows' in h and 'name="ev_kri" id="ev_kri" checked' in h
    inv = N(id=1, statut='envoyee', reponses={'ppe': 'non'}, expire_le=datetime(2027, 1, 15), soumis_le=None, jeton='j', revu_le=None,
            tiers_id=1, envoye_a=None, score=None, niveau=None, created_at=datetime(2026, 12, 7))
    secs = []
    for q in portail_tiers.QUESTIONS:
        if not secs or secs[-1][0] != q[1]:
            secs.append((q[1], []))
        secs[-1][1].append(q)
    h = rendre(app, 'egalyx/exc_portail_public.html', inv=inv, tiers=N(nom='Ivoire Logistique'), organisation='Sahel Finance', sections=secs,
               libelles=portail_tiers.LIBELLES, pieces={}, fermee=False, expire=False, remplies=1, total=len(portail_tiers.QUESTIONS))
    assert 'personne politiquement exposée' in h and 'value="non" checked' in h and 'type="file"' in h
    h = rendre(app, 'egalyx/exc_portail_revue.html', inv=N(**dict(vars(inv), statut='soumise', soumis_le=datetime(2026, 12, 8))),
               tiers=N(id=1, nom='Ivoire Logistique'), pieces=[], questions=portail_tiers.QUESTIONS, libelles=portail_tiers.LIBELLES,
               score=62, niveau='moyen', alertes=[], lien='https://x/portail/tiers/j')
    assert 'Enregistrer la revue' in h and '62 / 100' in h
    h = rendre(app, 'egalyx/exc_portail_liste.html', tiers=[N(id=1, nom='Ivoire Logistique', reference='T-1')], invitations=[inv],
               noms={1: 'Ivoire Logistique'}, lien='https://x/portail/tiers/j', maintenant=datetime(2026, 12, 7))
    assert 'Copier' in h and 'Ivoire Logistique' in h
    h = rendre(app, 'egalyx/exc_terrain_saisie.html', audits=[N(id=1, reference='AUD-1', titre='Agences')], coupures=terrain.COUPURES)
    assert 'indexedDB' in h and '/terrain/sw.js' in h and 'X-CSRFToken' in h and '<link' not in h, 'page autonome (hors ligne)'
    r = N(id=4, titre='Inventaire de caisse — Korhogo', lieu='Korhogo', type_releve='inventaire_caisse', statut='recu', incident_id=None,
          saisi_le=datetime(2026, 12, 7, 10, 42), recu_le=datetime(2026, 12, 7, 11, 0), latitude=9.458, longitude=-5.63,
          donnees={'b10000': '142', 'pieces': '38500', 'theorique': '1943500', 'total': 1893500, 'ecart': -50000})
    h = rendre(app, 'egalyx/exc_terrain_detail.html', r=r, photos=[], coupures=terrain.COUPURES, auteur=N(prenom='Awa', nom='Koné', username='awa'))
    assert '-50 000' in h and 'Créer un incident' in h
    h = rendre(app, 'egalyx/exc_terrain_liste.html', releves=[r], peut_saisir=True)
    assert '-50 000' in h and 'à traiter' in h
