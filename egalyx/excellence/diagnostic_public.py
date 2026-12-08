"""
Diagnostic gratuit sur le site public (/diagnostic-gratuit) — piloté par le super admin, DÉSACTIVÉ par défaut.

Un visiteur répond au même questionnaire que le diagnostic express, laisse ses coordonnées (avec son accord) et voit tout
de suite ses risques prioritaires et les premières actions. Il reçoit la synthèse par e-mail ; le super admin est
prévenu (notification + e-mail) et retrouve les demandes dans /super-admin/diagnostic-gratuit.
Les demandes sont enregistrées dans demandes_contact (référence « DIAG-… »), comme les demandes du formulaire de contact.
Rien n'est créé dans les espaces clients.

Protection : page 404 tant que le super admin ne l'a pas activée, jeton CSRF, champ piège anti-robot,
au plus 5 diagnostics par heure et par adresse IP.
"""
import csv
import io
import json
import secrets
from datetime import datetime, timedelta

from flask import Blueprint, Response, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user

from egalyx.commun import adresse_ip, super_admin_requis
from egalyx.excellence.diagnostic_moteur import (QUESTIONS, REPONSES_VALIDES, actions_prioritaires, completer, proposer,
                                                 sections)

bp_public = Blueprint('diagnostic_gratuit', __name__, url_prefix='/diagnostic-gratuit')
bp_admin = Blueprint('diagnostic_gratuit_admin', __name__, url_prefix='/super-admin/diagnostic-gratuit')
CLE = 'diagnostic_gratuit'
PREFIXE = 'DIAG-'
MARQUEUR = '\n\n--- réponses ---\n'
MAX_PAR_HEURE = 5
DEFAUT = {'actif': False, 'destinataire': ''}


# ------------------------------------------------------------------------------------------------ réglages
def reglages():
    try:
        import models as m
        p = m.ParametreSite.query.filter_by(cle=CLE).first()
        return dict(DEFAUT, **(p.valeur or {})) if p is not None else dict(DEFAUT)
    except Exception:  # noqa: BLE001 — table absente, base indisponible : le diagnostic reste fermé
        return dict(DEFAUT)


def definir(valeur):
    import models as m
    p = m.ParametreSite.query.filter_by(cle=CLE).first()
    if p is None:
        p = m.ParametreSite(cle=CLE)
        m.db.session.add(p)
    p.valeur = dict(valeur)
    p.updated_at = datetime.utcnow()


def actif():
    return bool(reglages().get('actif'))


# ------------------------------------------------------------------------------------------------ outils
def _libelle(code, valeur):
    for q in QUESTIONS:
        if q[0] == code:
            return dict(q[3]).get(valeur, valeur)
    return valeur


def reponses_de(demande):
    """Réponses enregistrées avec une demande (dans le message, après le marqueur)."""
    try:
        return json.loads((demande.message or '').split(MARQUEUR, 1)[1])
    except Exception:  # noqa: BLE001
        return {}


def texte_synthese(nom, societe, prop, actions):
    lignes = [f"Bonjour {nom},", "",
              f"Merci d'avoir réalisé le diagnostic gratuit Egalyx{(' pour ' + societe) if societe else ''}. Voici votre synthèse.", "",
              "VOS RISQUES PRIORITAIRES (cotation de 1 à 25)"]
    lignes += [f"  {i}. {o['intitule']} — {o['score']}/25" for i, o in enumerate(prop[:5], 1)]
    lignes += ["", "LES ACTIONS À MENER EN PREMIER"]
    lignes += [f"  {i}. {a['action']} ({a['responsable']})" for i, a in enumerate(actions, 1)]
    lignes += ["", f"Au total, {len(prop)} risques ont été repérés, dont {sum(1 for o in prop if o['score'] >= 12)} prioritaires.",
               "Avec Egalyx Control, ce diagnostic devient en un clic votre cartographie des risques, vos contrôles, "
               "votre plan d'action et vos indicateurs.", "",
               "Pour en parler : https://egalyx.com/home#contact", "", "L'équipe Egalyx"]
    return '\n'.join(lignes)


def _prevenir_super_admins(d, prop, destinataire):
    import models as m
    from egalyx import courriel
    titre = f"Diagnostic gratuit : {d.nom_complet}{(' — ' + d.societe) if d.societe else ''}"
    prio = sum(1 for o in prop if o['score'] >= 12)
    texte = (f"{d.nom_complet} ({d.email}{', ' + d.telephone if d.telephone else ''}) a réalisé le diagnostic gratuit.\n"
             f"Organisation : {d.societe or '—'}\nRisques : {len(prop)} dont {prio} prioritaires.\n"
             f"Premier risque : {prop[0]['intitule'] if prop else '—'}\nRéférence : {d.reference}")
    admins = [u for u in m.User.query.filter_by(role='super_admin').all() if getattr(u, 'is_active', True)]
    for u in admins:
        try:
            m.db.session.add(m.Notification(type_notification='info', titre=titre[:200], message=texte, destinataire_id=u.id,
                                            entite_type='demande_contact', entite_id=d.id))
        except Exception:  # noqa: BLE001
            pass
    dest = [destinataire] if destinataire else [u.email for u in admins if getattr(u, 'email', None)]
    try:
        courriel.envoyer(dest, titre, texte)
    except Exception:  # noqa: BLE001
        pass


# ------------------------------------------------------------------------------------------------ page publique
@bp_public.route('/', methods=['GET', 'POST'])
def formulaire():
    import models as m
    if not actif():
        abort(404)
    ctx = {'sections': sections(), 'questions': QUESTIONS, 'manquantes': [], 'rep': {}, 'contact': {}}
    if request.method == 'GET':
        return render_template('egalyx/exc_diagnostic_public.html', **ctx)
    rep = {q[0]: request.form.get(q[0]) for q in QUESTIONS}
    contact = {k: (request.form.get(k) or '').strip()[:200] for k in ('nom', 'societe', 'email', 'telephone')}
    manquantes = [q for q, v in rep.items() if v not in REPONSES_VALIDES[q]]
    erreurs = []
    if manquantes:
        erreurs.append(f'{len(manquantes)} question(s) sans réponse.')
    if not contact['nom']:
        erreurs.append('Indiquez votre nom.')
    if '@' not in contact['email'] or '.' not in contact['email'].split('@')[-1] or ' ' in contact['email']:
        erreurs.append('Indiquez une adresse e-mail valide pour recevoir votre synthèse.')
    if not request.form.get('accord'):
        erreurs.append('Cochez la case d’accord pour recevoir votre synthèse.')
    if erreurs:
        for e in erreurs:
            flash(e, 'warning')
        return render_template('egalyx/exc_diagnostic_public.html', **dict(ctx, rep=rep, contact=contact, manquantes=manquantes))
    prop = proposer(rep)
    actions = actions_prioritaires(prop)
    resultat = dict(prop=prop, actions=actions, nom=contact['nom'], pays=_libelle('pays', rep['pays']))
    if request.form.get('site_web'):          # champ piège : un robot l'a rempli, on affiche sans rien enregistrer
        return render_template('egalyx/exc_diagnostic_public_resultat.html', **resultat)
    ip = adresse_ip()[:50]
    depuis = datetime.utcnow() - timedelta(hours=1)
    recentes = [d for d in m.DemandeContact.query.filter_by(ip_address=ip).all()
                if (d.reference or '').startswith(PREFIXE) and d.created_at and d.created_at >= depuis]
    if len(recentes) >= MAX_PAR_HEURE:
        flash('Trop de diagnostics depuis cette connexion. Réessayez dans une heure.', 'warning')
        return render_template('egalyx/exc_diagnostic_public.html', **dict(ctx, rep=rep, contact=contact)), 429
    resume = (f"Diagnostic gratuit — {_libelle('secteur', rep['secteur'])}, {_libelle('effectif', rep['effectif'])} personnes, "
              f"{_libelle('pays', rep['pays'])}.\nRisques prioritaires :\n"
              + '\n'.join(f"- {o['intitule']} ({o['score']}/25)" for o in prop[:5]))
    d = m.DemandeContact(reference=f"{PREFIXE}{datetime.utcnow():%Y%m%d}-{secrets.token_hex(3).upper()}",
                         nom_complet=contact['nom'], email=contact['email'], societe=contact['societe'] or None,
                         telephone=contact['telephone'] or None, sujet='Diagnostic gratuit',
                         message=resume + MARQUEUR + json.dumps(rep, ensure_ascii=False), ip_address=ip,
                         user_agent=(request.headers.get('User-Agent') or '')[:500], traite=False)
    m.db.session.add(d)
    m.db.session.flush()
    _prevenir_super_admins(d, prop, reglages().get('destinataire'))
    m.db.session.commit()
    try:
        from egalyx import courriel
        courriel.envoyer([contact['email']], 'Votre diagnostic des risques — Egalyx',
                         texte_synthese(contact['nom'], contact['societe'], prop, actions))
    except Exception:  # noqa: BLE001 — l'envoi ne doit jamais empêcher d'afficher le résultat
        pass
    return render_template('egalyx/exc_diagnostic_public_resultat.html', **resultat)


# ------------------------------------------------------------------------------------------------ super admin
def _demandes():
    import models as m
    ds = [d for d in m.DemandeContact.query.all() if (d.reference or '').startswith(PREFIXE)]
    return sorted(ds, key=lambda d: d.created_at or datetime.min, reverse=True)


@bp_admin.route('/', methods=['GET', 'POST'])
@super_admin_requis
def tableau():
    import models as m
    if request.method == 'POST':
        dest = (request.form.get('destinataire') or '').strip()
        if dest and '@' not in dest:
            flash('Adresse e-mail de destination invalide.', 'warning')
        else:
            definir({'actif': bool(request.form.get('actif')), 'destinataire': dest})
            m.db.session.commit()
            flash('Diagnostic gratuit ' + ('activé : la page publique est ouverte.' if request.form.get('actif')
                                           else 'désactivé : la page publique est fermée.'), 'success')
        return redirect(url_for('diagnostic_gratuit_admin.tableau'))
    ds = _demandes()
    filtre = request.args.get('statut', '')
    if filtre == 'a_traiter':
        ds = [d for d in ds if not d.traite]
    lignes = []
    for d in ds:
        rep = reponses_de(d)
        prop = proposer(rep) if rep else []
        lignes.append({'d': d, 'secteur': _libelle('secteur', rep.get('secteur', '')), 'pays': _libelle('pays', rep.get('pays', '')),
                       'effectif': _libelle('effectif', rep.get('effectif', '')),
                       'prioritaires': sum(1 for o in prop if o['score'] >= 12), 'premier': prop[0]['intitule'] if prop else ''})
    if request.args.get('format') == 'csv':
        f = io.StringIO()
        w = csv.writer(f, delimiter=';')
        w.writerow(['Date', 'Référence', 'Nom', 'Organisation', 'E-mail', 'Téléphone', 'Pays', 'Secteur', 'Effectif',
                    'Risques prioritaires', 'Premier risque', 'Traité'])
        for l in lignes:
            d = l['d']
            w.writerow([d.created_at.strftime('%d/%m/%Y %H:%M') if d.created_at else '', d.reference, d.nom_complet, d.societe or '',
                        d.email, d.telephone or '', l['pays'], l['secteur'], l['effectif'], l['prioritaires'], l['premier'],
                        'oui' if d.traite else 'non'])
        return Response('﻿' + f.getvalue(), mimetype='text/csv',
                        headers={'Content-Disposition': 'attachment; filename=diagnostics-gratuits.csv'})
    tous = _demandes()
    semaine = datetime.utcnow() - timedelta(days=7)
    kpi = {'total': len(tous), 'semaine': sum(1 for d in tous if d.created_at and d.created_at >= semaine),
           'a_traiter': sum(1 for d in tous if not d.traite)}
    return render_template('egalyx/exc_diagnostic_gratuit_admin.html', reglages=reglages(), lignes=lignes, kpi=kpi,
                           filtre=filtre, lien=url_for('diagnostic_gratuit.formulaire', _external=True))


@bp_admin.route('/<int:demande_id>', methods=['GET', 'POST'])
@super_admin_requis
def detail(demande_id):
    import models as m
    d = m.db.session.get(m.DemandeContact, demande_id)
    if d is None or not (d.reference or '').startswith(PREFIXE):
        abort(404)
    if request.method == 'POST':
        d.notes = (request.form.get('notes') or '').strip() or None
        traite = bool(request.form.get('traite'))
        if traite and not d.traite:
            d.traite_le, d.traite_par = datetime.utcnow(), current_user.id
        d.traite = traite
        m.db.session.commit()
        flash('Demande mise à jour.', 'success')
        return redirect(url_for('diagnostic_gratuit_admin.detail', demande_id=d.id))
    rep = reponses_de(d)
    prop = proposer(rep) if rep else []
    reponses = [(q[1], q[2], _libelle(q[0], completer(rep).get(q[0], ''))) for q in QUESTIONS] if rep else []
    return render_template('egalyx/exc_diagnostic_gratuit_detail.html', d=d, prop=prop, actions=actions_prioritaires(prop),
                           reponses=reponses, resume=(d.message or '').split(MARQUEUR, 1)[0])


def enregistrer(app):
    app.register_blueprint(bp_public)
    app.register_blueprint(bp_admin)
    app.jinja_env.globals['diagnostic_gratuit_actif'] = actif
    try:
        from egalyx.commun import exempter_controle_ancien
        exempter_controle_ancien(app, ['diagnostic_gratuit.formulaire'])
    except Exception:  # noqa: BLE001
        pass
    with app.app_context():
        try:
            import models as m
            m.ParametreSite.__table__.create(m.db.engine, checkfirst=True)
        except Exception:  # noqa: BLE001
            pass
