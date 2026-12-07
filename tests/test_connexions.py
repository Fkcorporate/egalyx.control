"""Suivi des connexions des clients (super admin) : scénario complet, écriture en transaction séparée, pages rendues."""
import contextlib
import os
import subprocess
import sys
from datetime import datetime, timedelta
from types import SimpleNamespace as N

import pytest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, 'tests', 'stubs'))
SORTIE = os.path.join(RACINE, 'tests', 'rendu')
os.makedirs(SORTIE, exist_ok=True)


def test_scenario_complet_sur_les_vrais_champs():
    r = subprocess.run([sys.executable, os.path.join(RACINE, 'tests', 'simu_connexions.py')], capture_output=True, text=True,
                       cwd=RACINE, timeout=300)
    assert r.returncode == 0 and 'FIN' in r.stdout, (r.stdout[-3000:], r.stderr[-3000:])


def test_migration_0024():
    src = open(os.path.join(RACINE, 'migrations', 'versions', '20261207_0024_connexions.py'), encoding='utf-8').read()
    assert "down_revision = 'egalyx_0023_modules_excellence'" in src
    assert "'connexions_utilisateurs' not in existantes" in src and "'presences_utilisateurs' not in existantes" in src


# ---------------------------------------------------------------- écriture : expressions SQLAlchemy Core, transaction à part
class _Col:
    def __init__(self, nom):
        self.nom = nom

    def __eq__(self, v):
        return ('=', self.nom, v)

    def __lt__(self, v):
        return ('<', self.nom, v)

    __hash__ = object.__hash__


class _Stmt:
    def __init__(self, table, genre):
        self.table, self.genre, self.vals, self.cond = table, genre, None, None

    def values(self, **k):
        self.vals = k
        return self

    def where(self, c):
        self.cond = c
        return self


class _Table:
    def __init__(self, nom, cols):
        self.nom = nom
        self.c = N(**{c: _Col(c) for c in cols})

    def insert(self):
        return _Stmt(self, 'insert')

    def update(self):
        return _Stmt(self, 'update')

    def delete(self):
        return _Stmt(self, 'delete')


def test_ecriture_transaction_separee(monkeypatch):
    from egalyx import connexions as cx
    import random
    faits = []

    class Conn:
        def execute(self, st):
            faits.append((st.table.nom, st.genre, st.vals, st.cond))
            return N(rowcount=0 if (st.table.nom == 'presences' and st.genre == 'update') else 1)

    class Moteur:
        @contextlib.contextmanager
        def begin(self):
            faits.append(('BEGIN',))
            yield Conn()
            faits.append(('COMMIT',))

    m = N(db=N(engine=Moteur()),
          ConnexionUtilisateur=N(__table__=_Table('connexions', ['date'])),
          User=N(__table__=_Table('user', ['id'])), Client=N(__table__=_Table('clients', ['id'])),
          PresenceUtilisateur=N(__table__=_Table('presences', ['user_id'])))
    monkeypatch.setattr(cx, '_m', lambda: m)
    monkeypatch.setattr(random, 'random', lambda: 0.0)          # force la purge
    quand = datetime(2026, 12, 7, 9, 0)
    assert cx.ecrire_connexion(5, 2, True, 'mot_de_passe', None, '41.66.10.5', 'Chrome · Windows', quand)
    assert faits[0] == ('BEGIN',) and faits[-1] == ('COMMIT',)
    genres = [(f[0], f[1]) for f in faits[1:-1]]
    assert genres == [('connexions', 'insert'), ('user', 'update'), ('clients', 'update'), ('presences', 'update'),
                      ('presences', 'insert'), ('connexions', 'delete')]
    assert faits[2][2] == {'last_login': quand} and faits[2][3] == ('=', 'id', 5)
    assert faits[3][2] == {'derniere_activite': quand}
    assert faits[6][3] == ('<', 'date', quand - cx.CONSERVATION)
    # une erreur d'écriture ne remonte jamais (la connexion continue)

    class Casse:
        @contextlib.contextmanager
        def begin(self):
            raise RuntimeError('base indisponible')
            yield
    m.db.engine = Casse()
    from flask import Flask
    with Flask('x').app_context():
        assert cx.ecrire_connexion(5, 2, False, 'mot_de_passe', 'mot_de_passe', None, None) is False


# ---------------------------------------------------------------- pages
@pytest.fixture(scope='module')
def app():
    import models
    from test_v4_parcours import fabriquer_app
    from egalyx import connexions as cx
    a = fabriquer_app()
    a.register_blueprint(cx.bp)
    a.jinja_env.globals['connexions_depuis'] = cx.depuis
    models.User._registre.clear()
    models.db.session.add(models.User(id=1, username='sa', email='s@x', role='super_admin'))
    return a


def rendre(app, gabarit, **ctx):
    from flask import render_template, session
    with app.test_request_context('/'):
        session['_uid'] = 1
        html = render_template(gabarit, **ctx)
    with open(os.path.join(SORTIE, 'connexions__' + gabarit.replace('/', '__')), 'w', encoding='utf-8') as f:
        f.write(html)
    return html


def test_pages(app):
    from egalyx import connexions as cx
    maint = datetime(2026, 12, 7, 17, 0)
    awa = N(id=2, username='awa', prenom='Awa', nom='Koné', email='a@x', role='admin', is_client_admin=True, is_active=True, totp_actif=True)
    kofi = N(id=3, username='kofi', prenom=None, nom=None, email='k@x', role='utilisateur', is_client_admin=False, is_active=True, totp_actif=False)
    sod = N(id=1, nom='SODEMI', reference='SOD', is_active=True)
    fer = N(id=2, nom='Fonds d’entretien', reference='FER', is_active=True)
    lignes = [{'client': fer, 'comptes': 4, 'actifs7': 0, 'actifs30': 1, 'taux30': 25, 'derniere': maint - timedelta(days=19), 'qui': kofi,
               'activite': maint - timedelta(days=19), 'echecs7': 12, 'echecs24': 3, 'connexions30': 1, 'statut': 'a_relancer', 'client_actif': True},
              {'client': sod, 'comptes': 6, 'actifs7': 5, 'actifs30': 6, 'taux30': 100, 'derniere': maint - timedelta(hours=2), 'qui': awa,
               'activite': maint - timedelta(minutes=5), 'echecs7': 0, 'echecs24': 0, 'connexions30': 84, 'statut': 'actif', 'client_actif': True}]
    h = rendre(app, 'egalyx/connexions_vue.html', lignes=lignes, kpi={'clients': 2, 'actifs': 1, 'relancer': 1, 'inactifs': 0,
               'utilisateurs30': 7, 'echecs24': 3}, statuts=cx.STATUTS, q='', filtre=None, maintenant=maint)
    assert 'À relancer' in h and 'il y a 19 j' in h and 'il y a 5 min' in h and 'Awa Koné' in h and 'Exporter' in h
    histo = [N(date=maint - timedelta(hours=2), user_id=2, succes=True, methode='sso:microsoft', motif=None, ip='41.66.10.5', appareil='Edge · Windows'),
             N(date=maint - timedelta(hours=3), user_id=None, succes=False, methode='mot_de_passe', motif='inconnu', ip='185.1.1.1', appareil='Chrome · Linux')]
    ls = [{'u': awa, 'derniere': maint - timedelta(hours=2), 'activite': maint - timedelta(minutes=5), 'nb': 21, 'cnx': histo[0], 'statut': 'actif'},
          {'u': kofi, 'derniere': None, 'activite': None, 'nb': 0, 'cnx': None, 'statut': 'jamais'}]
    jours = {(maint - timedelta(days=i)).date(): (i % 5) + 1 for i in range(30)}
    h = rendre(app, 'egalyx/connexions_client.html', c=sod, lignes=ls, histo=histo, kpi={'comptes': 2, 'actifs7': 1, 'actifs30': 1, 'jamais': 1,
               'connexions': 21, 'echecs': 1}, jours=30, svg=cx.svg_jours(jours, 30, maint),
               ips=[{'ip': '185.1.1.1', 'nb': 12, 'derniere': maint - timedelta(hours=3), 'comptes': set()}], noms={2: awa, 3: kofi},
               statuts=cx.STATUTS, maintenant=maint)
    assert 'SSO Microsoft' in h and 'identifiant inconnu' in h and '<svg' in h and 'jamais' in h and 'Edge · Windows' in h
    assert 'Connexions refusées par adresse IP' in h
