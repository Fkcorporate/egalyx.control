"""Scénario complet de l'e-learning lot 3 sur le faux ORM strict (champs du vrai models.py).
Lancé par tests/test_formation_lot3.py dans un processus à part. Affiche « OK <étape> » ; s'arrête à la première erreur."""
import os
import sys
from datetime import date, datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faux_models_stricts as F  # noqa: E402

M = F.installer()
from flask import Flask, session  # noqa: E402

app = Flask('essai', template_folder=os.path.join(F.RACINE, 'templates'))
app.secret_key = 'x'
app.config['TESTING'] = True
app.add_url_rule('/qualite/non-conformite/<int:nc_id>', 'detail_non_conformite', lambda nc_id: '')
app.add_url_rule('/incident/<int:id>', 'detail_incident', lambda id: '')
app.add_url_rule('/', 'dashboard', lambda: '')
from egalyx import formation_bibliotheque as fb  # noqa: E402
from egalyx import formation_conformite as fc  # noqa: E402
from egalyx import formation_conformite_lot2 as lot2  # noqa: E402
from egalyx import formation_lot3 as lot3  # noqa: E402
app.register_blueprint(fc.bp)
db = M.db


def ok(msg):
    print('OK', msg, flush=True)


def ajouter(o):
    db.session.add(o)
    return o


# ---------------------------------------------------------------- bibliothèque
lot2.amorcer(app)
biblio = {b.code: b for b in M.ModuleBibliothequeFormation.query.all()}
assert len(biblio) == len(fb.MODULES), (len(biblio), len(fb.MODULES))
assert biblio['fp_budget_programme'].publics == 'encadrement' and biblio['btp_securite_chantier'].secteurs == 'btp'
assert 'btp' in biblio['ic_achats_stocks'].secteurs
ok(f'bibliothèque amorcée : {len(biblio)} modules, publics et secteurs copiés')

# ---------------------------------------------------------------- organisation
cl = ajouter(M.Client(nom='Ministère essai', reference='T01', is_active=True))
ajouter(M.ClientConfiguration(client_id=cl.id, couleurs={}, preferences={'secteur_activite': 'public', 'profil_reglementaire': 'uemoa'}))
sa = ajouter(M.User(username='sa', email='sa@x', role='super_admin', is_active=True))
dA = ajouter(M.Direction(nom='Direction A', client_id=cl.id, is_active=True))
dB = ajouter(M.Direction(nom='Direction B', client_id=cl.id, is_active=True))
admin = ajouter(M.User(username='admin', email='a@x', role='admin', client_id=cl.id, is_active=True, is_client_admin=True, direction_id=dA.id))
chef = ajouter(M.User(username='chef', email='c@x', role='manager', client_id=cl.id, is_active=True, direction_id=dA.id))
agentA = ajouter(M.User(username='agentA', email='g@x', role='utilisateur', client_id=cl.id, is_active=True, direction_id=dA.id))
audit = ajouter(M.User(username='audit', email='u@x', role='auditeur', client_id=cl.id, is_active=True, direction_id=dB.id))
respB = ajouter(M.User(username='respB', email='r@x', role='utilisateur', client_id=cl.id, is_active=True, direction_id=dB.id))
dB.responsable_id = respB.id

# ---------------------------------------------------------------- pilotage super admin
assert not fc.module_actif(cl.id)
with app.test_request_context('/formation-conformite/pilotage', method='POST', data={'client_id': cl.id, 'action': 'activer'}):
    session['_uid'] = sa.id
    r = lot3.pilotage()
assert r.status_code == 302 and fc.module_actif(cl.id)
from egalyx import modules_client as mcl  # noqa: E402
assert all(cl.modules_actifs[c] for c in mcl.MODULES if c not in mcl.SUR_ACTIVATION), 'les autres modules doivent rester ouverts'
assert not cl.modules_actifs.get('analyse_donnees'), 'un module sur activation non demandé reste fermé'
assert admin.permissions and admin.permissions.get(fc.PERM_GERER), 'l’administrateur reçoit le droit de gérer'
ok('pilotage : ouverture de l’e-learning sans fermer les autres modules, droits donnés à l’administrateur')

reco = {b.code for b in lot3.recommandes(cl.id)}
assert {'fp_chaine_depense', 'fp_budget_programme', 'pu_marches_publics', 'qu_demarche_qualite', 'ci_bases'} <= reco, reco
assert not any(c.startswith('btp_') for c in reco) and 'bq_kyc_agence' not in reco
with app.test_request_context('/formation-conformite/pilotage', method='POST', data={'client_id': cl.id, 'action': 'installer'}):
    session['_uid'] = sa.id
    lot3.pilotage()
mods = {x.origine: x for x in M.ModuleFormationConformite.query.filter_by(client_id=cl.id).all()}
assert set(mods) == reco and all(x.statut == 'publie' for x in mods.values())
assert mods['fp_budget_programme'].publics == 'encadrement'
ok(f'pilotage : {len(mods)} formations recommandées installées (secteur public, UEMOA), sans BTP ni banque')

with app.test_request_context('/formation-conformite/pilotage', method='POST', data={'client_id': cl.id, 'action': 'secteur', 'secteur': 'btp'}):
    session['_uid'] = sa.id
    lot3.pilotage()
assert lot2._secteur_client(cl.id) == 'btp'
assert any(b.code.startswith('btp_') for b in lot3.recommandes(cl.id))
lignes = lot3.tableau([cl])
assert lignes[0]['actif'] and lignes[0]['a_installer'] >= 6 and lignes[0]['modules'] == len(mods)
lot2_secteur = M.ClientConfiguration.query.filter_by(client_id=cl.id).first()
lot2_secteur.preferences = dict(lot2_secteur.preferences, secteur_activite='public')
ok('pilotage : changement de secteur → formations BTP recommandées ; tableau de suivi calculé')

# refus pour un non super admin
with app.test_request_context('/formation-conformite/pilotage'):
    session['_uid'] = admin.id
    try:
        lot3.pilotage()
        raise AssertionError('un administrateur client ne doit pas accéder au pilotage')
    except Exception as e:  # noqa: BLE001
        assert getattr(e, 'code', None) == 403, e
ok('pilotage refusé à un administrateur d’organisation (403)')

# ---------------------------------------------------------------- publics
pubs = {u.username: fc.publics_de_la_personne(u, cl.id) for u in (admin, chef, agentA, audit, respB)}
assert 'encadrement' in pubs['admin'] and 'encadrement' in pubs['chef'] and pubs['agentA'] == {'agents'}
assert pubs['audit'] == {'controle'} and pubs['respB'] == {'agents', 'encadrement'}, pubs
noms = lambda lst: sorted(u.username for u in lst)  # noqa: E731
assert noms(fc.utilisateurs_cibles(cl.id, {'type': 'publics', 'valeurs': ['encadrement']})) == ['admin', 'chef', 'respB']
assert noms(fc.utilisateurs_cibles(cl.id, {'type': 'publics', 'valeurs': ['encadrement'], 'directions': [str(dA.id)]})) == ['admin', 'chef']
assert noms(fc.utilisateurs_cibles(cl.id, {'type': 'publics', 'valeurs': ['controle']})) == ['audit']
ok('ciblage selon la fonction : encadrement (dont responsable de direction), agents, contrôle, limité à une direction')

# ---------------------------------------------------------------- parcours adapté au public
limite = (date.today() + timedelta(days=30)).isoformat()
with app.test_request_context('/formation-conformite/campagne/nouvelle', method='POST',
                              data={'module_id': 'parcours:metier', 'cible_type': 'tous', 'adapter_public': '1', 'inscription_auto': '1',
                                    'relances_auto': '1', 'date_limite': limite}):
    session['_uid'] = admin.id
    r = fc.campagne_form()
assert r.status_code == 302, r
camps = {c.titre.split(' — ', 1)[1]: c for c in M.CampagneFormationConformite.query.filter_by(client_id=cl.id).all()}
cb = next(c for t, c in camps.items() if t.startswith('Finances publiques : budget-programme'))
cm = next(c for t, c in camps.items() if t.startswith('Secteur public : marchés publics'))
aff = lambda c: noms([M.User.query.get(a.user_id) for a in M.AffectationFormationConformite.query.filter_by(campagne_id=c.id).all()])  # noqa: E731
assert cb.cible == {'type': 'publics', 'valeurs': ['encadrement'], 'directions': []} and aff(cb) == ['admin', 'chef', 'respB'], (cb.cible, aff(cb))
assert cm.cible['type'] == 'tous' and aff(cm) == ['admin', 'agentA', 'audit', 'chef', 'respB']
assert all(c.inscription_auto is True for c in camps.values())
ok(f'parcours métier lancé : {len(camps)} campagnes ; le budget-programme ne vise que l’encadrement, les marchés publics tout le monde')

# ---------------------------------------------------------------- inscription automatique
nouveau = ajouter(M.User(username='nouveau', email='n@x', role='utilisateur', client_id=cl.id, is_active=True, direction_id=dA.id))
ancienne = ajouter(M.CampagneFormationConformite(client_id=cl.id, module_id=cm.module_id, titre='Ancienne', cible={'type': 'tous', 'valeurs': []},
                                                  statut='active', inscription_auto=None))
with app.app_context():
    res = lot2.relancer_automatiquement()
assert 'nouveau' in aff(cm) and 'nouveau' not in aff(cb), (aff(cm), aff(cb))
assert aff(ancienne) == [], 'une campagne sans inscription automatique ne bouge pas'
assert res['inscrits'] >= 1
assert M.Notification.query.filter_by(destinataire_id=nouveau.id).count() >= 1
ok(f'inscription automatique : le nouvel agent est ajouté et prévenu ({res["inscrits"]} inscriptions), pas aux modules de l’encadrement')

# ---------------------------------------------------------------- former depuis une non-conformité / un incident
plan = ajouter(M.PlanQualiteFonction(reference='PAQ-1', titre='Plan A', direction_id=dA.id, client_id=cl.id, created_by=admin.id))
nc = ajouter(M.NonConformite(reference='NC-1', plan_qualite_id=plan.id, titre='Réclamations non traitées', description='x',
                             cause_racine='Procédure non diffusée', client_id=cl.id, created_by=admin.id))
o = lot3.origine(cl.id, 'non_conformite', nc.id)
assert o and o['directions'] == [dA.id] and o['reference'] == 'NC-1'
assert lot3.origine(cl.id + 99, 'non_conformite', nc.id) is None and lot3.lire_origine('inconnu:1', cl.id) is None
pre = lot3.preremplissage(o, [dA, dB])
assert pre.get('cible_type') == 'directions' and pre.getlist('cible_directions') == [str(dA.id)] and 'NC-1' in pre.get('titre')
carto = ajouter(M.Cartographie(nom='C', direction_id=dB.id, client_id=cl.id))
risque = ajouter(M.Risque(reference='R1', intitule='r', cartographie_id=carto.id, client_id=cl.id))
inc = ajouter(M.Incident(reference='INC-1', titre='Panne', description='d', risque_id=risque.id, client_id=cl.id))
assert lot3.origine(cl.id, 'incident', inc.id)['directions'] == [dB.id]
mod_reclam = mods['qu_reclamations']
with app.test_request_context('/formation-conformite/campagne/nouvelle', method='POST',
                              data={'module_id': str(mod_reclam.id), 'cible_type': 'directions', 'cible_directions': [str(dA.id)],
                                    'origine': f'non_conformite:{nc.id}', 'titre': pre.get('titre'), 'relances_auto': '1'}):
    session['_uid'] = admin.id
    r = fc.campagne_form()
assert r.status_code == 302
cn = M.CampagneFormationConformite.query.filter_by(origine_type='non_conformite', origine_id=nc.id).first()
assert cn is not None and cn.inscription_auto is False and sorted(aff(cn)) == ['admin', 'agentA', 'chef', 'nouveau']
with app.test_request_context('/'):
    session['_uid'] = admin.id
    fs = lot3.formation_suite('non_conformite', nc)
    assert fs and len(fs['campagnes']) == 1 and 'origine=non_conformite' in fs['url']
    session['_uid'] = agentA.id
    assert lot3.formation_suite('non_conformite', nc) is None, 'un agent ne voit pas le bouton'
ok('former depuis une non-conformité : direction préremplie, campagne reliée, rappelée sur la fiche ; incident → direction de la cartographie')

# origine d'une autre organisation refusée à l'enregistrement
autre = ajouter(M.Client(nom='Autre', reference='T02', is_active=True))
nc2 = ajouter(M.NonConformite(reference='NC-X', plan_qualite_id=plan.id, titre='x', description='x', client_id=autre.id, created_by=admin.id))
with app.test_request_context('/formation-conformite/campagne/nouvelle', method='POST',
                              data={'module_id': str(mod_reclam.id), 'cible_type': 'tous', 'origine': f'non_conformite:{nc2.id}'}):
    session['_uid'] = admin.id
    fc.campagne_form()
derniere = sorted(M.CampagneFormationConformite.query.filter_by(client_id=cl.id).all(), key=lambda c: c.id)[-1]
assert derniere.origine_type is None
ok('une origine d’une autre organisation est ignorée')

# ---------------------------------------------------------------- formulaires : public visé enregistré
with app.test_request_context('/formation-conformite/module/nouveau', method='POST',
                              data={'titre': 'Module maison', 'contenu': '## A\ntexte', 'publics': ['agents', 'controle'], 'action': 'enregistrer'}):
    session['_uid'] = admin.id
    r = fc.module_form()
assert r.status_code == 302
mm = sorted(M.ModuleFormationConformite.query.filter_by(client_id=cl.id).all(), key=lambda x: x.id)[-1]
assert mm.titre == 'Module maison' and mm.publics == 'agents,controle'
b0 = M.ModuleBibliothequeFormation.query.filter_by(code='qu_reclamations').first()
with app.test_request_context(f'/formation-conformite/bibliotheque-egalyx/module/{b0.id}', method='POST',
                              data={'titre': b0.titre, 'resume': b0.resume, 'contenu': b0.contenu, 'categorie': 'qualite', 'duree_minutes': '12',
                                    'score_min': '80', 'parcours': 'qualite', 'ordre': '2', 'profil': 'tous', 'publics': ['encadrement'],
                                    'questions_json': __import__('json').dumps(b0.questions), 'action': 'enregistrer'}):
    session['_uid'] = sa.id
    r = lot2.bib_form(bid=b0.id)
assert r.status_code == 302 and b0.publics == 'encadrement' and b0.updated_by == sa.id
ok('formulaires : public visé enregistré sur un module client et sur la bibliothèque (super admin)')
print('FIN')
