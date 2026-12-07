"""Suivi des connexions (super admin) sur le faux ORM strict. Lancé par tests/test_connexions.py ; finit par FIN."""
import os
import sys
import types
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faux_models_stricts as F  # noqa: E402

M = F.installer()
from flask import Flask, session  # noqa: E402
from werkzeug.exceptions import HTTPException  # noqa: E402

app = Flask('essai', template_folder=os.path.join(F.RACINE, 'templates'))
app.secret_key = 'x'
app.config['TESTING'] = True
for ep in ('login', 'login_fullscreen', 'dashboard'):
    app.add_url_rule('/' + ep, ep, lambda: '', methods=['GET', 'POST'])
app.add_url_rule('/client-login/<client_reference>', 'client_login_page', lambda client_reference: '', methods=['GET', 'POST'])
app.add_url_rule('/sso/<fournisseur>/retour', 'sso.retour', lambda fournisseur: '')
from egalyx import connexions as cx  # noqa: E402

app.register_blueprint(cx.bp)
db = M.db
RENDUS, ECRITS = [], []
cx.render_template = lambda g, **ctx: RENDUS.append((g, ctx)) or f'<{g}>'


def faux_ecrire_connexion(user_id, client_id, succes, methode, motif, ip, app_, quand=None):
    """Même effet que l'écriture réelle (transaction séparée), sur le faux ORM."""
    quand = quand or datetime.now(timezone.utc).replace(tzinfo=None)
    ECRITS.append(('cnx', user_id, client_id, succes, methode, motif, ip, app_))
    db.session.add(M.ConnexionUtilisateur(user_id=user_id, client_id=client_id, date=quand, succes=succes, methode=methode,
                                          motif=motif, ip=ip, appareil=app_))
    if succes and user_id:
        u = M.User.query.get(user_id)
        u.last_login = quand
        if client_id:
            M.Client.query.get(client_id).derniere_activite = quand
        faux_presence(user_id, client_id, ip, quand)
    return True


def faux_presence(user_id, client_id, ip, quand=None):
    ECRITS.append(('presence', user_id))
    p = M.PresenceUtilisateur.query.filter_by(user_id=user_id).first()
    if p is None:
        p = M.PresenceUtilisateur(user_id=user_id)
        db.session.add(p)
    p.client_id, p.derniere_activite, p.derniere_ip = client_id, quand or datetime.now(timezone.utc).replace(tzinfo=None), ip
    return True


cx.ecrire_connexion = faux_ecrire_connexion
cx.ecrire_presence = faux_presence


def ok(msg):
    print('OK', msg, flush=True)


def ajouter(o):
    db.session.add(o)
    return o


cl = ajouter(M.Client(nom='SODEMI essai', reference='SOD', is_active=True))
cl2 = ajouter(M.Client(nom='FER essai', reference='FER', is_active=True))
cl3 = ajouter(M.Client(nom='Jamais', reference='JAM', is_active=True))
sa = ajouter(M.User(username='sa', email='s@x', role='super_admin', is_active=True))
awa = ajouter(M.User(username='awa', email='a@x', role='admin', client_id=cl.id, is_active=True, prenom='Awa', nom='Koné', totp_actif=True))
kofi = ajouter(M.User(username='kofi', email='k@x', role='utilisateur', client_id=cl.id, is_active=True))
dort = ajouter(M.User(username='dort', email='d@x', role='utilisateur', client_id=cl.id, is_active=False))
yao = ajouter(M.User(username='yao', email='y@x', role='admin', client_id=cl2.id, is_active=True))
ajouter(M.User(username='zoe', email='z@x', role='admin', client_id=cl3.id, is_active=True))
CHROME = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'

# ---------------------------------------------------------------- appareil
assert cx.appareil(CHROME) == 'Chrome · Windows'
assert cx.appareil(IPHONE) == 'Safari · iPhone (mobile)'
assert cx.appareil('Mozilla/5.0 (Windows NT 10.0) AppleWebKit Chrome/131.0 Safari/537.36 Edg/131.0') == 'Edge · Windows'
assert cx.appareil('Mozilla/5.0 (Linux; Android 14) AppleWebKit Chrome/131.0 Mobile Safari/537.36') == 'Chrome · Android (mobile)'
assert cx.appareil('') is None
ok('appareil reconnu (navigateur · système, mobile)')

# ---------------------------------------------------------------- connexions réussies
with app.test_request_context('/login_fullscreen', method='POST', headers={'User-Agent': CHROME, 'X-Forwarded-For': '41.66.10.5, 10.0.0.1'}):
    cx.a_la_connexion(app, awa)
    assert session.get('_egx_presence')
assert ECRITS[-2][:7] == ('cnx', awa.id, cl.id, True, 'mot_de_passe', None, '41.66.10.5') and awa.last_login and cl.derniere_activite
with app.test_request_context('/sso/microsoft/retour', headers={'User-Agent': IPHONE}):
    cx.a_la_connexion(app, kofi)
assert [e for e in ECRITS if e[0] == 'cnx'][-1][4] == 'sso:microsoft'
n = len(ECRITS)
with app.test_request_context('/'):            # connexion technique (tâche programmée) : ignorée
    cx.a_la_connexion(app, awa)
with app.test_request_context('/login_fullscreen', method='POST'):
    cx.a_la_connexion(app, sa)                 # super admin : non suivi
assert len(ECRITS) == n
ok('connexions réussies : mot de passe et SSO enregistrés (IP réelle derrière le proxy) ; tâches techniques et super admin ignorés')

# ---------------------------------------------------------------- connexions refusées
rep = types.SimpleNamespace(status_code=200)
with app.test_request_context('/login_fullscreen', method='POST', data={'username': 'awa', 'password': 'faux'}, headers={'X-Forwarded-For': '185.1.1.1'}):
    cx.apres_requete(rep)
with app.test_request_context('/login_fullscreen', method='POST', data={'username': 'personne', 'password': 'MotDePasse!'}, headers={'X-Forwarded-For': '185.1.1.1'}):
    cx.apres_requete(rep)
with app.test_request_context('/login_fullscreen', method='POST', data={'username': 'dort', 'password': 'x'}):
    cx.apres_requete(rep)
with app.test_request_context('/client-login/FER', method='POST', data={'username': 'awa', 'password': 'x'}):
    cx.apres_requete(rep)                      # awa n'est pas un compte du client FER : compte inconnu pour cette page
echecs = [e for e in ECRITS if e[0] == 'cnx' and e[3] is False]
assert [(e[1], e[5]) for e in echecs] == [(awa.id, 'mot_de_passe'), (None, 'inconnu'), (dort.id, 'compte_desactive'), (None, 'inconnu')]
assert not any('personne' in str(c.__dict__) or 'MotDePasse' in str(c.__dict__) for c in M.ConnexionUtilisateur.query.all()), \
    "l'identifiant tapé n'est jamais conservé"
ok('connexions refusées : mot de passe erroné, compte désactivé, identifiant inconnu (non conservé), page de connexion d’un client')

# ---------------------------------------------------------------- présence (au plus toutes les 10 minutes)
n = len([e for e in ECRITS if e[0] == 'presence'])
with app.test_request_context('/tableau'):
    session['_uid'] = kofi.id
    cx.apres_requete(rep)
    cx.apres_requete(rep)
    assert len([e for e in ECRITS if e[0] == 'presence']) == n + 1
    session['_egx_presence'] = (datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(minutes=11)).timestamp()
    cx.apres_requete(rep)
    assert len([e for e in ECRITS if e[0] == 'presence']) == n + 2
with app.test_request_context('/tableau'):
    session['_uid'] = sa.id
    cx.apres_requete(rep)
assert len([e for e in ECRITS if e[0] == 'presence']) == n + 2
ok('dernière activité : une écriture toutes les 10 minutes au plus ; super admin non suivi')

# ---------------------------------------------------------------- statuts et tableau
maint = datetime.now(timezone.utc).replace(tzinfo=None)
assert cx.statut_client(None, maint) == 'jamais' and cx.statut_client(maint - timedelta(days=3), maint) == 'actif'
assert cx.statut_client(maint - timedelta(days=20), maint) == 'a_relancer' and cx.statut_client(maint - timedelta(days=45), maint) == 'inactif'
yao.last_login = maint - timedelta(days=22)                      # ancienne donnée (avant le suivi)
lignes = {l['client'].id: l for l in cx.tableau(maint)}
assert lignes[cl.id]['statut'] == 'actif' and lignes[cl.id]['comptes'] == 2 and lignes[cl.id]['actifs7'] == 2
assert lignes[cl.id]['echecs7'] == 2 and lignes[cl.id]['qui'].id in (awa.id, kofi.id)
assert lignes[cl2.id]['statut'] == 'a_relancer' and lignes[cl3.id]['statut'] == 'jamais'
ordre = [l['client'].reference for l in cx.tableau(maint)]
assert ordre.index('FER') < ordre.index('SOD') and ordre.index('JAM') < ordre.index('SOD'), 'les clients qui décrochent en premier'
ok('tableau : actifs 7 / 30 j, dernière connexion (qui), échecs, statut ; clients à relancer et jamais connectés en tête')

# ---------------------------------------------------------------- pages (super admin seulement)
def code(vue, url, uid, *a):
    with app.test_request_context(url):
        session['_uid'] = uid
        try:
            r = vue(*a)
            return getattr(r, 'status_code', 200), r
        except HTTPException as e:
            return e.code, None


assert code(cx.vue_generale, '/super-admin/connexions/', awa.id)[0] == 404
assert code(cx.client, f'/super-admin/connexions/client/{cl.id}', awa.id, cl.id)[0] == 404
assert code(cx.vue_generale, '/super-admin/connexions/', sa.id)[0] == 200
g, ctx = RENDUS[-1]
assert g == 'egalyx/connexions_vue.html' and ctx['kpi']['clients'] == 3 and ctx['kpi']['relancer'] == 1
assert code(cx.vue_generale, '/super-admin/connexions/?statut=jamais', sa.id)[0] == 200 and [l['client'].reference for l in RENDUS[-1][1]['lignes']] == ['JAM']
c, r = code(cx.vue_generale, '/super-admin/connexions/?format=csv', sa.id)
texte = r.get_data(as_text=True)
assert 'SODEMI essai' in texte and 'À relancer' in texte and texte.startswith('﻿Client;')
assert code(cx.client, f'/super-admin/connexions/client/{cl.id}?jours=7', sa.id, cl.id)[0] == 200
g, ctx = RENDUS[-1]
assert g == 'egalyx/connexions_client.html' and ctx['jours'] == 7 and ctx['kpi']['connexions'] == 2 and ctx['kpi']['echecs'] == 2
assert {e['ip']: e['nb'] for e in ctx['ips']} == {'185.1.1.1': 1, '—': 1} and '<svg' in str(ctx['svg'])
assert [l['u'].username for l in ctx['lignes']][:2] in (['awa', 'kofi'], ['kofi', 'awa'])
assert code(cx.client, '/super-admin/connexions/client/999', sa.id, 999)[0] == 404
ok('pages : réservées au super admin ; vue de tous les clients, filtre, export CSV ; détail client (jours, IP, utilisateurs)')
print('FIN', flush=True)
