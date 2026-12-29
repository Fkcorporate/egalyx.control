"""
outils/parcours_complet.py — le « robot » : ouvre TOUTES les pages et adresses de l'application et échoue si l'une plante.

Ce qu'il fait, sur une base vide qu'il remplit lui-même avec les données de démonstration (aucune donnée réelle) :
  1. crée la démonstration (deux organisations de démo, ministère, supervision) et un administrateur ayant tous les droits ;
  2. ouvre chaque page en lecture (GET), avec de vrais identifiants pris dans la base de démo ;
  3. envoie un formulaire vide à chaque adresse d'envoi (POST) : aucune ne doit planter (exception non rattrapée) ;
     celles qui répondent elles-mêmes « 500 » au lieu de « requête incorrecte » sont signalées, sans bloquer ;
  4. déroule quelques scénarios métier (changement de statut d'une action de veille, rapports PDF) ;
  5. affiche les erreurs (adresse, message, fichier et ligne) et se termine avec le code 1 s'il y en a.

Lancé par GitHub à chaque envoi de code et chaque nuit (.github/workflows/verification.yml). En local :
    DATABASE_URL=sqlite:////tmp/egalyx_parcours.db SECRET_KEY=essai python outils/parcours_complet.py
Les adresses qui suppriment, réinitialisent ou envoient des e-mails ne reçoivent pas de formulaire (liste EXCLURE_POST).
"""
import json
import os
import re
import sys
import time
import traceback

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RACINE)
sys.path.insert(0, RACINE)
os.environ.setdefault('SECRET_KEY', 'parcours-complet')
if not os.environ.get('DATABASE_URL'):
    os.environ['DATABASE_URL'] = 'sqlite:////tmp/egalyx_parcours_complet.db'
    if os.path.exists('/tmp/egalyx_parcours_complet.db'):
        os.remove('/tmp/egalyx_parcours_complet.db')

import app as A  # noqa: E402
import models as M  # noqa: E402
from models import db  # noqa: E402
from egalyx.double_auth import CLE_SESSION  # noqa: E402

app = A.app
app.config.update(TESTING=True, WTF_CSRF_ENABLED=False, PROPAGATE_EXCEPTIONS=False)
TRACES = []


@app.errorhandler(Exception)
def _capture(e):  # noqa: ANN001
    from werkzeug.exceptions import HTTPException
    if isinstance(e, HTTPException):
        return e
    TRACES.append(traceback.format_exc())
    return 'ERREUR', 500


# ------------------------------------------------------------------ 1. base de démonstration
with app.app_context():
    db.create_all()
    from egalyx.demo import creer_demo
    # deux organisations de démonstration : les défauts entre clients (contrainte commune à toute la base, données
    # d'une organisation visibles dans une autre) n'apparaissent qu'à partir de la 2e. Le parcours se fait avec la 2e.
    res1 = creer_demo(db)
    res = creer_demo(db, graine=8)
    client = res[0] if isinstance(res, tuple) else res
    client1 = res1[0] if isinstance(res1, tuple) else res1
    for module, fonction in (('egalyx.demo_ministere', 'creer_demo_ministere'),
                             ('egalyx.demo_supervision', 'creer_demo_supervision')):
        try:
            getattr(__import__(module, fromlist=[fonction]), fonction)(db)
        except Exception as e:  # noqa: BLE001 — module absent ou démo déjà là : le parcours continue
            db.session.rollback()
            print(f'(démo {module} non créée : {e})')
    CID = client.id
    admin = M.User.query.filter_by(client_id=CID, is_client_admin=True).first()
    if admin is None:
        rapport = res[2] if isinstance(res, tuple) and len(res) > 2 else res
        print('❌ La démonstration n’a pas créé d’administrateur (base déjà utilisée ? utilisez une base vide).')
        print('   Bilan de la démonstration :', [x for x in (rapport or []) if isinstance(x, tuple) and not x[1]] or rapport)
        sys.exit(1)
    DROITS = {p: True for p in set(re.findall(r"'(can_[a-z_]+)'", open('app.py', encoding='utf-8').read()))}
    admin.permissions = dict(DROITS)
    M.marquer_json_modifie(admin, 'permissions')
    admin1 = M.User.query.filter_by(client_id=client1.id, is_client_admin=True).first()
    if admin1 is not None:
        admin1.permissions = dict(DROITS)
        M.marquer_json_modifie(admin1, 'permissions')
    for u in M.User.query.all():
        u.totp_actif = True
    db.session.commit()
    UID = admin.id
    UID1 = admin1.id if admin1 is not None else None
    IDS = {}
    for mapper in db.Model.registry.mappers:
        cls = mapper.class_
        if not hasattr(cls, '__tablename__') or not hasattr(cls, 'id'):
            continue
        try:
            q = cls.query.filter_by(client_id=CID) if hasattr(cls, 'client_id') else cls.query
            o = q.first()
            if o is not None:
                IDS[cls.__name__.lower()] = o.id
                IDS[cls.__tablename__.lower()] = o.id
        except Exception:  # noqa: BLE001
            db.session.rollback()

CORRESP = {
    'audit_id': 'audit', 'risque_id': 'risque', 'cartographie_id': 'cartographie', 'kri_id': 'kri', 'incident_id': 'incident',
    'veille_id': 'veillereglementaire', 'action_id': 'actionconformite', 'plan_id': 'planaction', 'constatation_id': 'constatation',
    'recommandation_id': 'recommandation', 'feuille_id': 'feuilletravail', 'campagne_id': 'campagneevaluation', 'processus_id': 'processus',
    'user_id': 'user', 'direction_id': 'direction', 'service_id': 'service', 'dispositif_id': 'dispositifmaitrise',
    'questionnaire_id': 'questionnaire', 'pca_id': 'plancontinuite', 'tiers_id': 'tiers', 'imp_id': 'importexecutionbudgetaire',
    'programme_id': 'programmebudgetaire', 'mission_id': 'missionaudit', 'alerte_id': 'signalement', 'sous_action_id': 'sousaction',
}


def valeur(nom, endpoint):
    if nom in CORRESP and CORRESP[nom] in IDS:
        return IDS[CORRESP[nom]]
    base = nom[:-3] if nom.endswith('_id') else nom
    for k, v in IDS.items():
        if k.replace('_', '') == base.replace('_', ''):
            return v
    if nom == 'id':
        for s in reversed(endpoint.split('_')):
            for k, v in IDS.items():
                if s and k.startswith(s.rstrip('s')):
                    return v
    return 1


def adresse(regle):
    url = regle.rule
    for a in regle.arguments:
        conv = type(regle._converters.get(a)).__name__ if regle._converters.get(a) else None
        v = valeur(a, regle.endpoint) if conv in (None, 'IntegerConverter') else 'x'
        url = re.sub(r'<(?:[^:<>]+:)?' + a + '>', str(v), url)
    return url


cl = app.test_client()


UTILISATEUR_COURANT = [None]


def connecter(uid=None):
    uid = uid or UID
    UTILISATEUR_COURANT[0] = uid
    with cl.session_transaction() as s:
        s['_user_id'] = str(uid); s['_fresh'] = True; s[CLE_SESSION] = uid


connecter()
ERREURS = []
AVERTISSEMENTS = []


def appeler(methode, url, endpoint, **kw):
    n0 = len(TRACES)
    try:
        rep = getattr(cl, methode)(url, **kw)
        code, corps = rep.status_code, rep.data[:300].decode('utf-8', 'replace').replace('\n', ' ')
    except Exception:  # noqa: BLE001
        code, corps = 'EXC', ''
        TRACES.append(traceback.format_exc())
    if code == 500 or code == 'EXC':
        tb = TRACES[-1] if len(TRACES) > n0 else ''
        derniere = [l for l in tb.strip().splitlines() if l.strip()][-1:] or [corps]
        lieu = [l.strip() for l in tb.splitlines() if RACINE in l][-1:] or ['']
        e = {'methode': methode.upper(), 'url': url, 'endpoint': endpoint, 'erreur': derniere[0][:300],
             'lieu': lieu[0].replace(RACINE + '/', '')[:200]}
        # Lecture : toute erreur bloque. Formulaire vide : seul un plantage non prévu (exception non rattrapée) bloque ;
        # une adresse qui répond elle-même « 500 » à un formulaire vide est seulement signalée.
        (ERREURS if (methode == 'get' or tb or code == 'EXC') else AVERTISSEMENTS).append(e)
        connecter(UTILISATEUR_COURANT[0])                    # une erreur peut avoir cassé la session
    return code


EXCLURE_GET = re.compile(r'(logout|deconnexion|supprimer|delete|archiver|restaurer|export.*ical|sync|webhook|stream|/static/|'
                         r'reset|desactiver|activer|toggle|purge|vider|test-email|envoyer)', re.I)
EXCLURE_POST = re.compile(r'(logout|deconnexion|supprimer|delete|purge|vider|corbeille|reinitialis|reset|webhook|stream|/static/|'
                          r'test-email|envoyer|licence|double-auth|2fa|password|mot-de-passe|impersonat|switch|changer-client|'
                          r'installation|restauration|sauvegarde|backup)', re.I)

t0 = time.time()
regles = sorted(app.url_map.iter_rules(), key=lambda r: r.rule)
# ------------------------------------------------------------------ 2. toutes les pages en lecture
n_get = 0
if UID1:                                    # d'abord avec l'organisation 1 (elle crée ses réglages par défaut)…
    connecter(UID1)
    for r in regles:
        if 'GET' in r.methods and r.endpoint != 'static' and not EXCLURE_GET.search(r.rule):
            appeler('get', adresse(r), r.endpoint)
    connecter()
for r in regles:                            # … puis tout, avec l'organisation 2
    if 'GET' in r.methods and r.endpoint != 'static' and not EXCLURE_GET.search(r.rule):
        appeler('get', adresse(r), r.endpoint); n_get += 1
# ------------------------------------------------------------------ 3. formulaires envoyés vides
n_post = 0
for r in regles:
    if 'POST' in r.methods and not EXCLURE_POST.search(r.rule):
        appeler('post', adresse(r), r.endpoint, data={}); n_post += 1


# ------------------------------------------------------------------ 4. scénarios métier
def scenario(nom, fonction):
    with app.app_context():                     # les formulaires vides ont pu modifier l'administrateur de démo
        u = db.session.get(M.User, UID)
        u.is_active = True; u.client_id = CID; u.totp_actif = True; u.is_client_admin = True
        u.permissions = dict(DROITS); M.marquer_json_modifie(u, 'permissions')
        db.session.commit()
    connecter()
    try:
        fonction()
    except AssertionError as e:
        ERREURS.append({'methode': 'SCÉNARIO', 'url': nom, 'endpoint': '', 'erreur': str(e) or 'vérification non tenue', 'lieu': ''})
    except Exception:  # noqa: BLE001
        ERREURS.append({'methode': 'SCÉNARIO', 'url': nom, 'endpoint': '', 'erreur': traceback.format_exc().strip().splitlines()[-1], 'lieu': ''})


def statut_action_veille():
    from datetime import date, timedelta
    with app.app_context():
        v = M.VeilleReglementaire(titre='Texte de démonstration (parcours)', client_id=CID, created_by=UID, statut='en_vigueur',
                                  impact_estime='moyen')
        db.session.add(v); db.session.flush()
        a = M.ActionConformite(veille_id=v.id, description='Action de démonstration', responsable_id=UID, client_id=CID,
                               date_echeance=date.today() + timedelta(days=10), statut='a_faire')
        db.session.add(a); db.session.commit()
        aid = a.id
    for st in ('en_cours', 'termine', 'a_faire'):
        rep = cl.post(f'/veille/action/modifier-statut/{aid}', data={'statut': st})
        assert rep.status_code in (200, 302), f'changement de statut « {st} » : réponse {rep.status_code}'
        with app.app_context():
            assert db.session.get(M.ActionConformite, aid).statut == st, f'le statut « {st} » n’est pas enregistré'


def rapports_pdf():
    for url in ('/veille/rapport/pdf', '/veille/export/pdf'):
        rep = cl.get(url)
        assert rep.status_code == 200 and rep.data[:4] == b'%PDF', f'{url} : pas de PDF (réponse {rep.status_code} {rep.headers.get("Location", "")})'


if any(r.rule == '/veille/action/modifier-statut/<int:action_id>' for r in regles):
    scenario('veille : changement de statut d’une action', statut_action_veille)
scenario('veille : rapports PDF', rapports_pdf)

# ------------------------------------------------------------------ 5. bilan
print(f'\n{n_get} pages ouvertes, {n_post} formulaires envoyés, scénarios déroulés en {time.time() - t0:.0f} s')
if AVERTISSEMENTS:
    print(f'\n⚠️  {len(AVERTISSEMENTS)} avertissement(s) — formulaire vide refusé avec le code 500 au lieu de 400 (non bloquant) :')
    for e in AVERTISSEMENTS:
        print(f"  {e['methode']:8} {e['url']}  —  {e['erreur'][:140]}")
if ERREURS:
    print(f'\n❌ {len(ERREURS)} ERREUR(S) :')
    for e in ERREURS:
        print(f"  {e['methode']:8} {e['url']}\n           {e['erreur']}\n           {e['lieu']}")
    json.dump(ERREURS, open(os.environ.get('PARCOURS_SORTIE', '/tmp/parcours_erreurs.json'), 'w'), ensure_ascii=False, indent=1)
    sys.exit(1)
print('✅ Aucune erreur.')
