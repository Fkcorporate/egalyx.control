"""
egalyx/connexions.py — suivi des connexions des clients, réservé au super admin.

Enregistrement (toutes les voies de connexion : page de connexion, page de connexion d'un client, SSO) :
  - chaque connexion réussie : date, utilisateur, organisation, adresse IP, appareil (navigateur · système), méthode ;
    met aussi à jour « dernière connexion » de l'utilisateur et « dernière activité » de l'organisation (avant, la page
    de connexion principale ne mettait PAS à jour la dernière connexion : les dates affichées étaient anciennes) ;
  - chaque connexion refusée (mauvais mot de passe, compte désactivé) : date, IP, et le compte visé s'il existe
    (l'identifiant tapé n'est jamais conservé : il peut contenir un mot de passe saisi au mauvais endroit) ;
  - la dernière activité de chaque utilisateur (au plus une écriture toutes les 10 minutes) : un utilisateur resté
    connecté des semaines (« se souvenir de moi ») apparaît actif sans nouvelle connexion.
Les écritures se font dans une transaction SÉPARÉE : elles n'enregistrent jamais par erreur les données de la page en
cours, et une erreur d'écriture n'empêche jamais de se connecter. Les connexions des super admins ne sont pas suivies.
Conservation : 13 mois, purge automatique.

Pages (super admin) :
  /super-admin/connexions/                  vue de tous les clients (actifs, à relancer, inactifs, jamais connectés,
                                            échecs), export CSV
  /super-admin/connexions/client/<id>       un client : connexions par jour, utilisateurs, historique, échecs par IP
"""
import csv
import io
import random
import re
from datetime import datetime, timedelta

from flask import Blueprint, Response, abort, render_template, request, session
from flask_login import current_user
from markupsafe import Markup

from egalyx.commun import adresse_ip, super_admin_requis

bp = Blueprint('connexions', __name__, url_prefix='/super-admin/connexions')
PAGES_CONNEXION = {'login', 'login_fullscreen', 'client_login_page'}
INTERVALLE_PRESENCE = timedelta(minutes=10)
CONSERVATION = timedelta(days=396)
SEUIL_RELANCE, SEUIL_INACTIF = 14, 30


def _m():
    import models
    return models


# ====================================================================== appareil
def appareil(ua):
    """« Chrome · Windows », « Safari · iPhone (mobile) »… à partir de l'en-tête User-Agent."""
    ua = ua or ''
    if not ua:
        return None
    nav = ('Edge' if 'Edg/' in ua else 'Opera' if ('OPR/' in ua or 'Opera' in ua) else 'Firefox' if 'Firefox/' in ua
           else 'Chrome' if ('Chrome/' in ua or 'CriOS/' in ua) else 'Safari' if 'Safari/' in ua else 'Autre navigateur')
    syst = ('iPhone' if 'iPhone' in ua else 'iPad' if 'iPad' in ua else 'Android' if 'Android' in ua
            else 'Windows' if 'Windows' in ua else 'macOS' if 'Mac OS X' in ua else 'Linux' if 'Linux' in ua else 'Autre système')
    mobile = ' (mobile)' if re.search(r'Mobile|iPhone|Android', ua) and syst != 'iPad' else ''
    return f'{nav} · {syst}{mobile}'[:120]


# ====================================================================== écriture (transaction séparée)
def _transaction(fn):
    m = _m()
    try:
        with m.db.engine.begin() as conn:
            fn(conn, m)
        return True
    except Exception as e:  # noqa: BLE001 — le suivi ne doit jamais empêcher de se connecter
        try:
            from flask import current_app
            current_app.logger.warning('Suivi des connexions : %s', e)
        except Exception:  # noqa: BLE001
            pass
        return False


def ecrire_connexion(user_id, client_id, succes, methode, motif, ip, app_, quand=None):
    quand = quand or datetime.utcnow()

    def fn(conn, m):
        T = m.ConnexionUtilisateur.__table__
        conn.execute(T.insert().values(user_id=user_id, client_id=client_id, date=quand, succes=succes, methode=methode,
                                       motif=motif, ip=(ip or '')[:45] or None, appareil=app_))
        if succes and user_id:
            U = m.User.__table__
            conn.execute(U.update().where(U.c.id == user_id).values(last_login=quand))
            if client_id:
                C = m.Client.__table__
                conn.execute(C.update().where(C.c.id == client_id).values(derniere_activite=quand))
            _maj_presence(conn, m, user_id, client_id, quand, ip)
        if random.random() < 0.01:                          # purge de temps en temps (13 mois)
            conn.execute(T.delete().where(T.c.date < quand - CONSERVATION))
    return _transaction(fn)


def _maj_presence(conn, m, user_id, client_id, quand, ip):
    P = m.PresenceUtilisateur.__table__
    r = conn.execute(P.update().where(P.c.user_id == user_id).values(client_id=client_id, derniere_activite=quand,
                                                                      derniere_ip=(ip or '')[:45] or None))
    if not r.rowcount:
        conn.execute(P.insert().values(user_id=user_id, client_id=client_id, derniere_activite=quand,
                                       derniere_ip=(ip or '')[:45] or None))


def ecrire_presence(user_id, client_id, ip, quand=None):
    quand = quand or datetime.utcnow()
    return _transaction(lambda conn, m: _maj_presence(conn, m, user_id, client_id, quand, ip))


def _suivi(u):
    return u is not None and getattr(u, 'role', None) != 'super_admin'


# ====================================================================== branchements
def a_la_connexion(sender, user, **extra):
    """Signal Flask-Login : seulement les vraies connexions (pages de connexion, SSO) — pas les connexions
    techniques des tâches programmées."""
    try:
        ep = request.endpoint or ''
    except RuntimeError:
        return
    if not (ep in PAGES_CONNEXION or ep.startswith('sso.')) or not _suivi(user):
        return
    methode = ('sso:' + str((request.view_args or {}).get('fournisseur') or ''))[:30] if ep.startswith('sso.') else 'mot_de_passe'
    ecrire_connexion(user.id, getattr(user, 'client_id', None), True, methode, None, adresse_ip(),
                     appareil(request.headers.get('User-Agent')))
    session['_egx_presence'] = datetime.utcnow().timestamp()


def apres_requete(reponse):
    try:
        ep = request.endpoint or ''
        if request.method == 'POST' and ep in PAGES_CONNEXION and not getattr(current_user, 'is_authenticated', False):
            ident = (request.form.get('username') or '').strip()
            if ident:
                m = _m()
                q = m.User.query.filter_by(username=ident)
                if ep == 'client_login_page':
                    c = m.Client.query.filter_by(reference=(request.view_args or {}).get('client_reference')).first()
                    q = q.filter_by(client_id=c.id if c else -1)
                u = q.first()
                if u is None or _suivi(u):
                    motif = 'inconnu' if u is None else ('compte_desactive' if not getattr(u, 'is_active', True) else 'mot_de_passe')
                    ecrire_connexion(u.id if u else None, getattr(u, 'client_id', None), False, 'mot_de_passe', motif,
                                     adresse_ip(), appareil(request.headers.get('User-Agent')))
        elif getattr(current_user, 'is_authenticated', False) and _suivi(current_user) and reponse.status_code < 500:
            maintenant = datetime.utcnow()
            derniere = session.get('_egx_presence') or 0
            if maintenant.timestamp() - derniere >= INTERVALLE_PRESENCE.total_seconds():
                session['_egx_presence'] = maintenant.timestamp()
                ecrire_presence(current_user.id, getattr(current_user, 'client_id', None), adresse_ip(), maintenant)
    except Exception:  # noqa: BLE001
        pass
    return reponse


# ====================================================================== calculs (purs, testés)
def statut_client(derniere, aujourdhui):
    """actif / a_relancer / inactif / jamais selon la dernière activité connue."""
    if derniere is None:
        return 'jamais'
    jours = (aujourdhui - derniere).days
    if jours > SEUIL_INACTIF:
        return 'inactif'
    if jours > SEUIL_RELANCE:
        return 'a_relancer'
    return 'actif'


def _max(*dates):
    ds = [d for d in dates if d is not None]
    return max(ds) if ds else None


def _connexions_journal():
    """Dernière connexion connue par l'ancien journal d'activité (avant ce suivi) : {user_id: date}."""
    m = _m()
    try:
        J = m.JournalActivite
        lignes = m.db.session.query(J.utilisateur_id, m.db.func.max(J.date_creation)).filter(J.action == 'connexion') \
            .group_by(J.utilisateur_id).all()
        return {uid: d for uid, d in lignes if uid}
    except Exception:  # noqa: BLE001
        return {}


def tableau(maintenant=None, depuis_jours=30):
    """Une ligne par client : comptes, connectés sur 7 et 30 jours, dernière connexion (qui), dernière activité, échecs."""
    m = _m()
    maintenant = maintenant or datetime.utcnow()
    d30, d7, d1 = maintenant - timedelta(days=depuis_jours), maintenant - timedelta(days=7), maintenant - timedelta(days=1)
    clients = [c for c in m.Client.query.all()]
    users = [u for u in m.User.query.all() if getattr(u, 'client_id', None) and not getattr(u, 'deleted_at', None)
             and getattr(u, 'role', None) != 'super_admin']
    journal = _connexions_journal()
    C = m.ConnexionUtilisateur
    connexions = [c for c in C.query.filter(C.date >= d30).all() if c.date]
    presences = {p.user_id: p for p in m.PresenceUtilisateur.query.all()}
    par_client = {c.id: {'client': c, 'comptes': 0, 'actifs7': set(), 'actifs30': set(), 'derniere': None, 'qui': None,
                         'activite': None, 'echecs7': 0, 'echecs24': 0, 'connexions30': 0} for c in clients}
    noms = {}
    for u in users:
        d = par_client.get(u.client_id)
        if d is None:
            continue
        noms[u.id] = u
        if getattr(u, 'is_active', True):
            d['comptes'] += 1
        dern = _max(u.last_login, journal.get(u.id))
        if dern and (d['derniere'] is None or dern > d['derniere']):
            d['derniere'], d['qui'] = dern, u
        p = presences.get(u.id)
        act = _max(dern, p.derniere_activite if p else None)
        if act:
            d['activite'] = _max(d['activite'], act)
            if act >= d7:
                d['actifs7'].add(u.id)
            if act >= d30:
                d['actifs30'].add(u.id)
    for c in connexions:
        d = par_client.get(c.client_id)
        if d is None:
            continue
        if c.succes:
            d['connexions30'] += 1
            if c.user_id:
                d['actifs30'].add(c.user_id)
                if c.date >= d7:
                    d['actifs7'].add(c.user_id)
        else:
            if c.date >= d7:
                d['echecs7'] += 1
            if c.date >= d1:
                d['echecs24'] += 1
    lignes = []
    for d in par_client.values():
        c = d['client']
        d['actifs7'], d['actifs30'] = len(d['actifs7']), len(d['actifs30'])
        d['taux30'] = round(d['actifs30'] / d['comptes'] * 100) if d['comptes'] else 0
        d['statut'] = statut_client(_max(d['activite'], d['derniere']), maintenant)
        d['client_actif'] = getattr(c, 'is_active', True)
        lignes.append(d)
    ordre = {'inactif': 0, 'a_relancer': 1, 'jamais': 2, 'actif': 3}
    lignes.sort(key=lambda d: (not d['client_actif'], ordre[d['statut']], (d['client'].nom or '').lower()))
    return lignes


def svg_jours(compte, jours, maintenant):
    """Barres « connexions par jour » sur `jours` jours (SVG, sans bibliothèque)."""
    W, H = 900, 150
    debut = (maintenant - timedelta(days=jours - 1)).date()
    valeurs = [compte.get(debut + timedelta(days=i), 0) for i in range(jours)]
    mx = max(valeurs) or 1
    bw = W / jours
    parts = [f'<svg viewBox="0 0 {W} {H + 24}" width="100%" role="img" aria-label="Connexions par jour">',
             f'<line x1="0" y1="{H}" x2="{W}" y2="{H}" stroke="#CBD5E1"/>']
    for i, v in enumerate(valeurs):
        h = v / mx * (H - 18)
        j = debut + timedelta(days=i)
        parts.append(f'<rect x="{i * bw + 2:.1f}" y="{H - h:.1f}" width="{max(bw - 4, 1):.1f}" height="{h:.1f}" rx="2" '
                     f'fill="{"#2563EB" if j.weekday() < 5 else "#93C5FD"}"><title>{j.strftime("%d/%m")} : {v}</title></rect>')
        if v and v == mx:
            parts.append(f'<text x="{i * bw + bw / 2:.1f}" y="{H - h - 4:.1f}" font-size="11" text-anchor="middle" fill="#334155">{v}</text>')
        if i % 7 == 0 or (i == jours - 1 and i % 7 >= 3):
            parts.append(f'<text x="{i * bw + bw / 2:.1f}" y="{H + 16}" font-size="11" text-anchor="middle" fill="#64748B">{j.strftime("%d/%m")}</text>')
    parts.append('</svg>')
    return Markup(''.join(parts))


# ====================================================================== pages
@bp.route('/')
@super_admin_requis
def vue_generale():
    maintenant = datetime.utcnow()
    lignes = tableau(maintenant)
    q = (request.args.get('q') or '').strip().lower()
    filtre = request.args.get('statut')
    visibles = [l for l in lignes if (not q or q in (l['client'].nom or '').lower() or q in (l['client'].reference or '').lower())
                and (not filtre or l['statut'] == filtre)]
    if request.args.get('format') == 'csv':
        b = io.StringIO()
        w = csv.writer(b, delimiter=';')
        w.writerow(['Client', 'Référence', 'Statut', 'Comptes actifs', 'Actifs 7 j', 'Actifs 30 j', 'Taux 30 j (%)',
                    'Dernière connexion', 'Par', 'Dernière activité', 'Connexions 30 j', 'Échecs 7 j'])
        for l in visibles:
            w.writerow([l['client'].nom, l['client'].reference, STATUTS[l['statut']][0], l['comptes'], l['actifs7'], l['actifs30'],
                        l['taux30'], l['derniere'].strftime('%d/%m/%Y %H:%M') if l['derniere'] else '',
                        getattr(l['qui'], 'username', '') if l['qui'] else '',
                        l['activite'].strftime('%d/%m/%Y %H:%M') if l['activite'] else '', l['connexions30'], l['echecs7']])
        return Response('﻿' + b.getvalue(), mimetype='text/csv; charset=utf-8',
                        headers={'Content-Disposition': f'attachment; filename=connexions_clients_{maintenant:%Y%m%d}.csv'})
    actifs = [l for l in lignes if l['client_actif']]
    kpi = {'clients': len(actifs), 'actifs': sum(1 for l in actifs if l['statut'] == 'actif'),
           'relancer': sum(1 for l in actifs if l['statut'] == 'a_relancer'),
           'inactifs': sum(1 for l in actifs if l['statut'] in ('inactif', 'jamais')),
           'utilisateurs30': sum(l['actifs30'] for l in actifs), 'echecs24': sum(l['echecs24'] for l in lignes)}
    return render_template('egalyx/connexions_vue.html', lignes=visibles, kpi=kpi, statuts=STATUTS, q=q, filtre=filtre,
                           maintenant=maintenant)


@bp.route('/client/<int:client_id>')
@super_admin_requis
def client(client_id):
    m = _m()
    c = m.db.session.get(m.Client, client_id)
    if c is None:
        abort(404)
    maintenant = datetime.utcnow()
    jours = 30 if request.args.get('jours', type=int) not in (7, 30, 90) else request.args.get('jours', type=int)
    debut = maintenant - timedelta(days=jours)
    users = sorted([u for u in m.User.query.filter_by(client_id=client_id).all() if not getattr(u, 'deleted_at', None)],
                   key=lambda u: (u.username or '').lower())
    journal = _connexions_journal()
    presences = {p.user_id: p for p in m.PresenceUtilisateur.query.filter_by(client_id=client_id).all()}
    C = m.ConnexionUtilisateur
    histo = sorted([x for x in C.query.filter_by(client_id=client_id).filter(C.date >= debut).all() if x.date],
                   key=lambda x: x.date, reverse=True)
    par_user, derniere_cnx = {}, {}
    for x in histo:
        if x.succes and x.user_id:
            par_user[x.user_id] = par_user.get(x.user_id, 0) + 1
            derniere_cnx.setdefault(x.user_id, x)
    lignes = []
    for u in users:
        p = presences.get(u.id)
        dern = _max(u.last_login, journal.get(u.id))
        act = _max(dern, p.derniere_activite if p else None)
        lignes.append({'u': u, 'derniere': dern, 'activite': act, 'nb': par_user.get(u.id, 0), 'cnx': derniere_cnx.get(u.id),
                       'statut': statut_client(act, maintenant)})
    lignes.sort(key=lambda l: (l['activite'] is None, -(l['activite'].timestamp() if l['activite'] else 0)))
    par_jour = {}
    for x in histo:
        if x.succes:
            par_jour[x.date.date()] = par_jour.get(x.date.date(), 0) + 1
    echecs = [x for x in histo if not x.succes]
    par_ip = {}
    for x in echecs:
        e = par_ip.setdefault(x.ip or '—', {'ip': x.ip or '—', 'nb': 0, 'derniere': x.date, 'comptes': set()})
        e['nb'] += 1
        if x.user_id:
            e['comptes'].add(x.user_id)
    noms = {u.id: u for u in users}
    actifs = [l for l in lignes if getattr(l['u'], 'is_active', True)]
    kpi = {'comptes': len(actifs), 'actifs7': sum(1 for l in actifs if l['activite'] and l['activite'] >= maintenant - timedelta(days=7)),
           'actifs30': sum(1 for l in actifs if l['activite'] and l['activite'] >= maintenant - timedelta(days=30)),
           'jamais': sum(1 for l in actifs if l['derniere'] is None and l['activite'] is None),
           'connexions': sum(1 for x in histo if x.succes), 'echecs': len(echecs)}
    return render_template('egalyx/connexions_client.html', c=c, lignes=lignes, histo=histo[:300], kpi=kpi, jours=jours,
                           svg=svg_jours(par_jour, jours, maintenant), ips=sorted(par_ip.values(), key=lambda e: -e['nb'])[:20],
                           noms=noms, statuts=STATUTS, maintenant=maintenant)


STATUTS = {'actif': ('Actif', 'p-ok'), 'a_relancer': ('À relancer', 'p-att'), 'inactif': ('Inactif', 'p-ko'),
           'jamais': ('Jamais connecté', 'p-neutre')}


def depuis(d, maintenant):
    """« il y a 3 h », « hier », « il y a 12 j »."""
    if d is None:
        return '—'
    s = (maintenant - d).total_seconds()
    if s < 3600:
        return f'il y a {max(1, int(s // 60))} min'
    if s < 86400:
        return f'il y a {int(s // 3600)} h'
    j = int(s // 86400)
    return 'hier' if j == 1 else f'il y a {j} j'


def enregistrer(app):
    from flask_login import user_logged_in
    app.register_blueprint(bp)
    app.jinja_env.globals['connexions_depuis'] = depuis
    user_logged_in.connect(a_la_connexion, app)
    app.after_request(apres_requete)
    with app.app_context():
        try:
            m = _m()
            for t in (m.ConnexionUtilisateur, m.PresenceUtilisateur):
                t.__table__.create(m.db.engine, checkfirst=True)
        except Exception:  # noqa: BLE001
            pass
