"""Recette du 29/12/2026 : veille réglementaire, rapport d'audit, erreurs trouvées en parcourant toute l'application.

Contrôles qui empêchent le retour des anomalies corrigées :
- changement de statut d'une action de veille (Query.get_or_404 sur une requête filtrée) ;
- rapport PDF de veille réglementaire (sections, retards, textes) et ses boutons ;
- plus de logo au milieu de la page de garde du rapport d'audit ;
- méthodes appelées par les pages mais absentes des modèles, attributs inexistants.
"""
import os
import re
import sys
from datetime import date, timedelta
from types import SimpleNamespace

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)


def _lire(p):
    return open(os.path.join(RACINE, p), encoding='utf-8').read()


def test_pas_de_get_or_404_sur_une_requete_filtree():
    # get_client_filter(...) rend une requête filtrée : .get_or_404 y lève InvalidRequestError (erreur 500)
    for f in ('app.py', 'sections/audit.py', 'sections/risques.py'):
        assert not re.search(r'get_client_filter\([A-Za-z_]+\)\.get_or_404\(', _lire(f)), f


def test_statut_action_veille():
    src = _lire('app.py')
    corps = src[src.index('def modifier_statut_action('):]
    corps = corps[:corps.index('\n@app.route')]
    assert 'filter_by(id=action_id).first_or_404()' in corps
    assert 'action.date_accomplissement = None' in corps        # une action rouverte n'est plus accomplie


def test_rapport_pdf_veille_route_et_boutons():
    src = _lire('app.py')
    assert "@app.route('/veille/rapport/pdf')" in src and 'def rapport_veille_pdf(' in src
    assert "url_for('rapport_veille_pdf')" in _lire('templates/veille/rapport.html')
    assert "url_for('rapport_veille_pdf')" in _lire('templates/veille/liste.html')


def _action(aid, vid, statut, echeance, desc):
    return SimpleNamespace(id=aid, veille_id=vid, statut=statut, date_echeance=echeance, description=desc,
                           responsable=SimpleNamespace(prenom='Awa', nom='Koné', username='akone'),
                           est_en_retard=bool(echeance and statut != 'termine' and echeance < date.today()),
                           jours_retard=(date.today() - echeance).days if echeance and echeance < date.today() else 0)


def test_rapport_pdf_veille_contenu():
    from egalyx.rapport_veille_pdf import construire
    v1 = SimpleNamespace(id=1, titre='Décret relatif à la commande publique', reference='D-2026-114', statut='en_vigueur',
                         impact_estime='eleve', type_reglementation='decret', organisme_emetteur='Gouvernement',
                         date_application=date.today() - timedelta(days=60))
    v2 = SimpleNamespace(id=2, titre='Projet de loi de finances', reference=None, statut='projet', impact_estime=None,
                         type_reglementation=None, organisme_emetteur=None, date_application=None)
    actions = [_action(1, 1, 'en_cours', date.today() - timedelta(days=12), 'Revoir les seuils'),
               _action(2, 1, 'termine', date.today() - timedelta(days=40), 'Former les acheteurs'),
               _action(3, 2, 'a_faire', date.today() + timedelta(days=30), 'Analyser le projet')]
    for a in actions:
        a.veille = v1 if a.veille_id == 1 else v2
    pdf = construire([v1, v2], actions, rp={'nom': 'Organisation test', 'couleur_client': '#123456', 'pied': 'Pied'})
    assert pdf[:4] == b'%PDF' and len(pdf) > 2000
    vide = construire([], [], rp=None)                 # aucun texte, aucune action : le rapport se génère quand même
    assert vide[:4] == b'%PDF'
    try:
        from pypdf import PdfReader
    except ImportError:
        return
    import io
    texte = ' '.join(p.extract_text() for p in PdfReader(io.BytesIO(pdf)).pages)
    for attendu in ('Rapport de veille réglementaire', 'Synthèse', 'Actions de conformité à traiter', 'Textes suivis',
                    'Revoir les seuils', 'en retard de 12 j', 'Décret', '33 %'):
        assert attendu in texte, attendu
    assert 'Former les acheteurs' not in texte          # une action terminée n'est plus « à traiter »


def test_page_de_garde_du_rapport_d_audit_sans_logo():
    html = _lire('templates/audit/rapport_pdf.html')
    garde = html[html.index('<div class="cover-page">'):]
    garde = garde[:garde.index('cover-title')]
    assert 'cover-logo' not in garde and 'rp.logo' not in garde and '<svg' not in garde


def test_methodes_appelees_par_les_pages_existent():
    modeles = _lire('models.py')
    assert 'def get_dernier_resultat_cn1(self)' in modeles and 'def get_dernier_resultat_cn2(self)' in modeles
    audit = _lire('sections/audit.py')
    assert 'audit.get_couleur_progression()' not in audit and 'audit.created_by_user' not in audit
    risques = _lire('sections/risques.py')
    assert "statut='valide'" not in risques.split('def api_risques_critiques')[1][:1500] if 'def api_risques_critiques' in risques else True
    src = _lire('app.py')
    assert 'processus.etapes)' not in src and 'processus.controles' not in src
    assert 'r.impact_label' not in src and 'derniere_eval.impact if' not in src


def test_campagnes_sans_division_par_zero():
    assert '/ stats.total * 100)|default(0)' not in _lire('templates/campagnes/liste.html')


def test_empreinte_du_mot_de_passe_tient_dans_la_colonne():
    # PostgreSQL refuse une valeur plus longue que la colonne (SQLite, lui, ne vérifie pas) : l'empreinte doit tenir
    src = _lire('models.py')
    assert "generate_password_hash(password, method='pbkdf2:sha256:600000')" in src
    m = re.search(r'password_hash = db\.Column\(db\.String\((\d+)\)\)', src)
    from werkzeug.security import check_password_hash, generate_password_hash
    h = generate_password_hash('Mot-de-passe-Essai-2026!', method='pbkdf2:sha256:600000')
    assert len(h) <= 128 <= int(m.group(1))            # tient aussi dans les bases existantes (colonne de 128)
    assert check_password_hash(h, 'Mot-de-passe-Essai-2026!')


def test_papier_entete_compatible_pypdf_7():
    # pypdf 7 refuse de fusionner dans une page qui n'appartient pas à un document : le papier est rattaché avant
    src = _lire('egalyx/papier_entete.py')
    assert 'fond = sortie.add_page(_page_papier(r))' in src


def test_parametres_evaluation_propres_a_chaque_organisation():
    # une contrainte commune à toute la base bloquait la 2e organisation (PostgreSQL)
    src = _lire('models.py')
    assert "db.UniqueConstraint('categorie', 'niveau', name='u_categorie_niveau')" not in src
    assert "db.UniqueConstraint('client_id', 'categorie', 'niveau', name='u_client_categorie_niveau')" in src
    assert 'schema_organisations.enregistrer(app)' in _lire('egalyx/__init__.py')      # bases existantes converties
