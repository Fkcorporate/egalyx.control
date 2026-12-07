"""
Rapports réglementaires pré-remplis (module « rapports_reglementaires », sur activation du super admin).

Modèles : rapport annuel sur le contrôle interne (établissements de crédit de l'UMOA, circulaires 01 à 05-2017/CB/C),
rapport du conseil sur le contrôle interne (assurances, Code CIMA art. 331-15 et 331-16), rapport COBAC
(règlement R-2016/04). Chaque section est pré-rédigée à partir des données de l'organisation (cartographie, contrôles,
audits, incidents, recommandations, plans d'action) ; le texte reste entièrement modifiable avant validation.
Les données des modules ne sont jamais modifiées.
"""
import io
from datetime import date, datetime

from flask import Blueprint, abort, flash, redirect, render_template, request, send_file, url_for
from flask_login import current_user

from egalyx.commun import journaliser
from egalyx.excellence import devise, montant, peut, requis, risques_actifs, score_risque

CODE = 'rapports_reglementaires'
VOIR, GERER = 'can_view_rapports_regl', 'can_manage_rapports_regl'
bp = Blueprint('rapports_regl', __name__, url_prefix='/pilotage/rapports-reglementaires')

MODELES = {
    'umoa': {'nom': 'Rapport annuel sur le contrôle interne — UMOA',
             'texte': 'Circulaires n° 01 à 05-2017/CB/C de la Commission bancaire de l’UMOA',
             'sections': ['gouvernance', 'cartographie', 'controle_permanent', 'controle_periodique', 'conformite',
                          'risque_operationnel', 'recommandations_externes', 'plan_action']},
    'cima': {'nom': 'Rapport du conseil sur le contrôle interne — CIMA',
             'texte': 'Code des assurances CIMA, articles 331-15 et 331-16',
             'sections': ['gouvernance', 'cartographie', 'controle_permanent', 'controle_periodique', 'conformite',
                          'risque_operationnel', 'recommandations_externes', 'plan_action']},
    'cobac': {'nom': 'Rapport sur le contrôle interne — COBAC',
              'texte': 'Règlement COBAC R-2016/04 relatif au contrôle interne',
              'sections': ['gouvernance', 'cartographie', 'controle_permanent', 'controle_periodique', 'conformite',
                           'risque_operationnel', 'recommandations_externes', 'plan_action']},
}
TITRES = {
    'gouvernance': "Gouvernance et organisation du dispositif de contrôle interne",
    'cartographie': "Cartographie des risques et appétence",
    'controle_permanent': "Contrôle permanent : plan, résultats et anomalies",
    'controle_periodique': "Contrôle périodique : missions d'audit interne",
    'conformite': "Conformité et lutte contre le blanchiment de capitaux et le financement du terrorisme",
    'risque_operationnel': "Risque opérationnel : incidents et pertes",
    'recommandations_externes': "Suivi des recommandations des autorités et des commissaires aux comptes",
    'plan_action': "Plan d'action pour l'exercice suivant",
}
A_COMPLETER = '[À compléter : '
# statuts réels de l'application (models.py, egalyx/recommandations.py)
AUDIT_TERMINE = ('termine', 'terminee', 'clos', 'cloture', 'valide')
RECO_FERMEE = ('termine', 'terminee', 'realisee', 'rejetee', 'annulee', 'cloturee')
PLAN_TERMINE = ('termine', 'terminee', 'realise', 'realisee', 'annule', 'annulee')


def _m():
    import models
    return models


def _annee(d):
    if d is None:
        return None
    return d.year if hasattr(d, 'year') else None


def faits(cid, exercice):
    """Chiffres de l'exercice, lus dans les modules existants (lecture seule)."""
    m = _m()
    f = {'exercice': exercice}
    client = m.db.session.get(m.Client, cid)
    f['organisation'] = getattr(client, 'nom', '') or ''
    rs = risques_actifs(cid)
    f['nb_risques'] = len(rs)
    f['nb_majeurs'] = sum(1 for r in rs if (score_risque(r) or 0) >= 15)
    f['categories'] = sorted({(r.categorie or '').strip() for r in rs if r.categorie})
    evals = [e for e in m.EvaluationRisque.query.filter_by(client_id=cid).all()
             if _annee(e.date_confirmation or e.created_at) == exercice]
    f['nb_evalues'] = len({e.risque_id for e in evals})
    execs = [e for e in m.ExecutionControle.query.filter_by(client_id=cid).all() if _annee(e.date_execution) == exercice]
    camps = [c for c in m.CampagneControle.query.filter_by(client_id=cid).all()
             if _annee(c.date_fin or c.date_debut) == exercice and not getattr(c, 'is_archived', False)]
    f['nb_controles'] = len(execs) + len(camps)
    f['nb_anomalies'] = sum(int(e.nb_anomalies or 0) for e in execs) + sum(int(c.nb_anomalies or 0) for c in camps)
    taux = [float(x.taux_conformite) for x in execs + camps if x.taux_conformite is not None]
    f['taux_conformite'] = round(sum(taux) / len(taux), 1) if taux else None
    audits = [a for a in m.Audit.query.filter_by(client_id=cid).all() if not getattr(a, 'is_archived', False)
              and _annee(a.date_debut_reelle or a.date_debut_prevue) == exercice]
    f['nb_missions'] = len(audits)
    f['nb_missions_terminees'] = sum(1 for a in audits if (a.statut or '').lower() in AUDIT_TERMINE)
    recos = [r for r in m.Recommandation.query.filter_by(client_id=cid).all() if _annee(r.created_at) == exercice]
    f['nb_recos'] = len(recos)
    auj = date.today()
    toutes = m.Recommandation.query.filter_by(client_id=cid).all()
    ouvertes = [r for r in toutes if (r.statut or '').lower() not in RECO_FERMEE]
    f['nb_recos_ouvertes'] = len(ouvertes)
    f['nb_recos_retard'] = sum(1 for r in ouvertes if r.date_echeance and (r.date_echeance.date() if isinstance(r.date_echeance, datetime) else r.date_echeance) < auj)
    incs = [i for i in m.Incident.query.filter_by(client_id=cid).all() if _annee(i.date_occurrence or i.created_at) == exercice]
    f['nb_incidents'] = len(incs)
    f['pertes'] = sum(float(i.impact_financier_reel or 0) for i in incs)
    f['nb_incidents_graves'] = sum(1 for i in incs if (i.gravite or '').lower() in ('critique', 'majeure', 'majeur', 'elevee', 'élevée', 'haute'))
    ext = m.RecommandationExterne.query.filter_by(client_id=cid).all()
    f['nb_ext'] = len(ext)
    f['nb_ext_regulateur'] = sum(1 for r in ext if r.source == 'regulateur')
    f['nb_ext_cac'] = sum(1 for r in ext if r.source == 'cac')
    f['nb_ext_ouvertes'] = sum(1 for r in ext if (r.statut or '').lower() not in ('cloturee', 'rejetee'))
    f['nb_ext_retard'] = sum(1 for r in ext if (r.statut or '').lower() not in ('cloturee', 'rejetee')
                             and r.date_echeance and (r.date_echeance.date() if isinstance(r.date_echeance, datetime) else r.date_echeance) < auj)
    plans = [p for p in m.PlanAction.query.filter_by(client_id=cid).all() if not getattr(p, 'is_archived', False)]
    f['nb_plans'] = len(plans)
    f['nb_plans_retard'] = sum(1 for p in plans if p.date_fin_prevue and (p.date_fin_prevue.date() if isinstance(p.date_fin_prevue, datetime) else p.date_fin_prevue) < auj
                               and (p.statut or '').lower() not in PLAN_TERMINE)
    f['nb_tiers'] = len([t for t in m.Tiers.query.filter_by(client_id=cid).all() if not getattr(t, 'is_archived', False)])
    f['dev'] = devise(cid)
    return f


def _n(x):
    return f'{x:,}'.replace(',', ' ') if isinstance(x, int) else str(x)


def texte_auto(section, f):
    """Premier jet d'une section à partir des chiffres ; les éléments non disponibles sont signalés « À compléter »."""
    e = f['exercice']
    if section == 'gouvernance':
        return (f"Au cours de l'exercice {e}, le dispositif de contrôle interne de {f['organisation'] or 'l’établissement'} "
                "s'est appuyé sur les organes de gouvernance (conseil d'administration et comités spécialisés), la direction "
                "générale, les fonctions de contrôle permanent, de gestion des risques et de conformité, et la fonction "
                f"d'audit interne. {A_COMPLETER}composition et réunions du conseil et des comités, changements d'organisation "
                "intervenus dans l'exercice]")
    if section == 'cartographie':
        cats = ', '.join(f['categories'][:8]) or '—'
        return (f"La cartographie des risques compte {_n(f['nb_risques'])} risques actifs, dont {_n(f['nb_majeurs'])} "
                f"risques majeurs (criticité de 15 ou plus). {_n(f['nb_evalues'])} risques ont été évalués au cours de l'exercice {e}. "
                f"Familles couvertes : {cats}. {A_COMPLETER}date de validation de la cartographie et de l'appétence au risque par le conseil]")
    if section == 'controle_permanent':
        taux = f"un taux de conformité moyen de {str(f['taux_conformite']).replace('.', ',')} %" if f['taux_conformite'] is not None else 'un taux de conformité non disponible'
        return (f"En {e}, {_n(f['nb_controles'])} contrôles de deuxième niveau et campagnes de contrôle ont été exécutés, "
                f"faisant ressortir {_n(f['nb_anomalies'])} anomalies et {taux}. Les anomalies ont donné lieu à des actions "
                "correctives suivies dans l'outil de pilotage.")
    if section == 'controle_periodique':
        return (f"Le plan d'audit {e} comprenait {_n(f['nb_missions'])} missions, dont {_n(f['nb_missions_terminees'])} terminées "
                f"à la date du rapport. {_n(f['nb_recos'])} recommandations ont été émises au cours de l'exercice. "
                f"À la date du rapport, {_n(f['nb_recos_ouvertes'])} recommandations restent ouvertes, dont {_n(f['nb_recos_retard'])} "
                "en retard par rapport à l'échéance convenue.")
    if section == 'conformite':
        return (f"La fonction conformité a assuré la veille réglementaire, le contrôle de conformité et le dispositif de lutte "
                f"contre le blanchiment. {_n(f['nb_tiers'])} tiers sont suivis dans le dispositif de connaissance de la clientèle "
                f"et des partenaires. {A_COMPLETER}nombre de déclarations de soupçon transmises à la cellule de renseignement "
                "financier, formations dispensées, principaux constats de conformité]")
    if section == 'risque_operationnel':
        return (f"{_n(f['nb_incidents'])} incidents opérationnels ont été déclarés en {e}, dont {_n(f['nb_incidents_graves'])} "
                f"de gravité élevée, pour des pertes financières constatées de {montant(f['pertes'], f['dev'])}. Les incidents "
                "significatifs ont fait l'objet d'une analyse des causes et d'actions correctives.")
    if section == 'recommandations_externes':
        return (f"{_n(f['nb_ext'])} recommandations externes sont suivies, dont {_n(f['nb_ext_regulateur'])} émises par "
                f"l'autorité de supervision et {_n(f['nb_ext_cac'])} par les commissaires aux comptes. {_n(f['nb_ext_ouvertes'])} "
                f"restent ouvertes, dont {_n(f['nb_ext_retard'])} en retard.")
    if section == 'plan_action':
        return (f"{_n(f['nb_plans'])} plans d'action sont en cours de suivi, dont {_n(f['nb_plans_retard'])} en retard. "
                f"{A_COMPLETER}priorités retenues pour l'exercice {e + 1} : renforcement du dispositif, missions prévues, "
                "chantiers de conformité]")
    return ''


def etat(texte):
    if not (texte or '').strip():
        return 'vide'
    return 'a_completer' if A_COMPLETER in texte else 'complet'


def _rapport(cid, rid):
    r = _m().db.session.get(_m().RapportReglementaire, rid)
    if r is None or r.client_id != cid:
        abort(404)
    return r


def _sections(r, f=None):
    out = []
    for code in MODELES[r.modele]['sections']:
        t = (r.sections or {}).get(code)
        if t is None and f is not None:
            t = texte_auto(code, f)
        out.append({'code': code, 'titre': TITRES[code], 'texte': t or '', 'etat': etat(t)})
    return out


@bp.route('/')
@requis(CODE, VOIR, GERER)
def liste(cid):
    m = _m()
    rapports = sorted(m.RapportReglementaire.query.filter_by(client_id=cid).all(), key=lambda r: (-(r.exercice or 0), r.modele))
    return render_template('egalyx/exc_rapports.html', rapports=rapports, modeles=MODELES, gerer=peut(CODE, GERER, cid=cid),
                           annee=date.today().year)


@bp.route('/nouveau', methods=['POST'])
@requis(CODE, GERER)
def nouveau(cid):
    m = _m()
    modele = request.form.get('modele')
    exercice = request.form.get('exercice', type=int)
    if modele not in MODELES or not exercice or not 2000 <= exercice <= 2100:
        flash('Modèle ou exercice invalide.', 'warning')
        return redirect(url_for('rapports_regl.liste'))
    existant = m.RapportReglementaire.query.filter_by(client_id=cid, modele=modele, exercice=exercice).first()
    if existant is not None:
        return redirect(url_for('rapports_regl.edition', rid=existant.id))
    f = faits(cid, exercice)
    r = m.RapportReglementaire(client_id=cid, modele=modele, exercice=exercice, statut='brouillon',
                               created_by=current_user.id,
                               sections={c: texte_auto(c, f) for c in MODELES[modele]['sections']})
    m.db.session.add(r)
    journaliser('rapport_reglementaire_cree', {'modele': modele, 'exercice': exercice}, client_id=cid)
    m.db.session.commit()
    flash('Rapport pré-rempli à partir de vos données. Relisez et complétez les sections signalées.', 'success')
    return redirect(url_for('rapports_regl.edition', rid=r.id))


@bp.route('/<int:rid>', methods=['GET', 'POST'])
@requis(CODE, VOIR, GERER)
def edition(cid, rid):
    m = _m()
    r = _rapport(cid, rid)
    gerer = peut(CODE, GERER, cid=cid)
    if request.method == 'POST':
        if not gerer:
            abort(403)
        action = request.form.get('action')
        if action == 'rouvrir':
            r.statut, r.valide_par_id, r.valide_le = 'brouillon', None, None
        elif r.statut == 'valide':
            flash('Rapport validé : rouvrez-le pour le modifier.', 'warning')
            return redirect(url_for('rapports_regl.edition', rid=r.id))
        else:
            sections = dict(r.sections or {})
            actualiser = request.form.get('actualiser')
            if actualiser in MODELES[r.modele]['sections']:
                sections[actualiser] = texte_auto(actualiser, faits(cid, r.exercice))
            else:
                for code in MODELES[r.modele]['sections']:
                    if f'texte_{code}' in request.form:
                        sections[code] = (request.form.get(f'texte_{code}') or '').strip()
            r.sections = sections
            try:
                m.marquer_json_modifie(r, 'sections')
            except Exception:  # noqa: BLE001
                pass
            if action == 'valider':
                r.statut, r.valide_par_id, r.valide_le = 'valide', current_user.id, datetime.utcnow()
        r.updated_at = datetime.utcnow()
        journaliser('rapport_reglementaire', {'id': r.id, 'action': action or 'enregistrer'}, client_id=cid)
        m.db.session.commit()
        flash('Rapport enregistré.' if action != 'valider' else 'Rapport validé.', 'success')
        return redirect(url_for('rapports_regl.edition', rid=r.id))
    sections = _sections(r)
    completes = sum(1 for s in sections if s['etat'] == 'complet')
    return render_template('egalyx/exc_rapport_edition.html', r=r, modele=MODELES[r.modele], sections=sections,
                           completes=completes, gerer=gerer and r.statut != 'valide', peut_rouvrir=gerer and r.statut == 'valide')


def document_word(r, sections, organisation=''):
    from docx import Document
    from docx.shared import Pt
    doc = Document()
    st = doc.styles['Normal']
    st.font.name, st.font.size = 'Calibri', Pt(11)
    doc.add_heading(MODELES[r.modele]['nom'], 0)
    doc.add_paragraph(f"{organisation} — exercice {r.exercice}")
    doc.add_paragraph().add_run(MODELES[r.modele]['texte']).italic = True
    for i, s in enumerate(sections, 1):
        doc.add_heading(f"{i}. {s['titre']}", level=1)
        for para in (s['texte'] or '').split('\n'):
            if para.strip():
                doc.add_paragraph(para.strip())
    b = io.BytesIO()
    doc.save(b)
    b.seek(0)
    return b


@bp.route('/<int:rid>/word')
@requis(CODE, VOIR, GERER)
def word(cid, rid):
    m = _m()
    r = _rapport(cid, rid)
    client = m.db.session.get(m.Client, cid)
    b = document_word(r, _sections(r), getattr(client, 'nom', '') or '')
    return send_file(b, as_attachment=True, download_name=f'rapport_{r.modele}_{r.exercice}.docx',
                     mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document')


@bp.route('/<int:rid>/imprimer')
@requis(CODE, VOIR, GERER)
def imprimer(cid, rid):
    m = _m()
    r = _rapport(cid, rid)
    client = m.db.session.get(m.Client, cid)
    return render_template('egalyx/exc_rapport_imprimer.html', r=r, modele=MODELES[r.modele], sections=_sections(r),
                           organisation=getattr(client, 'nom', '') or '')


def enregistrer(app):
    app.register_blueprint(bp)
