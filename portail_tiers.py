"""
Portail tiers (module « portail_tiers », sur activation du super admin).

L'organisation envoie à un fournisseur, un client ou un partenaire un LIEN PERSONNEL (jeton aléatoire, durée limitée) :
le tiers remplit lui-même son questionnaire d'évaluation (identité, intégrité, sanctions, conformité, sécurité,
social) et dépose ses pièces, sans créer de compte. L'organisation revoit les réponses, voit un score et des signaux
d'alerte, puis enregistre le résultat comme REVUE dans la fiche du tiers existante (module Tiers et LCB-FT).
"""
import secrets
from datetime import datetime, timedelta

from flask import Blueprint, Response, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user

from egalyx.commun import journaliser
from egalyx.excellence import module_actif, requis

CODE = 'portail_tiers'
DROIT = 'can_manage_portail_tiers'
bp = Blueprint('portail_tiers', __name__, url_prefix='/conformite/portail-tiers')
bp_public = Blueprint('portail_tiers_public', __name__, url_prefix='/portail/tiers')
TAILLE_MAX = 5 * 1024 * 1024
TYPES = {b'%PDF': 'application/pdf', b'\x89PNG': 'image/png', b'\xff\xd8\xff': 'image/jpeg'}

# (code, section, question, type, options, poids, réponse attendue, signal d'alerte si...)
QUESTIONS = [
    ('raison_sociale', 'Identité', "Raison sociale", 'texte', None, 0, None, None),
    ('immatriculation', 'Identité', "Numéro d'immatriculation (RCCM, SIREN…)", 'texte', None, 0, None, None),
    ('pays', 'Identité', "Pays d'immatriculation", 'texte', None, 0, None, None),
    ('beneficiaires', 'Identité', "Bénéficiaires effectifs (personnes détenant 25 % ou plus)", 'texte', None, 0, None, None),
    ('code_conduite', 'Intégrité et anticorruption', "Votre entreprise dispose-t-elle d'un code de conduite anticorruption diffusé au personnel ?", 'choix', ('oui', 'non', 'en_cours'), 10, 'oui', None),
    ('piece_code', 'Intégrité et anticorruption', "Code de conduite (facultatif)", 'fichier', None, 0, None, None),
    ('ppe', 'Intégrité et anticorruption', "Un dirigeant, actionnaire ou bénéficiaire est-il une personne politiquement exposée ?", 'choix', ('oui', 'non'), 10, 'non', 'oui'),
    ('condamnation', 'Intégrité et anticorruption', "L'entreprise ou un dirigeant a-t-il été poursuivi ou condamné pour corruption, fraude ou blanchiment ces cinq dernières années ?", 'choix', ('oui', 'non'), 15, 'non', 'oui'),
    ('sanctions', 'Intégrité et anticorruption', "L'entreprise, ses dirigeants ou ses actionnaires figurent-ils sur une liste de sanctions (ONU, UE, OFAC, nationale) ?", 'choix', ('oui', 'non'), 15, 'non', 'oui'),
    ('intermediaires', 'Intégrité et anticorruption', "Faites-vous appel à des intermédiaires rémunérés pour obtenir des contrats ou des autorisations publiques ?", 'choix', ('oui', 'non'), 5, 'non', None),
    ('fiscal', 'Conformité', "Attestation de régularité fiscale de moins de 3 mois", 'fichier', None, 10, 'piece', None),
    ('social', 'Conformité', "Attestation de régularité sociale (cotisations)", 'fichier', None, 5, 'piece', None),
    ('donnees', 'Conformité', "Si vous traitez des données personnelles pour notre compte, appliquez-vous les règles de protection des données (loi nationale, RGPD) ?", 'choix', ('oui', 'non', 'sans_objet'), 5, 'oui', None),
    ('securite_it', 'Sécurité', "Disposez-vous de sauvegardes régulières et d'une double authentification sur vos accès sensibles ?", 'choix', ('oui', 'non', 'en_cours'), 5, 'oui', None),
    ('travail_enfants', 'Social et environnement', "Le travail des enfants est-il interdit et contrôlé chez vous et vos sous-traitants ?", 'choix', ('oui', 'non'), 10, 'oui', None),
    ('sante_securite', 'Social et environnement', "Avez-vous une politique de santé et sécurité au travail appliquée ?", 'choix', ('oui', 'non', 'en_cours'), 10, 'oui', None),
]
LIBELLES = {'oui': 'Oui', 'non': 'Non', 'en_cours': 'En cours', 'sans_objet': 'Sans objet'}
RISQUES_TXT = {'faible': 'faible', 'moyen': 'moyen', 'eleve': 'élevé'}


def _m():
    import models
    return models


def evaluer(reponses, pieces=()):
    """Score de 0 à 100 (plus c'est haut, mieux c'est), niveau de risque et signaux d'alerte."""
    total = obtenu = 0
    alertes = []
    pieces = set(pieces)
    for code, _s, q, type_, _o, poids, attendu, alerte in QUESTIONS:
        if not poids:
            continue
        total += poids
        v = (reponses or {}).get(code)
        if type_ == 'fichier':
            obtenu += poids if code in pieces else 0
        elif v == attendu or v == 'sans_objet':
            obtenu += poids
        elif v == 'en_cours':
            obtenu += poids / 2
        if alerte and v == alerte:
            alertes.append(q)
    score = round(obtenu / total * 100) if total else 0
    niveau = 'eleve' if alertes or score < 50 else ('moyen' if score < 75 else 'faible')
    return score, niveau, alertes


def _type_fichier(octets):
    for debut, mime in TYPES.items():
        if octets.startswith(debut):
            return mime
    return None


def _invitation(cid, iid):
    i = _m().db.session.get(_m().InvitationTiers, iid)
    if i is None or i.client_id != cid:
        abort(404)
    return i


def _pieces(inv):
    return _m().PieceInvitationTiers.query.filter_by(invitation_id=inv.id).all()


# ---------------------------------------------------------------- côté organisation
@bp.route('/', methods=['GET', 'POST'])
@requis(CODE, DROIT)
def liste(cid):
    m = _m()
    tiers = sorted([t for t in m.Tiers.query.filter_by(client_id=cid).all() if not getattr(t, 'is_archived', False)],
                   key=lambda t: t.nom or '')
    lien = None
    if request.method == 'POST':
        tid = request.form.get('tiers_id', type=int)
        t = m.db.session.get(m.Tiers, tid) if tid else None
        if t is None or t.client_id != cid:
            flash('Choisissez un tiers.', 'warning')
            return redirect(url_for('portail_tiers.liste'))
        jours = max(1, min(90, request.form.get('jours', type=int) or 30))
        inv = m.InvitationTiers(client_id=cid, tiers_id=t.id, jeton=secrets.token_urlsafe(32), modele='standard',
                                statut='envoyee', reponses={}, envoye_a=(request.form.get('email') or '').strip()[:200] or None,
                                expire_le=datetime.utcnow() + timedelta(days=jours), created_by=current_user.id)
        m.db.session.add(inv)
        journaliser('portail_tiers_invitation', {'tiers_id': t.id, 'jours': jours}, client_id=cid)
        m.db.session.commit()
        lien = url_for('portail_tiers_public.repondre', jeton=inv.jeton, _external=True)
        if inv.envoye_a:
            try:
                from egalyx import courriel
                if courriel.est_configure():
                    courriel.envoyer([inv.envoye_a], 'Questionnaire d’évaluation à compléter',
                                     f"Bonjour,\n\nNous vous remercions de compléter le questionnaire d'évaluation de "
                                     f"{t.nom} avant le {inv.expire_le.strftime('%d/%m/%Y')} :\n{lien}\n\n"
                                     "Ce lien est personnel ; aucun compte n'est nécessaire.\n")
                    flash(f'Invitation envoyée à {inv.envoye_a}.', 'success')
            except Exception:  # noqa: BLE001
                flash("L'e-mail n'a pas pu partir : copiez le lien ci-dessous et envoyez-le vous-même.", 'warning')
    invitations = sorted(m.InvitationTiers.query.filter_by(client_id=cid).all(), key=lambda i: i.created_at or datetime.min, reverse=True)
    noms = {t.id: t.nom for t in tiers}
    return render_template('egalyx/exc_portail_liste.html', tiers=tiers, invitations=invitations, noms=noms, lien=lien,
                           maintenant=datetime.utcnow())


@bp.route('/<int:iid>', methods=['GET', 'POST'])
@requis(CODE, DROIT)
def revue(cid, iid):
    m = _m()
    inv = _invitation(cid, iid)
    t = m.db.session.get(m.Tiers, inv.tiers_id)
    pieces = _pieces(inv)
    score, niveau, alertes = evaluer(inv.reponses, [p.question for p in pieces])
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'annuler' and inv.statut != 'soumise':
            inv.statut = 'annulee'
        elif action == 'revue' and inv.statut == 'soumise' and not inv.revu_le:
            # revue ajoutée à la fiche du tiers : note sur 5 comme les autres revues, vigilance du tiers inchangée
            m.db.session.add(m.RevueTiers(client_id=cid, tiers_id=inv.tiers_id, type_revue='questionnaire_portail',
                                          note=round(score / 20, 1), niveau_vigilance=getattr(t, 'niveau_vigilance', None),
                                          score_lcb=getattr(t, 'score_lcb', None), auteur_id=current_user.id,
                                          commentaire=(f"Questionnaire rempli par le tiers le {inv.soumis_le.strftime('%d/%m/%Y')} "
                                                       f"via le portail : score {score}/100, risque {RISQUES_TXT[niveau]}."
                                                       + (f" Signaux d'alerte : {'; '.join(alertes)}" if alertes else '')
                                                       + ' ' + (request.form.get('commentaire') or '')).strip()))
            inv.revu_par_id, inv.revu_le = current_user.id, datetime.utcnow()
        journaliser('portail_tiers_revue', {'invitation': inv.id, 'action': action}, client_id=cid)
        m.db.session.commit()
        flash('Enregistré.', 'success')
        return redirect(url_for('portail_tiers.revue', iid=inv.id))
    return render_template('egalyx/exc_portail_revue.html', inv=inv, tiers=t, pieces=pieces, questions=QUESTIONS,
                           libelles=LIBELLES, score=score, niveau=niveau, alertes=alertes,
                           lien=url_for('portail_tiers_public.repondre', jeton=inv.jeton, _external=True))


@bp.route('/<int:iid>/piece/<int:pid>')
@requis(CODE, DROIT)
def piece(cid, iid, pid):
    m = _m()
    inv = _invitation(cid, iid)
    p = m.db.session.get(m.PieceInvitationTiers, pid)
    if p is None or p.invitation_id != inv.id or p.client_id != cid:
        abort(404)
    nom = (p.nom_fichier or 'piece').replace('"', '')
    return Response(bytes(p.donnees), mimetype=p.type_mime or 'application/octet-stream',
                    headers={'Content-Disposition': f'attachment; filename="{nom}"', 'X-Content-Type-Options': 'nosniff'})


# ---------------------------------------------------------------- côté tiers (sans compte)
def _invitation_publique(jeton):
    m = _m()
    if not jeton or len(jeton) > 64:
        abort(404)
    inv = m.InvitationTiers.query.filter_by(jeton=jeton).first()
    if inv is None or inv.statut == 'annulee' or not module_actif(inv.client_id, CODE):
        abort(404)
    return inv


@bp_public.route('/<jeton>', methods=['GET', 'POST'])
def repondre(jeton):
    m = _m()
    inv = _invitation_publique(jeton)
    client = m.db.session.get(m.Client, inv.client_id)
    t = m.db.session.get(m.Tiers, inv.tiers_id)
    expire = inv.expire_le is not None and inv.expire_le < datetime.utcnow()
    fermee = inv.statut == 'soumise' or expire
    pieces = _pieces(inv)
    if request.method == 'POST' and not fermee:
        rep = dict(inv.reponses or {})
        for code, _s, _q, type_, options, *_ in QUESTIONS:
            if type_ == 'texte':
                rep[code] = (request.form.get(code) or '').strip()[:500]
            elif type_ == 'choix':
                v = request.form.get(code)
                if v in options:
                    rep[code] = v
            elif type_ == 'fichier':
                f = request.files.get(code)
                if f and f.filename:
                    octets = f.read(TAILLE_MAX + 1)
                    mime = _type_fichier(octets)
                    if len(octets) > TAILLE_MAX or mime is None:
                        flash(f"« {f.filename} » refusé : PDF, PNG ou JPEG de 5 Mo au plus.", 'warning')
                        continue
                    for ancien in [p for p in pieces if p.question == code]:
                        m.db.session.delete(ancien)
                    m.db.session.add(m.PieceInvitationTiers(client_id=inv.client_id, invitation_id=inv.id, question=code,
                                                            nom_fichier=f.filename[:255], type_mime=mime,
                                                            taille=len(octets), donnees=octets))
        inv.reponses = rep
        try:
            m.marquer_json_modifie(inv, 'reponses')
        except Exception:  # noqa: BLE001
            pass
        if request.form.get('action') == 'soumettre':
            pieces = _pieces(inv)
            inv.score, inv.niveau, _a = evaluer(rep, [p.question for p in pieces])
            inv.statut, inv.soumis_le = 'soumise', datetime.utcnow()
        else:
            inv.statut = 'en_cours'
        inv.updated_at = datetime.utcnow()
        m.db.session.commit()
        return redirect(url_for('portail_tiers_public.repondre', jeton=jeton))
    sections = []
    for q in QUESTIONS:
        if not sections or sections[-1][0] != q[1]:
            sections.append((q[1], []))
        sections[-1][1].append(q)
    remplies = sum(1 for q in QUESTIONS if (inv.reponses or {}).get(q[0]) or q[0] in {p.question for p in pieces})
    return render_template('egalyx/exc_portail_public.html', inv=inv, tiers=t, organisation=getattr(client, 'nom', ''),
                           sections=sections, libelles=LIBELLES, pieces={p.question: p for p in pieces},
                           fermee=fermee, expire=expire, remplies=remplies, total=len(QUESTIONS))


def enregistrer(app):
    app.register_blueprint(bp)
    app.register_blueprint(bp_public)
    try:
        from egalyx.commun import exempter_controle_ancien
        exempter_controle_ancien(app, ['portail_tiers_public.repondre'])
    except Exception:  # noqa: BLE001
        pass
