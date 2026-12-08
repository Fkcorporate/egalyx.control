"""
Diagnostic express (module « diagnostic_express », sur activation du super admin) — pour les petites organisations.

Version 2 : 27 questions en 6 sections, chacune avec une aide. À partir des réponses, l'outil prépare en un clic :
  - une NOUVELLE cartographie « Diagnostic express » (aucune cartographie existante n'est modifiée) ;
  - les risques pertinents (bibliothèque sectorielle + risques propres aux PME), cotés selon les réponses, avec les
    textes du pays cités (Côte d'Ivoire, UEMOA, CEMAC, France) ;
  - un responsable proposé par risque, à désigner nommément depuis la synthèse ;
  - les contrôles types de chaque risque, un plan d'action pour les 5 risques prioritaires, jusqu'à 6 indicateurs ;
  - une synthèse d'une page pour le dirigeant et la comparaison avec le diagnostic précédent.
On peut enregistrer ses réponses en brouillon et reprendre plus tard.
Le moteur (questions, risques, cotations) est dans diagnostic_moteur.py, partagé avec le diagnostic gratuit du site.
"""
from datetime import date, datetime, timedelta

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user

from egalyx.commun import journaliser
from egalyx.excellence import enregistrer_preferences, preferences, requis
from egalyx.excellence.diagnostic_moteur import (CONTROLES_PME, QUESTIONS, REPONSES_VALIDES, RISQUES_PME,  # noqa: F401
                                                 SECTEURS_CHOIX, actions_prioritaires, comparer, completer, proposer,
                                                 sections)

CODE = 'diagnostic_express'
DROIT = 'can_use_diagnostic'
bp = Blueprint('diagnostic', __name__, url_prefix='/risques/diagnostic-express')
PLAN_TERMINE = ('termine', 'terminee', 'realise', 'realisee', 'cloture', 'cloturee')
NB_KRI = 6


def _etat(cid):
    e = preferences(cid, 'diagnostic_express', {}) or {}
    return {'executions': list(e.get('executions') or []), 'brouillon': e.get('brouillon')}


def _sauver(cid, etat):
    enregistrer_preferences(cid, 'diagnostic_express', etat)


def _meta(r, **valeurs):
    from models import marquer_json_modifie
    md = dict(r.metadonnees or {}) if isinstance(getattr(r, 'metadonnees', None), dict) else {}
    md.update(valeurs)
    r.metadonnees = md
    try:
        marquer_json_modifie(r, 'metadonnees')
    except Exception:  # noqa: BLE001
        pass


def appliquer(cid, rep, auteur_id, aujourdhui=None):
    """Crée la cartographie, les risques, les contrôles, le plan d'action et les KRI (sans commit). Renvoie un résumé."""
    import models as m
    from egalyx.bibliotheque import CODES, creer_controles, prochaine_reference
    from egalyx.bibliotheque_donnees import IMPACT_TXT, PROBA_TXT
    auj = aujourdhui or date.today()
    prop = proposer(rep)
    auteur = m.db.session.get(m.User, auteur_id) if auteur_id else None
    responsable = auteur_id if auteur is not None and getattr(auteur, 'client_id', None) == cid else None   # pas le super admin
    carto = m.Cartographie(nom=f"Diagnostic express du {auj.strftime('%d/%m/%Y')}", client_id=cid, created_by=auteur_id,
                           description="Cartographie préparée par le diagnostic express à partir des réponses du "
                                       "questionnaire. Les cotations sont des valeurs de départ, à ajuster.")
    m.db.session.add(carto)
    m.db.session.flush()
    refs, crees = set(), {}
    for o in prop:
        prefixe = CODES.get(o['cle'][0], 'PME') if o['cle'][0] != 'pme' else 'PME'
        ref = prochaine_reference(cid, prefixe, refs)
        refs.add(ref)
        r = m.Risque(reference=ref, intitule=o['intitule'], categorie=o['categorie'],
                     description=f"Proposé par le diagnostic express ({o['raison']}). Référentiel : {o['referentiel']}. "
                                 f"Responsable proposé : {o['responsable']}.",
                     cause_racine=o['cause'], consequences=o['consequences'], impact=IMPACT_TXT[o['impact']],
                     probabilite=PROBA_TXT[o['probabilite']], cartographie_id=carto.id, client_id=cid,
                     created_by=auteur_id, statut='actif')
        try:
            r.metadonnees = {'source': 'diagnostic_express', 'cle': list(o['cle']), 'importe_le': datetime.utcnow().isoformat(),
                             'responsable_propose': o['responsable'], 'referentiel': o['referentiel']}
        except Exception:  # noqa: BLE001
            pass
        for meth in ('calculer_score_risque', 'calculer_niveau_criticite'):
            try:
                getattr(r, meth)()
            except Exception:  # noqa: BLE001
                pass
        m.db.session.add(r)
        m.db.session.flush()
        crees[o['cle']] = r
        if o['cle'][0] == 'pme':
            for n, (nom, type_, freq) in enumerate(CONTROLES_PME[o['cle'][1]], 1):
                m.db.session.add(m.DispositifMaitrise(reference=f'DM-{ref}-{n:03d}', nom=nom, type_dispositif=type_,
                                                      nature='Manuel', frequence=freq, statut='actif', risque_id=r.id,
                                                      client_id=cid, created_by=auteur_id,
                                                      description="Contrôle proposé par le diagnostic express : adaptez-le "
                                                                  "et désignez un responsable."))
        else:
            creer_controles(cid, r, o['intitule'], auteur_id)
    plans = []
    for i, a in enumerate(actions_prioritaires(prop), 1):
        risque = crees[prop[i - 1]['cle']]
        pa = m.PlanAction(reference=f"PA-DX{carto.id}-{i:02d}", nom=a['action'][:200],
                          description=f"{a['action']}\nResponsable proposé : {a['responsable']}.",
                          date_debut=auj, date_fin_prevue=auj + timedelta(days=90 if i <= 3 else 180), statut='en_attente',
                          pourcentage_realisation=0, priorite='haute' if i <= 3 else 'moyenne', risque_id=risque.id,
                          responsable_id=responsable, created_by=auteur_id, client_id=cid)
        m.db.session.add(pa)
        plans.append(pa)
    kris = []
    for o in prop:   # du plus critique au moins critique
        if not o.get('kri') or len(kris) >= NB_KRI:
            continue
        nom, unite, alerte, critique = o['kri']
        if any(k.nom == nom for k in kris):
            continue
        k = m.KRI(nom=nom, unite_mesure=unite, seuil_alerte=alerte, seuil_critique=critique, sens_evaluation_seuil='superieur',
                  frequence_mesure='mensuelle', type_indicateur='kri', est_actif=True, client_id=cid, risque_id=crees[o['cle']].id,
                  responsable_mesure_id=responsable, created_by=auteur_id,
                  description=f"Indicateur proposé par le diagnostic express pour : {o['intitule']}.")
        m.db.session.add(k)
        kris.append(k)
    m.db.session.flush()
    return {'cartographie': carto, 'risques': list(crees.values()), 'plans': plans, 'kris': kris, 'proposition': prop}


def affecter_responsable(cid, risque, user_id):
    """Désigne un responsable pour un risque du diagnostic et ses actions, contrôles et indicateurs."""
    import models as m
    _meta(risque, responsable_id=user_id)
    for modele, champ in ((m.PlanAction, 'responsable_id'), (m.DispositifMaitrise, 'responsable_id'), (m.KRI, 'responsable_mesure_id')):
        for o in modele.query.filter_by(risque_id=risque.id).all():
            if getattr(o, 'client_id', cid) == cid and hasattr(o, champ):
                setattr(o, champ, user_id)


def _avancement_plans(cid, carto_id):
    import models as m
    pas = [p for p in m.PlanAction.query.filter_by(client_id=cid).all() if (p.reference or '').startswith(f'PA-DX{carto_id}-')]
    return len(pas), sum(1 for p in pas if (p.statut or '').lower() in PLAN_TERMINE)


@bp.route('/', methods=['GET', 'POST'])
@requis(CODE, DROIT)
def questionnaire(cid):
    import models as m
    etat = _etat(cid)
    historique = etat['executions']
    ctx = {'sections': sections(), 'questions': QUESTIONS, 'historique': historique, 'manquantes': [],
           'brouillon': etat['brouillon']}
    if request.method == 'POST':
        rep = {q[0]: request.form.get(q[0]) for q in QUESTIONS}
        etape = request.form.get('etape')
        if etape == 'brouillon':
            etat['brouillon'] = {'le': datetime.utcnow().isoformat(timespec='minutes'),
                                 'reponses': {k: v for k, v in rep.items() if v in REPONSES_VALIDES[k]}}
            _sauver(cid, etat)
            m.db.session.commit()
            flash('Brouillon enregistré : vous pourrez reprendre vos réponses plus tard.', 'success')
            return redirect(url_for('diagnostic.questionnaire'))
        manquantes = [q for q, v in rep.items() if v not in REPONSES_VALIDES[q]]
        if manquantes:
            flash(f'Merci de répondre à toutes les questions ({len(manquantes)} sans réponse).', 'warning')
            return render_template('egalyx/exc_diagnostic.html', **dict(ctx, rep=rep, manquantes=manquantes))
        if etape != 'creer':
            prop = proposer(rep)
            return render_template('egalyx/exc_diagnostic_apercu.html', rep=rep, prop=prop,
                                   actions=actions_prioritaires(prop), questions=QUESTIONS)
        res = appliquer(cid, rep, current_user.id)
        etat['executions'] = (historique + [{'le': datetime.utcnow().isoformat(timespec='minutes'),
                                             'cartographie_id': res['cartographie'].id, 'reponses': rep,
                                             'nb_risques': len(res['risques']), 'version': 2}])[-20:]
        etat['brouillon'] = None
        _sauver(cid, etat)
        journaliser('diagnostic_express', {'cartographie_id': res['cartographie'].id, 'risques': len(res['risques'])},
                    client_id=cid)
        m.db.session.commit()
        flash('Diagnostic terminé : cartographie, contrôles, plan d’action et indicateurs créés.', 'success')
        return redirect(url_for('diagnostic.synthese', carto_id=res['cartographie'].id))
    if request.args.get('effacer') == 'brouillon' and etat['brouillon']:
        etat['brouillon'] = None
        _sauver(cid, etat)
        m.db.session.commit()
        return redirect(url_for('diagnostic.questionnaire'))
    rep = {}
    if etat['brouillon'] and request.args.get('reprendre', '1') != '0':
        rep = dict(etat['brouillon'].get('reponses') or {})
    elif request.args.get('depuis') and historique:     # refaire le diagnostic à partir des réponses précédentes
        rep = dict(historique[-1].get('reponses') or {})
    return render_template('egalyx/exc_diagnostic.html', **dict(ctx, rep=rep))


def _execution(cid, carto_id):
    hist = _etat(cid)['executions']
    for i, h in enumerate(hist):
        if h.get('cartographie_id') == carto_id:
            return h, (hist[i - 1] if i > 0 else None)
    return None, None


@bp.route('/synthese/<int:carto_id>', methods=['GET', 'POST'])
@requis(CODE, DROIT)
def synthese(cid, carto_id):
    import models as m
    h, precedent = _execution(cid, carto_id)
    carto = m.db.session.get(m.Cartographie, carto_id)
    if carto is None or carto.client_id != cid or h is None:
        abort(404)
    risques = [r for r in m.Risque.query.filter_by(cartographie_id=carto_id).all() if r.client_id == cid]
    utilisateurs = sorted([u for u in m.User.query.filter_by(client_id=cid).all() if getattr(u, 'is_active', True)],
                          key=lambda u: (u.username or '').lower())
    ids_valides = {u.id for u in utilisateurs}
    if request.method == 'POST':
        n = 0
        for r in risques:
            v = request.form.get(f'resp_{r.id}', '')
            if not v.isdigit() or int(v) not in ids_valides:
                continue
            if (r.metadonnees or {}).get('responsable_id') != int(v):
                affecter_responsable(cid, r, int(v))
                n += 1
        m.db.session.commit()
        flash(f'{n} responsable(s) désigné(s) : actions, contrôles et indicateurs mis à jour.' if n else 'Aucun changement.',
              'success' if n else 'info')
        return redirect(url_for('diagnostic.synthese', carto_id=carto_id))
    rep = completer(h['reponses'])
    prop = proposer(rep)
    par_intitule = {r.intitule: r for r in risques}
    lignes = []
    for o in prop:
        r = par_intitule.get(o['intitule'])
        lignes.append({'o': o, 'risque': r, 'responsable_id': ((r.metadonnees or {}).get('responsable_id') if r else None)})
    comp = None
    if precedent:
        comp = comparer(proposer(completer(precedent['reponses'])), prop)
        comp['plans'], comp['plans_termines'] = _avancement_plans(cid, precedent['cartographie_id'])
        comp['le'] = precedent['le']
    nb_plans, termines = _avancement_plans(cid, carto_id)
    return render_template('egalyx/exc_diagnostic_synthese.html', carto=carto, prop=prop, lignes=lignes,
                           actions=actions_prioritaires(prop), risques=risques, nb_plans=nb_plans, plans_termines=termines,
                           utilisateurs=utilisateurs, comp=comp, date=h['le'], pays=dict(QUESTIONS[0][3]).get(rep['pays']))


def enregistrer(app):
    app.register_blueprint(bp)
