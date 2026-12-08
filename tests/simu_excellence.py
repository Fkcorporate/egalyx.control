"""Modules « excellence » (sur activation du super admin) sur le faux ORM strict (champs du vrai models.py).
Lancé par tests/test_excellence.py dans un processus à part. Affiche « OK <étape> » ; finit par FIN."""
import base64
import contextlib
import io
import os
import sys
import types
import zipfile
from datetime import date, datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faux_models_stricts as F  # noqa: E402

M = F.installer()
# SQLAlchemy et Flask-WTF ne sont pas installables ici : doubles minimaux (seulement ce que le code appelle)
sa = types.ModuleType('sqlalchemy')
sa.event = types.SimpleNamespace(listen=lambda *a, **k: None)
sys.modules.setdefault('sqlalchemy', sa)
wtf = types.ModuleType('flask_wtf')
wtf_csrf = types.ModuleType('flask_wtf.csrf')
wtf_csrf.generate_csrf = lambda: 'jeton-essai'
sys.modules.setdefault('flask_wtf', wtf)
sys.modules.setdefault('flask_wtf.csrf', wtf_csrf)

from flask import Flask, session  # noqa: E402
from werkzeug.exceptions import HTTPException  # noqa: E402

app = Flask('essai', template_folder=os.path.join(F.RACINE, 'templates'))
app.secret_key = 'x'
app.config['TESTING'] = True
app.add_url_rule('/', 'dashboard', lambda: '')
app.add_url_rule('/login', 'login', lambda: '')
from egalyx import modules_client as mc  # noqa: E402
from egalyx import excellence as ex  # noqa: E402
from egalyx.excellence import (assurance, chiffrage, diagnostic, diagnostic_public, messagerie, objectifs,  # noqa: E402
                               portail_tiers, rapports, terrain)
import egalyx.bibliotheque as biblio  # noqa: E402

for mod in (chiffrage, objectifs, diagnostic, assurance, rapports, terrain, portail_tiers, messagerie):
    app.register_blueprint(mod.bp)
app.register_blueprint(portail_tiers.bp_public)
app.register_blueprint(diagnostic_public.bp_public)
app.register_blueprint(diagnostic_public.bp_admin)
app.register_blueprint(mc.bp)
db = M.db
RENDUS = []


def faux_rendu(gabarit, **ctx):
    RENDUS.append((gabarit, ctx))
    return f'<rendu {gabarit}>'


for mod in (chiffrage, objectifs, diagnostic, diagnostic_public, assurance, rapports, terrain, portail_tiers, messagerie):
    mod.render_template = faux_rendu
terrain.Response = lambda corps, **k: types.SimpleNamespace(status_code=200, headers={}, corps=corps)


def _prochaine_reference(cid, prefixe, deja=None):     # faux ORM sans with_entities : même règle que l'original
    deja = deja if deja is not None else set()
    existantes = {r.reference for r in M.Risque.query.filter_by(client_id=cid).all()} | deja
    n = 1
    while f'R-{prefixe}-{n:03d}' in existantes:
        n += 1
    return f'R-{prefixe}-{n:03d}'


biblio.prochaine_reference = _prochaine_reference


def ok(msg):
    print('OK', msg, flush=True)


def ajouter(o):
    db.session.add(o)
    return o


def code_http(fonction, *a, **k):
    try:
        r = fonction(*a, **k)
        if isinstance(r, tuple):
            return r[1], r[0]
        return getattr(r, 'status_code', 200), r
    except HTTPException as e:
        return e.code, None


def dernier_rendu():
    return RENDUS[-1]


def appel(uid, url, vue, *a, method='GET', **k):
    with app.test_request_context(url, method=method, **k):
        if uid is not None:
            session['_uid'] = uid
        return code_http(vue, *a)


cl = ajouter(M.Client(nom='Sahel Finance', reference='T01', is_active=True))
autre = ajouter(M.Client(nom='Autre', reference='T02', is_active=True))
sa_ = ajouter(M.User(username='sa', email='sa@x', role='super_admin', is_active=True))
admin = ajouter(M.User(username='admin', email='a@x', role='admin', client_id=cl.id, is_active=True, is_client_admin=True))
lecteur = ajouter(M.User(username='lecteur', email='l@x', role='utilisateur', client_id=cl.id, is_active=True,
                         permissions={'can_view_chiffrage': True, 'can_use_releves_terrain': True}))
agent = ajouter(M.User(username='agent', email='g@x', role='utilisateur', client_id=cl.id, is_active=True, permissions={}))
admin2 = ajouter(M.User(username='admin2', email='b@x', role='admin', client_id=autre.id, is_active=True, is_client_admin=True))
carto0 = ajouter(M.Cartographie(nom='Cartographie existante', client_id=cl.id))
R = []
for i, (intitule, cat, score) in enumerate([("Fraude au faux fournisseur", 'Fraude', 16), ("Rançongiciel", "Systèmes d'information", 15),
                                            ("Erreur de virement", 'Opérationnel', 6), ("Non-conformité LBC/FT", 'Conformité', 12)]):
    R.append(ajouter(M.Risque(reference=f'R-{i + 1:03d}', intitule=intitule, categorie=cat, client_id=cl.id, statut='actif',
                              cartographie_id=carto0.id, score_risque=score, is_archived=False)))
r_autre = ajouter(M.Risque(reference='R-X', intitule='Autre org', categorie='Fraude', client_id=autre.id, statut='actif', score_risque=20))

VUES = [(chiffrage.accueil, '/risques/chiffrage/'), (objectifs.liste, '/pilotage/objectifs/'), (diagnostic.questionnaire, '/risques/diagnostic-express/'),
        (assurance.carte, '/audit/assurance-combinee/'), (rapports.liste, '/pilotage/rapports-reglementaires/'), (terrain.liste, '/terrain/'),
        (portail_tiers.liste, '/conformite/portail-tiers/'), (messagerie.reglages, '/integrations/messagerie/')]

# ---------------------------------------------------------------- fermés par défaut
for v, url in VUES:
    assert appel(admin.id, url, v)[0] == 404, url
with app.test_request_context('/'):
    session['_uid'] = admin.id
    assert not any(ex.visible(c) for c in ex.CODES)
ok('les 8 modules sont fermés par défaut : pages introuvables et menus absents, même pour l’administrateur')

ouverts = [c for c in mc.MODULES if c not in mc.SUR_ACTIVATION] + list(ex.CODES)
with app.test_request_context(f'/super-admin/client/{cl.id}/modules', method='POST', data={'modules': ouverts}):
    session['_uid'] = sa_.id
    mc.page(cl.id)
assert all(ex.module_actif(cl.id, c) for c in ex.CODES) and not any(ex.module_actif(autre.id, c) for c in ex.CODES)
assert admin.permissions.get('can_manage_chiffrage') and admin.permissions.get('can_manage_portail_tiers')
for v, url in VUES:
    assert appel(admin.id, url, v)[0] == 200, url
    assert appel(admin2.id, url, v)[0] == 404, url
    assert appel(agent.id, url, v)[0] == 403, url
ok('super admin : modules attribués à une seule organisation ; administrateurs servis, agent refusé, autre organisation : 404')

# ---------------------------------------------------------------- chiffrage
res = chiffrage.simuler([{'id': 1, 'intitule': 'a', 'frequence': 1.2, 'median': 18e6, 'extreme': 60e6},
                         {'id': 2, 'intitule': 'b', 'frequence': 0.15, 'median': 220e6, 'extreme': 500e6}], appetence=250e6)
res2 = chiffrage.simuler([{'id': 1, 'intitule': 'a', 'frequence': 1.2, 'median': 18e6, 'extreme': 60e6},
                          {'id': 2, 'intitule': 'b', 'frequence': 0.15, 'median': 220e6, 'extreme': 500e6}], appetence=250e6)
assert res['moyenne'] == res2['moyenne'] and res['p95'] < res['p99'] and 0 < res['p_depasse'] < 1
attendu = 1.2 * 18e6 * 2.718281828 ** (chiffrage.sigma(18e6, 60e6) ** 2 / 2) + 0.15 * 220e6 * 2.718281828 ** (chiffrage.sigma(220e6, 500e6) ** 2 / 2)
assert abs(res['moyenne'] / attendu - 1) < 0.08, (res['moyenne'], attendu)
assert chiffrage.simuler([{'id': 1, 'frequence': 0, 'median': 5}]) is None
ok(f"moteur : déterministe, perte moyenne conforme à la théorie ({res['moyenne'] / 1e6:.1f} M contre {attendu / 1e6:.1f} M)")

donnees = {f'f_{R[0].id}': '1,2', f'm_{R[0].id}': '18 000 000', f'x_{R[0].id}': '60000000',
           f'f_{R[1].id}': '0,15', f'm_{R[1].id}': '220000000', f'x_{R[1].id}': '500000000', 'appetence': '250 000 000'}
assert appel(lecteur.id, '/risques/chiffrage/saisie', chiffrage.saisie, method='POST', data=donnees)[0] == 403
assert appel(admin.id, '/risques/chiffrage/saisie', chiffrage.saisie, method='POST', data=donnees)[0] == 302
qs = M.QuantificationRisque.query.filter_by(client_id=cl.id).all()
assert len(qs) == 2 and qs[0].frequence_an == 1.2 and qs[0].montant_median == 18e6
assert ex.preferences(cl.id, 'chiffrage')['appetence'] == 250e6
assert R[0].score_risque == 16 and R[0].intitule == "Fraude au faux fournisseur", 'la fiche risque n’est pas modifiée'
assert appel(lecteur.id, '/risques/chiffrage/', chiffrage.accueil)[0] == 200
g, ctx = dernier_rendu()
assert g == 'egalyx/exc_chiffrage.html' and ctx['res'] and len(ctx['params']) == 2 and not ctx['gerer'] and 'svg' in str(ctx['svg'])
assert appel(admin.id, f'/risques/chiffrage/?risque={R[0].id}&frequence=0,3&cout=4000000', chiffrage.accueil)[0] == 200
e = dernier_rendu()[1]['et_si']
assert e and e['delta_moyenne'] < -5 and e['cout'] == 4e6
# effacer un risque le retire du chiffrage
donnees2 = dict(donnees, **{f'f_{R[1].id}': '', f'm_{R[1].id}': '', f'x_{R[1].id}': ''})
appel(admin.id, '/risques/chiffrage/saisie', chiffrage.saisie, method='POST', data=donnees2)
assert len(M.QuantificationRisque.query.filter_by(client_id=cl.id).all()) == 1
appel(admin.id, '/risques/chiffrage/saisie', chiffrage.saisie, method='POST', data=donnees)
ok('chiffrage : saisie (virgules, espaces), appétence, simulation, « et si », lecture seule respectée, fiche risque intacte')

# ---------------------------------------------------------------- objectifs
assert appel(admin.id, '/pilotage/objectifs/nouveau', objectifs.formulaire, method='POST',
             data={'intitule': 'Croître de 15 % l’encours PME', 'axe': 'Croissance', 'avancement': '72', 'echeance': '2027-12-31',
                   'risques': [str(R[0].id), str(R[2].id), str(r_autre.id)], 'responsable_id': str(admin.id)})[0] == 302
o = M.ObjectifStrategique.query.filter_by(client_id=cl.id).first()
assert o.risques_ids == [R[0].id, R[2].id] and o.avancement == 72 and o.echeance == date(2027, 12, 31), 'risque d’une autre organisation ignoré'
assert appel(admin.id, '/pilotage/objectifs/', objectifs.liste)[0] == 200
c = dernier_rendu()[1]['cartes'][0]
assert c['niveau'] == 'forte' and c['risques'][0].id == R[0].id
assert appel(admin2.id, f'/pilotage/objectifs/{o.id}/modifier', objectifs.formulaire, o.id)[0] == 404
ok('objectifs : création, risques reliés (ceux de l’organisation seulement), exposition calculée')

# ---------------------------------------------------------------- assurance combinée
auj = date.today()
ajouter(M.DispositifMaitrise(reference='DM-1', nom='Contre-appel RIB', risque_id=R[0].id, client_id=cl.id, statut='actif',
                             date_derniere_verification=auj - timedelta(days=30), is_archived=False))
ajouter(M.EvaluationRisque(risque_id=R[0].id, client_id=cl.id, created_at=datetime.now() - timedelta(days=20)))
ajouter(M.EvaluationRisque(risque_id=R[2].id, client_id=cl.id, created_at=datetime.now() - timedelta(days=20)))
a1 = ajouter(M.Audit(reference='AUD-1', titre='Achats', client_id=cl.id, statut='termine', date_fin_reelle=auj - timedelta(days=100), is_archived=False))
ajouter(M.AuditRisque(audit_id=a1.id, risque_id=R[0].id))
lignes = {l['famille']: l for l in assurance.calculer(cl.id)}
assert lignes['Fraude']['niveaux'] == {'n1': 'fort', 'n2': 'aucun', 'risques': 'fort', 'audit': 'fort'} and lignes['Fraude']['diagnostic'] == 'equilibre'
assert lignes["Systèmes d'information"]['diagnostic'] == 'trou'
assert assurance.diagnostic({'n1': 'fort', 'n2': 'fort', 'risques': 'fort', 'audit': 'aucun'}, 6) == 'chevauchement'
assert 'Autre org' not in str(lignes)
ok('assurance combinée : niveaux calculés depuis dispositifs, évaluations et missions ; trou et chevauchement repérés')

# ---------------------------------------------------------------- rapports réglementaires
ajouter(M.Incident(reference='INC-1', titre='Virement frauduleux', client_id=cl.id, gravite='critique',
                   date_occurrence=datetime(2026, 3, 1), impact_financier_reel=18_500_000))
ajouter(M.RecommandationExterne(client_id=cl.id, source='regulateur', titre='Renforcer le KYC', statut='ouverte',
                                date_echeance=auj - timedelta(days=5)))
f = rapports.faits(cl.id, 2026)
assert f['nb_risques'] == 4 and f['nb_majeurs'] == 2 and f['nb_incidents'] == 1 and f['pertes'] == 18_500_000 and f['nb_ext_retard'] == 1
assert appel(lecteur.id, '/pilotage/rapports-reglementaires/nouveau', rapports.nouveau, method='POST', data={'modele': 'umoa', 'exercice': '2026'})[0] == 403
assert appel(admin.id, '/pilotage/rapports-reglementaires/nouveau', rapports.nouveau, method='POST', data={'modele': 'umoa', 'exercice': '2026'})[0] == 302
rr = M.RapportReglementaire.query.filter_by(client_id=cl.id).first()
assert '18' in rr.sections['risque_operationnel'] and 'À compléter' in rr.sections['conformite'] and len(rr.sections) == 8
assert appel(admin.id, f'/pilotage/rapports-reglementaires/{rr.id}', rapports.edition, rr.id, method='POST',
             data={'texte_conformite': '12 déclarations de soupçon transmises à la CENTIF.', 'action': 'enregistrer'})[0] == 302
assert rr.sections['conformite'].startswith('12 déclarations')
assert appel(admin.id, f'/pilotage/rapports-reglementaires/{rr.id}', rapports.edition, rr.id, method='POST', data={'action': 'valider'})[0] == 302
assert rr.statut == 'valide' and rr.valide_par_id == admin.id
appel(admin.id, f'/pilotage/rapports-reglementaires/{rr.id}', rapports.edition, rr.id, method='POST', data={'texte_conformite': 'X', 'action': 'enregistrer'})
assert rr.sections['conformite'].startswith('12 déclarations'), 'rapport validé : verrouillé'
b = rapports.document_word(rr, rapports._sections(rr), 'Sahel Finance')
assert zipfile.ZipFile(b).namelist() and b'12 d' in zipfile.ZipFile(b).read('word/document.xml')
assert appel(admin2.id, f'/pilotage/rapports-reglementaires/{rr.id}', rapports.edition, rr.id)[0] == 404
ok('rapports : pré-remplissage chiffré, sections à compléter signalées, modification, validation verrouillée, export Word')

# ---------------------------------------------------------------- diagnostic express
rep = {'pays': 'ci', 'secteur': 'industrie_commerce', 'effectif': '10-49', 'chiffre_affaires': 'petit', 'especes': 'beaucoup',
       'validation': 'une', 'contre_appel': 'non', 'devises': 'non', 'clients_publics': 'oui', 'impayes': 'souvent',
       'dependance': 'oui', 'fournisseur_unique': 'oui', 'marches_publics': 'oui', 'stocks': 'oui', 'sauvegardes': 'non',
       'securite_it': 'non', 'donnees_perso': 'oui', 'personne_cle': 'oui', 'procedures': 'non', 'physique': 'oui',
       'vehicules': 'oui', 'reputation': 'non', 'comptable': 'oui', 'echeances': 'non', 'assurances': 'partiel',
       'litiges': 'non', 'assujetti': 'non'}
assert set(rep) == {q[0] for q in diagnostic.QUESTIONS}
prop = diagnostic.proposer(rep)
assert prop == diagnostic.proposer(rep) and prop[0]['score'] >= prop[-1]['score']
intit = [p['intitule'] for p in prop]
assert 'Retards de paiement des clients publics' in intit and len(intit) == len(set(i.lower() for i in intit)), 'aucun doublon'
prop2 = diagnostic.proposer(dict(rep, validation='deux', contre_appel='oui'))
s1 = next(p['score'] for p in prop if p['cle'] == ('transverse', 1))
s2 = next(p['score'] for p in prop2 if p['cle'] == ('transverse', 1))
assert s2 < s1, 'double validation et contre-appel réduisent la fraude aux paiements'
assert appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire, method='POST', data=dict(rep, especes=''))[0] == 200
assert dernier_rendu()[1]['manquantes'] == ['especes']
nb_avant = len(M.Risque.query.filter_by(cartographie_id=carto0.id).all())
assert appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire, method='POST', data=rep)[0] == 200
assert dernier_rendu()[0] == 'egalyx/exc_diagnostic_apercu.html' and not M.Cartographie.query.filter_by(client_id=cl.id).all()[1:]
assert appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire, method='POST', data=dict(rep, etape='creer'))[0] == 302
cartos = M.Cartographie.query.filter_by(client_id=cl.id).all()
nouvelle = [c for c in cartos if c.id != carto0.id][0]
rs = M.Risque.query.filter_by(cartographie_id=nouvelle.id).all()
assert len(rs) == len(prop) and all(r.client_id == cl.id for r in rs)
assert len(M.Risque.query.filter_by(cartographie_id=carto0.id).all()) == nb_avant, 'cartographie existante intacte'
disp = [d for d in M.DispositifMaitrise.query.filter_by(client_id=cl.id).all() if d.risque_id in {r.id for r in rs}]
assert len(disp) >= len(rs)
plans = [p for p in M.PlanAction.query.filter_by(client_id=cl.id).all() if (p.reference or '').startswith(f'PA-DX{nouvelle.id}-')]
kris = [k for k in M.KRI.query.filter_by(client_id=cl.id).all() if k.risque_id in {r.id for r in rs}]
assert len(plans) == 5 and 3 <= len(kris) <= 6
refs = [r.reference for r in M.Risque.query.filter_by(client_id=cl.id).all()]
assert len(refs) == len(set(refs)), 'références uniques'
assert appel(admin.id, f'/risques/diagnostic-express/synthese/{nouvelle.id}', diagnostic.synthese, nouvelle.id)[0] == 200
assert appel(admin2.id, f'/risques/diagnostic-express/synthese/{nouvelle.id}', diagnostic.synthese, nouvelle.id)[0] == 404
# deuxième passage : nouvelles références, aucun conflit
appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire, method='POST', data=dict(rep, etape='creer'))
refs = [r.reference for r in M.Risque.query.filter_by(client_id=cl.id).all()]
plans = [p.reference for p in M.PlanAction.query.filter_by(client_id=cl.id).all()]
assert len(refs) == len(set(refs)) and len(plans) == len(set(plans))
# lancé par le super admin qui consulte l'organisation : il n'est pas désigné responsable des actions ni des KRI
with app.test_request_context(f'/risques/diagnostic-express/?client_id={cl.id}', method='POST', data=dict(rep, etape='creer')):
    session['_uid'] = sa_.id
    assert code_http(diagnostic.questionnaire)[0] == 302
derniere = max(M.Cartographie.query.filter_by(client_id=cl.id).all(), key=lambda c: c.id)
pas = [p for p in M.PlanAction.query.filter_by(client_id=cl.id).all() if (p.reference or '').startswith(f'PA-DX{derniere.id}-')]
assert len(pas) == 5 and all(p.responsable_id is None for p in pas)
ok('diagnostic lancé par le super admin : actions sans responsable extérieur à l’organisation')
ok(f'diagnostic express : {len(rs)} risques, {len(disp)} contrôles, 5 actions, {len(kris)} KRI dans une NOUVELLE cartographie ; existante intacte')

# ---- V2 : pays, taille, chiffre d'affaires, nouveaux risques, responsables, KRI, brouillon, comparaison, compatibilité
intit = {p['intitule']: p for p in prop}
for i in ('Impayés et retards de paiement des clients', 'Dépendance à un fournisseur clé', 'Redressement fiscal ou social et pénalités',
          'Sinistre non ou mal assuré', 'Accidents et mauvais usage des véhicules'):
    assert i in intit, i
assert 'Pertes de change' not in intit and 'Manquement aux obligations de lutte contre le blanchiment' not in intit
assert '2013-450' in intit['Fuite de données personnelles']['referentiel'], 'texte ivoirien cité'
assert 'RGPD' in next(p for p in diagnostic.proposer(dict(rep, pays='france')) if p['intitule'] == 'Fuite de données personnelles')['referentiel']
lbc = next(p for p in diagnostic.proposer(dict(rep, assujetti='oui', pays='cemac')) if p['cle'] == ('pme', 'lbc'))
assert 'CEMAC' in lbc['referentiel'] and lbc['responsable'] == 'Responsable conformité ou juridique'
s_petit = intit['Impayés et retards de paiement des clients']['impact']
s_grand = next(p for p in diagnostic.proposer(dict(rep, chiffre_affaires='grand')) if p['cle'] == ('pme', 'impayes'))['impact']
assert s_petit == s_grand + 1, "petite structure : impact financier relevé"
f_petit = next(p for p in prop if p['cle'] == ('transverse', 0))['probabilite']
f_grand = next(p for p in diagnostic.proposer(dict(rep, effectif='250+')) if p['cle'] == ('transverse', 0))['probabilite']
assert f_grand >= f_petit and len(diagnostic.proposer(dict(rep, effectif='250+'))) >= len(prop), 'grande structure : plus de risques du secteur'
assert all(p['responsable'] and p['action'] for p in prop)
assert any(p['kri'] and p['cle'][0] not in ('transverse', 'pme') for p in prop), 'KRI aussi pour les risques du secteur'
ancien = {'secteur': 'transverse', 'effectif': '1-9', 'especes': 'un_peu', 'validation': 'deux', 'contre_appel': 'oui',
          'sauvegardes': 'oui', 'procedures': 'oui', 'comptable': 'oui'}
assert diagnostic.proposer(ancien), 'réponses de la première version toujours lisibles'
assert all(p['intitule'] for p in diagnostic.proposer({})), 'aucune réponse : pas de plantage'
assert all(len(q) == 5 and q[4] for q in diagnostic.QUESTIONS) and len(diagnostic.QUESTIONS) == 27
# brouillon : réponses partielles enregistrées puis reprises
assert appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire, method='POST',
             data={'pays': 'ci', 'secteur': 'banque', 'etape': 'brouillon'})[0] == 302
assert appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire)[0] == 200
assert dernier_rendu()[1]['rep'] == {'pays': 'ci', 'secteur': 'banque'} and dernier_rendu()[1]['brouillon']
_c = appel(admin2.id, '/risques/diagnostic-express/', diagnostic.questionnaire)[0]
assert _c == 404 or (_c == 200 and dernier_rendu()[1]['rep'] == {}), 'brouillon cloisonné'
assert appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire, method='POST', data=dict(rep, etape='creer'))[0] == 302
assert appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire)[0] == 200 and not dernier_rendu()[1]['brouillon'], 'brouillon effacé après création'
assert appel(admin.id, '/risques/diagnostic-express/?depuis=1&reprendre=0', diagnostic.questionnaire)[0] == 200 and dernier_rendu()[1]['rep'] == rep
# responsables : désignés depuis la synthèse, appliqués aux actions, contrôles et KRI du risque ; utilisateur d'une autre organisation refusé
c3 = max(M.Cartographie.query.filter_by(client_id=cl.id).all(), key=lambda c: c.id)
rs3 = M.Risque.query.filter_by(cartographie_id=c3.id).all()
cible = next(r for r in rs3 if r.intitule == 'Impayés et retards de paiement des clients')
autre_r = rs3[0] if rs3[0] is not cible else rs3[1]
assert appel(admin.id, f'/risques/diagnostic-express/synthese/{c3.id}', diagnostic.synthese, c3.id, method='POST',
             data={f'resp_{cible.id}': str(lecteur.id), f'resp_{autre_r.id}': str(admin2.id)})[0] == 302
assert cible.metadonnees['responsable_id'] == lecteur.id and cible.metadonnees['source'] == 'diagnostic_express'
assert (autre_r.metadonnees or {}).get('responsable_id') is None, 'utilisateur d’une autre organisation refusé'
assert all(d.responsable_id == lecteur.id for d in M.DispositifMaitrise.query.filter_by(risque_id=cible.id).all())
assert all(k.responsable_mesure_id == lecteur.id for k in M.KRI.query.filter_by(risque_id=cible.id).all())
assert M.KRI.query.filter_by(risque_id=cible.id).all(), 'KRI des impayés créé'
# comparaison avec le diagnostic précédent : on termine une action, on améliore les réponses
p_prec = [p for p in M.PlanAction.query.filter_by(client_id=cl.id).all() if (p.reference or '').startswith(f'PA-DX{c3.id}-')]
p_prec[0].statut = 'termine'
mieux = dict(rep, validation='deux', contre_appel='oui', sauvegardes='oui', securite_it='oui', impayes='rarement', echeances='oui')
appel(admin.id, '/risques/diagnostic-express/', diagnostic.questionnaire, method='POST', data=dict(mieux, etape='creer'))
c4 = max(M.Cartographie.query.filter_by(client_id=cl.id).all(), key=lambda c: c.id)
assert appel(admin.id, f'/risques/diagnostic-express/synthese/{c4.id}', diagnostic.synthese, c4.id)[0] == 200
comp = dernier_rendu()[1]['comp']
assert comp and comp['moyenne_apres'] < comp['moyenne_avant'] and comp['plans_termines'] == 1 and comp['plans'] == 5
assert any(o['intitule'] == 'Impayés et retards de paiement des clients' for o in comp['disparus'])
assert any(o['cle'] == ('transverse', 1) for o, _ in comp['baisses'])
assert appel(admin.id, f'/risques/diagnostic-express/synthese/{c3.id}', diagnostic.synthese, c3.id)[0] == 200
assert dernier_rendu()[1]['lignes'] and any(l['responsable_id'] == lecteur.id for l in dernier_rendu()[1]['lignes'])
ok('diagnostic V2 : pays et textes, taille et CA dans les cotations, 11 nouvelles questions, responsables, KRI, brouillon, comparaison')

# ---- diagnostic gratuit du site (lead), piloté par le super admin
pub = {'nom': 'Awa Koné', 'societe': 'Koné Distribution', 'email': 'awa@kone.ci', 'telephone': '+225 07 00 00 00', 'accord': '1'}
assert not diagnostic_public.actif()
assert appel(None, '/diagnostic-gratuit/', diagnostic_public.formulaire)[0] == 404, 'fermé par défaut'
assert appel(admin.id, '/super-admin/diagnostic-gratuit/', diagnostic_public.tableau)[0] == 404, 'réservé au super admin'
assert appel(sa_.id, '/super-admin/diagnostic-gratuit/', diagnostic_public.tableau, method='POST',
             data={'actif': '1', 'destinataire': 'commercial@egalyx.com'})[0] == 302
assert diagnostic_public.actif() and diagnostic_public.reglages()['destinataire'] == 'commercial@egalyx.com'
assert appel(None, '/diagnostic-gratuit/', diagnostic_public.formulaire)[0] == 200
assert appel(None, '/diagnostic-gratuit/', diagnostic_public.formulaire, method='POST', data=dict(rep, **dict(pub, accord='')))[0] == 200
assert dernier_rendu()[0] == 'egalyx/exc_diagnostic_public.html' and dernier_rendu()[1]['contact']['email'] == 'awa@kone.ci'
nb_notif = len(M.Notification.query.all())
assert appel(None, '/diagnostic-gratuit/', diagnostic_public.formulaire, method='POST', data=dict(rep, site_web='x', **pub))[0] == 200
assert not [d for d in M.DemandeContact.query.all() if d.reference.startswith('DIAG-')], 'robot : rien enregistré'
ENVOIS = []
import egalyx.courriel as courriel_mod  # noqa: E402
courriel_mod.envoyer = lambda dest, sujet, texte, **k: ENVOIS.append((list(dest), sujet, texte)) or True
assert appel(None, '/diagnostic-gratuit/', diagnostic_public.formulaire, method='POST', data=dict(rep, **pub))[0] == 200
assert dernier_rendu()[0] == 'egalyx/exc_diagnostic_public_resultat.html' and dernier_rendu()[1]['prop']
leads = [d for d in M.DemandeContact.query.all() if d.reference.startswith('DIAG-')]
assert len(leads) == 1 and leads[0].email == 'awa@kone.ci' and diagnostic_public.reponses_de(leads[0]) == rep
assert len(M.Notification.query.all()) == nb_notif + 1 and M.Notification.query.all()[-1].destinataire_id == sa_.id
assert [e[0] for e in ENVOIS] == [['commercial@egalyx.com'], ['awa@kone.ci']] and 'VOS RISQUES PRIORITAIRES' in ENVOIS[1][2]
assert not M.Cartographie.query.filter_by(client_id=None).all(), 'rien créé dans un espace client'
for _ in range(4):
    appel(None, '/diagnostic-gratuit/', diagnostic_public.formulaire, method='POST', data=dict(rep, **pub))
assert appel(None, '/diagnostic-gratuit/', diagnostic_public.formulaire, method='POST', data=dict(rep, **pub))[0] == 429, 'limite par heure'
assert appel(sa_.id, '/super-admin/diagnostic-gratuit/', diagnostic_public.tableau)[0] == 200
ctx = dernier_rendu()[1]
assert ctx['kpi']['total'] == 5 and ctx['lignes'][0]['prioritaires'] >= 1 and ctx['lignes'][0]['pays'] == "Côte d'Ivoire"
code, r = appel(sa_.id, '/super-admin/diagnostic-gratuit/?format=csv', diagnostic_public.tableau)
assert code == 200 and 'Koné Distribution' in r.get_data(as_text=True)
assert appel(sa_.id, f'/super-admin/diagnostic-gratuit/{leads[0].id}', diagnostic_public.detail, leads[0].id, method='POST',
             data={'traite': '1', 'notes': 'Rappelée, démo le 15'})[0] == 302
assert leads[0].traite and leads[0].traite_par == sa_.id and leads[0].notes == 'Rappelée, démo le 15'
assert appel(sa_.id, f'/super-admin/diagnostic-gratuit/{leads[0].id}', diagnostic_public.detail, leads[0].id)[0] == 200
assert len(dernier_rendu()[1]['reponses']) == 27
appel(sa_.id, '/super-admin/diagnostic-gratuit/', diagnostic_public.tableau, method='POST', data={'destinataire': ''})
assert not diagnostic_public.actif() and appel(None, '/diagnostic-gratuit/', diagnostic_public.formulaire)[0] == 404
ok('diagnostic gratuit : fermé par défaut, ouvert par le super admin, anti-robot, limite par IP, synthèse envoyée, super admin prévenu, suivi des demandes')

# ---------------------------------------------------------------- messagerie Teams / Slack
assert messagerie.url_autorisee('https://prod-12.westeurope.logic.azure.com:443/workflows/abc/triggers/manual/paths/invoke?sig=x')
assert messagerie.url_autorisee('https://acme.webhook.office.com/webhookb2/abc')
assert messagerie.url_autorisee('https://hooks.slack.com/services/T/B/X')
for mauvais in ('http://hooks.slack.com/x', 'https://evil.com/hooks.slack.com/', 'https://hooks.slack.com.evil.com/x',
                'https://169.254.169.254/latest', 'https://webhook.office.com.attaquant.net/x'):
    assert not messagerie.url_autorisee(mauvais), mauvais
assert appel(admin.id, '/integrations/messagerie/', messagerie.reglages, method='POST', data={'url': 'https://evil.com/x', 'actif': '1'})[0] == 302
assert not ex.preferences(cl.id, 'messagerie_equipe').get('actif')
assert appel(admin.id, '/integrations/messagerie/', messagerie.reglages, method='POST',
             data={'url': 'https://hooks.slack.com/services/T/B/X', 'type': 'slack', 'actif': '1', 'ev_kri': '1', 'ev_signalement': '1'})[0] == 302
reg = ex.preferences(cl.id, 'messagerie_equipe')
assert reg['actif'] and reg['evenements'] == ['kri', 'signalement']
POSTES = []
messagerie.poster = lambda url, d, poster_=None: POSTES.append((url, d)) or True


class _Fil:
    def __init__(self, target=None, daemon=None):
        self.t = target

    def start(self):
        self.t()


messagerie.threading = types.SimpleNamespace(Thread=_Fil)
n1 = ajouter(M.Notification(type_notification='kri_alerte', titre='KRI en alerte', message='RIB non contre-appelés : 6', destinataire_id=admin.id, client_id=cl.id))
n2 = ajouter(M.Notification(type_notification='kri_alerte', titre='KRI en alerte', message='RIB non contre-appelés : 6', destinataire_id=lecteur.id, client_id=cl.id))
n3 = ajouter(M.Notification(type_notification='signalement', titre='Signalement : harcèlement au service X', message='détails confidentiels', destinataire_id=admin.id, client_id=cl.id))
n4 = ajouter(M.Notification(type_notification='retard', titre='Échéance dépassée', message='x', destinataire_id=admin.id, client_id=cl.id))
n5 = ajouter(M.Notification(type_notification='kri_alerte', titre='KRI autre', message='y', destinataire_id=admin2.id, client_id=autre.id))
sess = types.SimpleNamespace(new=[n1, n2, n3, n4, n5], info={}, get=db.session.get, no_autoflush=contextlib.nullcontext())
messagerie._apres_flush(sess, None)
messagerie._apres_commit(sess)
textes = [str(d) for _u, d in POSTES]
assert len(POSTES) == 2, 'KRI publié une fois (2 destinataires) + signalement ; échéance non cochée ; autre organisation exclue'
assert any('RIB non contre-appel' in t for t in textes) and not any('harcèlement' in t or 'confidentiels' in t for t in textes)
ok('Teams / Slack : seules les adresses Microsoft et Slack acceptées ; une publication par notification ; signalement sans détail')

# ---------------------------------------------------------------- portail tiers
t1 = ajouter(M.Tiers(client_id=cl.id, nom='Ivoire Logistique', reference='T-001', is_archived=False))
assert appel(admin.id, '/conformite/portail-tiers/', portail_tiers.liste, method='POST', data={'tiers_id': str(t1.id), 'jours': '15'})[0] == 200
inv = M.InvitationTiers.query.filter_by(client_id=cl.id).first()
assert inv and len(inv.jeton) >= 40 and dernier_rendu()[1]['lien'].endswith(inv.jeton)
assert appel(None, '/portail/tiers/inconnu', portail_tiers.repondre, 'inconnu')[0] == 404
assert appel(None, f'/portail/tiers/{inv.jeton}', portail_tiers.repondre, inv.jeton)[0] == 200
pdf = b'%PDF-1.4 attestation'
exe = b'MZ\x90\x00 programme'
code, _r = appel(None, f'/portail/tiers/{inv.jeton}', portail_tiers.repondre, inv.jeton, method='POST', content_type='multipart/form-data',
                 data={'raison_sociale': 'Ivoire Logistique SARL', 'code_conduite': 'oui', 'ppe': 'non', 'condamnation': 'non',
                       'sanctions': 'non', 'intermediaires': 'non', 'donnees': 'oui', 'securite_it': 'en_cours', 'travail_enfants': 'oui',
                       'sante_securite': 'oui', 'fiscal': (io.BytesIO(pdf), 'fiscal.pdf'), 'social': (io.BytesIO(exe), 'social.exe'),
                       'action': 'enregistrer'})
assert code == 302 and inv.statut == 'en_cours'
pieces = M.PieceInvitationTiers.query.filter_by(invitation_id=inv.id).all()
assert [p.question for p in pieces] == ['fiscal'] and pieces[0].type_mime == 'application/pdf', 'fichier non PDF/image refusé'
appel(None, f'/portail/tiers/{inv.jeton}', portail_tiers.repondre, inv.jeton, method='POST', data={'ppe': 'oui', 'action': 'soumettre'})
assert inv.statut == 'soumise' and inv.niveau == 'eleve' and inv.score is not None
appel(None, f'/portail/tiers/{inv.jeton}', portail_tiers.repondre, inv.jeton, method='POST', data={'ppe': 'non', 'action': 'enregistrer'})
assert inv.reponses['ppe'] == 'oui', 'questionnaire transmis : plus modifiable'
assert appel(admin.id, f'/conformite/portail-tiers/{inv.id}', portail_tiers.revue, inv.id, method='POST', data={'action': 'revue'})[0] == 302
rev = M.RevueTiers.query.filter_by(tiers_id=t1.id).first()
assert rev and rev.type_revue == 'questionnaire_portail' and 0 <= rev.note <= 5 and 'personne politiquement exposée' in rev.commentaire
assert 'risque élevé' in rev.commentaire
assert appel(admin2.id, f'/conformite/portail-tiers/{inv.id}', portail_tiers.revue, inv.id)[0] == 404
# module retiré au client : le lien public ne répond plus
with app.test_request_context(f'/super-admin/client/{cl.id}/modules', method='POST', data={'modules': [c for c in ouverts if c != 'portail_tiers']}):
    session['_uid'] = sa_.id
    mc.page(cl.id)
assert appel(None, f'/portail/tiers/{inv.jeton}', portail_tiers.repondre, inv.jeton)[0] == 404
with app.test_request_context(f'/super-admin/client/{cl.id}/modules', method='POST', data={'modules': ouverts}):
    session['_uid'] = sa_.id
    mc.page(cl.id)
s, n, al = portail_tiers.evaluer({'code_conduite': 'oui', 'ppe': 'non', 'condamnation': 'non', 'sanctions': 'non', 'intermediaires': 'non',
                                  'donnees': 'oui', 'securite_it': 'oui', 'travail_enfants': 'oui', 'sante_securite': 'oui'}, ['fiscal', 'social'])
assert s == 100 and n == 'faible' and not al
ok('portail tiers : lien personnel, dépôt de pièces (PDF accepté, exécutable refusé), signal PPE, revue écrite dans la fiche du tiers')

# ---------------------------------------------------------------- relevés terrain
from PIL import Image  # noqa: E402
bi = io.BytesIO()
Image.new('RGB', (40, 30), (200, 30, 30)).save(bi, 'JPEG')
photo = 'data:image/jpeg;base64,' + base64.b64encode(bi.getvalue()).decode()
corps = {'uuid': 'abc-123-def-456', 'type': 'inventaire_caisse', 'lieu': 'Agence de Korhogo', 'donnees': {'b10000': '142', 'b5000': '87', 'pieces': '38500', 'theorique': '1943500'},
         'photos': [photo, 'data:image/jpeg;base64,AAAA', 'data:text/html;base64,PHNjcmlwdD4='], 'lat': 9.458, 'lon': -5.6296,
         'saisi_le': '2027-12-07T10:42:00.000Z', 'audit_id': a1.id}
assert appel(agent.id, '/terrain/api/releves', terrain.recevoir, method='POST', json=corps)[0] == 403
code, r = appel(lecteur.id, '/terrain/api/releves', terrain.recevoir, method='POST', json=corps)
assert code == 200 and r.get_json()['ok']
rel = M.ReleveTerrain.query.filter_by(client_id=cl.id).first()
assert rel.donnees['total'] == 1_893_500 and rel.donnees['ecart'] == -50_000 and rel.audit_id == a1.id and rel.auteur_id == lecteur.id
assert len(M.PhotoReleveTerrain.query.filter_by(releve_id=rel.id).all()) == 1, 'photos invalides écartées'
code, r = appel(lecteur.id, '/terrain/api/releves', terrain.recevoir, method='POST', json=corps)
assert r.get_json().get('deja') and len(M.ReleveTerrain.query.filter_by(client_id=cl.id).all()) == 1, 'envoi répété sans doublon'
assert appel(lecteur.id, '/terrain/api/releves', terrain.recevoir, method='POST', json=dict(corps, uuid='<script>'))[0] == 400
assert appel(lecteur.id, '/terrain/', terrain.liste)[0] == 200 and len(dernier_rendu()[1]['releves']) == 1
assert appel(admin.id, f'/terrain/{rel.id}', terrain.detail, rel.id, method='POST', data={'action': 'incident'})[0] == 302
inc = M.Incident.query.filter_by(client_id=cl.id, reference=f'INC-T{rel.id:05d}').first()
assert inc and 'Écart de caisse' in inc.titre and rel.incident_id == inc.id and rel.statut == 'traite'
assert appel(admin2.id, f'/terrain/{rel.id}', terrain.detail, rel.id)[0] == 404
assert terrain.total_caisse({'b10000': '1', 'pieces': '500', 'theorique': '10500'}) == (10500.0, 0.0)
ok('relevés terrain : réception, écart de caisse calculé, photos contrôlées, pas de doublon, incident créé en un clic')

print('FIN', flush=True)
