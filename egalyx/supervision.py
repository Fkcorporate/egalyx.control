"""
egalyx/supervision.py — module « Supervision consolidée » (sur activation du super admin).

Principe
  - Le super admin crée un GROUPE de supervision : une organisation « superviseur » (ex. la direction de la réforme
    budgétaire) et des organisations « membres » (ex. des ministères). Lui seul compose les groupes.
  - Le superviseur voit, en LECTURE SEULE, des synthèses recalculées à partir des données de chaque membre :
    exécution budgétaire, performance des programmes, contrôle interne budgétaire, plans d'action, état du RAP.
    Il ne se connecte jamais dans l'espace d'un membre et ne peut rien y modifier.
  - Niveau de partage, membre par membre : « synthese » (chiffres seulement) ou « detail » (en plus : programmes,
    plans d'action en retard, risques insuffisamment maîtrisés).
  - Circuit du rapport annuel de performance : le membre SOUMET depuis sa page « Performance des programmes » ;
    le superviseur VALIDE ou RENVOIE avec un commentaire. Chaque étape est datée, tracée et notifiée.
  - Transparence : le membre voit un bandeau « vos synthèses sont partagées avec … » ; chaque consultation est journalisée.

Droits
  - Module « supervision » activé pour l'organisation superviseur ; permission can_view_supervision (lecture) et
    can_manage_supervision (valider / renvoyer un RAP, relancer). L'administrateur de l'organisation a les deux.
  - Toute requête est limitée aux membres actifs des groupes actifs dont l'organisation de l'utilisateur est superviseur.
"""
from contextlib import contextmanager
from datetime import date, datetime
from io import BytesIO

from flask import Blueprint, abort, flash, g, has_request_context, redirect, render_template, request, send_file, url_for
from flask_login import current_user, login_required

from egalyx.commun import client_id_courant, est_super_admin, journaliser, super_admin_requis

bp = Blueprint('supervision', __name__, url_prefix='/supervision')
CODE_MODULE = 'supervision'
SEUIL_ANOMALIES = 15
INCIDENTS_FINIS = ('resolu', 'ferme', 'rejete', 'clos')        # % des engagements contrôlés en anomalie à partir duquel le superviseur est alerté
PERM_VOIR, PERM_GERER = 'can_view_supervision', 'can_manage_supervision'
NIVEAUX = {'synthese': 'Synthèse (chiffres seulement)', 'detail': 'Détail (programmes, plans en retard, risques)'}
STATUTS_RAP = {'non_commence': ('Non commencé', 'non'), 'en_cours': ('En cours', 'cours'), 'soumis': ('Soumis', 'soumis'),
               'renvoye': ('Renvoyé', 'non'), 'valide': ('Validé', 'valide')}
DIAGNOSTICS = {'efficient': ('Efficient', '#16a34a'), 'sans_resultat': ('Dépense sans résultat', '#dc2626'),
               'retard': ('Retard global', '#f97316'), 'sous_conso': ('Sous-consommation', '#3b82f6'),
               'intermediaire': ('Intermédiaire', '#f59e0b'), 'inconnu': ('Données insuffisantes', '#94a3b8')}
TERMINES = ('termine', 'terminee', 'realise', 'realisee', 'cloture', 'cloturee', 'annule', 'annulee')


def _m():
    import models
    return models


# ====================================================================== droits
def module_actif(cid):
    from egalyx.modules_client import module_sur_activation_actif
    m = _m()
    client = m.db.session.get(m.Client, cid) if cid else None
    return module_sur_activation_actif(client, CODE_MODULE)


def _admin_org(u):
    return getattr(u, 'role', None) == 'admin' or bool(getattr(u, 'is_client_admin', False))


def peut_voir(u=None, cid=None):
    u = u or current_user
    if not getattr(u, 'is_authenticated', False):
        return False
    cid = cid or getattr(u, 'client_id', None)
    if not cid or not module_actif(cid):
        return False
    return _admin_org(u) or u.has_permission(PERM_VOIR) or u.has_permission(PERM_GERER)


def peut_gerer(u=None, cid=None):
    u = u or current_user
    cid = cid or getattr(u, 'client_id', None)
    return peut_voir(u, cid) and (_admin_org(u) or u.has_permission(PERM_GERER))


def visible():
    try:
        return peut_voir(cid=client_id_courant())
    except Exception:  # noqa: BLE001
        return False


def _cid_superviseur():
    cid = client_id_courant()
    if not cid or not module_actif(cid):
        abort(404)                     # module non attribué : la page n'existe pas pour cette organisation
    if not peut_voir(cid=cid):
        abort(403)
    return cid


@contextmanager
def lecture_autorisee():
    """Suspend, le temps d'un calcul, le cloisonnement automatique des listes (une organisation ne voit que ses lignes)
    et le périmètre par direction. À n'utiliser QUE pour des requêtes déjà limitées explicitement aux organisations
    que l'utilisateur a le droit de voir (membres de ses groupes, superviseurs de son organisation). Le rendu des pages
    se fait toujours en dehors de ce bloc, pour que le menu et les compteurs restent cloisonnés."""
    from egalyx.cloisonnement_listes import sans_cloisonnement
    precedent = g.get('eg_perimetre_pause') if has_request_context() else None
    if has_request_context():
        g.eg_perimetre_pause = True
    try:
        with sans_cloisonnement():
            yield
    finally:
        if has_request_context():
            g.eg_perimetre_pause = precedent


# ====================================================================== groupes et membres
def groupes_supervises(cid):
    m = _m()
    return m.GroupeSupervision.query.filter_by(client_superviseur_id=cid, actif=True).order_by(m.GroupeSupervision.nom).all()


def membres(groupe):
    m = _m()
    out = []
    for mb in m.MembreSupervision.query.filter_by(groupe_id=groupe.id, actif=True).order_by(m.MembreSupervision.id).all():
        c = m.db.session.get(m.Client, mb.client_id)
        if c is not None:
            out.append((mb, c))
    return out


def membre_autorise(cid_superviseur, cid_membre):
    """Le MembreSupervision qui autorise cid_superviseur à voir cid_membre, ou None (jamais d'accès par défaut)."""
    m = _m()
    for g in groupes_supervises(cid_superviseur):
        mb = m.MembreSupervision.query.filter_by(groupe_id=g.id, client_id=cid_membre, actif=True).first()
        if mb is not None:
            return mb
    return None


def superviseurs_de(cid_membre):
    """[(groupe, client superviseur, niveau)] des supervisions actives qui portent sur cette organisation."""
    m = _m()
    out = []
    with lecture_autorisee():           # lit l'activation du module chez le superviseur (une autre organisation)
        for mb in m.MembreSupervision.query.filter_by(client_id=cid_membre, actif=True).all():
            g = m.db.session.get(m.GroupeSupervision, mb.groupe_id)
            if g is None or not g.actif:
                continue
            sup = m.db.session.get(m.Client, g.client_superviseur_id)
            if sup is not None and module_actif(sup.id):
                out.append((g, sup, mb.niveau or 'synthese'))
    return out


# ====================================================================== circuit du RAP
def etat_rap(cid, exercice):
    """(code statut, EtatRAP ou None). Sans circuit commencé : « en_cours » dès qu'un réalisé est saisi, sinon « non_commence »."""
    m = _m()
    e = m.EtatRAP.query.filter_by(client_id=cid, exercice=exercice).first() if hasattr(m, 'EtatRAP') else None
    if e is not None and e.statut:
        return e.statut, e
    try:
        ids_obj = {o.id for o in m.ObjectifPerformance.query.filter_by(client_id=cid, exercice=exercice).all()}
        saisi = any(i.realise is not None for i in m.IndicateurPerformance.query.filter_by(client_id=cid).all() if i.objectif_id in ids_obj)
    except Exception:  # noqa: BLE001
        saisi = False
    return ('en_cours' if saisi else 'non_commence'), None


def changer_etat_rap(cid, exercice, statut, auteur_id, commentaire=None):
    """Enregistre une étape du circuit (soumis, valide, renvoye) avec son historique. Ne valide pas la transaction."""
    m = _m()
    e = m.EtatRAP.query.filter_by(client_id=cid, exercice=exercice).first()
    if e is None:
        e = m.EtatRAP(client_id=cid, exercice=exercice, historique=[])
        m.db.session.add(e)
    maintenant = datetime.utcnow()
    e.statut = statut
    if statut == 'soumis':
        e.soumis_le, e.soumis_par = maintenant, auteur_id
    else:
        e.decision_le, e.decision_par = maintenant, auteur_id
        e.commentaire = commentaire or None
    h = list(e.historique or [])
    h.append({'statut': statut, 'le': maintenant.strftime('%d/%m/%Y %H:%M'), 'par': auteur_id, 'commentaire': commentaire or ''})
    e.historique = h
    try:
        m.marquer_json_modifie(e, 'historique')
    except Exception:  # noqa: BLE001
        pass
    return e


def _destinataires_budget(cid):
    """Utilisateurs actifs d'un membre qui gèrent le contrôle budgétaire (ou administrent l'organisation)."""
    m = _m()
    return [u for u in m.User.query.filter_by(client_id=cid, is_active=True).all()
            if _admin_org(u) or (u.permissions or {}).get('can_manage_budget')]


def _destinataires_supervision(cid):
    m = _m()
    return [u for u in m.User.query.filter_by(client_id=cid, is_active=True).all()
            if _admin_org(u) or (u.permissions or {}).get(PERM_GERER)]


def _notifier(users, cid, titre, message, url=None, urgence='normal'):
    m = _m()
    for u in users:
        m.db.session.add(m.Notification(
            type_notification='warning' if urgence == 'important' else 'info', titre=titre[:200], message=message[:1000],
            destinataire_id=u.id, entite_type='supervision', entite_id=cid, urgence=urgence, est_lue=False,
            created_at=datetime.utcnow(), donnees_supplementaires={'url': url} if url else None, client_id=cid))
    return len(users)


# ====================================================================== calculs (une organisation membre)
def categorie(execution, perf):
    """Même lecture que la page « Performance des programmes » (seuils 75 % / 50 %)."""
    from egalyx.budget_performance import EXEC_BAS, EXEC_HAUT, PERF_BAS, PERF_HAUT
    if execution is None or perf is None:
        return 'inconnu'
    if execution >= EXEC_HAUT and perf >= PERF_HAUT:
        return 'efficient'
    if execution >= EXEC_HAUT and perf < PERF_BAS:
        return 'sans_resultat'
    if execution < EXEC_BAS and perf < PERF_BAS:
        return 'retard'
    if execution < EXEC_BAS and perf >= PERF_HAUT:
        return 'sous_conso'
    return 'intermediaire'


def _maitrise(ev):
    v = getattr(ev, 'niveau_maitrise_conf', None) or getattr(ev, 'niveau_maitrise_val', None) or getattr(ev, 'niveau_maitrise_pre', None)
    if not v:
        return None
    return 'maitrise' if v >= 4 else 'partielle' if v == 3 else 'insuffisante'


def synthese(cid, exercice, detail=False, aujourdhui=None):
    """Tout ce que le superviseur peut voir d'une organisation membre. Lecture seule, rien n'est écrit."""
    from egalyx import budget, budget_performance as bperf
    m = _m()
    auj = aujourdhui or date.today()
    s = {'cid': cid, 'exercice': exercice}
    try:
        t = bperf.tableau(cid, exercice)
    except Exception:  # noqa: BLE001  — module performance absent ou vide
        t = {'lignes': [], 'total': {}, 'import': None}
    progs = [p for p in budget._programmes(cid) if p.actif is not False]
    imp = t.get('import') or m.ImportExecutionBudgetaire.query.filter_by(client_id=cid, statut='analyse') \
        .order_by(m.ImportExecutionBudgetaire.id.desc()).first()
    tot = ((imp.synthese or {}).get('total') or {}) if imp is not None else {}
    T = t.get('total') or {}
    s.update(programmes=len(progs), execution=tot.get('taux_execution'), credits=tot.get('credits'), paye=tot.get('paye'),
             anomalies=(imp.nb_anomalies if imp is not None else None), arrieres=tot.get('arrieres'),
             perf=T.get('perf'), indicateurs=T.get('indicateurs') or 0, renseignes=T.get('renseignes') or 0,
             atteints=T.get('atteints') or 0, a_examiner=T.get('a_examiner') or 0,
             import_nom=getattr(imp, 'nom_fichier', None), import_date=getattr(imp, 'date_extraction', None))
    s['lignes_controlees'] = getattr(imp, 'nb_lignes', None)
    s['taux_anomalies'] = round(100 * s['anomalies'] / s['lignes_controlees'], 1) if s['anomalies'] and s['lignes_controlees'] else None
    s['anomalies_elevees'] = (s['taux_anomalies'] or 0) >= SEUIL_ANOMALIES
    s['taux_renseignes'] = round(100 * s['renseignes'] / s['indicateurs'], 1) if s['indicateurs'] else None
    s['taux_atteints'] = round(100 * s['atteints'] / s['indicateurs'], 1) if s['indicateurs'] else None
    s['categorie'] = categorie(s['execution'], s['perf'])
    # contrôle interne budgétaire
    carto = m.Cartographie.query.filter(m.Cartographie.client_id == cid, m.Cartographie.nom.ilike('Risques budgétaires%')).first()
    risques = [r for r in m.Risque.query.filter_by(cartographie_id=carto.id).all() if not getattr(r, 'is_archived', False)] if carto else []
    cib = {'total': len(risques), 'evalues': 0, 'maitrise': 0, 'partielle': 0, 'insuffisante': 0}
    insuffisants = []
    for r in risques:
        ev = m.EvaluationRisque.query.filter_by(risque_id=r.id).order_by(m.EvaluationRisque.created_at.desc()).first()
        niv = _maitrise(ev) if ev is not None else None
        if niv:
            cib['evalues'] += 1
            cib[niv] += 1
            if niv == 'insuffisante':
                insuffisants.append(r)
    s['cib'] = cib
    s['cib_taux'] = round(100 * cib['evalues'] / cib['total'], 1) if cib['total'] else None
    # maîtrise insuffisante au regard de la gravité (appétence de l'organisation, sinon règle par défaut)
    from egalyx.maitrise_proposee import au_regard_du_risque
    a_renforcer = []
    for r in risques:
        ev = m.EvaluationRisque.query.filter_by(risque_id=r.id).order_by(m.EvaluationRisque.created_at.desc()).first()
        x = au_regard_du_risque(r, ev)
        if x:
            a_renforcer.append((r, x['raison']))
    s['a_renforcer'] = len(a_renforcer)
    # incidents budgétaires ouverts et indicateurs du contrôle budgétaire en alerte
    ids_r0 = [r.id for r in risques]
    ids_set = set(ids_r0)
    incidents = [i for i in m.Incident.query.filter_by(client_id=cid).all()
                 if (i.statut or '') not in INCIDENTS_FINIS and not getattr(i, 'is_archived', False)
                 and (i.source == 'controle_budgetaire' or i.risque_id in ids_set)]
    s['incidents'] = len(incidents)
    s['incidents_graves'] = sum(1 for i in incidents if (i.gravite or '') in ('critique', 'elevee', 'élevée', 'haute'))
    kri_ids = sorted({int(v) for p in progs for v in (p.indicateurs or {}).values() if str(v).isdigit()})
    kri_alerte, kri_total, kri_liste = 0, 0, []
    for k in (m.KRI.query.filter(m.KRI.id.in_(kri_ids), m.KRI.client_id == cid).all() if kri_ids else []):
        der = m.MesureKRI.query.filter_by(kri_id=k.id).order_by(m.MesureKRI.date_mesure.desc(), m.MesureKRI.id.desc()).first()
        if der is None:
            continue
        kri_total += 1
        etat = etat_kri(k, der.valeur)
        if etat in ('alerte', 'critique', 'hors_cible', 'sous_performance'):
            kri_alerte += 1
            kri_liste.append((k, der.valeur, etat))
    s.update(kri_alerte=kri_alerte, kri_total=kri_total)
    # plans d'action liés aux risques budgétaires
    ids_r = {r.id for r in risques}
    plans = [p for p in m.PlanAction.query.filter_by(client_id=cid).all() if p.risque_id in ids_r] if ids_r else []
    ouverts = [p for p in plans if (p.statut or '').lower() not in TERMINES]
    retard = [p for p in ouverts if p.date_fin_prevue and p.date_fin_prevue < auj]
    s.update(plans_ouverts=len(ouverts), plans_retard=len(retard))
    code, e = etat_rap(cid, exercice)
    s['rap'] = code
    s['rap_etat'] = e
    if detail:
        s['lignes'] = [{'code': l['programme'].code, 'libelle': l['programme'].libelle, 'execution': l['execution'], 'perf': l['perf'],
                        'ton': l['ton'], 'diagnostic': l['diagnostic'], 'anomalies': l['anomalies'],
                        'atteints': l['nb_atteints'], 'nb_ind': l['nb_ind']} for l in t.get('lignes') or []]
        s['retards'] = sorted(retard, key=lambda p: p.date_fin_prevue)
        s['insuffisants'] = insuffisants
        s['a_renforcer_liste'] = a_renforcer
        s['incidents_liste'] = sorted(incidents, key=lambda i: i.date_detection or datetime.min, reverse=True)[:10]
        s['kri_liste'] = kri_liste
    return s


def etat_kri(k, valeur):
    """Même règle que KRI.get_etat_alerte (sens « inférieur » ou « supérieur » aux seuils)."""
    if valeur is None:
        return 'inconnu'
    kri = (k.type_indicateur or 'kri') == 'kri'
    crit, alerte = k.seuil_critique, k.seuil_alerte
    if (k.sens_evaluation_seuil or '') == 'inferieur':
        if crit is not None and valeur <= crit:
            return 'critique' if kri else 'hors_cible'
        if alerte is not None and valeur <= alerte:
            return 'alerte' if kri else 'sous_performance'
    else:
        if crit is not None and valeur >= crit:
            return 'critique' if kri else 'hors_cible'
        if alerte is not None and valeur >= alerte:
            return 'alerte' if kri else 'sous_performance'
    return 'normal' if kri else 'dans_cible'


def points_attention(lignes, exercice):
    """Liste ordonnée (gravité décroissante) des sujets à signaler au superviseur."""
    out = []
    for mb, c, s in lignes:
        nom = mb.libelle or c.nom
        if s['categorie'] == 'sans_resultat':
            out.append((0, 'rouge', 'fa-triangle-exclamation', f'{nom} : dépense sans résultat',
                        f'{_pc(s["execution"])} des crédits payés, {_pc(s["taux_atteints"])} des cibles atteintes.', c.id))
        if s['anomalies_elevees']:
            out.append((1, 'rouge', 'fa-file-invoice-dollar', f'{nom} : {s["anomalies"]} anomalies d’exécution',
                        f'{_pc(s["taux_anomalies"])} des engagements contrôlés (seuil d’alerte : {SEUIL_ANOMALIES} %).', c.id))
        if s.get('a_renforcer'):
            out.append((1, 'rouge', 'fa-scale-unbalanced', f'{nom} : {s["a_renforcer"]} risque(s) budgétaire(s) insuffisamment maîtrisé(s)',
                        'Maîtrise retenue trop faible au regard de la gravité du risque.', c.id))
        if s.get('incidents'):
            out.append((2, 'orange', 'fa-bolt', f'{nom} : {s["incidents"]} incident(s) budgétaire(s) ouvert(s)',
                        (f'Dont {s["incidents_graves"]} grave(s). ' if s.get('incidents_graves') else '') + 'Déclarés et non résolus.', c.id))
        if s.get('kri_alerte'):
            out.append((3, 'orange', 'fa-gauge-high', f'{nom} : {s["kri_alerte"]} indicateur(s) en alerte',
                        'Indicateurs du contrôle budgétaire (exécution, arriérés, anomalies) au-delà de leur seuil.', c.id))
        if s['plans_retard']:
            out.append((2, 'orange', 'fa-list-check', f'{nom} : {s["plans_retard"]} plan(s) d’action en retard',
                        'Plans d’action du contrôle interne budgétaire dont l’échéance est dépassée.', c.id))
        if s['rap'] in ('non_commence', 'renvoye'):
            out.append((3, 'orange', 'fa-clock', f'{nom} : RAP {exercice} {"non commencé" if s["rap"] == "non_commence" else "renvoyé"}',
                        'Aucun réalisé saisi.' if s['rap'] == 'non_commence' else 'Renvoyé pour compléments.', c.id))
        if s['cib']['total'] and s['cib_taux'] is not None and s['cib_taux'] < 60:
            out.append((4, 'bleu', 'fa-user-clock', f'{nom} : {s["cib"]["total"] - s["cib"]["evalues"]} risques budgétaires non évalués',
                        'Contrôle interne budgétaire à compléter.', c.id))
    out.sort(key=lambda x: x[0])
    return out


def _pc(v):
    return '—' if v is None else f'{round(v):d} %'


def consolider(groupe, exercice, aujourdhui=None):
    lignes = [(mb, c, synthese(c.id, exercice, detail=(mb.niveau == 'detail'), aujourdhui=aujourdhui)) for mb, c in membres(groupe)]
    S = [s for _mb, _c, s in lignes]

    def somme(k):
        return sum(x[k] or 0 for x in S)

    credits, paye = somme('credits'), somme('paye')
    ind, ren, att = somme('indicateurs'), somme('renseignes'), somme('atteints')
    rap = {k: sum(1 for x in S if x['rap'] == k) for k in STATUTS_RAP}
    total = {'membres': len(S), 'programmes': somme('programmes'),
             'execution': round(100 * paye / credits, 1) if credits else None,
             'taux_atteints': round(100 * att / ind, 1) if ind else None, 'taux_renseignes': round(100 * ren / ind, 1) if ind else None,
             'renseignes': ren, 'indicateurs': ind, 'anomalies': somme('anomalies'), 'plans_ouverts': somme('plans_ouverts'),
             'plans_retard': somme('plans_retard'), 'rap': rap,
             'a_renforcer': somme('a_renforcer'), 'incidents': somme('incidents'), 'kri_alerte': somme('kri_alerte')}
    cib_ordre = sorted([x for x in lignes if x[2]['cib']['total']], key=lambda x: -(x[2]['cib_taux'] or 0))
    return {'lignes': lignes, 'total': total, 'points': points_attention(lignes, exercice), 'cib_ordre': cib_ordre}


def exercices(groupe):
    m = _m()
    ans = set()
    for _mb, c in membres(groupe):
        ans |= {i.exercice for i in m.ImportExecutionBudgetaire.query.filter_by(client_id=c.id, statut='analyse').all() if i.exercice}
        try:
            ans |= {o.exercice for o in m.ObjectifPerformance.query.filter_by(client_id=c.id).all() if o.exercice}
        except Exception:  # noqa: BLE001
            pass
    return sorted(ans, reverse=True) or [date.today().year - 1]


def exercice_par_defaut(groupe, exs=None):
    """Le dernier exercice qui a des objectifs de performance (celui dont on rend compte), sinon le plus récent.
    Un import de l'exécution de l'année en cours ne fait pas basculer la vue sur un exercice encore sans résultats."""
    m = _m()
    exs = exs or exercices(groupe)
    avec_perf = set()
    for _mb, c in membres(groupe):
        try:
            avec_perf |= {o.exercice for o in m.ObjectifPerformance.query.filter_by(client_id=c.id).all() if o.exercice}
        except Exception:  # noqa: BLE001
            pass
    return next((e for e in exs if e in avec_perf), exs[0])


# ====================================================================== pages du superviseur
def _groupe_choisi(cid):
    gs = groupes_supervises(cid)
    if not gs:
        return None, gs
    gid = request.args.get('groupe', type=int)
    return next((g for g in gs if g.id == gid), gs[0]), gs


@bp.route('/')
@login_required
def index():
    cid = _cid_superviseur()
    g, gs = _groupe_choisi(cid)
    if g is None:
        return render_template('egalyx/supervision.html', groupe=None, groupes=gs, c=None, exercice=None, exercices=[],
                               DIAG=DIAGNOSTICS, RAP=STATUTS_RAP, gerer=peut_gerer(cid=cid))
    with lecture_autorisee():
        exs = exercices(g)
        ex = request.args.get('exercice', type=int) or exercice_par_defaut(g, exs)
        c = consolider(g, ex)
    journaliser('supervision_consultation', f'Vue consolidée « {g.nom} », exercice {ex}', client_id=cid, valider=True)
    return render_template('egalyx/supervision.html', groupe=g, groupes=gs, c=c, exercice=ex, exercices=sorted(set(exs) | {ex}, reverse=True),
                           DIAG=DIAGNOSTICS, RAP=STATUTS_RAP, gerer=peut_gerer(cid=cid))


def _membre_ou_404(cid, cid_membre):
    with lecture_autorisee():
        mb = membre_autorise(cid, cid_membre)
    if mb is None:
        abort(404)                     # pas membre d'un groupe supervisé : la fiche n'existe pas
    m = _m()
    return mb, m.db.session.get(m.Client, cid_membre)


@bp.route('/organisation/<int:cid_membre>')
@login_required
def organisation(cid_membre):
    cid = _cid_superviseur()
    mb, client = _membre_ou_404(cid, cid_membre)
    ex = request.args.get('exercice', type=int) or date.today().year - 1
    m = _m()
    with lecture_autorisee():
        s = synthese(cid_membre, ex, detail=(mb.niveau == 'detail'))
        noms = {u.id: (u.username or '') for u in m.User.query.filter_by(client_id=cid_membre).all()}
        noms.update({u.id: (u.username or '') for u in m.User.query.filter_by(client_id=cid).all()})
    journaliser('supervision_consultation', f'Fiche de « {client.nom} », exercice {ex}', client_id=cid, valider=True)
    return render_template('egalyx/supervision_organisation.html', mb=mb, client=client, s=s, exercice=ex, DIAG=DIAGNOSTICS,
                           RAP=STATUTS_RAP, gerer=peut_gerer(cid=cid), noms=noms)


def _exercice_valide(ex):
    """Un exercice budgétaire plausible (année sur 4 chiffres), sinon None."""
    return ex if isinstance(ex, int) and 2000 <= ex <= date.today().year + 1 else None


@bp.route('/organisation/<int:cid_membre>/rap', methods=['POST'])
@login_required
def decision_rap(cid_membre):
    cid = _cid_superviseur()
    if not peut_gerer(cid=cid):
        abort(403)
    mb, client = _membre_ou_404(cid, cid_membre)
    ex = _exercice_valide(request.form.get('exercice', type=int))
    if ex is None:
        flash('Exercice manquant ou invalide.', 'warning')
        return redirect(url_for('.organisation', cid_membre=cid_membre))
    action = request.form.get('action')
    commentaire = (request.form.get('commentaire') or '').strip()[:2000]
    with lecture_autorisee():
        code, _e = etat_rap(cid_membre, ex)
    if action not in ('valider', 'renvoyer') or code != 'soumis':
        flash('Seul un rapport soumis peut être validé ou renvoyé.', 'warning')
        return redirect(url_for('.organisation', cid_membre=cid_membre, exercice=ex))
    if action == 'renvoyer' and not commentaire:
        flash('Indiquez ce qui doit être complété : le commentaire est transmis à l’organisation.', 'warning')
        return redirect(url_for('.organisation', cid_membre=cid_membre, exercice=ex))
    statut = 'valide' if action == 'valider' else 'renvoye'
    with lecture_autorisee():
        changer_etat_rap(cid_membre, ex, statut, current_user.id, commentaire)
        dest = _destinataires_budget(cid_membre)
    sup = _m().db.session.get(_m().Client, cid)
    try:
        url = url_for('budget.performance', exercice=ex)
    except Exception:  # noqa: BLE001
        url = None
    _notifier(dest, cid_membre,
              f'Rapport annuel de performance {ex} {"validé" if statut == "valide" else "renvoyé"}',
              f'{getattr(sup, "nom", "Le superviseur")} a {"validé" if statut == "valide" else "renvoyé"} votre RAP {ex}.'
              + (f' Commentaire : {commentaire}' if commentaire else ''), url, 'normal' if statut == 'valide' else 'important')
    journaliser('supervision_rap', f'RAP {ex} de « {client.nom} » : {statut}', client_id=cid)
    journaliser('supervision_rap', f'RAP {ex} {statut} par {getattr(sup, "nom", "")}', client_id=cid_membre)
    _m().db.session.commit()
    flash(f'RAP {ex} {"validé" if statut == "valide" else "renvoyé"} ; l’organisation a été prévenue.', 'success')
    return redirect(url_for('.organisation', cid_membre=cid_membre, exercice=ex))


@bp.route('/organisation/<int:cid_membre>/relance', methods=['POST'])
@login_required
def relance(cid_membre):
    cid = _cid_superviseur()
    if not peut_gerer(cid=cid):
        abort(403)
    _mb, client = _membre_ou_404(cid, cid_membre)
    ex = request.form.get('exercice', type=int)
    message = (request.form.get('message') or '').strip()[:2000] or 'Merci de compléter la saisie de vos indicateurs et le suivi de vos plans d’action.'
    sup = _m().db.session.get(_m().Client, cid)
    try:
        url = url_for('budget.performance', exercice=ex)
    except Exception:  # noqa: BLE001
        url = None
    with lecture_autorisee():
        dest = _destinataires_budget(cid_membre)
    n = _notifier(dest, cid_membre, f'Relance de {getattr(sup, "nom", "la supervision")}', message, url, 'important')
    journaliser('supervision_relance', f'Relance de « {client.nom} » ({n} destinataire(s))', client_id=cid)
    journaliser('supervision_relance', f'Relance reçue de {getattr(sup, "nom", "")}', client_id=cid_membre)
    _m().db.session.commit()
    flash(f'Relance envoyée à {n} personne(s) de {client.nom}.' if n else 'Aucun responsable budgétaire actif dans cette organisation.',
          'success' if n else 'warning')
    return redirect(request.referrer or url_for('.index'))


@bp.route('/export.xlsx')
@login_required
def export_excel():
    cid = _cid_superviseur()
    if not (current_user.has_permission('can_export_data') or _admin_org(current_user)):
        abort(403)
    g, _gs = _groupe_choisi(cid)
    if g is None:
        abort(404)
    with lecture_autorisee():
        ex = request.args.get('exercice', type=int) or exercice_par_defaut(g)
        c = consolider(g, ex)
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = 'Synthèse'
    ws.append([f'Supervision consolidée — {g.nom} — exercice {ex}'])
    ws['A1'].font = Font(bold=True, size=13)
    ws.append([])
    entetes = ['Organisation', 'Programmes', 'Crédits payés (%)', 'Cibles atteintes (%)', 'Indicateurs renseignés (%)',
               'Risques budgétaires évalués', 'Risques maîtrisés', 'Maîtrise partielle', 'Maîtrise insuffisante',
               'Anomalies d’exécution', 'Plans d’action ouverts', 'Plans d’action en retard', 'RAP', 'Diagnostic',
               'Risques à renforcer (gravité)', 'Incidents budgétaires ouverts', 'Indicateurs en alerte']
    ws.append(entetes)
    for cell in ws[3]:
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill('solid', fgColor='1A2A5E')
    for mb, cl, s in c['lignes']:
        ws.append([mb.libelle or cl.nom, s['programmes'], s['execution'], s['taux_atteints'], s['taux_renseignes'],
                   f'{s["cib"]["evalues"]}/{s["cib"]["total"]}', s['cib']['maitrise'], s['cib']['partielle'], s['cib']['insuffisante'],
                   s['anomalies'], s['plans_ouverts'], s['plans_retard'], STATUTS_RAP[s['rap']][0], DIAGNOSTICS[s['categorie']][0],
                   s.get('a_renforcer'), s.get('incidents'), f'{s.get("kri_alerte", 0)}/{s.get("kri_total", 0)}'])
    for col, w in zip('ABCDEFGHIJKLMNOPQ', (34, 12, 16, 18, 20, 18, 14, 14, 16, 16, 16, 18, 14, 22, 20, 18, 16)):
        ws.column_dimensions[col].width = w
    ws2 = wb.create_sheet('Points d’attention')
    ws2.append(['Sujet', 'Détail'])
    for p in c['points']:
        ws2.append([p[3], p[4]])
    ws2.column_dimensions['A'].width, ws2.column_dimensions['B'].width = 60, 80
    out = BytesIO()
    wb.save(out)
    out.seek(0)
    journaliser('supervision_export', f'Export Excel « {g.nom} », exercice {ex}', client_id=cid, valider=True)
    return send_file(out, as_attachment=True, download_name=f'supervision_{ex}.xlsx',
                     mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')


# ====================================================================== côté organisation membre : soumettre le RAP
@bp.route('/rap/soumettre', methods=['POST'])
@login_required
def soumettre_rap():
    from egalyx import budget
    cid = budget._cid(gestion=True)        # organisation membre : il faut gérer son contrôle budgétaire
    sups = superviseurs_de(cid)
    if not sups:
        abort(404)
    ex = _exercice_valide(request.form.get('exercice', type=int))
    if ex is None:
        flash('Exercice manquant ou invalide.', 'warning')
        return redirect(url_for('budget.performance'))
    code, _e = etat_rap(cid, ex)
    if code in ('soumis', 'valide'):
        flash('Ce rapport est déjà soumis ou validé.', 'info')
        return redirect(url_for('budget.performance', exercice=ex))
    changer_etat_rap(cid, ex, 'soumis', current_user.id)
    m = _m()
    moi = m.db.session.get(m.Client, cid)
    for g, sup, _niv in sups:
        try:
            url = url_for('supervision.organisation', cid_membre=cid, exercice=ex)
        except Exception:  # noqa: BLE001
            url = None
        with lecture_autorisee():
            dest = _destinataires_supervision(sup.id)
        _notifier(dest, sup.id, f'RAP {ex} soumis', f'{getattr(moi, "nom", "Une organisation")} a soumis son rapport '
                  f'annuel de performance {ex} (groupe « {g.nom} »).', url)
    journaliser('supervision_rap', f'RAP {ex} soumis à {", ".join(s.nom for _g, s, _n in sups)}', client_id=cid)
    m.db.session.commit()
    flash(f'RAP {ex} soumis à {", ".join(s.nom for _g, s, _n in sups)}.', 'success')
    return redirect(url_for('budget.performance', exercice=ex))


def partage(cid=None, exercice=None):
    """Pour le bandeau de transparence côté membre : {'superviseurs': [...], 'rap': code, 'etat': EtatRAP} ou None."""
    try:
        cid = cid or client_id_courant()
        sups = superviseurs_de(cid) if cid else []
        if not sups:
            return None
        out = {'superviseurs': [(s.nom, NIVEAUX.get(n, n)) for _g, s, n in sups]}
        if exercice:
            code, e = etat_rap(cid, exercice)
            out.update(rap=code, rap_libelle=STATUTS_RAP[code][0], etat=e)
        return out
    except Exception:  # noqa: BLE001
        return None


# ====================================================================== super admin : composer les groupes
@bp.route('/administration', methods=['GET', 'POST'])
@super_admin_requis
def administration():
    m = _m()
    if request.method == 'POST':
        action = request.form.get('action')
        cibles = []                      # organisations dont le journal garde la trace de l'opération
        try:
            if action == 'creer_groupe':
                nom = (request.form.get('nom') or '').strip()
                sup = request.form.get('superviseur_id', type=int)
                if not nom or not sup or m.db.session.get(m.Client, sup) is None:
                    raise ValueError('Nom et organisation superviseur obligatoires.')
                g = m.GroupeSupervision(nom=nom[:200], client_superviseur_id=sup, actif=True, created_by=current_user.id,
                                        description=(request.form.get('description') or '').strip() or None)
                m.db.session.add(g)
                cibles = [sup]
                if request.form.get('activer_module'):
                    from egalyx.modules_client import activer_module
                    activer_module(m.db.session.get(m.Client, sup), CODE_MODULE, True)
                msg = f'Groupe « {nom} » créé.'
            elif action == 'ajouter_membre':
                g = m.db.session.get(m.GroupeSupervision, request.form.get('groupe_id', type=int))
                cid_m = request.form.get('client_id', type=int)
                if g is None or not cid_m or m.db.session.get(m.Client, cid_m) is None:
                    raise ValueError('Groupe ou organisation introuvable.')
                if cid_m == g.client_superviseur_id:
                    raise ValueError('L’organisation superviseur ne peut pas être membre de son propre groupe.')
                mb = m.MembreSupervision.query.filter_by(groupe_id=g.id, client_id=cid_m).first()
                if mb is None:
                    mb = m.MembreSupervision(groupe_id=g.id, client_id=cid_m, ajoute_par=current_user.id)
                    m.db.session.add(mb)
                mb.actif = True
                mb.niveau = request.form.get('niveau') if request.form.get('niveau') in NIVEAUX else 'synthese'
                mb.libelle = (request.form.get('libelle') or '').strip()[:200] or None
                msg = f'Organisation rattachée au groupe « {g.nom} » ({NIVEAUX.get(mb.niveau, mb.niveau)}).'
                cibles = [g.client_superviseur_id, cid_m]
            elif action == 'niveau':
                mb = m.db.session.get(m.MembreSupervision, request.form.get('membre_id', type=int))
                if mb is None or request.form.get('niveau') not in NIVEAUX:
                    raise ValueError('Membre introuvable.')
                mb.niveau = request.form.get('niveau')
                msg = f'Niveau de partage modifié : {NIVEAUX.get(mb.niveau, mb.niveau)}.'
                g = m.db.session.get(m.GroupeSupervision, mb.groupe_id)
                cibles = [getattr(g, 'client_superviseur_id', None), mb.client_id]
            elif action == 'retirer':
                mb = m.db.session.get(m.MembreSupervision, request.form.get('membre_id', type=int))
                if mb is None:
                    raise ValueError('Membre introuvable.')
                mb.actif = False
                msg = 'Organisation retirée du groupe (plus aucune synthèse partagée).'
                g = m.db.session.get(m.GroupeSupervision, mb.groupe_id)
                cibles = [getattr(g, 'client_superviseur_id', None), mb.client_id]
            elif action == 'basculer_groupe':
                g = m.db.session.get(m.GroupeSupervision, request.form.get('groupe_id', type=int))
                if g is None:
                    raise ValueError('Groupe introuvable.')
                g.actif = not g.actif
                msg = f'Groupe « {g.nom} » {"activé" if g.actif else "désactivé"}.'
                cibles = [g.client_superviseur_id]
            else:
                raise ValueError('Action inconnue.')
            m.db.session.flush()
            for c in dict.fromkeys(x for x in cibles if x):
                journaliser('supervision_administration', f'{msg} (super admin)', client_id=c)
            m.db.session.commit()
            flash(msg, 'success')
        except ValueError as e:
            m.db.session.rollback()
            flash(str(e), 'warning')
        return redirect(url_for('.administration'))
    groupes = m.GroupeSupervision.query.order_by(m.GroupeSupervision.id.desc()).all()
    clients = m.Client.query.order_by(m.Client.nom).all()
    noms = {c.id: c.nom for c in clients}
    composition = {g.id: m.MembreSupervision.query.filter_by(groupe_id=g.id).order_by(m.MembreSupervision.id).all() for g in groupes}
    return render_template('egalyx/supervision_admin.html', groupes=groupes, clients=clients, noms=noms, composition=composition,
                           NIVEAUX=NIVEAUX, module_actif=module_actif)


# ====================================================================== enregistrement
def enregistrer(app):
    app.register_blueprint(bp)
    app.jinja_env.globals['supervision_visible'] = visible
    app.jinja_env.globals['supervision_partage'] = partage
    with app.app_context():
        try:
            m = _m()
            for t in (m.GroupeSupervision, m.MembreSupervision, m.EtatRAP):
                t.__table__.create(m.db.engine, checkfirst=True)
        except Exception:  # noqa: BLE001
            pass
