"""Photo de profil gardée en base (et non plus en fichier effacé à chaque déploiement), sur le faux ORM strict.
Lancé par tests/test_photo_profil.py dans un processus à part ; finit par FIN."""
import io
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faux_models_stricts as F  # noqa: E402

M = F.installer()
from flask import Flask, session  # noqa: E402
from werkzeug.datastructures import FileStorage  # noqa: E402
from werkzeug.exceptions import HTTPException  # noqa: E402

app = Flask('essai', instance_path=tempfile.mkdtemp())
app.secret_key = 'x'
app.add_url_rule('/profil', 'profil_utilisateur', lambda: '')
from egalyx import photo_profil as pp  # noqa: E402
app.register_blueprint(pp.bp)
db = M.db


def ok(msg):
    print('OK', msg, flush=True)


def ajouter(o):
    db.session.add(o)
    return o


def png(couleur=(200, 30, 30), taille=(400, 300)):
    from PIL import Image
    b = io.BytesIO()
    Image.new('RGB', taille, couleur).save(b, 'PNG')
    return b.getvalue()


cl = ajouter(M.Client(nom='Essai', reference='T01', is_active=True))
autre = ajouter(M.Client(nom='Autre', reference='T02', is_active=True))
u = ajouter(M.User(username='awa', email='a@x', role='utilisateur', client_id=cl.id, is_active=True))
collegue = ajouter(M.User(username='kofi', email='k@x', role='utilisateur', client_id=cl.id, is_active=True))
etranger = ajouter(M.User(username='zed', email='z@x', role='utilisateur', client_id=autre.id, is_active=True))


def deposer(fichier=None, retirer=False):
    data = {'retour': '/profil'}
    if retirer:
        data['retirer'] = '1'
    else:
        data['photo'] = FileStorage(io.BytesIO(fichier), filename='moi.png', content_type='image/png')
    with app.test_request_context('/compte/photo/', method='POST', data=data, content_type='multipart/form-data'):
        session['_uid'] = u.id
        return pp.deposer()


def voir(uid, qui):
    with app.test_request_context(f'/compte/photo/{uid}'):
        session['_uid'] = qui.id
        try:
            r = pp.voir(uid)
            r.direct_passthrough = False
            return r.status_code, r.get_data()
        except HTTPException as e:
            return e.code, None


# dépôt : en base, aucun fichier
deposer(png())
lignes = M.PhotoProfil.query.filter_by(user_id=u.id).all()
assert len(lignes) == 1 and lignes[0].donnees[:8] == b'\x89PNG\r\n\x1a\n' and lignes[0].updated_at
assert not os.path.exists(os.path.join(app.instance_path, 'avatars', f'user_{u.id}.png')), 'plus de fichier sur le disque'
from PIL import Image  # noqa: E402
assert Image.open(io.BytesIO(lignes[0].donnees)).size == (256, 256)
ok('photo déposée : enregistrée en base (PNG 256 × 256), aucun fichier sur le disque')

# « redémarrage » : le dossier instance est vidé, la photo reste
import shutil  # noqa: E402
shutil.rmtree(app.instance_path, ignore_errors=True)
with app.test_request_context('/'):
    session['_uid'] = u.id
    url = pp.photo_url(u)
assert url and f'/compte/photo/{u.id}' in url and 'v=' in url
code, octets = voir(u.id, u)
assert code == 200 and octets == lignes[0].donnees
assert voir(u.id, collegue)[0] == 200 and voir(u.id, etranger)[0] == 404
ok('après un redéploiement (disque vidé) : photo toujours affichée ; visible par la même organisation seulement')

# remplacement : une seule ligne, nouvelle version d'URL
ancienne = lignes[0].donnees
import time  # noqa: E402
time.sleep(1.1)
deposer(png((10, 120, 200)))
lignes = M.PhotoProfil.query.filter_by(user_id=u.id).all()
assert len(lignes) == 1 and lignes[0].donnees != ancienne
with app.test_request_context('/'):
    url2 = pp.photo_url(u)
assert url2 != url
ok('changement de photo : remplacée (une seule ligne), nouvelle URL pour que le navigateur la recharge')

# retrait
deposer(retirer=True)
assert M.PhotoProfil.query.filter_by(user_id=u.id).first() is None and voir(u.id, u)[0] == 404
with app.test_request_context('/'):
    assert pp.photo_url(u) is None
ok('retrait : supprimée de la base, initiales affichées')

# ancienne photo restée sur le disque (déposée avant la mise à jour) : reprise en base
os.makedirs(os.path.join(app.instance_path, 'avatars'), exist_ok=True)
ancien = os.path.join(app.instance_path, 'avatars', f'user_{collegue.id}.png')
with open(ancien, 'wb') as f:
    f.write(pp.preparer(png((0, 160, 60))))
with app.test_request_context('/'):
    assert pp.photo_url(collegue)
code, octets = voir(collegue.id, collegue)
assert code == 200 and M.PhotoProfil.query.filter_by(user_id=collegue.id).first().donnees == octets and not os.path.exists(ancien)
ok('photo déposée avant la mise à jour : reprise en base à sa première lecture, puis fichier retiré')

# fichiers refusés
for mauvais in (b'<svg xmlns="http://www.w3.org/2000/svg"/>', b'GIF89a....', b''):
    try:
        pp.preparer(mauvais)
        raise AssertionError('refus attendu')
    except ValueError:
        pass
ok('SVG, GIF et fichier vide refusés')
print('FIN')
