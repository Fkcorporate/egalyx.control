"""Recette : formations par secteur d'activité.

Secteurs (profil réglementaire), parcours métier amorcé (12 modules), classement des modules par secteur dans la
bibliothèque du client, choix du secteur par le gestionnaire (et refus pour les autres rôles), choix par le super admin,
import du parcours métier limité au secteur, gestion des secteurs d'un module par le super admin, cloisonnement."""
import os
import re

os.environ['EGALYX_COLLECTE_AUTO'] = '0'
import socle
from socle import Muet, appel
with Muet():
    A, ids = socle.preparer()
import models as M
from models import db
from egalyx import formation_bibliotheque as fb
from egalyx import formation_conformite_lot2 as lot2
from egalyx import profil_reglementaire as pr
from egalyx.modules_client import MODULES

res = []


def verif(nom, cond, detail=''):
    res.append(bool(cond)); print('OK   ' if cond else 'ÉCHEC', nom, detail)


def jeton(c, url='/dashboard'):
    t = appel(c, 'get', url).data.decode(errors='ignore')
    m = re.search(r'name="csrf_token" value="([^"]+)"', t) or re.search(r'name="csrf-token" content="([^"]+)"', t)
    return m.group(1) if m else ''


sa, admin, lect, oper, admin_b = (socle.navigateur(A, ids[r]) for r in ('superadmin', 'admin_a', 'lecteur', 'operateur', 'admin_b'))
with A.app.app_context():
    for cid in (1, 2):
        c = db.session.get(M.Client, cid)
        if c is not None:
            c.modules_actifs = {k: True for k in MODULES}
    db.session.commit()
    cid_b = db.session.get(M.User, ids['admin_b']).client_id

print('--- 1. Secteurs et parcours métier')
verif('9 secteurs dont assurance et « autre activité »', len(pr.SECTEURS) == 9 and {'banque', 'assurance', 'mines', 'public', 'autre'} <= set(pr.SECTEURS))
metier = [x for x in fb.MODULES if x['parcours'] == 'metier']
verif('12 modules métier, chaque secteur (hors « autre ») en a au moins un', len(metier) == 12 and all(
    any(s in x['secteurs'].split(',') for x in metier) for s in pr.SECTEURS if s != 'autre'))
verif('le socle (contrôle interne, conformité) reste commun à tous les secteurs',
      all(x['secteurs'] == 'tous' for x in fb.MODULES if x['parcours'] != 'metier'))
with A.app.app_context():
    verif('amorçage : les modules métier sont en base avec leurs secteurs',
          M.ModuleBibliothequeFormation.query.filter_by(parcours='metier').count() == 12
          and M.ModuleBibliothequeFormation.query.filter_by(code='as_fraude').first().secteurs == 'assurance'
          and M.ModuleBibliothequeFormation.query.filter_by(code='ic_achats_stocks').first().secteurs == 'industrie,mines')
    verif('sans secteur choisi : code_secteur vide', pr.code_secteur(1) is None)
    v = lot2.vue_client(1)
    p = {x['code']: x for x in v['parcours']}
    verif('sans secteur : parcours métier vide, tout dans « autres secteurs »', not p['metier']['lignes'] and len(p['metier']['autres']) == 12)

r = appel(admin, 'get', '/formation-conformite/')
t = r.data.decode(errors='ignore')
verif('accueil : choix du secteur affiché au gestionnaire', r.status_code == 200 and 'Votre secteur d’activité' in t and 'value="assurance"' in t
      and 'Choisissez votre secteur d’activité ci-dessus' in t)

print('--- 2. Choix du secteur par le gestionnaire')
r = appel(lect, 'post', '/formation-conformite/secteur', data={'csrf_token': jeton(lect), 'secteur': 'banque'})
with A.app.app_context():
    verif('lecteur : refusé', r.status_code in (302, 403, 404) and pr.code_secteur(1) is None, r.status_code)
r = appel(oper, 'post', '/formation-conformite/secteur', data={'csrf_token': jeton(oper), 'secteur': 'banque'})
with A.app.app_context():
    verif('opérateur : refusé', r.status_code in (302, 403, 404) and pr.code_secteur(1) is None, r.status_code)
r = appel(admin, 'post', '/formation-conformite/secteur', data={'csrf_token': jeton(admin, '/formation-conformite/'), 'secteur': 'assurance'})
with A.app.app_context():
    verif('gestionnaire : secteur « assurance » enregistré', r.status_code == 302 and pr.code_secteur(1) == 'assurance')
    verif('autre organisation non touchée', pr.code_secteur(cid_b) is None)
    v = lot2.vue_client(1)
    p = {x['code']: x for x in v['parcours']}
    verif('parcours métier : les 2 modules assurance en premier', sorted(l['b'].code for l in p['metier']['lignes']) == ['as_conformite_client', 'as_fraude']
          and len(p['metier']['autres']) == 10)
    verif('parcours contrôle interne et conformité inchangés', len(p['controle_interne']['lignes']) == 7 and len(p['conformite']['lignes']) >= 5)
    verif('journal : changement de secteur tracé', M.JournalActiviteClient.query.filter_by(action='secteur_activite', client_id=1).count() >= 1)
r = appel(admin, 'post', '/formation-conformite/secteur', data={'csrf_token': jeton(admin, '/formation-conformite/'), 'secteur': 'nimporte'})
with A.app.app_context():
    verif('secteur inconnu refusé', r.status_code == 400 and pr.code_secteur(1) == 'assurance')
r = appel(admin, 'get', '/formation-conformite/')
t = r.data.decode(errors='ignore')
verif('accueil : secteur actif mis en évidence, puces de secteur sur les cartes',
      'fg-sect actif' in t and 'fg-sect-puce' in t and 'Formations des autres secteurs (10)' in t and 'secteur assurance' in t)

print('--- 3. Import du parcours métier')
r = appel(admin, 'post', '/formation-conformite/bibliotheque/parcours/metier/importer', data={'csrf_token': jeton(admin, '/formation-conformite/')})
with A.app.app_context():
    orig = {m.origine for m in M.ModuleFormationConformite.query.filter_by(client_id=1) if m.origine}
    verif('seuls les modules du secteur sont importés', {'as_fraude', 'as_conformite_client'} <= orig and 'bq_kyc_agence' not in orig and 'mi_securite' not in orig)
r = appel(admin, 'post', '/formation-conformite/bibliotheque/mi_securite/importer', data={'csrf_token': jeton(admin, '/formation-conformite/')})
with A.app.app_context():
    verif('un module d’un autre secteur reste importable à l’unité', M.ModuleFormationConformite.query.filter_by(client_id=1, origine='mi_securite').count() == 1)

print('--- 4. Super admin')
with A.app.app_context():
    cid_b_nom = db.session.get(M.Client, cid_b).nom
r = appel(sa, 'post', f'/super-admin/client/{cid_b}/profil-reglementaire', data={'csrf_token': jeton(sa), 'secteur': 'public'})
with A.app.app_context():
    verif('super admin : secteur d’une organisation choisi dans ses réglages', r.status_code == 302 and pr.code_secteur(cid_b) == 'public'
          and pr.code_profil(cid_b) in pr.PROFILS)
r = appel(admin, 'post', f'/super-admin/client/{cid_b}/profil-reglementaire', data={'csrf_token': jeton(admin), 'secteur': 'banque'})
with A.app.app_context():
    verif('un administrateur client ne peut pas changer le secteur d’une autre organisation', r.status_code in (302, 403, 404) and pr.code_secteur(cid_b) == 'public')
r = appel(sa, 'get', f'/super-admin/client/{cid_b}/reglages')
t = r.data.decode(errors='ignore')
verif('réglages de l’organisation : liste des secteurs', r.status_code == 200 and 'Secteur d’activité' in t and 'value="public" selected' in t)
r = appel(sa, 'get', '/formation-conformite/bibliotheque-egalyx')
t = r.data.decode(errors='ignore')
verif('bibliothèque super admin : parcours métier et puces de secteur', r.status_code == 200 and 'Parcours métier' in t and 'fg-sect-puce' in t and 'Assurance' in t)
with A.app.app_context():
    b = M.ModuleBibliothequeFormation.query.filter_by(code='pu_deontologie').first()
    bid, v0 = b.id, b.version
r = appel(sa, 'get', f'/formation-conformite/bibliotheque-egalyx/module/{bid}')
t = r.data.decode(errors='ignore')
verif('formulaire du module : cases des secteurs', 'name="secteurs" value="public"' in t and 'id="sect_public" checked' in t)
with A.app.app_context():
    b = db.session.get(M.ModuleBibliothequeFormation, bid)
    donnees = {'csrf_token': jeton(sa), 'titre': b.titre, 'resume': b.resume, 'contenu': b.contenu, 'categorie': b.categorie,
               'duree_minutes': b.duree_minutes, 'score_min': b.score_min, 'questions_json': lot2.json_dumps(b.questions),
               'parcours': 'metier', 'ordre': b.ordre, 'profil': 'tous', 'secteurs': ['public', 'ong'], 'action': 'enregistrer'}
r = appel(sa, 'post', f'/formation-conformite/bibliotheque-egalyx/module/{bid}', data=donnees)
with A.app.app_context():
    b = db.session.get(M.ModuleBibliothequeFormation, bid)
    verif('super admin : secteurs du module modifiés (public + ONG), sans nouvelle version', b.secteurs == 'public,ong' and b.version == v0, (b.secteurs, b.version))
    lot2.amorcer(A.app)
    verif('amorçage relancé : un classement modifié à l’écran n’est pas écrasé', db.session.get(M.ModuleBibliothequeFormation, bid).secteurs == 'public,ong')
donnees['secteurs'] = []
r = appel(sa, 'post', f'/formation-conformite/bibliotheque-egalyx/module/{bid}', data=donnees)
with A.app.app_context():
    verif('aucune case cochée : module pour tous les secteurs', db.session.get(M.ModuleBibliothequeFormation, bid).secteurs == 'tous')

print(f'\n{sum(res)}/{len(res)} vérifications réussies')
