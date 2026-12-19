"""Corrections du 18/12/2026 : création d'indicateur sans faux message d'erreur, suppression réelle d'une direction,
double authentification des gestionnaires, noms avec apostrophe dans les boutons, matrices du rapport PDF."""
import os
import re
import subprocess
import sys
import types

import pytest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.append(os.path.join(RACINE, 'tests', 'stubs'))


def _source(chemin):
    return open(os.path.join(RACINE, chemin), encoding='utf-8').read()


# ------------------------------------------------------------------ 1. KRI / KPI : plus de « Erreur lors de la création »
def test_imports_de_l_application_tous_presents():
    src = _source('models.py')
    assert re.search(r'^def log_activity\(user_id, action, description=None, entite_type=None, entite_id=None\):', src, re.M)
    assert re.search(r'^processus_metier_directions = ProcessusMetierDirection.__table__', src, re.M)
    sortie = subprocess.run([sys.executable, os.path.join(RACINE, 'tests', 'outils_scan_imports.py'), RACINE],
                            capture_output=True, text=True, check=True).stdout
    for nom in ('log_activity', 'processus_metier_directions', 'generer_matrice'):
        assert nom not in sortie, sortie


def test_relais_log_activity_n_echoue_jamais(monkeypatch):
    src = _source('models.py')
    ns = {}
    debut = src.index('def log_activity(user_id')
    fin = src.find('\n# ====', debut)
    exec(src[debut:fin if fin > 0 else None], ns)
    faux_utils = types.ModuleType('utils')
    appels = []
    faux_utils.log_activity = lambda *a: appels.append(a) or True
    monkeypatch.setitem(sys.modules, 'utils', faux_utils)
    assert ns['log_activity'](1, 'creation_indicateur', 'x', 'kri', 5) is True
    assert appels == [(1, 'creation_indicateur', 'x', 'kri', 5)]
    faux_utils.log_activity = lambda *a: 1 / 0
    assert ns['log_activity'](1, 'a') is False, "la journalisation ne doit jamais faire échouer l'action"


# ------------------------------------------------------------------ 2. suppression réelle d'une direction
class _Colonne:
    def __init__(self, nom, cible=None):
        self.name = nom
        self.foreign_keys = [types.SimpleNamespace(column=types.SimpleNamespace(table=types.SimpleNamespace(name=cible)))] \
            if cible else []

    def __eq__(self, autre):                 # User.direction_id == 3 → prédicat (colonne, valeur)
        return (self.name, autre)

    __hash__ = object.__hash__


class _Requete:
    def __init__(self, db, table):
        self.db, self.table, self.pred = db, table, []

    def filter_by(self, **k):
        self.pred += list(k.items())
        return self

    def filter(self, p):
        self.pred.append(p)
        return self

    def all(self):
        return [r for r in self.db.lignes[self.table] if all(getattr(r, c, None) == v for c, v in self.pred)]

    def count(self):
        return len(self.all())


class _Fabrique:
    def __init__(self, db, table):
        self.db, self.table = db, table

    def filter_by(self, **k):
        return _Requete(self.db, self.table).filter_by(**k)

    def filter(self, p):
        return _Requete(self.db, self.table).filter(p)


class _Base:
    """Base minimale (tables, clés étrangères, lignes) pour tester la logique de suppression sans serveur SQL."""
    SCHEMA = {'direction': [('id', None)], 'service': [('id', None), ('direction_id', 'direction')],
              'cartographie': [('id', None), ('direction_id', 'direction'), ('service_id', 'service')],
              'user': [('id', None), ('direction_id', None), ('service_id', None)]}   # pas de clé étrangère, comme models.py

    def __init__(self):
        self.lignes = {t: [] for t in self.SCHEMA}
        self.metadata = types.SimpleNamespace(sorted_tables=[
            types.SimpleNamespace(name=t, columns=[_Colonne(c, cible) for c, cible in cols]) for t, cols in self.SCHEMA.items()])
        lignes = self.lignes
        self.session = types.SimpleNamespace(delete=lambda o: lignes[o._table].remove(o), flush=lambda: None,
                                             rollback=lambda: None)

    def ajouter(self, table, **k):
        o = types.SimpleNamespace(_table=table, **k)
        self.lignes[table].append(o)
        return o


@pytest.fixture()
def base(monkeypatch):
    from egalyx import suppression
    db = _Base()
    monkeypatch.setattr(suppression, 'compter',
                        lambda _db, table, col, ident: sum(1 for r in db.lignes[table.name] if getattr(r, col.name, None) == ident))
    faux_models = types.ModuleType('models')
    for nom, table in (('Service', 'service'), ('User', 'user')):
        cls = type(nom, (), {'query': _Fabrique(db, table)})
        for c, _cible in _Base.SCHEMA[table]:
            setattr(cls, c, _Colonne(c))
        setattr(faux_models, nom, cls)
    monkeypatch.setitem(sys.modules, 'models', faux_models)
    return db


def test_direction_libre_supprimee_avec_ses_services(base):
    from egalyx import suppression
    d = base.ajouter('direction', id=1, nom="Direction de l'Audit")
    base.ajouter('service', id=10, nom='Service A', direction_id=1)
    base.ajouter('service', id=11, nom='Service B', direction_id=1)
    ok, msg = suppression.supprimer_direction(base, d)
    assert ok and 'supprimée définitivement' in msg and '2 service(s)' in msg
    assert not base.lignes['direction'] and not base.lignes['service']


def test_direction_utilisee_refusee_avec_explication(base):
    from egalyx import suppression
    d = base.ajouter('direction', id=1, nom='Finances')
    base.ajouter('service', id=10, nom='Trésorerie', direction_id=1)
    base.ajouter('cartographie', id=1, direction_id=1)
    base.ajouter('cartographie', id=2, service_id=10)          # lien via un de ses services
    base.ajouter('user', id=5, direction_id=1)
    ok, msg = suppression.supprimer_direction(base, d)
    assert not ok and '2 cartographies' in msg and '1 utilisateur' in msg and 'Archivez-la' in msg
    assert len(base.lignes['direction']) == 1 and len(base.lignes['service']) == 1, 'rien supprimé'


def test_service_utilise_refuse_puis_supprime(base):
    from egalyx import suppression
    base.ajouter('direction', id=1, nom='X')
    s = base.ajouter('service', id=10, nom='Paie', direction_id=1)
    base.ajouter('user', id=3, service_id=10)
    ok, msg = suppression.supprimer_service(base, s)
    assert not ok and '1 utilisateur' in msg and 'supprimé définitivement' in msg and 'Archivez-le' in msg
    base.lignes['user'].clear()
    ok, msg = suppression.supprimer_service(base, s)
    assert ok and not base.lignes['service']


def test_routes_et_ecran_de_suppression():
    app = _source('app.py')
    i = app.index("def supprimer_direction(direction_id):")
    bloc = app[i:i + 1500]
    assert 'suppression.supprimer_direction(db, direction)' in bloc and 'direction.is_archived = True' not in bloc
    assert "'peut_archiver'" in bloc and ', 409' in bloc
    assert "@app.route('/admin/direction/<int:direction_id>/supprimer', methods=['DELETE', 'POST'])" in app
    html = _source('templates/admin/directions.html')
    assert 'bg-${couleur}' in html and "{error: 'danger'" in html, 'les erreurs doivent être visibles (en rouge)'
    assert 'function lireReponse' in html and 'archiverDirectionSansQuestion' in html
    assert "confirmDeleteDirection({{ direction.id }}, {{ direction.nom|tojson }})" in html
    assert 'This action' not in _source('templates/admin/directions_archivees.html')


def test_noms_avec_apostrophe_dans_les_boutons():
    motif = re.compile(r"""on(?:click|change)="[^"]*'\{\{ *[a-z_\.]+(?:nom|name|intitule|titre|title|libelle|reference|username)"""
                       r"""[a-z_]* *\}\}'""")
    fautifs = []
    for dossier, _d, fichiers in os.walk(os.path.join(RACINE, 'templates')):
        for f in fichiers:
            if f.endswith('.html') and not re.search('copie|backup|old', f):
                if motif.search(open(os.path.join(dossier, f), encoding='utf-8').read()):
                    fautifs.append(f)
    assert not fautifs, fautifs
    from jinja2 import Environment
    rendu = Environment(autoescape=True).from_string('<b onclick="f({{ x|tojson|forceescape }})">').render(x="Direction de l'Audit")
    assert rendu == '<b onclick="f(&#34;Direction de l\\u0027Audit&#34;)">'


# ------------------------------------------------------------------ 3. double authentification des gestionnaires
def test_gestionnaire_doit_activer_la_double_authentification(monkeypatch):
    from egalyx import double_auth
    monkeypatch.setattr(double_auth, 'reglage_organisation', lambda cid: False)
    monkeypatch.setenv('EGALYX_2FA_OBLIGATOIRE_ADMINS', '1')

    def u(role, gere=False):
        return types.SimpleNamespace(is_authenticated=True, client_id=3, is_client_admin=False, can_manage_users=gere, role=role)
    assert double_auth.obligatoire_pour(u('manager', gere=True)), 'gestionnaire'
    assert double_auth.obligatoire_pour(u('admin'))
    assert not double_auth.obligatoire_pour(u('utilisateur'))
    assert double_auth.obligatoire_pour(u('super_admin')), 'super admin : inchangé (déjà obligatoire)'
    monkeypatch.setattr(double_auth, 'reglage_organisation', lambda cid: True)
    assert double_auth.obligatoire_pour(u('utilisateur')), "l'organisation l'exige pour tous"
    for f in ('client_admin/creer_gestionnaire.html', 'client_admin/nouvel_utilisateur.html', 'gestionnaire/creer_utilisateur.html'):
        assert 'Double authentification' in _source('templates/' + f), f


# ------------------------------------------------------------------ 4. autres corrections
def test_matrices_du_rapport_pdf_et_liens_morts():
    src = _source('sections/risques.py')
    assert 'generer_matrice_criticite, generer_matrice_priorisation' not in src
    assert "generer_matrice_risques(evals_matrice, 'priorisation')" in src
    html = _source('templates/cartographie/risque_detail.html')
    assert "url_for('telecharger_champ_fichier', champ_id=champ.id) }}" not in html
    assert "else url_for('detail_kri', kri_id=risque.kri.id) ~ '#mesures'" in html
