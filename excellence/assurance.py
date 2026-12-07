"""
Assurance combinée (module « assurance_combinee », sur activation du super admin) — lecture seule.

Pour chaque famille de risques (catégorie des risques de la cartographie), la carte indique qui apporte une assurance,
calculé à partir de ce qui existe déjà dans l'outil :
  - Métiers (1re ligne)     dispositifs de maîtrise des risques, vérifiés ou évalués depuis 12 mois ;
  - Contrôle permanent      contrôles de 2e niveau (référentiel) et campagnes de contrôle exécutés depuis 12 mois ;
  - Gestion des risques     risques évalués depuis 12 mois ;
  - Audit interne           missions reliées aux risques, terminées depuis 24 mois (ou en cours / plus anciennes).
Diagnostic : « trou d'assurance » (famille critique couverte par au plus un acteur), « chevauchement » (famille peu
critique couverte fortement par trois acteurs ou plus : effort à réallouer), sinon « équilibré ».
"""
from datetime import date, datetime, timedelta

from flask import Blueprint, render_template

from egalyx.excellence import requis, risques_actifs, score_risque

CODE = 'assurance_combinee'
VOIR = 'can_view_assurance_combinee'
bp = Blueprint('assurance', __name__, url_prefix='/audit/assurance-combinee')
ACTEURS = [('n1', 'Métiers (1re ligne)'), ('n2', 'Contrôle permanent'), ('risques', 'Gestion des risques'),
           ('audit', 'Audit interne')]


def _m():
    import models
    return models


def _jour(d):
    if d is None:
        return None
    if isinstance(d, datetime):
        return d.date()
    return d if isinstance(d, date) else None


def niveau(nb_forts, nb_partiels, total):
    """fort / partiel / aucun pour un acteur sur une famille de `total` risques."""
    if total and nb_forts and nb_forts * 2 >= total:
        return 'fort'
    if nb_forts or nb_partiels:
        return 'partiel'
    return 'aucun'


def diagnostic(niveaux, criticite_max):
    couverts = sum(1 for v in niveaux.values() if v != 'aucun')
    forts = sum(1 for v in niveaux.values() if v == 'fort')
    if criticite_max >= 12 and couverts <= 1:
        return 'trou'
    if couverts == 0:
        return 'trou'
    if criticite_max < 8 and forts >= 3:
        return 'chevauchement'
    return 'equilibre'


def calculer(cid, aujourdhui=None):
    m = _m()
    auj = aujourdhui or date.today()
    un_an, deux_ans, quatre_ans = auj - timedelta(days=365), auj - timedelta(days=730), auj - timedelta(days=1460)
    risques = risques_actifs(cid)
    ids = {r.id for r in risques}

    # 1re ligne : dispositifs
    n1 = {}
    dispositifs = {d.id: d for d in m.DispositifMaitrise.query.filter_by(client_id=cid).all()}
    for d in dispositifs.values():
        if d.risque_id not in ids or getattr(d, 'is_archived', False):
            continue
        verifie = (_jour(d.date_derniere_verification) or date.min) >= un_an or d.efficacite_reelle is not None
        n1.setdefault(d.risque_id, set()).add('fort' if verifie else 'partiel')
    for v in m.VerificationDispositif.query.filter_by(client_id=cid).all():
        d = dispositifs.get(v.dispositif_id)
        if d is not None and d.risque_id in ids and (_jour(v.date_verification) or date.min) >= un_an:
            n1.setdefault(d.risque_id, set()).add('fort')

    # 2e niveau : référentiel N2 exécuté, campagnes de contrôle
    n2 = {}
    executions = {e.id: e for e in m.ExecutionControle.query.filter_by(client_id=cid).all()}
    recents = set()
    for p in m.PlanificationControle.query.filter_by(client_id=cid).all():
        e = executions.get(p.execution_id) if p.execution_id else None
        if e is not None and (_jour(e.date_execution) or date.min) >= un_an:
            recents.add(p.referentiel_id)
    for rc in m.ReferentielControle.query.filter_by(client_id=cid).all():
        if getattr(rc, 'is_archived', False):
            continue
        for rid in (rc.risques_ids or []):
            try:
                rid = int(rid)
            except (TypeError, ValueError):
                continue
            if rid in ids:
                n2.setdefault(rid, set()).add('fort' if rc.id in recents else 'partiel')
    controles = {c.id: c for c in m.ControleProcessus.query.filter_by(client_id=cid).all()}
    for camp in m.CampagneControle.query.filter_by(client_id=cid).all():
        c = controles.get(camp.controle_id) if camp.controle_id else None
        if c is None or c.risque_id not in ids or getattr(camp, 'is_archived', False):
            continue
        quand = _jour(camp.date_fin) or _jour(camp.date_debut)
        n2.setdefault(c.risque_id, set()).add('fort' if quand and quand >= un_an else 'partiel')

    # gestion des risques : évaluations
    ev = {}
    for e in m.EvaluationRisque.query.filter_by(client_id=cid).all():
        if e.risque_id in ids:
            quand = _jour(e.date_confirmation) or _jour(e.created_at)
            ev.setdefault(e.risque_id, set()).add('fort' if quand and quand >= un_an else 'partiel')

    # audit interne : missions reliées aux risques
    audits = {a.id: a for a in m.Audit.query.filter_by(client_id=cid).all() if not getattr(a, 'is_archived', False)}
    au = {}
    for ar in m.AuditRisque.query.all():
        a = audits.get(ar.audit_id)
        if a is None or ar.risque_id not in ids:
            continue
        fin = _jour(a.date_fin_reelle) or _jour(a.date_fin_prevue) or _jour(a.date_debut_reelle)
        termine = (a.statut or '').lower() in ('termine', 'terminee', 'clos', 'cloture', 'valide')
        if termine and fin and fin >= deux_ans:
            au.setdefault(ar.risque_id, set()).add('fort')
        elif fin is None or fin >= quatre_ans:
            au.setdefault(ar.risque_id, set()).add('partiel')

    familles = {}
    for r in risques:
        familles.setdefault((r.categorie or 'Sans catégorie').strip() or 'Sans catégorie', []).append(r)
    lignes = []
    for nom, rs in sorted(familles.items()):
        niveaux = {}
        for code, source in (('n1', n1), ('n2', n2), ('risques', ev), ('audit', au)):
            forts = sum(1 for r in rs if 'fort' in source.get(r.id, ()))
            partiels = sum(1 for r in rs if source.get(r.id))
            niveaux[code] = niveau(forts, partiels - forts, len(rs))
        cmax = max((score_risque(r) or 0 for r in rs), default=0)
        lignes.append({'famille': nom, 'nb': len(rs), 'criticite_max': cmax, 'niveaux': niveaux,
                       'diagnostic': diagnostic(niveaux, cmax)})
    lignes.sort(key=lambda l: ({'trou': 0, 'chevauchement': 1, 'equilibre': 2}[l['diagnostic']], -l['criticite_max']))
    return lignes


@bp.route('/')
@requis(CODE, VOIR)
def carte(cid):
    lignes = calculer(cid)
    return render_template('egalyx/exc_assurance.html', lignes=lignes, acteurs=ACTEURS,
                           trous=[l for l in lignes if l['diagnostic'] == 'trou'],
                           chevauchements=[l for l in lignes if l['diagnostic'] == 'chevauchement'])


def enregistrer(app):
    app.register_blueprint(bp)
