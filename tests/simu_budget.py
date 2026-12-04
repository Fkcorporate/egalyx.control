"""Scénario complet du contrôle budgétaire sur le faux ORM strict (champs du vrai models.py).
Lancé par tests/test_budget.py dans un processus à part. Affiche « OK <étape> » ; s'arrête à la première erreur ; finit par FIN."""
import io
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faux_models_stricts as F  # noqa: E402

M = F.installer()
from flask import Flask, session  # noqa: E402
from werkzeug.exceptions import HTTPException  # noqa: E402

app = Flask('essai', template_folder=os.path.join(F.RACINE, 'templates'))
app.secret_key = 'x'
app.config['TESTING'] = True
app.add_url_rule('/', 'dashboard', lambda: '')
from egalyx import budget, budget_exemple as bx, modules_client as mc  # noqa: E402
from egalyx import budget_audit, budget_suites, budget_pilotage  # noqa: E402,F401  (routes ajoutées avant l’enregistrement du blueprint)
app.register_blueprint(budget.bp)
app.register_blueprint(mc.bp)
db = M.db


def ok(msg):
    print('OK', msg, flush=True)


def ajouter(o):
    db.session.add(o)
    return o


def code_http(fonction, *a, **k):
    try:
        r = fonction(*a, **k)
        return getattr(r, 'status_code', 200), r
    except HTTPException as e:
        return e.code, None


cl = ajouter(M.Client(nom='Ministère essai', reference='T01', is_active=True))
autre = ajouter(M.Client(nom='Banque essai', reference='T02', is_active=True))
ajouter(M.ClientConfiguration(client_id=cl.id, couleurs={}, preferences={'profil_reglementaire': 'uemoa'}))
sa = ajouter(M.User(username='sa', email='sa@x', role='super_admin', is_active=True))
admin = ajouter(M.User(username='admin', email='a@x', role='admin', client_id=cl.id, is_active=True, is_client_admin=True))
lecteur = ajouter(M.User(username='lecteur', email='l@x', role='utilisateur', client_id=cl.id, is_active=True, permissions={'can_view_budget': True}))
agent = ajouter(M.User(username='agent', email='g@x', role='utilisateur', client_id=cl.id, is_active=True, permissions={}))
admin_autre = ajouter(M.User(username='admin2', email='b@x', role='admin', client_id=autre.id, is_active=True, is_client_admin=True))
dA = ajouter(M.Direction(nom='DR Bouaké', client_id=cl.id, is_active=True))

# ---------------------------------------------------------------- module fermé tant que le super admin ne l'a pas attribué
with app.test_request_context('/controle-budgetaire/'):
    session['_uid'] = admin.id
    assert code_http(budget.accueil)[0] == 404 and not budget.visible()
ok('module non attribué : page introuvable et menu absent, même pour l’administrateur de l’organisation')

ouverts = [c for c in mc.MODULES if c not in mc.SUR_ACTIVATION] + ['controle_budgetaire']
with app.test_request_context(f'/super-admin/client/{cl.id}/modules', method='POST', data={'modules': ouverts}):
    session['_uid'] = sa.id
    mc.page(cl.id)
assert budget.module_actif(cl.id) and not budget.module_actif(autre.id)
assert admin.permissions.get('can_manage_budget') and admin.permissions.get('can_view_budget')
ok('super admin : module attribué à une seule organisation ; ses administrateurs reçoivent les droits')

with app.test_request_context('/'):
    session['_uid'] = admin.id
    assert budget.visible() and budget.peut_gerer()
    session['_uid'] = lecteur.id
    assert budget.visible() and not budget.peut_gerer()
    session['_uid'] = agent.id
    assert not budget.visible()
    session['_uid'] = admin_autre.id
    assert not budget.visible()
ok('droits : gestion pour l’administrateur, lecture seule avec « voir », rien pour un agent ni pour une autre organisation')

# ---------------------------------------------------------------- programmes
with app.test_request_context('/controle-budgetaire/programmes', method='POST',
                              data={'code': 'P01', 'libelle': 'Administration générale', 'credits': '2 100 000 000', 'exercice': '2026',
                                    'responsable_id': str(admin.id), 'direction_id': str(dA.id), 'action': 'enregistrer'}):
    session['_uid'] = admin.id
    assert code_http(budget.programmes)[0] == 302
p1 = M.ProgrammeBudgetaire.query.filter_by(client_id=cl.id, code='P01').first()
assert p1.credits == 2_100_000_000 and p1.responsable_id == admin.id and p1.direction_id == dA.id
with app.test_request_context('/controle-budgetaire/programmes', method='POST', data={'code': 'P02', 'libelle': 'Gestion', 'credits': '1800000000'}):
    session['_uid'] = lecteur.id
    assert code_http(budget.programmes)[0] == 403
ok('programmes : création avec crédits, responsable et direction ; refusée en lecture seule')

# ---------------------------------------------------------------- import et contrôle
octets = bx.en_csv(bx.lignes(2026, ['DR Abidjan-Nord', 'DR Bouaké', 'DR Korhogo', 'DR San-Pédro']))
with app.test_request_context('/controle-budgetaire/importer', method='POST',
                              data={'fichier': (io.BytesIO(octets), 'execution_2026.csv'), 'exercice': '2026', 'date_extraction': '2026-12-31'},
                              content_type='multipart/form-data'):
    session['_uid'] = admin.id
    code, r = code_http(budget.importer)
assert code == 302, code
imp = M.ImportExecutionBudgetaire.query.filter_by(client_id=cl.id).first()
assert imp.statut == "analyse" and imp.brut is None and imp.donnees and imp.nb_lignes == len(bx.lignes(2026, ["a"])) and len(imp.empreinte) == 64
res = imp.resultats
attendu = {'BUD_PAIEMENT_AVANT_ENGAGEMENT': 1, 'BUD_AVANT_SERVICE_FAIT': 1, 'BUD_DOUBLE_PAIEMENT': 1, 'BUD_RIB_MULTIPLES': 1,
           'BUD_ARRIERES': 3, 'BUD_PAYE_SUP_ENGAGE': 1, 'BUD_FIN_EXERCICE': 2, 'BUD_WEEKEND': 1}
for k, v in attendu.items():
    assert res[k]['nb'] == v, (k, res[k]['nb'])
assert all(r['applicable'] and not r.get('erreur') for r in res.values())
progs = {p.code: p for p in M.ProgrammeBudgetaire.query.filter_by(client_id=cl.id).all()}
assert set(progs) == {'P01', 'P02', 'P03'}, 'les programmes du fichier sans fiche sont créés'
s = imp.synthese
p01 = next(x for x in s['programmes'] if x['code'] == 'P01')
assert p01['credits'] == 2_100_000_000 and p01['taux_engagement'] and len(s['directions']) == 4
ok(f'import : {imp.nb_lignes} lignes, {imp.nb_anomalies} anomalies, les 12 contrôles appliqués, P02 et P03 créés, synthèse par programme et par région')

# un import d'une autre organisation est inaccessible
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/indicateurs', method='POST'):
    session['_uid'] = admin_autre.id
    assert code_http(budget.indicateurs, imp.id)[0] == 404
ok('cloisonnement : l’import est introuvable pour une autre organisation')

# ---------------------------------------------------------------- crédits saisis puis réglages : dépassement détecté
progs['P03'].credits = 1_430_000_000
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/reglages', method='POST',
                              data={'BUD_FRACTIONNEMENT__seuil': '5 000 000', 'BUD_ARRIERES__jours': '120'}):
    session['_uid'] = admin.id
    assert code_http(budget.reglages, imp.id)[0] == 302
assert imp.parametres == {'BUD_FRACTIONNEMENT': {'seuil': 5_000_000}, 'BUD_ARRIERES': {'jours': 120}}
assert imp.resultats['BUD_DEPASSEMENT']['nb'] == 1 and 'P03' in imp.resultats['BUD_DEPASSEMENT']['anomalies'][0]['detail']
assert imp.resultats['BUD_FRACTIONNEMENT']['parametres']['seuil'] == 5_000_000
ok('réglages : seuils enregistrés, contrôles relancés sur les données stockées, dépassement de crédits de P03 détecté')

# ---------------------------------------------------------------- indicateurs
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/indicateurs', method='POST'):
    session['_uid'] = admin.id
    assert code_http(budget.indicateurs, imp.id)[0] == 302
kris = M.KRI.query.filter_by(client_id=cl.id).all()
assert len(kris) >= 12 and all(k.type_indicateur in ('kpi', 'kri') for k in kris)
n_mesures = M.MesureKRI.query.filter_by(client_id=cl.id).count()
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/indicateurs', method='POST'):
    session['_uid'] = admin.id
    budget.indicateurs(imp.id)
assert len(M.KRI.query.filter_by(client_id=cl.id).all()) == len(kris), 'pas de doublon d’indicateur'
assert M.MesureKRI.query.filter_by(client_id=cl.id).count() == 2 * n_mesures
assert progs['P01'].indicateurs.get('taux_execution')
ok(f'indicateurs : {len(kris)} KRI créés par programme, une nouvelle mesure à chaque alimentation, sans doublon')

# ---------------------------------------------------------------- cartographie
with app.test_request_context('/controle-budgetaire/cartographie', method='POST', data={'exercice': ''}):
    session['_uid'] = admin.id
    assert code_http(budget.cartographie)[0] == 302
    budget.cartographie()
carto = M.Cartographie.query.filter_by(client_id=cl.id, nom='Risques budgétaires').first()
risques = M.Risque.query.filter_by(cartographie_id=carto.id).all()
from egalyx import budget_donnees as bd  # noqa: E402
assert len(risques) == len(bd.RISQUES), 'deuxième clic : pas de doublon'
assert M.DispositifMaitrise.query.filter_by(client_id=cl.id).count() == sum(len(r[7]) for r in bd.RISQUES)
ok(f'cartographie : {len(risques)} risques budgétaires et leurs contrôles types, sans doublon au second clic')

# ---------------------------------------------------------------- colonnes à associer
entetes_libres = 'Prog;Ref;Le;Combien;Qui\nP01;E1;02/03/2026;1000000;X\nP01;E2;03/03/2026;2000000;Y\n'.encode()
with app.test_request_context('/controle-budgetaire/importer', method='POST',
                              data={'fichier': (io.BytesIO(entetes_libres), 'libre.csv'), 'exercice': '2026'}, content_type='multipart/form-data'):
    session['_uid'] = admin.id
    code, r = code_http(budget.importer)
imp2 = sorted(M.ImportExecutionBudgetaire.query.filter_by(client_id=cl.id).all(), key=lambda x: x.id)[-1]
assert code == 302 and imp2.statut == 'a_associer' and imp2.brut and 'colonnes' in r.location
with app.test_request_context(f'/controle-budgetaire/import/{imp2.id}/colonnes', method='POST',
                              data={'c_programme': 'Prog', 'c_engagement': 'Ref', 'c_date_engagement': 'Le', 'c_montant_engage': 'Combien',
                                    'c_beneficiaire': 'Qui'}):
    session['_uid'] = admin.id
    code, r = code_http(budget.colonnes, imp2.id)
assert code == 302 and imp2.statut == 'analyse' and imp2.nb_lignes == 2 and imp2.brut is None
assert not imp2.resultats['BUD_VISA_TARDIF']['applicable'] and 'Date du visa du contrôle financier' in imp2.resultats['BUD_VISA_TARDIF']['manque']
ok('colonnes non reconnues : association manuelle, puis contrôle ; les contrôles sans leurs colonnes sont « non applicables »')

# ---------------------------------------------------------------- option : contrôles automatiques (oui / non, lesquels)
with app.test_request_context('/controle-budgetaire/reglages', method='POST',
                              data={'controles_actifs': '1', 'ctl_BUD_ARRIERES': '1', 'ctl_BUD_DOUBLE_PAIEMENT': '1'}):
    session['_uid'] = admin.id
    assert code_http(budget.reglages_module)[0] == 302
r = budget.reglages_org(cl.id)
assert r['controles'] == ['BUD_DOUBLE_PAIEMENT', 'BUD_ARRIERES'] and not r['filtrage']
actifs = [c for c, x in imp.resultats.items() if not x['desactive']]
assert sorted(actifs) == ['BUD_ARRIERES', 'BUD_DOUBLE_PAIEMENT'] and imp.nb_anomalies == imp.resultats['BUD_ARRIERES']['nb'] + imp.resultats['BUD_DOUBLE_PAIEMENT']['nb']
with app.test_request_context('/controle-budgetaire/reglages', method='POST', data={}):        # interrupteur coupé
    session['_uid'] = admin.id
    budget.reglages_module()
assert budget.reglages_org(cl.id)['controles_actifs'] is False and imp.nb_anomalies == 0
assert budget.reglages_org(cl.id)['controles'] == ['BUD_DOUBLE_PAIEMENT', 'BUD_ARRIERES'], 'le choix est gardé pour plus tard'
assert imp.synthese['total']['engage'] > 0, 'la synthèse de l’exécution reste disponible'
with app.test_request_context('/controle-budgetaire/reglages', method='POST',
                              data={'controles_actifs': '1', **{'ctl_' + t['code']: '1' for t in __import__('egalyx.budget_moteur', fromlist=['x']).TESTS}}):
    session['_uid'] = admin.id
    budget.reglages_module()
assert budget.reglages_org(cl.id)['controles'] is None and imp.nb_anomalies > 0
with app.test_request_context('/controle-budgetaire/reglages', method='POST', data={'controles_actifs': '1'}):
    session['_uid'] = lecteur.id
    assert code_http(budget.reglages_module)[0] == 403
ok('option contrôles : choix de 2 contrôles, puis aucun (synthèse seule, choix conservé), puis tous ; réglages refusés en lecture seule')

# ---------------------------------------------------------------- option : filtrage selon le périmètre
dK = ajouter(M.Direction(nom='Direction régionale de Korhogo', client_id=cl.id, is_active=True))
dir_k = ajouter(M.User(username='drk', email='k@x', role='manager', client_id=cl.id, is_active=True, direction_id=dK.id,
                       perimetre_acces='direction', permissions={'can_view_budget': True}))
with app.test_request_context('/'):
    session['_uid'] = dir_k.id
    res_v, s_v, perim = budget.vue(imp, cl.id)
    assert perim is None and s_v['total']['lignes'] == imp.nb_lignes, 'option désactivée : vue complète'
with app.test_request_context('/controle-budgetaire/reglages', method='POST',
                              data={'controles_actifs': '1', **{'ctl_' + t['code']: '1' for t in __import__('egalyx.budget_moteur', fromlist=['x']).TESTS},
                                    'filtrage': '1'}):
    session['_uid'] = admin.id
    budget.reglages_module()
with app.test_request_context('/'):
    session['_uid'] = dir_k.id
    res_v, s_v, perim = budget.vue(imp, cl.id)
    assert perim['valeurs'] == {'DR Korhogo'} and [d['code'] for d in s_v['directions']] == ['DR Korhogo'], (perim, s_v['directions'])
    assert 0 < s_v['total']['lignes'] < imp.nb_lignes and s_v['total']['credits'] is None
    assert res_v['BUD_ARRIERES']['nb'] == 3 and all(a['direction'] == 'DR Korhogo' for r in res_v.values() for a in r['anomalies'])
    session['_uid'] = admin.id
    assert budget.vue(imp, cl.id)[2] is None, 'l’administrateur garde la vue complète'
# correspondance corrigée à la main : Korhogo ↔ DR San-Pédro (exemple)
with app.test_request_context('/controle-budgetaire/reglages', method='POST',
                              data={'controles_actifs': '1', 'filtrage': '1', 'correspondance_envoyee': '1', f'dir_{dK.id}': ['DR San-Pédro'],
                                    **{'ctl_' + t['code']: '1' for t in __import__('egalyx.budget_moteur', fromlist=['x']).TESTS}}):
    session['_uid'] = admin.id
    budget.reglages_module()
with app.test_request_context('/'):
    session['_uid'] = dir_k.id
    assert budget.vue(imp, cl.id)[2]['valeurs'] == {'DR San-Pédro'}
    r = budget.export(imp.id)
    r.direct_passthrough = False
    from openpyxl import load_workbook  # noqa: E402
    lignes_x = list(load_workbook(io.BytesIO(r.get_data())).worksheets[0].iter_rows(min_row=2, values_only=True))
    assert lignes_x and all(x[4] == 'DR San-Pédro' for x in lignes_x), 'l’export respecte le périmètre'
ok('option filtrage : vue complète si désactivée ; sinon le directeur de Korhogo ne voit que sa région (synthèse, anomalies, export), '
   'correspondance corrigeable ; l’administrateur voit tout')

# ---------------------------------------------------------------- export, modèle, suppression
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/anomalies.xlsx'):
    session['_uid'] = lecteur.id
    r = budget.export(imp.id)
    r.direct_passthrough = False
    assert r.status_code == 200 and r.get_data()[:2] == b'PK'
    r = budget.modele()
    r.direct_passthrough = False
    assert r.get_data()[:2] == b'PK'
with app.test_request_context(f'/controle-budgetaire/import/{imp2.id}/supprimer', method='POST'):
    session['_uid'] = admin.id
    budget.supprimer(imp2.id)
assert M.ImportExecutionBudgetaire.query.get(imp2.id) is None
ok('export Excel des anomalies (lecture seule autorisée), modèle d’export, suppression d’un import')

# ---------------------------------------------------------------- modules liés : on n'écrit pas dans un module fermé
choix_sauve = dict(cl.modules_actifs)
cl.modules_actifs = dict(choix_sauve, kri=False, cartographie=False)
n_kri = M.KRI.query.filter_by(client_id=cl.id).count()
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/indicateurs', method='POST'):
    session['_uid'] = admin.id
    budget.indicateurs(imp.id)
with app.test_request_context('/controle-budgetaire/cartographie', method='POST', data={'exercice': '2027'}):
    session['_uid'] = admin.id
    budget.cartographie()
assert M.KRI.query.filter_by(client_id=cl.id).count() == n_kri and not M.Cartographie.query.filter_by(client_id=cl.id, nom='Risques budgétaires 2027').first()
cl.modules_actifs = choix_sauve
ok('modules liés fermés (KRI, cartographie) : le contrôle budgétaire n’y écrit rien')

# ====================================================================== options du super admin
from egalyx import options_client as oc, budget_audit as ba, budget_missions as bmi  # noqa: E402
app.register_blueprint(oc.bp)
assert not oc.active(cl.id, 'budget_pont_audit') and not ba.disponible(cl.id, admin)
with app.test_request_context(f'/super-admin/client/{cl.id}/options', method='POST', data={'budget_pont_audit': '1'}):
    session['_uid'] = admin.id
    assert code_http(oc.page, cl.id)[0] == 403, 'un administrateur client ne règle pas les options Egalyx'
with app.test_request_context(f'/super-admin/client/{autre.id}/options', method='POST',
                              data={'budget_pont_audit': '1', 'budget_tests_missions': '1'}):
    session['_uid'] = sa.id
    oc.page(autre.id)
assert oc.options(autre.id)['budget_pont_audit'] and not oc.active(autre.id, 'budget_pont_audit'), 'sans le module, l’option est sans effet'
with app.test_request_context(f'/super-admin/client/{cl.id}/options', method='POST',
                              data={'budget_pont_audit': '1', 'budget_tests_missions': '1', 'vocabulaire_inspection': '1'}):
    session['_uid'] = sa.id
    oc.page(cl.id)
assert oc.active(cl.id, 'budget_pont_audit') and oc.active(cl.id, 'vocabulaire_inspection')
assert not oc.active(cl.id, 'budget_tests_missions'), 'sans le module « Analyse de données », pas de contrôles dans les missions'
mc.activer_module(cl, 'analyse_donnees', True)
assert oc.active(cl.id, 'budget_tests_missions')
ok('options Egalyx : réglées par le super admin seul, sans effet si les modules requis ne sont pas attribués')

# ---- pont budget → audit
assert ba.disponible(cl.id, admin) and not ba.disponible(cl.id, lecteur)
audit = ajouter(M.Audit(reference='AUD-2026-0001', titre='Inspection DR Korhogo', type_audit='interne', statut='en_cours',
                        client_id=cl.id, created_by=admin.id, is_archived=False))
ajouter(M.Audit(reference='AUD-2025-0009', titre='Mission close', type_audit='interne', statut='termine', client_id=cl.id, is_archived=False))
assert [x.reference for x in ba.missions_ouvertes(cl.id)] == ['AUD-2026-0001']
arr = imp.resultats['BUD_ARRIERES']['anomalies']
cles = [f'BUD_ARRIERES:{x["ligne"]}' for x in arr] + ['BUD_DOUBLE_PAIEMENT:%d' % imp.resultats['BUD_DOUBLE_PAIEMENT']['anomalies'][0]['ligne']]
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/constats', method='POST', data={'audit_id': str(audit.id), 'anomalie': cles}):
    session['_uid'] = admin.id
    code, r = code_http(ba.creer_constats, imp.id)
assert code == 302
cons = M.Constatation.query.filter_by(audit_id=audit.id).all()
assert len(cons) == 4 and all(c.statut == 'a_analyser' and c.critere and c.consequence and 'SHA-256' in c.documents_justificatifs for c in cons)
risque_arr = M.Risque.query.filter(M.Risque.client_id == cl.id, M.Risque.reference.ilike('BUD-08%')).first()
assert all(c.risque_id == risque_arr.id for c in cons if 'arriérés' in c.description.lower())
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/constats', method='POST', data={'audit_id': str(audit.id), 'anomalie': cles}):
    session['_uid'] = admin.id
    ba.creer_constats(imp.id)
assert len(M.Constatation.query.filter_by(audit_id=audit.id).all()) == 4, 'pas de doublon'
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/mission', method='POST', data={'direction': 'DR Korhogo'}):
    session['_uid'] = admin.id
    code, r = code_http(ba.preparer_mission, imp.id)
mission = sorted(M.Audit.query.filter_by(client_id=cl.id).all(), key=lambda x: x.id)[-1]
nk = sum(1 for x in imp.resultats.values() for a in x['anomalies'] if a['direction'] == 'DR Korhogo')
assert code == 302 and mission.statut == 'planifie' and 'DR Korhogo' in mission.titre and mission.reference.startswith('AUD-')
assert len(M.Constatation.query.filter_by(audit_id=mission.id).all()) == min(nk, 60) and nk > 0
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/mission', method='POST', data={'direction': 'DR Korhogo'}):
    session['_uid'] = lecteur.id
    assert code_http(ba.preparer_mission, imp.id)[0] == 403
ok(f'pont budget → audit : 4 constats créés dans une mission ouverte (critère, conséquence, risque BUD-08, fichier et empreinte), '
   f'sans doublon ; mission préparée pour DR Korhogo avec ses {nk} anomalies à vérifier ; refusé en lecture seule')

# ---- contrôles budgétaires dans les missions (analyse de données)
bmi.brancher()
from egalyx import profil_reglementaire as pr, analyse_moteur as am  # noqa: E402
assert {t['code'] for t in pr.tests(cl.id)} >= bmi.CODES and not ({t['code'] for t in pr.tests(autre.id)} & bmi.CODES)
assert bmi.jeu_autorise(cl.id, 'execution_budgetaire') and not bmi.jeu_autorise(autre.id, 'execution_budgetaire')
assert [c[0] for c in bmi.cycles(cl.id)][-1] == 'budget' and 'budget' not in [c[0] for c in bmi.cycles(autre.id)]
from egalyx import budget_moteur as bm2  # noqa: E402
ent, _l, inf = bm2.lire(bx.en_csv(bx.lignes(2026, ['DR Bouaké', 'DR Korhogo'])), 'x.csv')
df, _q = am.normaliser('execution_budgetaire', ent, inf['lignes_brutes'], bm2.proposer(ent), inf['premiere_ligne'])
r_am = am.executer({'execution_budgetaire': df}, list(bmi.CODES), cloture=date(2026, 12, 31))
assert r_am['BUD_ARRIERES']['statut'] == 'anomalies' and r_am['BUD_ARRIERES']['nb'] == 3
assert r_am['BUD_DOUBLE_PAIEMENT']['anomalies'][0]['jeu'] == 'execution_budgetaire' and r_am['BUD_DOUBLE_PAIEMENT']['anomalies'][0]['motif']
assert all(r['statut'] in ('ok', 'anomalies') for r in r_am.values()), {k: r['raison'] for k, r in r_am.items() if r['statut'] not in ('ok', 'anomalies')}
ok('missions : les 12 contrôles budgétaires apparaissent dans l’analyse de données de cette organisation seulement, et tournent sur le moteur des missions')

# ---- suites : incidents, formation, notifications, pilotage, assistant (une option chacune)
from egalyx import budget_suites as bs, budget_pilotage as bpi  # noqa: E402
assert not any(oc.active(cl.id, c) for c in ('budget_incidents', 'budget_formation', 'budget_notifications', 'budget_pilotage', 'budget_assistant'))
assert not bs.incidents_disponibles(cl.id, admin) and bpi.pour_comite(cl.id) is None and bs.notifier_controle(imp, admin.id) == 0
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/incidents', method='POST', data={'anomalie': cles}):
    session['_uid'] = admin.id
    assert code_http(bs.declarer_incidents, imp.id)[0] == 404, 'option fermée : adresse introuvable'
assert bs.origine_formation(cl.id, f'{imp.id}@DR Korhogo') is None
ok('suites du contrôle budgétaire : rien sans l’option du super admin (incidents, formation, notifications, pilotage)')

tout = {'budget_pont_audit': True, 'budget_tests_missions': True, 'vocabulaire_inspection': True, 'budget_incidents': True,
        'budget_formation': True, 'budget_notifications': True, 'budget_pilotage': True, 'budget_assistant': True}
oc.definir(cl.id, tout)
assert not oc.active(cl.id, 'budget_formation'), 'sans l’e-learning attribué, l’option formation est sans effet'
mc.activer_module(cl, 'formation_conformite', True)
assert oc.active(cl.id, 'budget_formation') and oc.active(cl.id, 'budget_incidents') and oc.active(cl.id, 'budget_pilotage')

# incidents
assert bs.incidents_disponibles(cl.id, admin) and not bs.incidents_disponibles(cl.id, lecteur)
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/incidents', method='POST', data={'anomalie': cles}):
    session['_uid'] = admin.id
    code, r = code_http(bs.declarer_incidents, imp.id)
incs = M.Incident.query.filter_by(client_id=cl.id, source='controle_budgetaire').all()
assert code == 302 and len(incs) == 4, len(incs)
assert all(i.statut == 'ouvert' and i.reference.startswith('INC-') and i.date_occurrence for i in incs)
dp = [i for i in incs if i.type_incident == 'operationnel']
assert len(dp) == 1 and dp[0].gravite == 'elevee' and dp[0].cout_estime > 0, 'double paiement : incident opérationnel (fraude)'
assert all(i.risque_id == risque_arr.id for i in incs if i.type_incident == 'conformite')
assert len({i.reference for i in incs}) == 4
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/incidents', method='POST', data={'anomalie': cles}):
    session['_uid'] = admin.id
    bs.declarer_incidents(imp.id)
assert M.Incident.query.filter_by(client_id=cl.id, source='controle_budgetaire').count() == 4, 'pas de doublon'
with app.test_request_context(f'/controle-budgetaire/import/{imp.id}/incidents', method='POST', data={'anomalie': cles}):
    session['_uid'] = lecteur.id
    assert code_http(bs.declarer_incidents, imp.id)[0] in (403, 404)
ok('anomalies → incidents : 4 incidents ouverts (double paiement = opérationnel, arriérés = conformité reliée au risque BUD-08), sans doublon, refusé en lecture seule')

# formation
mod = ajouter(M.ModuleFormationConformite(client_id=cl.id, titre='La chaîne de la dépense', statut='publie', origine='fp_chaine_depense',
                                          created_by=admin.id))
dK = ajouter(M.Direction(nom='DR Korhogo', client_id=cl.id, is_active=True))
with app.test_request_context('/'):
    session['_uid'] = admin.id
    assert bs.formation_disponible(cl.id, admin)
    o = bs.origine_formation(cl.id, f'{imp.id}@DR Korhogo')
    from egalyx import formation_lot3 as lot3  # noqa: E402
    assert lot3.lire_origine(f'budget:{imp.id}@DR Korhogo', cl.id)['id'] == imp.id
    pre = lot3.preremplissage(o, [dA, dK])
assert o['type'] == 'budget' and o['id'] == imp.id and o['module_id'] == mod.id and dK.id in o['directions'] and dA.id not in o['directions']
assert pre.get('module_id') == str(mod.id) and pre.getlist('cible_directions') == [str(dK.id)] and pre.get('cible_type') == 'directions'
assert pre.get('titre').startswith('Formation suite au contrôle budgétaire') and 'chaîne de la dépense' in pre.get('message')
assert bs.origine_formation(cl.id, f'{imp.id}@Direction inconnue') is None and bs.origine_formation(autre.id, f'{imp.id}@DR Korhogo') is None
ok('anomalies → formation : campagne préremplie (direction DR Korhogo cochée, module « chaîne de la dépense » choisi), refusée pour une autre organisation')

# notifications
prog1 = M.ProgrammeBudgetaire.query.filter_by(client_id=cl.id).order_by(M.ProgrammeBudgetaire.code).first()
resp = ajouter(M.User(username='resp', email='r@x', role='utilisateur', client_id=cl.id, is_active=True, permissions={'can_view_budget': True}))
gest = ajouter(M.User(username='gest', email='gs@x', role='utilisateur', client_id=cl.id, is_active=True,
                      permissions={'can_view_budget': True, 'can_manage_budget': True}))
prog1.responsable_id = resp.id
avant = M.Notification.query.count()
with app.test_request_context('/'):
    n = bs.notifier_controle(imp, admin.id)
notes = M.Notification.query.all()[avant:]
dest = {x.destinataire_id for x in notes}
assert n == len(notes) and gest.id in dest and resp.id in dest and admin.id not in dest and lecteur.id not in dest and agent.id not in dest
assert any(prog1.code in x.message for x in notes if x.destinataire_id == resp.id) and all(x.client_id == cl.id for x in notes)
ok(f'notifications : {n} envoyée(s) — gestionnaires du budget et responsable du programme {prog1.code} (pas l’auteur, ni la lecture seule)')

# pilotage : rapport au comité et tableau de bord
c = bpi.pour_comite(cl.id)
assert c['imp'].id == imp.id and c['nb'] == sum(r['nb'] for r in imp.resultats.values() if not r.get('desactive')) and c['decisions']
assert c['phrase'].startswith('Exécution budgétaire') and bpi.pour_comite(autre.id) is None
from egalyx import rapport_contenu as rc  # noqa: E402
assert 'budget' not in rc.sections_cachees(cl.id, 'comite') and 'budget' in rc.sections_cachees(autre.id, 'comite')
with app.test_request_context('/'):
    session['_uid'] = lecteur.id
    carte = bpi.pour_tableau_de_bord()
    assert carte and carte['imp'].id == imp.id
    session['_uid'] = agent.id
    assert bpi.pour_tableau_de_bord() is None, 'sans accès au contrôle budgétaire, pas de carte'
ok('pilotage : section « Exécution budgétaire » du rapport au comité (cachée pour une autre organisation) et carte du tableau de bord selon les droits')

# ---- vocabulaire « Inspection »
app.after_request(oc._apres_requete)
app.add_url_rule('/page-audit', 'page_audit', lambda: '<h1>Audit interne</h1><a href="/audit/1">Nouvel audit</a><textarea>audit</textarea>'
                 '<p>Comité d’audit — l’auditeur</p>')
with app.test_client() as cli:
    with cli.session_transaction() as ss:
        ss['_uid'] = admin.id
    h = cli.get('/page-audit').get_data(as_text=True)
    assert '<h1>Inspection</h1>' in h and 'href="/audit/1">Nouvelle inspection<' in h and '<textarea>audit</textarea>' in h
    assert 'Comité d’audit — l’inspecteur' in h
    with cli.session_transaction() as ss:
        ss['_uid'] = admin_autre.id
    assert '<h1>Audit interne</h1>' in cli.get('/page-audit').get_data(as_text=True), 'autre organisation : vocabulaire inchangé'
ok('vocabulaire « Inspection » : textes affichés remplacés (pas les liens, ni les zones de saisie, ni le comité d’audit) pour cette organisation seulement')
# ---- rapport au comité selon les modules attribués
from egalyx import pilotage_modules as pmo, rapport_comite as rco  # noqa: E402
assert pmo.ouverts(cl.id)['incidents'] and pmo.ouverts(cl.id)['controle_budgetaire'] and not pmo.ouverts(autre.id)['controle_budgetaire']
sauve = dict(cl.modules_actifs)
cl.modules_actifs = dict(sauve, incidents=False, kri=False, tiers=False, alertes=False)
assert pmo.sections_comite_fermees(cl.id) == {'incidents', 'kri'}


def tdb_factice(cid):
    return {'kpi': {'couverture': {'total': 10, 'evalues': 8, 'valeur': 80}, 'critiques': {'valeur': 1, 'brut': 3, 'tendance': None},
                    'plans_retard': {'valeur': 2, 'ouverts': 5}, 'incidents': {'valeur': 4, 'graves': 2}, 'kri_alerte': {'valeur': 3, 'actifs': 6}},
            'fenetre_jours': 30, 'plans_retard': [{'jours': 12}], 'appetence': {'nombre': 1}}


with app.test_request_context('/'):
    session['_uid'] = admin.id
    r = rco.collecter(cl.id, tdb_factice)
txt = ' '.join(r['synthese'])
assert r['c']['incidents'] is None and r['c']['kri_alerte'] == 0 and r['c']['alertes'] is None and r['c']['tiers'] == 0
assert 'incident' not in txt and 'indicateur' not in txt and 'Exécution budgétaire' in txt and 'plans' in txt.lower()
assert r['budget'] and r['budget']['imp'].id == imp.id
cl.modules_actifs = sauve
with app.test_request_context('/'):
    session['_uid'] = admin.id
    r = rco.collecter(cl.id, tdb_factice)
assert r['c']['incidents'] == 4 and 'incidents déclarés' in ' '.join(r['synthese'])
ok('rapport au comité : seules les parties des modules attribués (incidents, KRI, LCB-FT, alertes fermés → absents de la synthèse et des sections)')

# ---- assistant
import types  # noqa: E402
from egalyx import assistant_budget as abu  # noqa: E402


class Refus(Exception):
    pass


appels = []
A = types.SimpleNamespace(ASSISTANT_FONCTIONS={}, ASSISTANT_SCHEMAS=[], ASSISTANT_MAX_LIGNES=15, AssistantAccesRefuse=Refus,
                          _assistant_exiger_client=lambda: __import__('egalyx.commun', fromlist=['x']).client_id_courant(),
                          _assistant_outil=lambda n, d, p=None, r=None: {'type': 'function', 'function': {'name': n, 'description': d}},
                          assistant_moteur_local=lambda q: 'origine',
                          _assistant_q_liste=lambda outil, args, *x: appels.append((outil, args)) or 'budget')
abu.installer(A)
abu.installer(A)
assert [x['function']['name'] for x in A.ASSISTANT_SCHEMAS] == ['controle_budgetaire']
with app.test_request_context('/'):
    session['_uid'] = lecteur.id
    r = A.ASSISTANT_FONCTIONS['controle_budgetaire']('synthese')
    assert r['total'] >= 1 and r['elements'][0]['titre'].startswith('Exécution budgétaire')
    assert A.ASSISTANT_FONCTIONS['controle_budgetaire']('programmes')['total'] == len(imp.synthese['programmes'])
    assert A.assistant_moteur_local('Quels programmes ont des arriérés ?') == 'budget' and appels[-1] == ('controle_budgetaire', {'vue': 'programmes'})
    assert A.assistant_moteur_local('Qui est le responsable qualité ?') == 'origine'
    session['_uid'] = agent.id
    try:
        A.ASSISTANT_FONCTIONS['controle_budgetaire']()
        raise AssertionError('accès refusé attendu')
    except Refus:
        pass
    session['_uid'] = admin_autre.id
    try:
        A.ASSISTANT_FONCTIONS['controle_budgetaire']()
        raise AssertionError('option fermée : refus attendu')
    except Refus:
        pass
    assert A.assistant_moteur_local('exécution budgétaire ?') == 'origine'
ok('assistant : outil « contrôle budgétaire » (synthèse, programmes…) pour qui a accès, refusé sans droit ou sans l’option')
print('FIN')
