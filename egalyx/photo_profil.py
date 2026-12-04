"""
egalyx/photo_profil.py — photo de profil de chaque utilisateur.

  - Chacun dépose ou retire sa photo depuis « Mon profil » (PNG, JPEG ou WebP, 2 Mo au plus).
  - L'image est recadrée en carré et réencodée en PNG 256 × 256 (Pillow) : aucun contenu malveillant ne passe,
    les métadonnées (position GPS de la photo…) sont supprimées. SVG refusé.
  - Gardée EN BASE (table photos_profil) : avant, elle était un fichier instance/avatars/user_<id>.png, effacé à chaque
    déploiement ou redémarrage sur Render sans disque persistant (« la photo ne se sauvegarde pas »). Une ancienne photo
    encore présente sur le disque est reprise en base à sa première lecture.
  - Servie seulement aux utilisateurs de la même organisation et au super admin.
  - Affichée dans l'en-tête, le menu mobile et le profil ; ailleurs, initiales sur fond coloré.
"""
import io
import logging
import os
from datetime import datetime

from flask import Blueprint, abort, current_app, flash, g, redirect, request, send_file, url_for
from flask_login import current_user

from egalyx.commun import est_super_admin, journaliser

bp = Blueprint('photo_profil', __name__, url_prefix='/compte/photo')
journal = logging.getLogger(__name__)

TAILLE_MAX = 2 * 1024 * 1024
COTE = 256
SIGNATURES = {b'\x89PNG\r\n\x1a\n': 'png', b'\xff\xd8\xff': 'jpg', b'RIFF': 'webp'}


def _dossier():
    d = os.path.join(current_app.instance_path, 'avatars')
    os.makedirs(d, exist_ok=True)
    return d


def _chemin(uid):
    return os.path.join(_dossier(), f'user_{int(uid)}.png')


def preparer(contenu):
    if not contenu:
        raise ValueError('Fichier vide.')
    if len(contenu) > TAILLE_MAX:
        raise ValueError('Photo trop lourde : 2 Mo au maximum.')
    fmt = next((f for sig, f in SIGNATURES.items() if contenu.startswith(sig)), None)
    if fmt == 'webp' and contenu[8:12] != b'WEBP':
        fmt = None
    if fmt is None:
        raise ValueError('Format non accepté : PNG, JPEG ou WebP.')
    try:
        from PIL import Image, ImageOps
    except ImportError:
        if fmt != 'png':
            raise ValueError('Ce serveur n\'accepte que les photos PNG (bibliothèque Pillow absente).')
        return contenu
    try:
        # formats limités : jamais d'EPS/PostScript, que Pillow confierait à Ghostscript (alerte Upload2Shell, nov. 2026)
        img = Image.open(io.BytesIO(contenu), formats=('PNG', 'JPEG', 'WEBP'))
        img.load()
    except Exception:  # noqa: BLE001
        raise ValueError('Image illisible.')
    if img.width * img.height > 40_000_000:
        raise ValueError('Image trop grande.')
    img = ImageOps.exif_transpose(img)            # photo de téléphone : bonne orientation
    img = ImageOps.fit(img.convert('RGB'), (COTE, COTE), method=Image.LANCZOS)
    sortie = io.BytesIO()
    img.save(sortie, 'PNG', optimize=True)
    return sortie.getvalue()


def _m():
    import models
    return models


def _fichier_ancien(uid):
    """Photo déposée avant le passage en base (fichier), ou None."""
    try:
        p = _chemin(uid)
        return p if os.path.exists(p) else None
    except Exception:  # noqa: BLE001
        return None


def _ligne(uid):
    m = _m()
    return m.PhotoProfil.query.filter_by(user_id=int(uid)).first() if hasattr(m, 'PhotoProfil') else None


def lire(uid):
    """(octets PNG, date de mise à jour) ou (None, None). Reprend en base une photo restée sur le disque."""
    try:
        x = _ligne(uid)
        if x is not None:
            return x.donnees, x.updated_at
    except Exception as e:  # noqa: BLE001
        journal.warning('photo de profil : lecture en base impossible (%r)', e)
        _annuler()
        x = None
    p = _fichier_ancien(uid)
    if p is None:
        return None, None
    with open(p, 'rb') as f:
        donnees = f.read()
    quand = datetime.utcfromtimestamp(os.path.getmtime(p))
    if ecrire(uid, donnees, quand):
        _commit()
    return donnees, quand


def ecrire(uid, donnees, quand=None):
    """Enregistre la photo en base (sans valider). Rend True si c'est fait ; à défaut, la garde en fichier."""
    try:
        m = _m()
        x = _ligne(uid)
        if x is None:
            x = m.PhotoProfil(user_id=int(uid), donnees=donnees, updated_at=quand or datetime.utcnow())
            m.db.session.add(x)
        else:
            x.donnees, x.updated_at = donnees, quand or datetime.utcnow()
        m.db.session.flush()
        _supprimer_fichier(uid)
        return True
    except Exception as e:  # noqa: BLE001  — table absente (migration non passée) : ancien comportement
        journal.warning('photo de profil : enregistrement en base impossible, fichier utilisé (%r)', e)
        _annuler()
        with open(_chemin(uid), 'wb') as sortie:
            sortie.write(donnees)
        return False


def retirer(uid):
    try:
        x = _ligne(uid)
        if x is not None:
            _m().db.session.delete(x)
            _m().db.session.flush()
    except Exception:  # noqa: BLE001
        _annuler()
    _supprimer_fichier(uid)


def _supprimer_fichier(uid):
    p = _fichier_ancien(uid)
    if p:
        try:
            os.remove(p)
        except OSError:
            pass


def _annuler():
    try:
        _m().db.session.rollback()
    except Exception:  # noqa: BLE001
        pass


def _version(uid):
    """Date de la photo (pour l'URL, donc le cache du navigateur), mémorisée le temps de la requête."""
    cache = g.setdefault('_egalyx_photos', {}) if g else {}
    if uid not in cache:
        quand = None
        try:
            x = _ligne(uid)                     # « donnees » est différée : l'image n'est pas chargée ici
            if x is not None:
                quand = x.updated_at or datetime(2026, 1, 1)
        except Exception:  # noqa: BLE001
            _annuler()
        if quand is None:
            p = _fichier_ancien(uid)
            quand = datetime.utcfromtimestamp(os.path.getmtime(p)) if p else None
        cache[uid] = quand
    return cache[uid]


def photo_url(u):
    """URL de la photo (avec version pour le cache) ou None."""
    try:
        uid = getattr(u, 'id', None)
        if not uid:
            return None
        quand = _version(uid)
        if quand is not None:
            return url_for('photo_profil.voir', uid=uid, v=int(quand.timestamp()))
    except Exception:  # noqa: BLE001
        pass
    return None


def initiales(u):
    nom = ' '.join(x for x in (getattr(u, 'prenom', None), getattr(u, 'nom', None)) if x) or getattr(u, 'username', '') or '?'
    morceaux = [m for m in nom.replace('.', ' ').replace('_', ' ').split() if m]
    return ''.join(m[0] for m in morceaux[:2]).upper() or '?'


@bp.route('/', methods=['POST'])
def deposer():
    if not getattr(current_user, 'is_authenticated', False):
        abort(401)
    retour = request.form.get('retour') or request.referrer or url_for('profil_utilisateur')
    if request.form.get('retirer') == '1':
        retirer(current_user.id)
        journaliser('photo_profil_retiree', {})
        _commit()
        flash('Photo de profil retirée.', 'info')
        return redirect(retour)
    f = request.files.get('photo')
    if not f or not f.filename:
        flash('Choisissez une photo.', 'warning')
        return redirect(retour)
    try:
        donnees = preparer(f.read(TAILLE_MAX + 1))
    except ValueError as e:
        flash(str(e), 'warning')
        return redirect(retour)
    ecrire(current_user.id, donnees)
    journaliser('photo_profil_modifiee', {})
    _commit()
    flash('Photo de profil enregistrée.', 'success')
    return redirect(retour)


def _commit():
    try:
        from models import db
        db.session.commit()
    except Exception:  # noqa: BLE001
        pass


@bp.route('/<int:uid>')
def voir(uid):
    if not getattr(current_user, 'is_authenticated', False):
        abort(404)
    if uid != current_user.id and not est_super_admin():
        from models import db, User
        cible = db.session.get(User, uid)
        if cible is None or cible.client_id != getattr(current_user, 'client_id', None):
            abort(404)
    donnees, _quand = lire(uid)
    if not donnees:
        abort(404)
    r = send_file(io.BytesIO(donnees), mimetype='image/png', max_age=86400)
    r.headers['X-Content-Type-Options'] = 'nosniff'
    return r


def enregistrer(app):
    from egalyx.commun import exempter_controle_ancien
    with app.app_context():                        # table créée au besoin (en plus de la migration 0021)
        try:
            m = _m()
            m.PhotoProfil.__table__.create(m.db.engine, checkfirst=True)
        except Exception:  # noqa: BLE001
            pass
    app.register_blueprint(bp)
    exempter_controle_ancien(app, {'photo_profil.deposer', 'photo_profil.voir'})
    app.jinja_env.globals['photo_url'] = photo_url
    app.jinja_env.globals['initiales'] = initiales
