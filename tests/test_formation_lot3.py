"""E-learning, lot 3 : contenu (finances publiques, BTP, qualité), public visé, inscription automatique,
« Former » depuis une non-conformité ou un incident, pilotage super admin.

- Le scénario complet tourne dans un processus séparé sur un faux ORM strict (champs lus dans le vrai models.py) :
  tests/simu_formation_lot3.py ;
- les pages sont rendues avec des données de test (copies dans tests/rendu/)."""
import os
import subprocess
import sys
from datetime import date, datetime, timedelta
from types import SimpleNamespace as N

import pytest
from werkzeug.datastructures import MultiDict

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, 'tests', 'stubs'))
SORTIE = os.path.join(RACINE, 'tests', 'rendu')
os.makedirs(SORTIE, exist_ok=True)


# ====================================================================== contenu
def test_contenu_lot3():
    from egalyx import formation_bibliotheque as fb
    from egalyx.formation_bibliotheque_lot3 import MODULES_LOT3
    from egalyx.profil_reglementaire import SECTEURS
    assert 'btp' in SECTEURS and 'BTP' not in SECTEURS['industrie']['exemples']
    codes = [m['code'] for m in MODULES_LOT3]
    assert len(codes) == 13 and len(set(codes)) == 13
    assert sum(1 for m in MODULES_LOT3 if m['secteurs'] == 'btp') == 6
    assert sum(1 for m in MODULES_LOT3 if 'public' in m['secteurs']) == 5
    assert sum(1 for m in MODULES_LOT3 if m['parcours'] == 'qualite') == 2 and 'qualite' in fb.PARCOURS
    for m in MODULES_LOT3:
        assert 10 <= m['duree_minutes'] <= 20 and len(m['questions']) >= 4, m['code']
        assert m['contenu'].count('## ') >= 4 and '## Dans Egalyx' in m['contenu'], m['code']
        assert all(len(q['choix']) >= 2 for q in m['questions'])
    assert fb.lire_publics(['agents', 'encadrement']) == 'encadrement,agents'
    assert fb.lire_publics(list(fb.PUBLICS)) == 'tous' and fb.lire_publics([]) == 'tous' and fb.lire_publics(['x']) == 'tous'
    assert fb.publics_du_module({'publics': 'tous'}) == set()


def test_scenario_complet_sur_les_vrais_champs():
    r = subprocess.run([sys.executable, os.path.join(RACINE, 'tests', 'simu_formation_lot3.py')], capture_output=True, text=True,
                       cwd=RACINE, timeout=300)
    assert r.returncode == 0 and 'FIN' in r.stdout, (r.stdout[-3000:], r.stderr[-3000:])


def test_migration_0019():
    src = open(os.path.join(RACINE, 'migrations', 'versions', '20261204_0019_formation_publics.py'), encoding='utf-8').read()
    assert "down_revision = 'egalyx_0018_corbeille'" in src
    for col in ('publics', 'inscription_auto', 'origine_type', 'origine_id'):
        assert f"'{col}'" in src


# ====================================================================== rendu des pages
@pytest.fixture(scope='module')
def app():
    import models
    from test_v4_parcours import fabriquer_app
    from egalyx import formation_conformite as fc
    from egalyx import formation_conformite_lot2  # noqa: F401  (routes)
    from egalyx import formation_lot3, formation_visuels
    a = fabriquer_app()
    a.register_blueprint(fc.bp)
    formation_lot3.enregistrer(a)
    formation_visuels.enregistrer(a)
    a.jinja_env.globals.update(formation_bib_admin_visible=lambda: True)
    for ep, regle in (('detail_non_conformite', '/qualite/nc/<int:nc_id>'), ('detail_incident', '/incident/<int:id>')):
        a.add_url_rule(regle, ep, lambda **k: '')
    models.User._registre.clear()
    models.db.session.add(models.User(id=1, username='sa', email='sa@x', role='super_admin', client_id=None))
    return a


def rendre(app, gabarit, **ctx):
    from flask import render_template, session
    with app.test_request_context('/'):
        session['_uid'] = 1
        html = render_template(gabarit, **ctx)
    with open(os.path.join(SORTIE, 'formation3__' + gabarit.replace('/', '__')), 'w', encoding='utf-8') as f:
        f.write(html)
    return html


def test_page_pilotage(app):
    from egalyx.profil_reglementaire import SECTEURS
    from egalyx import formation_bibliotheque as fb
    lignes = [
        {'client': N(id=3, nom='Ministère du Budget (démonstration)', reference='DEMO01', is_active=True), 'actif': True, 'secteur': 'public',
         'secteur_libelle': 'Secteur public', 'profil': 'uemoa', 'modules': 21, 'maj': 2, 'a_installer': 3, 'campagnes': 7,
         'affectations': 120, 'reussi': 84, 'retard': 9, 'taux': 70},
        {'client': N(id=4, nom='Bâtir CI', reference='C004', is_active=True), 'actif': False, 'secteur': None, 'secteur_libelle': None,
         'profil': 'uemoa', 'modules': 0, 'maj': 0, 'a_installer': 0, 'campagnes': 0, 'affectations': 0, 'reussi': 0, 'retard': 0, 'taux': None},
    ]
    h = rendre(app, 'egalyx/formation_pilotage.html', lignes=lignes,
               totaux={'ouverts': 1, 'modules': 38, 'affectations': 120, 'reussi': 84, 'retard': 9, 'campagnes': 7, 'taux': 70},
               SECTEURS=SECTEURS, par_secteur={'public': 7, 'btp': 7}, PARCOURS=fb.PARCOURS, PROFILS={'uemoa': 'Côte d’Ivoire / UEMOA'},
               nb_parcours={})
    assert 'Pilotage e-learning' in h and 'Ministère du Budget (démonstration)' in h and 'Installer 3 formations' in h
    assert 'Ouvrir l’e-learning' in h and 'BTP et travaux publics' in h and '70 %' in h and '2 mises à jour dispo.' in h


def test_formulaire_campagne_depuis_une_non_conformite(app):
    from egalyx import formation_lot3
    dirs = [N(id=4, nom='Direction régionale de Korhogo'), N(id=5, nom='Direction régionale de Bouaké')]
    orig = {'type': 'non_conformite', 'id': 12, 'libelle': 'Non-conformité', 'article': 'la non-conformité', 'reference': 'NC-2026-301', 'titre': 'Réclamations non traitées',
            'url': '/qualite/nc/12', 'directions': [4], 'detail': ''}
    saisie = formation_lot3.preremplissage(orig, dirs)
    mods = [N(id=1, titre='Traiter une réclamation et en tirer des leçons', duree_minutes=12)]
    h = rendre(app, 'egalyx/formation_campagne_form.html', modules=mods, directions=dirs, personnes=[], roles=['manager', 'utilisateur'],
               saisie=saisie, choisi=None, parcours=[('metier', 'Parcours métier', 7)], kris=[], origine=orig)
    assert 'Formation suite à la non-conformité NC-2026-301' in h and 'name="origine" value="non_conformite:12"' in h
    assert 'id="d4" value="4" checked' in h and 'id="d5" value="5" checked' not in h
    assert 'Selon la fonction' in h and 'Fonctions de contrôle' in h and 'Inscription automatique' in h
    # l'inscription automatique n'est pas cochée par défaut pour une formation corrective
    assert 'name="inscription_auto" value="1" checked' not in h


def test_formulaire_module_public(app):
    from egalyx import formation_bibliotheque as fb
    from egalyx import formation_conformite as fc
    from egalyx.profil_reglementaire import SECTEURS
    b = N(id=9, code='fp_budget_programme', titre='Finances publiques : budget-programme', resume='', contenu='## A', video_url=None,
          categorie='finances_publiques', duree_minutes=15, score_min=80, questions=[], parcours='metier', ordre=4, profil='uemoa',
          secteurs='public', publics='encadrement', version=1, statut='publie')
    h = rendre(app, 'egalyx/formation_module_form.html', mod=b, bib=True, saisie=None, questions='[]', CATEGORIES=fc.CATEGORIES,
               PARCOURS=fb.PARCOURS, PROFILS={'tous': 'Toutes', 'uemoa': 'UEMOA'}, SECTEURS=SECTEURS, secteurs_choisis={'public'})
    assert 'Public visé' in h and 'id="pub_encadrement" checked' in h and 'id="pub_agents" ' in h and 'Parcours qualité' in h
    assert 'Finances publiques' in h and 'BTP et travaux publics' in h


def test_page_campagne_cible_et_origine(app):
    from egalyx import formation_conformite as fc
    c = N(id=3, titre='Parcours métier — Finances publiques : budget-programme', statut='active', date_limite=date.today() + timedelta(days=20),
          cible={'type': 'publics', 'valeurs': ['encadrement'], 'directions': ['4']}, inscription_auto=True, relances_auto=True,
          derniere_relance=None, kri_id=None, message=None, origine_type='non_conformite', origine_id=12, module_id=1)
    mod = N(id=1, titre='Finances publiques : budget-programme', categorie='finances_publiques')
    h = rendre(app, 'egalyx/formation_campagne.html', c=c, mod=mod, lignes=[], stats={'total': 0, 'reussi': 0, 'taux': 0, 'en_cours': 0,
               'en_retard': 0, 'score_moyen': None, 'a_faire': 0}, STATUTS=fc.STATUTS, gerer=True, nom_personne=lambda u: u.username,
               kris=[], kri=None, today=date.today(), CATEGORIE=fc.CATEGORIE)
    assert 'Selon la fonction : Encadrement' in h and 'dans 1 direction' in h and 'Inscription automatique' in h
    assert 'une non-conformité' in h and 'Finances publiques' in h


def test_gabarits_modifies_se_compilent(app):
    for g in ('qualite/detail_non_conformite.html', 'incidents/detail.html', 'base.html', 'egalyx/formation_bib_admin.html'):
        app.jinja_env.get_template(g)


def test_formulaire_campagne_selon_la_fonction(app):
    dirs = [N(id=4, nom='Direction régionale de Korhogo'), N(id=5, nom='Direction régionale de Bouaké')]
    saisie = MultiDict([('cible_type', 'publics'), ('cible_publics', 'encadrement'), ('cible_publics_directions', '5'), ('relances_auto', '1'),
                        ('inscription_auto', '1'), ('adapter_public', '1'), ('module_id', 'parcours:metier')])
    h = rendre(app, 'egalyx/formation_campagne_form.html', modules=[N(id=1, titre='Module', duree_minutes=12)], directions=dirs, personnes=[],
               roles=['manager'], saisie=saisie, choisi=None, parcours=[('metier', 'Parcours métier', 7)], kris=[], origine=None)
    assert 'id="ct_pub" value="publics" checked' in h and 'id="pub_encadrement" value="encadrement" checked' in h
    assert 'id="pd5" value="5" checked' in h and 'id="adapter_public" name="adapter_public" value="1" checked' in h
    assert 'name="inscription_auto" value="1" checked' in h


def test_tableaux_dans_le_contenu():
    from egalyx.formation_conformite import rendre_contenu
    h = str(rendre_contenu('Avant\n| A | B |\n|---|---|\n| **x** | <y> |\nAprès'))
    assert '<table>' in h and '<th scope="col">A</th>' in h and '<strong>x</strong>' in h and '&lt;y&gt;' in h and '---' not in h
    assert h.index('Avant') < h.index('<table>') < h.index('Après')


def test_page_apprenant_module_btp(app):
    from egalyx import formation_conformite as fc
    from egalyx.formation_bibliotheque_lot3 import MODULES_LOT3
    x = next(m for m in MODULES_LOT3 if m['code'] == 'btp_securite_chantier')
    mod = N(id=1, titre=x['titre'], resume=x['resume'], contenu=x['contenu'], categorie=x['categorie'], duree_minutes=x['duree_minutes'],
            score_min=80, questions=x['questions'], version=1, video_url=None)
    c = N(id=2, titre=x['titre'], date_limite=date.today() + timedelta(days=10), statut='active', message=None)
    a = N(id=3, statut='en_cours', tentatives=0, meilleur_score=None, dernier_score=None, reussi_le=None, historique=[])
    h = rendre(app, 'egalyx/formation_suivre.html', mod=mod, a=a, c=c, apercu=False, resultat=None, contenu=fc.rendre_contenu(mod.contenu),
               chapitres=fc.chapitres(mod.contenu), today=date.today(), CATEGORIE=fc.CATEGORIE, video=None, choisis=None)
    assert 'Chute de hauteur' in h and '<table>' in h and 'Pourquoi déclarer un presque-accident' in h
