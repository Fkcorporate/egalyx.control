"""
Objectifs stratégiques (module « objectifs_strategiques », sur activation du super admin).
Chaque objectif du plan de la direction est relié aux risques de la cartographie qui le menacent : la direction voit
d'un coup d'œil quels objectifs sont exposés. Les risques ne sont pas modifiés (lien rangé dans l'objectif).
"""
from datetime import datetime

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user

from egalyx.commun import journaliser
from egalyx.excellence import peut, requis, risques_actifs, score_risque

CODE = 'objectifs_strategiques'
VOIR, GERER = 'can_view_objectifs', 'can_manage_objectifs'
bp = Blueprint('objectifs', __name__, url_prefix='/pilotage/objectifs')


def _m():
    import models
    return models


def couleur(score):
    if score is None:
        return '#94A3B8'
    return '#DC2626' if score >= 15 else ('#F59E0B' if score >= 8 else '#0D9488')


def exposition(objectif, risques_par_id):
    """Risques liés (triés du plus critique au moins critique) et niveau d'exposition de l'objectif."""
    liste = [risques_par_id[i] for i in (objectif.risques_ids or []) if i in risques_par_id]
    liste.sort(key=lambda r: -(score_risque(r) or 0))
    pire = max((score_risque(r) or 0 for r in liste), default=0)
    niveau = 'forte' if pire >= 15 else ('moyenne' if pire >= 8 else ('faible' if liste else 'non évaluée'))
    return liste, niveau


def _objectif(cid, oid):
    o = _m().db.session.get(_m().ObjectifStrategique, oid)
    if o is None or o.client_id != cid:
        abort(404)
    return o


@bp.route('/')
@requis(CODE, VOIR, GERER)
def liste(cid):
    m = _m()
    objectifs = [o for o in m.ObjectifStrategique.query.filter_by(client_id=cid).all() if o.statut != 'abandonne']
    objectifs.sort(key=lambda o: (o.axe or '', o.intitule or ''))
    par_id = {r.id: r for r in risques_actifs(cid)}
    cartes = []
    for o in objectifs:
        rs, niveau = exposition(o, par_id)
        cartes.append({'o': o, 'risques': rs, 'niveau': niveau})
    exposes = sum(1 for c in cartes if c['niveau'] == 'forte')
    return render_template('egalyx/exc_objectifs.html', cartes=cartes, exposes=exposes, couleur=couleur,
                           score=score_risque, gerer=peut(CODE, GERER, cid=cid))


@bp.route('/nouveau', methods=['GET', 'POST'])
@bp.route('/<int:oid>/modifier', methods=['GET', 'POST'])
@requis(CODE, GERER)
def formulaire(cid, oid=None):
    m = _m()
    o = _objectif(cid, oid) if oid else None
    risques = sorted(risques_actifs(cid), key=lambda r: -(score_risque(r) or 0))
    users = [u for u in m.User.query.filter_by(client_id=cid).all() if getattr(u, 'is_active', True)]
    if request.method == 'POST':
        intitule = (request.form.get('intitule') or '').strip()[:300]
        if not intitule:
            flash("L'intitulé est obligatoire.", 'warning')
            return redirect(request.url)
        if o is None:
            o = m.ObjectifStrategique(client_id=cid, created_by=current_user.id, statut='actif')
            m.db.session.add(o)
        ids_valides = {r.id for r in risques}
        o.intitule = intitule
        o.description = (request.form.get('description') or '').strip() or None
        o.axe = (request.form.get('axe') or '').strip()[:150] or None
        o.indicateur = (request.form.get('indicateur') or '').strip()[:300] or None
        try:
            o.avancement = max(0, min(100, int(request.form.get('avancement') or 0)))
        except ValueError:
            o.avancement = 0
        try:
            o.echeance = datetime.strptime(request.form.get('echeance') or '', '%Y-%m-%d').date()
        except ValueError:
            o.echeance = None
        rid = request.form.get('responsable_id', type=int)
        o.responsable_id = rid if rid in {u.id for u in users} else None
        o.risques_ids = [i for i in (request.form.getlist('risques', type=int)) if i in ids_valides]
        o.statut = request.form.get('statut') if request.form.get('statut') in ('actif', 'atteint', 'abandonne') else 'actif'
        o.updated_at = datetime.utcnow()
        journaliser('objectif_strategique', {'intitule': intitule}, client_id=cid)
        m.db.session.commit()
        flash('Objectif enregistré.', 'success')
        return redirect(url_for('objectifs.liste'))
    return render_template('egalyx/exc_objectif_form.html', o=o, risques=risques, users=users, score=score_risque,
                           couleur=couleur)


def enregistrer(app):
    app.register_blueprint(bp)
