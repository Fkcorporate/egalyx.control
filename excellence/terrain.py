"""
Relevés terrain hors ligne (module « releves_terrain », sur activation du super admin).

Sur téléphone, l'auditeur ou le contrôleur saisit un inventaire de caisse ou un constat même SANS RÉSEAU : le relevé
(et ses photos, réduites sur l'appareil) est gardé dans le téléphone, puis envoyé automatiquement au retour du réseau.
Un identifiant créé sur l'appareil empêche les doublons si l'envoi est répété. Au bureau, le relevé se consulte et peut
devenir un incident en un clic.
Seule la page de saisie est gardée sur l'appareil (son propre service worker, limité à /terrain/saisie) ; les relevés
envoyés sont effacés du téléphone.
"""
import base64
import re
from datetime import datetime

from flask import Blueprint, Response, abort, flash, jsonify, redirect, render_template, request, url_for
from flask_login import current_user

from egalyx.commun import journaliser
from egalyx.excellence import peut, requis

CODE = 'releves_terrain'
SAISIR, VOIR = 'can_use_releves_terrain', 'can_view_releves_terrain'
bp = Blueprint('terrain', __name__, url_prefix='/terrain')
PHOTO_MAX = 2 * 1024 * 1024
PHOTOS_MAX = 6
COUPURES = [10000, 5000, 2000, 1000, 500]
UUID = re.compile(r'^[A-Za-z0-9-]{8,64}$')

SW = r"""
const CACHE = 'egalyx-terrain-v1';
const PAGE = '/terrain/saisie';
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.add(PAGE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('egalyx-terrain') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.pathname !== PAGE) return;
  e.respondWith(fetch(e.request).then(r => { const c = r.clone(); if (r.ok && !r.redirected && new URL(r.url).pathname === PAGE) caches.open(CACHE).then(x => x.put(PAGE, c)); return r; })
    .catch(() => caches.match(PAGE)));
});
"""


def _m():
    import models
    return models


def total_caisse(donnees):
    """Total compté (coupures × quantités + pièces) et écart au solde théorique."""
    d = donnees or {}
    total = 0.0
    for c in COUPURES:
        try:
            total += c * max(0, int(float(d.get(f'b{c}') or 0)))
        except (TypeError, ValueError):
            pass
    try:
        total += max(0.0, float(d.get('pieces') or 0))
    except (TypeError, ValueError):
        pass
    try:
        theorique = float(d.get('theorique')) if d.get('theorique') not in (None, '') else None
    except (TypeError, ValueError):
        theorique = None
    return total, (total - theorique) if theorique is not None else None


def decoder_photo(texte):
    """« data:image/jpeg;base64,… » → (octets, type) ou None si invalide ou trop lourd."""
    m = re.match(r'^data:(image/(?:jpeg|png));base64,([A-Za-z0-9+/=]+)$', texte or '')
    if not m:
        return None
    try:
        octets = base64.b64decode(m.group(2), validate=True)
    except Exception:  # noqa: BLE001
        return None
    if len(octets) > PHOTO_MAX:
        return None
    if not (octets.startswith(b'\xff\xd8\xff') or octets.startswith(b'\x89PNG')):
        return None
    return octets, m.group(1)


def _date(texte):
    try:
        return datetime.fromisoformat((texte or '').replace('Z', '+00:00')).replace(tzinfo=None)
    except ValueError:
        return None


def _nombre(v):
    try:
        x = float(v)
        return x if x == x else None
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------- saisie (téléphone)
@bp.route('/saisie')
@requis(CODE, SAISIR)
def saisie(cid):
    m = _m()
    audits = [a for a in m.Audit.query.filter_by(client_id=cid).all()
              if not getattr(a, 'is_archived', False) and (a.statut or '').lower() not in ('termine', 'terminé', 'cloture', 'clos', 'annule')]
    audits.sort(key=lambda a: a.reference or '')
    r = render_template('egalyx/exc_terrain_saisie.html', audits=audits[:200], coupures=COUPURES)
    resp = Response(r)
    resp.headers['Cache-Control'] = 'no-store'
    return resp


@bp.route('/sw.js')
def service_worker():
    r = Response(SW, mimetype='application/javascript')
    r.headers['Service-Worker-Allowed'] = '/terrain/'
    r.headers['Cache-Control'] = 'no-cache'
    return r


@bp.route('/api/jeton')
@requis(CODE, SAISIR)
def jeton(cid):
    from flask_wtf.csrf import generate_csrf
    return jsonify({'jeton': generate_csrf()})


@bp.route('/api/releves', methods=['POST'])
@requis(CODE, SAISIR)
def recevoir(cid):
    m = _m()
    d = request.get_json(silent=True) or {}
    uid = str(d.get('uuid') or '')
    if not UUID.match(uid):
        return jsonify({'ok': False, 'erreur': 'identifiant invalide'}), 400
    deja = m.ReleveTerrain.query.filter_by(client_id=cid, uuid_local=uid).first()
    if deja is not None:
        return jsonify({'ok': True, 'id': deja.id, 'deja': True})
    type_ = d.get('type') if d.get('type') in ('inventaire_caisse', 'constat') else 'constat'
    donnees = d.get('donnees') if isinstance(d.get('donnees'), dict) else {}
    donnees = {str(k)[:40]: (str(v)[:4000] if not isinstance(v, (int, float)) else v) for k, v in list(donnees.items())[:60]}
    signature = d.get('signature')
    if isinstance(signature, str) and len(signature) < 300_000 and signature.startswith('data:image/png;base64,'):
        donnees['signature'] = signature
    if type_ == 'inventaire_caisse':
        total, ecart = total_caisse(donnees)
        donnees['total'], donnees['ecart'] = total, ecart
    audit_id = d.get('audit_id') if isinstance(d.get('audit_id'), int) else None
    if audit_id:
        a = m.db.session.get(m.Audit, audit_id)
        audit_id = a.id if a is not None and a.client_id == cid else None
    r = m.ReleveTerrain(client_id=cid, uuid_local=uid, type_releve=type_, titre=str(d.get('titre') or '')[:300] or None,
                        lieu=str(d.get('lieu') or '')[:200] or None, audit_id=audit_id, donnees=donnees,
                        latitude=_nombre(d.get('lat')), longitude=_nombre(d.get('lon')), saisi_le=_date(d.get('saisi_le')),
                        recu_le=datetime.utcnow(), auteur_id=current_user.id, statut='recu')
    m.db.session.add(r)
    m.db.session.flush()
    n = 0
    for p in (d.get('photos') or [])[:PHOTOS_MAX]:
        res = decoder_photo(p)
        if res:
            m.db.session.add(m.PhotoReleveTerrain(client_id=cid, releve_id=r.id, type_mime=res[1], donnees=res[0]))
            n += 1
    journaliser('releve_terrain', {'id': r.id, 'type': type_, 'photos': n}, client_id=cid)
    m.db.session.commit()
    return jsonify({'ok': True, 'id': r.id})


# ---------------------------------------------------------------- consultation (bureau)
def _visibles(cid):
    m = _m()
    tous = m.ReleveTerrain.query.filter_by(client_id=cid).all()
    if peut(CODE, VOIR, cid=cid) and (current_user.has_permission(VOIR) or getattr(current_user, 'role', '') in ('admin', 'super_admin')
                                     or getattr(current_user, 'is_client_admin', False)):
        return tous
    return [r for r in tous if r.auteur_id == current_user.id]


@bp.route('/')
@requis(CODE, SAISIR, VOIR)
def liste(cid):
    releves = sorted(_visibles(cid), key=lambda r: r.recu_le or datetime.min, reverse=True)
    return render_template('egalyx/exc_terrain_liste.html', releves=releves, peut_saisir=peut(CODE, SAISIR, cid=cid))


def _releve(cid, rid):
    r = _m().db.session.get(_m().ReleveTerrain, rid)
    if r is None or r.client_id != cid or r not in _visibles(cid):
        abort(404)
    return r


@bp.route('/<int:rid>', methods=['GET', 'POST'])
@requis(CODE, SAISIR, VOIR)
def detail(cid, rid):
    m = _m()
    r = _releve(cid, rid)
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'incident' and not r.incident_id:
            d = r.donnees or {}
            if r.type_releve == 'inventaire_caisse':
                titre = f"Écart de caisse — {r.lieu or 'relevé terrain'}"
                desc = f"Inventaire de caisse du {(r.saisi_le or r.recu_le).strftime('%d/%m/%Y %H:%M')} : total compté {d.get('total')}, écart {d.get('ecart')}."
            else:
                titre = (r.titre or 'Constat terrain')[:200]
                desc = d.get('description') or titre
            inc = m.Incident(reference=f'INC-T{r.id:05d}', titre=titre, description=desc, gravite='moyenne', statut='ouvert',
                             type_incident='operationnel', source='releve_terrain', date_occurrence=r.saisi_le or r.recu_le,
                             date_detection=r.recu_le, client_id=cid, created_by=current_user.id, declare_par_id=current_user.id)
            m.db.session.add(inc)
            m.db.session.flush()
            r.incident_id, r.statut = inc.id, 'traite'
            flash('Incident créé à partir du relevé.', 'success')
        elif action == 'traite':
            r.statut = 'traite'
            flash('Relevé marqué comme traité.', 'success')
        journaliser('releve_terrain_suite', {'id': r.id, 'action': action}, client_id=cid)
        m.db.session.commit()
        return redirect(url_for('terrain.detail', rid=r.id))
    photos = m.PhotoReleveTerrain.query.filter_by(releve_id=r.id).all()
    return render_template('egalyx/exc_terrain_detail.html', r=r, photos=photos, coupures=COUPURES,
                           auteur=m.db.session.get(m.User, r.auteur_id) if r.auteur_id else None)


@bp.route('/<int:rid>/photo/<int:pid>')
@requis(CODE, SAISIR, VOIR)
def photo(cid, rid, pid):
    m = _m()
    r = _releve(cid, rid)
    p = m.db.session.get(m.PhotoReleveTerrain, pid)
    if p is None or p.releve_id != r.id:
        abort(404)
    resp = Response(bytes(p.donnees), mimetype=p.type_mime or 'image/jpeg')
    resp.headers['X-Content-Type-Options'] = 'nosniff'
    resp.headers['Cache-Control'] = 'private, max-age=3600'
    return resp


def enregistrer(app):
    app.register_blueprint(bp)
    try:                       # l'API de réception est appelée en JSON avec l'en-tête X-CSRFToken (protection conservée)
        from egalyx.commun import exempter_controle_ancien
        exempter_controle_ancien(app, ['terrain.service_worker'])
    except Exception:  # noqa: BLE001
        pass
