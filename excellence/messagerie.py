"""
Notifications Teams / Slack (module « messagerie_equipe », sur activation du super admin).

Les notifications que l'application crée déjà (KRI en alerte, incidents, échéances, validations, signalements) sont
recopiées dans un canal de la messagerie d'équipe de l'organisation, via un lien « webhook » entrant :
  - Microsoft Teams : flux Workflows « Publier dans un canal à la réception d'une requête webhook » (ou ancien
    connecteur « Incoming Webhook ») ;
  - Slack : « Incoming Webhooks ».
Aucune donnée détaillée d'un signalement (dispositif d'alerte) n'est envoyée : seulement « nouveau signalement reçu ».
Le lien est gardé chiffré ; seules les adresses Microsoft et Slack sont acceptées (pas d'envoi vers un serveur
quelconque). Une notification envoyée à plusieurs destinataires n'est publiée qu'une fois.
"""
import re
import threading

from flask import Blueprint, flash, redirect, render_template, request, url_for

from egalyx.commun import journaliser
from egalyx.excellence import enregistrer_preferences, module_actif, preferences, requis

CODE = 'messagerie_equipe'
DROIT = 'can_manage_messagerie'
CLE = 'messagerie_equipe'
bp = Blueprint('messagerie', __name__, url_prefix='/integrations/messagerie')

EVENEMENTS = [('kri', 'KRI en alerte ou critique'), ('incident', 'Incident déclaré, assigné ou résolu'),
              ('incident_alerte', 'Incident : délai dépassé ou escalade'), ('echeance', 'Échéance proche ou dépassée'),
              ('a_valider', 'Élément à valider'), ('signalement', 'Nouveau signalement (sans aucun détail)')]
DEFAUT = {'actif': False, 'type': 'teams', 'url': '', 'evenements': ['kri', 'incident', 'incident_alerte', 'echeance']}
HOTES = re.compile(r'^https://([a-z0-9-]+\.)*(webhook\.office\.com|logic\.azure\.com|powerplatform\.com|'
                   r'environment\.api\.powerplatform\.com|hooks\.slack\.com)(:443)?/', re.I)


def url_autorisee(url):
    return bool(url) and len(url) < 1000 and bool(HOTES.match(url.strip())) and not re.search(r'\s', url.strip())


def _chiffrer(url):
    try:
        from models import chiffrer_secret
        return chiffrer_secret(url)
    except Exception:  # noqa: BLE001
        return url


def _dechiffrer(url):
    try:
        from models import dechiffrer_secret
        return dechiffrer_secret(url)
    except Exception:  # noqa: BLE001
        return url


def charge_utile(type_, titre, texte, lien, couleur='attention'):
    """Message au format attendu par Teams (carte adaptative) ou Slack (texte)."""
    if type_ == 'slack':
        return {'text': f'*{titre}*\n{texte}' + (f'\n<{lien}|Ouvrir dans Egalyx>' if lien else '')}
    corps = [{'type': 'TextBlock', 'text': titre, 'weight': 'Bolder', 'size': 'Medium', 'wrap': True, 'color': couleur},
             {'type': 'TextBlock', 'text': texte, 'wrap': True}]
    carte = {'$schema': 'http://adaptivecards.io/schemas/adaptive-card.json', 'type': 'AdaptiveCard', 'version': '1.4',
             'body': corps}
    if lien:
        carte['actions'] = [{'type': 'Action.OpenUrl', 'title': 'Ouvrir dans Egalyx', 'url': lien}]
    return {'type': 'message', 'attachments': [{'contentType': 'application/vnd.microsoft.card.adaptive', 'content': carte}]}


def poster(url, donnees, poster_=None):
    import requests
    r = (poster_ or requests.post)(url, json=donnees, timeout=10, allow_redirects=False)
    return 200 <= getattr(r, 'status_code', 0) < 300


def message_de(n, code):
    """Titre et texte publiés pour une notification ; rien de confidentiel pour un signalement."""
    if code == 'signalement':
        return 'Nouveau signalement reçu', "Un signalement attend son traitement dans le dispositif d'alerte."
    titre = (n.titre or 'Notification Egalyx')[:200]
    texte = (n.message or '')[:600]
    return titre, texte


# ---------------------------------------------------------------- branchement sur les notifications existantes
def _apres_flush(session_, _ctx):
    import models as m
    nouvelles = [n for n in session_.new if isinstance(n, m.Notification)]
    if not nouvelles:
        return
    from egalyx.notifications_prefs import _base, evenement
    cache = {}
    with session_.no_autoflush:
        for n in nouvelles:
            cid = n.client_id
            if cid is None and n.destinataire_id:
                u = session_.get(m.User, n.destinataire_id)
                cid = getattr(u, 'client_id', None)
            if not cid:
                continue
            if cid not in cache:
                try:
                    reg = preferences(cid, CLE, DEFAUT) if module_actif(cid, CODE) else None
                except Exception:  # noqa: BLE001
                    reg = None
                cache[cid] = reg if reg and reg.get('actif') and reg.get('url') else None
            reg = cache[cid]
            if reg is None:
                continue
            code = evenement(n)
            if code not in (reg.get('evenements') or []):
                continue
            titre, texte = message_de(n, code)
            lien = f"{_base()}/notifications/notification/{n.id}/lire" if (n.id and code != 'signalement') else _base()
            cle = (cid, titre, texte)
            envois = session_.info.setdefault('egalyx_messagerie', {})
            if cle not in envois:
                couleur = 'attention' if code in ('kri', 'incident_alerte') else 'default'
                envois[cle] = (_dechiffrer(reg['url']), charge_utile(reg.get('type', 'teams'), titre, texte, lien, couleur))


def _apres_commit(session_):
    envois = session_.info.pop('egalyx_messagerie', None)
    if not envois:
        return

    def envoyer():
        for url, donnees in envois.values():
            try:
                if url_autorisee(url):
                    poster(url, donnees)
            except Exception:  # noqa: BLE001
                pass
    threading.Thread(target=envoyer, daemon=True).start()


# ---------------------------------------------------------------- réglages
@bp.route('/', methods=['GET', 'POST'])
@requis(CODE, DROIT)
def reglages(cid):
    import models as m
    reg = preferences(cid, CLE, DEFAUT)
    if request.method == 'POST':
        action = request.form.get('action')
        url = (request.form.get('url') or '').strip()
        type_ = request.form.get('type') if request.form.get('type') in ('teams', 'slack') else 'teams'
        if url and not url_autorisee(url):
            flash("Adresse refusée : seules les adresses de webhook Microsoft Teams (Workflows ou connecteur) et Slack sont acceptées.", 'danger')
            return redirect(url_for('messagerie.reglages'))
        nouveau = {'actif': bool(request.form.get('actif')), 'type': type_,
                   'url': _chiffrer(url) if url else reg.get('url', ''),
                   'evenements': [c for c, _ in EVENEMENTS if request.form.get(f'ev_{c}')]}
        if request.form.get('effacer'):
            nouveau['url'], nouveau['actif'] = '', False
        enregistrer_preferences(cid, CLE, nouveau)
        journaliser('messagerie_equipe', {'actif': nouveau['actif'], 'type': type_, 'evenements': nouveau['evenements']},
                    client_id=cid)
        m.db.session.commit()
        if action == 'tester':
            u = _dechiffrer(nouveau['url'])
            ok = False
            if url_autorisee(u or ''):
                try:
                    ok = poster(u, charge_utile(type_, 'Test Egalyx', 'Les notifications de votre organisation arriveront dans ce canal.', None, 'good'))
                except Exception:  # noqa: BLE001
                    ok = False
            flash('Message de test envoyé : vérifiez le canal.' if ok else "Le test n'a pas abouti : vérifiez l'adresse du webhook.",
                  'success' if ok else 'warning')
        else:
            flash('Réglages enregistrés.', 'success')
        return redirect(url_for('messagerie.reglages'))
    return render_template('egalyx/exc_messagerie.html', reg=reg, evenements=EVENEMENTS, url_renseignee=bool(reg.get('url')))


def enregistrer(app):
    import models as m
    from sqlalchemy import event
    from sqlalchemy.orm import Session
    app.register_blueprint(bp)
    if not getattr(m, '_egalyx_messagerie', False):
        event.listen(Session, 'after_flush', _apres_flush)
        event.listen(Session, 'after_commit', _apres_commit)
        event.listen(Session, 'after_soft_rollback', lambda s, _t: s.info.pop('egalyx_messagerie', None))
        m._egalyx_messagerie = True
