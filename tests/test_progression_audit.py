"""Avancement des audits, taux de réalisation et progression des feuilles de travail (models.py)."""
import os
import sys
from types import SimpleNamespace as N

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)

import ast  # noqa: E402

# models.py dépend de la base : on en extrait seulement les propriétés testées (et les constantes de statuts)
_SRC = open(os.path.join(RACINE, 'models.py'), encoding='utf-8').read()
_ARBRE = ast.parse(_SRC)
_NS = {'_aujourdhui': lambda: __import__('datetime').date.today()}
for _n in _ARBRE.body:
    if isinstance(_n, ast.Assign) and any(getattr(t, 'id', '').startswith(('STATUTS_', 'SOUS_STATUTS_')) for t in _n.targets):
        exec(compile(ast.Module([_n], []), 'models.py', 'exec'), _NS)


def _classe(nom, props):
    cls = next(n for n in _ARBRE.body if isinstance(n, ast.ClassDef) and n.name == nom)
    out = {}
    for f in cls.body:
        if isinstance(f, ast.FunctionDef) and f.name in props:
            f.decorator_list = []
            ns = dict(_NS)
            exec(compile(ast.Module([f], []), 'models.py', 'exec'), ns)
            out[f.name] = property(ns[f.name])
    return N(**out)


A = _classe('Audit', {'taux_traitement_constats', 'progression_globale', 'taux_realisation_recommandations', 'taux_realisation_plans'})
F = _classe('FeuilleTravail', {'progression'})
M = _classe('MissionAudit', {'statut_effectif', 'progression_effective'})


def _audit(**k):
    d = dict(statut='en_cours', sous_statut='execution', etat_rapport=None, constatations=[], recommandations=[],
             plans_action=[], feuilles_travail=[])
    d.update(k)
    o = N(**d)
    o.taux_traitement_constats = A.taux_traitement_constats.fget(o)
    return o


def _feuille(statut='en_cours', resultats=(), contenu=None):
    return N(statut=statut, tests=[N(resultat=r) for r in resultats], contenu=contenu or {}, is_archived=False)


def test_feuille_test_non_conforme_compte_comme_fait():
    assert F.progression.fget(_feuille(resultats=['non_conforme', 'non_conforme'])) == 100
    assert F.progression.fget(_feuille(resultats=['conforme', 'non_testé', 'partiellement_conforme', 'non_testé'])) == 50
    assert F.progression.fget(_feuille(statut='valide', resultats=['non_testé'])) == 100
    assert F.progression.fget(_feuille(contenu={'progression': 40})) == 40      # curseur manuel sans tests


def test_progression_audit_par_phase():
    g = lambda **k: A.progression_globale.fget(_audit(**k))
    assert g(statut='planifie') == 0
    f = N(progression=50, is_archived=False)
    assert g(statut='en_cours', feuilles_travail=[f]) == 50            # 20 + 60 x 50 %
    assert g(etat_rapport='provisoire') == 90
    assert g(etat_rapport='definitif') == 100
    assert g(statut='termine') == 100
    assert g(statut='en_cours', sous_statut='redaction') == 80


def test_taux_realisation_toutes_graphies_et_exclusions():
    recos = [N(statut='termine'), N(statut='realisee'), N(statut='en_cours'), N(statut='rejetee')]
    assert A.taux_realisation_recommandations.fget(N(recommandations=recos)) == round(2 / 3 * 100, 2)
    plans = [N(statut='terminee'), N(statut='en_cours'), N(statut='annule')]
    assert A.taux_realisation_plans.fget(N(plans_action=plans)) == 50


def test_mission_suit_son_audit():
    audit = N(etat_rapport='definitif', statut='en_cours', is_archived=False, progression_globale=100)
    m = N(statut='en_cours', audit_id=1, audit=audit, progression=30)
    assert M.statut_effectif.fget(m) == 'termine'
    audit2 = N(etat_rapport=None, statut='en_cours', is_archived=False, progression_globale=62)
    m2 = N(statut='planifie', audit_id=2, audit=audit2, progression=0)
    m2.statut_effectif = M.statut_effectif.fget(m2)
    assert m2.statut_effectif == 'en_cours'
    assert M.progression_effective.fget(m2) == 62
    assert M.statut_effectif.fget(N(statut='realisee', audit_id=None, audit=None)) == 'termine'
