"""
Chiffrage des risques (module « chiffrage_risques », sur activation du super admin).

Pour chaque risque, l'organisation saisit trois chiffres compréhensibles par un non-spécialiste :
  - combien de fois par an il se produit en moyenne (0,2 = une fois tous les cinq ans) ;
  - ce que coûte habituellement un événement ;
  - ce que coûte un événement grave (le cas qui arrive une fois sur vingt).
Le moteur simule des milliers d'années (fréquence : loi de Poisson ; coût d'un événement : loi log-normale calée sur
les deux montants) et donne la perte moyenne, la perte d'une mauvaise année (1 sur 20) et d'une très mauvaise année
(1 sur 100), la probabilité de dépasser l'appétence en montant, et la contribution de chaque risque.
Les données vivent dans une table à part (QuantificationRisque) : fiche risque, cotations et matrices inchangées.
"""
import math
from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user
from markupsafe import Markup

from egalyx.commun import journaliser
from egalyx.excellence import (devise, enregistrer_preferences, garde, montant, peut, preferences, requis,
                               risques_actifs)

CODE = 'chiffrage_risques'
VOIR, GERER = 'can_view_chiffrage', 'can_manage_chiffrage'
Z95 = 1.6448536269514722          # quantile 95 % de la loi normale
N_SIMULATIONS = 20000
bp = Blueprint('chiffrage', __name__, url_prefix='/risques/chiffrage')


def _m():
    import models
    return models


# ====================================================================== moteur (pur, testé)
FREQUENCE_MAX = 365.0        # au-delà, ce n'est plus un « événement » mais un flux : à chiffrer autrement


def parametres_valides(frequence, median, extreme):
    try:
        f, med = float(frequence), float(median)
    except (TypeError, ValueError):
        return False
    return 0 < f <= FREQUENCE_MAX and med > 0 and math.isfinite(med)


def sigma(median, extreme):
    """Dispersion de la loi log-normale : le coût « grave » est le quantile 95 % d'un événement."""
    try:
        med, ext = float(median), float(extreme)
    except (TypeError, ValueError):
        return 0.8
    if not ext or ext <= med:
        return 0.8                       # valeur prudente quand le cas grave n'est pas renseigné
    return min(max(math.log(ext / med) / Z95, 0.05), 3.0)


def simuler(params, n=N_SIMULATIONS, graine=7, appetence=None, classes=40):
    """params : [{'id', 'intitule', 'frequence', 'median', 'extreme'}] → résultats. Même graine : mêmes chiffres."""
    import numpy as np
    rng = np.random.default_rng(graine)
    total = np.zeros(n)
    contributions = []
    for p in params:
        if not parametres_valides(p.get('frequence'), p.get('median'), p.get('extreme')):
            continue
        lam, med = float(p['frequence']), float(p['median'])
        sig = sigma(med, p.get('extreme'))
        k = rng.poisson(lam, n)
        tirages = rng.lognormal(math.log(med), sig, int(k.sum()))
        idx = np.repeat(np.arange(n), k)
        pertes = np.bincount(idx, weights=tirages, minlength=n) if len(tirages) else np.zeros(n)
        total += pertes
        contributions.append({'id': p.get('id'), 'intitule': p.get('intitule'), 'frequence': lam, 'median': med,
                              'extreme': p.get('extreme'), 'moyenne': float(pertes.mean()),
                              'p99': float(np.percentile(pertes, 99))})
    if not contributions:
        return None
    contributions.sort(key=lambda c: -c['p99'])
    res = {'n': n, 'moyenne': float(total.mean()), 'p95': float(np.percentile(total, 95)),
           'p99': float(np.percentile(total, 99)), 'mediane': float(np.percentile(total, 50)),
           'contributions': contributions, 'appetence': appetence, 'p_depasse': None}
    if appetence:
        res['p_depasse'] = float((total > float(appetence)).mean())
    haut = float(np.percentile(total, 99.7)) or 1.0
    h, bords = np.histogram(np.clip(total, 0, haut), bins=classes, range=(0, haut))
    res['histogramme'] = {'effectifs': [int(x) for x in h], 'bords': [float(x) for x in bords]}
    return res


def svg_histogramme(res, dev=''):
    """Histogramme des pertes annuelles en SVG (aucune bibliothèque côté navigateur)."""
    h = res['histogramme']
    eff, bords = h['effectifs'], h['bords']
    W, H = 860, 250
    haut = bords[-1] or 1
    mx = max(eff) or 1
    bw = W / len(eff)
    parts = [f'<svg viewBox="-10 0 {W + 20} {H + 42}" width="100%" role="img" aria-label="Distribution des pertes annuelles">',
             f'<line x1="0" y1="{H}" x2="{W}" y2="{H}" stroke="#CBD5E1"/>']
    for i, c in enumerate(eff):
        hh = c / mx * (H - 34)
        coul = '#DC2626' if bords[i] >= res['p99'] else ('#F59E0B' if bords[i] >= res['p95'] else '#3B82F6')
        parts.append(f'<rect x="{i * bw + 1:.1f}" y="{H - hh:.1f}" width="{max(bw - 2, 1):.1f}" height="{hh:.1f}" rx="2" fill="{coul}"/>')
    reperes = [(res['moyenne'], 'Perte moyenne', '#0F172A', 16), (res['p95'], '1 an sur 20', '#B45309', 16),
               (res['p99'], '1 an sur 100', '#B91C1C', 16)]
    if res.get('appetence'):
        reperes.append((float(res['appetence']), 'Appétence', '#0D9488', 32))
    for v, lib, c, y in reperes:
        x = min(v / haut, 1) * W
        parts.append(f'<line x1="{x:.1f}" y1="6" x2="{x:.1f}" y2="{H}" stroke="{c}" stroke-width="2" stroke-dasharray="5 4"/>'
                     f'<text x="{x + 4:.1f}" y="{y}" font-size="12" fill="{c}" font-weight="600">{lib}</text>')
    for k in range(6):
        v = haut * k / 5
        ancre = 'start' if k == 0 else ('end' if k == 5 else 'middle')
        parts.append(f'<text x="{W * k / 5:.0f}" y="{H + 17}" font-size="11" fill="#64748B" text-anchor="{ancre}">'
                     f'{montant(v)}</text>')
    parts.append(f'<text x="{W / 2}" y="{H + 37}" font-size="12" fill="#64748B" text-anchor="middle">'
                 f'Pertes annuelles simulées ({dev})</text></svg>')
    return Markup(''.join(parts))


# ====================================================================== données
def _quantifications(cid):
    m = _m()
    return {q.risque_id: q for q in m.QuantificationRisque.query.filter_by(client_id=cid).all()}


def _params(cid):
    qs = _quantifications(cid)
    out = []
    for r in risques_actifs(cid):
        q = qs.get(r.id)
        if q is not None and parametres_valides(q.frequence_an, q.montant_median, q.montant_extreme):
            out.append({'id': r.id, 'intitule': f'{r.reference} — {r.intitule}', 'frequence': q.frequence_an,
                        'median': q.montant_median, 'extreme': q.montant_extreme})
    return out


def _nombre(v):
    v = (v or '').strip().replace(' ', '').replace(' ', '').replace(',', '.')
    if not v:
        return None
    try:
        x = float(v)
    except ValueError:
        return None
    return x if x >= 0 and math.isfinite(x) else None


# ====================================================================== pages
@bp.route('/')
@requis(CODE, VOIR, GERER)
def accueil(cid):
    reg = preferences(cid, 'chiffrage', {'appetence': None})
    params = _params(cid)
    res = simuler(params, appetence=reg.get('appetence')) if params else None
    # « et si » : un risque, une fréquence et/ou des montants modifiés
    et_si = None
    rid = request.args.get('risque', type=int)
    if res and rid:
        modifies = []
        cible = None
        for p in params:
            p2 = dict(p)
            if p['id'] == rid:
                cible = p2
                for cle, arg in (('frequence', 'frequence'), ('median', 'median'), ('extreme', 'extreme')):
                    x = _nombre(request.args.get(arg))
                    if x is not None:
                        p2[cle] = x
            modifies.append(p2)
        if cible is not None:
            apres = simuler(modifies, appetence=reg.get('appetence'))
            if apres:
                et_si = {'risque': cible, 'avant': res, 'apres': apres,
                         'delta_moyenne': (apres['moyenne'] / res['moyenne'] - 1) * 100 if res['moyenne'] else 0,
                         'delta_p99': (apres['p99'] / res['p99'] - 1) * 100 if res['p99'] else 0,
                         'cout': _nombre(request.args.get('cout'))}
    dev = devise(cid)
    return render_template('egalyx/exc_chiffrage.html', res=res, svg=svg_histogramme(res, dev) if res else None,
                           et_si=et_si, params=params, nb_risques=len(risques_actifs(cid)), reglages=reg, dev=dev,
                           gerer=peut(CODE, GERER, cid=cid), montant=montant, cid=cid)


@bp.route('/saisie', methods=['GET', 'POST'])
@requis(CODE, GERER)
def saisie(cid):
    m = _m()
    risques = sorted(risques_actifs(cid), key=lambda r: (r.reference or ''))
    qs = _quantifications(cid)
    if request.method == 'POST':
        n = 0
        trop = []
        for r in risques:
            f = _nombre(request.form.get(f'f_{r.id}'))
            if f is not None and f > FREQUENCE_MAX:
                trop.append(r.reference)
                f = FREQUENCE_MAX
            med = _nombre(request.form.get(f'm_{r.id}'))
            ext = _nombre(request.form.get(f'x_{r.id}'))
            q = qs.get(r.id)
            if f is None and med is None and ext is None:
                if q is not None:                       # tout effacé : le risque sort du chiffrage
                    m.db.session.delete(q)
                    n += 1
                continue
            if q is None:
                q = m.QuantificationRisque(client_id=cid, risque_id=r.id)
                m.db.session.add(q)
            if (q.frequence_an, q.montant_median, q.montant_extreme) != (f, med, ext):
                q.frequence_an, q.montant_median, q.montant_extreme = f, med, ext
                q.updated_by = current_user.id
                q.updated_at = datetime.utcnow()
                n += 1
        appetence = _nombre(request.form.get('appetence'))
        reg = preferences(cid, 'chiffrage', {'appetence': None})
        if reg.get('appetence') != appetence:
            enregistrer_preferences(cid, 'chiffrage', {'appetence': appetence})
            n += 1
        journaliser('chiffrage_risques', {'modifications': n}, client_id=cid)
        m.db.session.commit()
        if trop:
            flash(f"Fréquence ramenée à {FREQUENCE_MAX:g} fois par an pour : {', '.join(trop[:10])}.", 'warning')
        flash(f'{n} modification(s) enregistrée(s).', 'success')
        return redirect(url_for('chiffrage.accueil'))
    return render_template('egalyx/exc_chiffrage_saisie.html', risques=risques, qs=qs, dev=devise(cid),
                           reglages=preferences(cid, 'chiffrage', {'appetence': None}))


def enregistrer(app):
    app.register_blueprint(bp)
