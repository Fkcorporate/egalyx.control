"""
egalyx/maitrise_proposee.py — proposition de note de maîtrise pour les risques budgétaires (option super admin
« budget_maitrise_proposee », éteinte par défaut).

Principe : l'outil PROPOSE une note (échelle 1 à 5 de l'organisation), avec son explication ; la personne qui évalue décide.
Si elle retient une autre note que la proposition, elle doit dire pourquoi : la note proposée, la note retenue et la
justification sont gardées dans l'évaluation et inscrites au journal.

Règle (mêmes seuils pour toutes les organisations ; le seuil d'anomalies se règle dans les réglages du contrôle budgétaire) :
  - pas de contrôle automatique pour ce risque, aucun contrôle réalisé, ou contrôle non applicable → pas de proposition ;
  - anomalie sur un risque de fraude (paiement hors chaîne, double paiement, compte bancaire multiple) → 2 ;
  - taux d'anomalies au-delà du seuil (15 % des engagements contrôlés par défaut) → 2 ;
  - contrôle de ce risque testé et jugé inefficace (efficacité ≤ 2/5) → 2 ;
  - quelques anomalies, sous le seuil → 3 ;
  - aucune anomalie mais incident déclaré sur ce risque dans les 12 derniers mois → 3 ;
  - aucune anomalie et contrôle testé efficace (efficacité ≥ 4/5, vérification datée) → 4 ;
  - aucune anomalie, contrôle jamais testé → 3, « à confirmer par un test de contrôle ».
5/5 (excellent) n'est jamais proposé : c'est un jugement que seule la personne qui évalue peut porter.
"""
from datetime import datetime, timedelta

from flask import flash, g, has_request_context, redirect, request
from flask_login import current_user

from egalyx.commun import journaliser

CODE_OPTION = 'budget_maitrise_proposee'
SEUIL_DEFAUT = 15            # % des engagements contrôlés
FRAUDE = {'BUD-04', 'BUD-05', 'BUD-07'}
LIBELLES = {1: 'Contrôle inexistant', 2: 'Contrôle faible', 3: 'Contrôle modéré', 4: 'Contrôle bon', 5: 'Contrôle excellent'}


def _m():
    import models
    return models


def _norm(t):
    return ' '.join((t or '').strip().lower().split())


def option_active(cid):
    try:
        from egalyx import options_client
        return options_client.active(cid, CODE_OPTION)
    except Exception:  # noqa: BLE001
        return False


def seuil(cid):
    try:
        from egalyx.budget import reglages_org
        v = reglages_org(cid).get('seuil_maitrise')
        v = float(v) if v not in (None, '') else SEUIL_DEFAUT
        return v if 1 <= v <= 100 else SEUIL_DEFAUT
    except Exception:  # noqa: BLE001
        return SEUIL_DEFAUT


def risque_budgetaire(risque):
    """(code BUD-xx, liste des contrôles automatiques) si c'est un risque type du contrôle budgétaire, sinon None."""
    if risque is None:
        return None
    m = _m()
    carto = m.db.session.get(m.Cartographie, risque.cartographie_id) if getattr(risque, 'cartographie_id', None) else None
    if carto is None or not (carto.nom or '').startswith('Risques budgétaires'):
        return None
    from egalyx import budget_donnees as bd
    t = _norm(risque.intitule)
    for code, _cat, intitule, *_reste, tests in bd.RISQUES:
        if _norm(intitule) == t:
            return code, list(tests)
    return None


def dernier_import(cid):
    m = _m()
    return (m.ImportExecutionBudgetaire.query.filter_by(client_id=cid, statut='analyse')
            .order_by(m.ImportExecutionBudgetaire.created_at.desc(), m.ImportExecutionBudgetaire.id.desc()).first())


def _date(d):
    return d.strftime('%d/%m/%Y') if d else '—'


def _n(v):
    return f'{float(v):g}'.replace('.', ',')


def _pc(v):
    return f'{v:.1f} %'.replace('.', ',') if v is not None else '—'


def calculer(risque, aujourdhui=None, forcer=False):
    """Proposition pour ce risque, ou None (option éteinte, risque hors contrôle budgétaire).
    {'note': int|None, 'libelle', 'motif', 'elements': [str], 'code', 'import_id', 'seuil'}"""
    if risque is None or (not forcer and not option_active(risque.client_id)):
        return None
    rb = risque_budgetaire(risque)
    if rb is None:
        return None
    code, tests = rb
    m = _m()
    aujourdhui = aujourdhui or datetime.utcnow()
    s = seuil(risque.client_id)
    out = {'note': None, 'libelle': None, 'motif': '', 'elements': [], 'code': code, 'import_id': None, 'seuil': s}
    if not tests:
        out['motif'] = 'Aucun contrôle automatique ne couvre ce risque : évaluez-le sur pièces.'
        return out
    imp = dernier_import(risque.client_id)
    if imp is None:
        out['motif'] = 'Aucun contrôle de l’exécution budgétaire n’a encore été réalisé : importez une exécution.'
        return out
    out['import_id'] = imp.id
    res = imp.resultats or {}
    applicables = [res[t] for t in tests if t in res and res[t].get('applicable')]
    if not applicables:
        manque = sorted({c for t in tests for c in ((res.get(t) or {}).get('manque') or [])})
        out['motif'] = ('Contrôle non applicable sur le dernier fichier' + (f' (colonne(s) manquante(s) : {", ".join(manque)})' if manque else '')
                        + ' : pas de proposition.')
        return out
    nb = sum(int(r.get('nb') or 0) for r in applicables)
    montant = sum(float(r.get('montant') or 0) for r in applicables)
    lignes = int(imp.nb_lignes or 0)
    taux = (100.0 * nb / lignes) if lignes else None
    titres = ', '.join(r.get('titre', '') for r in applicables)
    fichier = f'contrôle du {_date(imp.date_extraction or imp.created_at)} (« {imp.nom_fichier or "fichier"} »)'
    out['elements'].append(f'{nb} anomalie(s) sur {lignes} engagement(s) contrôlé(s) ({_pc(taux)}) — {titres} ; {fichier}.')
    if montant:
        from egalyx.budget import fr
        out['elements'].append(f'Montant concerné : {fr(montant)}.')
    # contrôles du risque testés sur pièces (efficacité réelle et date de vérification)
    disp = m.DispositifMaitrise.query.filter_by(risque_id=risque.id).all()
    testes = [d for d in disp if not d.is_archived and d.efficacite_reelle and d.date_derniere_verification
              and d.date_derniere_verification >= (aujourdhui.date() - timedelta(days=548))]
    inefficaces = [d for d in testes if d.efficacite_reelle <= 2]
    efficaces = [d for d in testes if d.efficacite_reelle >= 4]
    if testes:
        out['elements'].append(f'{len(testes)} contrôle(s) testé(s) sur pièces : '
                               + ', '.join(f'« {d.nom[:60]} » {d.efficacite_reelle}/5' for d in testes[:3]) + '.')
    else:
        out['elements'].append('Aucun contrôle de ce risque n’a été testé sur pièces dans les 18 derniers mois.')
    incidents = m.Incident.query.filter(m.Incident.risque_id == risque.id,
                                        m.Incident.date_occurrence >= aujourdhui - timedelta(days=365)).count()
    if incidents:
        out['elements'].append(f'{incidents} incident(s) déclaré(s) sur ce risque dans les 12 derniers mois.')

    if nb and code in FRAUDE:
        note, motif = 2, 'Des anomalies existent sur un risque de fraude : la maîtrise ne peut pas être jugée suffisante.'
    elif taux is not None and taux >= s:
        note, motif = 2, f'Le taux d’anomalies ({_pc(taux)}) dépasse le seuil d’alerte de {s:g} %.'
    elif inefficaces:
        note, motif = 2, 'Un contrôle de ce risque a été testé et jugé inefficace.'
    elif nb:
        note, motif = 3, 'Quelques anomalies, sous le seuil d’alerte : le contrôle fonctionne en partie.'
    elif incidents:
        note, motif = 3, 'Aucune anomalie dans le fichier, mais le risque s’est produit (incident déclaré).'
    elif efficaces:
        note, motif = 4, 'Aucune anomalie et contrôle testé efficace sur pièces.'
    else:
        note, motif = 3, 'Aucune anomalie dans le fichier, mais le contrôle n’a pas été testé : à confirmer par un test de contrôle.'
    out.update(note=note, libelle=LIBELLES[note], motif=motif)
    return out


def pour_risque(risque):
    """Version mise en cache pour la requête (appelée par les gabarits)."""
    if risque is None:
        return None
    if not has_request_context():
        return calculer(risque)
    cache = request.environ.setdefault('egalyx.maitrise_proposee', {})     # une requête = un calcul par risque
    if risque.id not in cache:
        try:
            cache[risque.id] = calculer(risque)
        except Exception:  # noqa: BLE001
            cache[risque.id] = None
    return cache[risque.id]


# ====================================================================== contrôle de l'écart à l'enregistrement
# (point d'entrée, champ de la note pour chaque phase, champ de la phase précédente quand « 0 = identique »)
CHAMPS = {
    'evaluer_risque_triphase': {'submit_phase1': ('pre', 'niveau_maitrise_pre'), 'submit_phase2': ('val', 'niveau_maitrise_val'),
                                'submit_phase3': ('conf', 'niveau_maitrise_conf')},
    'operateur_evaluer_risque': {'phase1': ('pre', 'niveau_maitrise'), 'phase2': ('val', 'niveau_maitrise_val')},
}
COLONNE = {'pre': 'niveau_maitrise_pre', 'val': 'niveau_maitrise_val', 'conf': 'niveau_maitrise_conf'}


def _phase(endpoint, form):
    table = CHAMPS.get(endpoint) or {}
    if endpoint == 'operateur_evaluer_risque':
        return table.get(form.get('action', 'phase1'))
    for cle, v in table.items():
        if cle in form:
            return v
    return None


def _evaluation_courante(risque):
    m = _m()
    camp = (m.CampagneEvaluation.query.filter_by(cartographie_id=risque.cartographie_id, statut='en_cours')
            .order_by(m.CampagneEvaluation.created_at.desc()).first())
    q = m.EvaluationRisque.query.filter_by(risque_id=risque.id)
    if camp is not None:
        q = q.filter_by(campagne_id=camp.id)
    return q.order_by(m.EvaluationRisque.created_at.desc()).first()


def note_effective(phase, valeur, ev):
    """« 0 = identique » : la note de la phase précédente."""
    if valeur:
        return valeur
    if ev is None:
        return None
    if phase == 'val':
        return ev.niveau_maitrise_pre
    if phase == 'conf':
        return ev.niveau_maitrise_val or ev.niveau_maitrise_pre
    return None


def justification_saisie(form):
    return next((v.strip() for v in form.getlist('justification_maitrise') if (v or '').strip()), '')[:2000]


def avant_requete():
    if request.method != 'POST' or request.endpoint not in CHAMPS:
        return None
    try:
        rid = (request.view_args or {}).get('id') or (request.view_args or {}).get('risque_id')
        m = _m()
        risque = m.db.session.get(m.Risque, rid) if rid else None
        if risque is None or not getattr(current_user, 'is_authenticated', False) or risque.client_id != getattr(current_user, 'client_id', None):
            return None
        ph = _phase(request.endpoint, request.form)
        if ph is None:
            return None
        phase, champ = ph
        prop = calculer(risque)
        if not prop or not prop.get('note'):
            return None
        try:
            valeur = int(request.form.get(champ) or 0)
        except (TypeError, ValueError):
            return None
        ev = _evaluation_courante(risque)
        retenue = note_effective(phase, valeur, ev)
        if retenue is None:
            return None
        justif = justification_saisie(request.form)
        if retenue != prop['note'] and not justif:
            flash(f'Vous retenez une maîtrise de {retenue}/5 alors que l’outil propose {prop["note"]}/5 : '
                  'indiquez pourquoi dans « Justification de l’écart ». Rien n’a été enregistré.', 'warning')
            return redirect(request.full_path if request.query_string else request.path)
        g.eg_maitrise_trace = dict(risque_id=risque.id, phase=phase, proposee=prop['note'], retenue=retenue,
                                   justification=justif or None, motif=prop['motif'], import_id=prop.get('import_id'))
    except Exception:  # noqa: BLE001  — la proposition n'empêche jamais d'évaluer
        return None
    return None


def apres_requete(reponse):
    t = g.pop('eg_maitrise_trace', None) if has_request_context() else None
    if not t or reponse.status_code >= 400:
        return reponse
    try:
        m = _m()
        risque = m.db.session.get(m.Risque, t['risque_id'])
        ev = _evaluation_courante(risque)
        if ev is None or getattr(ev, COLONNE[t['phase']]) != t['retenue']:
            return reponse                               # l'enregistrement n'a pas eu lieu : rien à tracer
        meta = dict(ev.metadonnees or {})
        hist = list(meta.get('maitrise_proposee') or [])
        hist.append(dict(phase=t['phase'], proposee=t['proposee'], retenue=t['retenue'], justification=t['justification'],
                         motif=t['motif'], import_id=t['import_id'], par=getattr(current_user, 'username', None),
                         le=datetime.utcnow().isoformat(timespec='seconds')))
        meta['maitrise_proposee'] = hist[-20:]
        ev.metadonnees = meta
        try:
            m.marquer_json_modifie(ev, 'metadonnees')
        except Exception:  # noqa: BLE001
            pass
        journaliser('maitrise_proposee', {'risque': risque.reference, 'phase': t['phase'], 'proposee': t['proposee'],
                                          'retenue': t['retenue'], 'ecart': t['retenue'] - t['proposee'],
                                          'relevee': t['retenue'] > t['proposee'], 'justification': t['justification']},
                    client_id=risque.client_id)
        m.db.session.commit()
    except Exception:  # noqa: BLE001
        try:
            _m().db.session.rollback()
        except Exception:  # noqa: BLE001
            pass
    return reponse


def historique(ev):
    meta = getattr(ev, 'metadonnees', None) if ev is not None else None
    return list((meta if isinstance(meta, dict) else {}).get('maitrise_proposee') or [])


def ecarts_releves(cid):
    """Évaluations des risques budgétaires dont la note retenue dépasse la proposition (pour la supervision)."""
    m = _m()
    n = 0
    for ev in (m.EvaluationRisque.query.join(m.Risque, m.Risque.id == m.EvaluationRisque.risque_id)
               .join(m.Cartographie, m.Cartographie.id == m.Risque.cartographie_id)
               .filter(m.Risque.client_id == cid, m.Cartographie.nom.ilike('Risques budgétaires%')).all()):
        h = historique(ev)
        if h and h[-1].get('retenue') and h[-1].get('proposee') and h[-1]['retenue'] > h[-1]['proposee']:
            n += 1
    return n


def enregistrer(app):
    app.before_request(avant_requete)
    app.after_request(apres_requete)
    app.jinja_env.globals['maitrise_proposee'] = pour_risque
    app.jinja_env.globals['maitrise_proposee_historique'] = historique
    app.jinja_env.globals['budget_risques_a_renforcer'] = pour_accueil


# ====================================================================== maîtrise insuffisante au regard de la gravité du risque
def au_regard_du_risque(risque, ev):
    """None si la maîtrise retenue est suffisante pour ce risque (ou s'il n'est pas évalué) ; sinon {'raison', 'mode'}.
    Avec une appétence définie (Paramètres > Risques) : risque net au-delà de l'appétence. Sinon, règle par défaut :
    risque brut élevé ou critique → au moins 4/5 ; risque brut moyen → au moins 3/5."""
    if risque is None or ev is None:
        return None
    try:
        import cotation
        c = cotation.depuis_evaluation(ev)
    except Exception:  # noqa: BLE001
        return None
    if not c.get('evalue') or not c.get('niveau_maitrise'):
        return None
    mt = int(c['niveau_maitrise'])
    try:
        from egalyx.parametres_risque import etat_appetence, objet_parametres
        e = etat_appetence(c.get('score_net'), getattr(risque, 'categorie', None), objet_parametres(risque.client_id))
    except Exception:  # noqa: BLE001
        e = None
    if e is not None:
        if e['depasse']:
            return {'mode': 'appetence', 'maitrise': mt,
                    'raison': f'Risque net {_n(c["score_net"])}/25 au-delà de l’appétence fixée ({_n(e["seuil"])}/25), avec une maîtrise de {mt}/5.'}
        return None
    nb = c.get('niveau_brut')
    if nb in ('Élevé', 'Critique') and mt < 4:
        return {'mode': 'regle', 'maitrise': mt, 'raison': f'Risque brut {nb.lower()} : il faut une maîtrise d’au moins 4/5 (retenue : {mt}/5).'}
    if nb == 'Moyen' and mt < 3:
        return {'mode': 'regle', 'maitrise': mt, 'raison': f'Risque brut moyen : il faut une maîtrise d’au moins 3/5 (retenue : {mt}/5).'}
    return None


def risques_a_renforcer(cid):
    """[(risque, raison)] des risques budgétaires dont la maîtrise est insuffisante au regard de leur gravité."""
    m = _m()
    carto = m.Cartographie.query.filter(m.Cartographie.client_id == cid, m.Cartographie.nom.ilike('Risques budgétaires%')).first()
    if carto is None:
        return []
    out = []
    for r in m.Risque.query.filter_by(cartographie_id=carto.id).order_by(m.Risque.reference).all():
        if getattr(r, 'is_archived', False):
            continue
        ev = m.EvaluationRisque.query.filter_by(risque_id=r.id).order_by(m.EvaluationRisque.created_at.desc()).first()
        x = au_regard_du_risque(r, ev)
        if x:
            out.append((r, x['raison']))
    return out


def pour_accueil():
    """Pour la page du contrôle budgétaire de l'organisation : None si l'option est éteinte, sinon la liste à renforcer."""
    try:
        from egalyx.commun import client_id_courant
        cid = client_id_courant()
        if not cid or not option_active(cid):
            return None
        return risques_a_renforcer(cid)
    except Exception:  # noqa: BLE001
        return None
