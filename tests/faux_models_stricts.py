"""
Faux module « models » strict, construit à partir du VRAI models.py : une classe par modèle, avec exactement ses colonnes,
relations et méthodes déclarées. Poser un attribut qui n'existe pas dans models.py lève une erreur : on détecte ainsi les
noms de champs faux sans SQLAlchemy (non installable ici). Stockage en mémoire (tests/stubs/faux_orm.py).

À importer dans un processus à part (il remplace sys.modules['models']).
"""
import ast
import os
import sys
import types

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, 'tests', 'stubs'))

import faux_orm  # noqa: E402
from faux_orm import Champ, FauxDB, Modele, _ChampClasse, _Pred  # noqa: E402

# opérateurs SQLAlchemy utilisés par le code et absents du faux ORM
_ChampClasse.is_ = lambda self, v: _Pred(lambda o: getattr(o, self.nom) is v or (v is None and getattr(o, self.nom) is None))
_ChampClasse.isnot = lambda self, v: _Pred(lambda o: getattr(o, self.nom) is not v)
_ChampClasse.__lt__ = lambda self, v: _Pred(lambda o: getattr(o, self.nom) is not None and getattr(o, self.nom) < v)
_ChampClasse.__le__ = lambda self, v: _Pred(lambda o: getattr(o, self.nom) is not None and getattr(o, self.nom) <= v)
_ChampClasse.__gt__ = lambda self, v: _Pred(lambda o: getattr(o, self.nom) is not None and getattr(o, self.nom) > v)
_ChampClasse.__ge__ = lambda self, v: _Pred(lambda o: getattr(o, self.nom) is not None and getattr(o, self.nom) >= v)
_ChampClasse.__hash__ = object.__hash__
_Pred.__and__ = lambda self, autre: _Pred(lambda o: self.f(o) and autre.f(o))


def colonnes_du_vrai_modele():
    t = ast.parse(open(os.path.join(RACINE, 'models.py'), encoding='utf-8').read())
    cols = {}
    for n in t.body:
        if isinstance(n, ast.ClassDef):
            s = cols.setdefault(n.name, set())
            for b in n.body:
                if isinstance(b, ast.Assign):
                    for tg in b.targets:
                        if isinstance(tg, ast.Name):
                            s.add(tg.id)
                elif isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    s.add(b.name)
    return cols


class Strict(Modele):
    _autorises = set()

    def __init__(self, **kw):
        for k, v in kw.items():
            if k not in self._autorises:
                raise AttributeError(f'{type(self).__name__}.{k} inconnu dans models.py')
            setattr(self, k, v)

    def __setattr__(self, k, v):
        if k != 'id' and not k.startswith('_') and k not in type(self)._autorises:
            raise AttributeError(f'{type(self).__name__}.{k} inconnu dans models.py')
        object.__setattr__(self, k, v)


class _Table:
    def create(self, *a, **k):
        return None


class _PointDeSauvegarde:
    def commit(self):
        pass

    def rollback(self):
        pass


def installer():
    """Crée le faux module models strict et l'installe dans sys.modules. Renvoie le module."""
    cols = colonnes_du_vrai_modele()
    M = types.ModuleType('models')
    db = FauxDB()
    db.session.begin_nested = lambda: _PointDeSauvegarde()
    db.session.execute = lambda *a, **k: types.SimpleNamespace(rowcount=1)
    db.session.delete = lambda o: type(o)._registre.remove(o) if o in type(o)._registre else None
    db.engine = None
    M.db = db
    M.marquer_json_modifie = lambda o, c: None
    for nom, s in cols.items():
        attrs = {c: Champ() for c in s if not c.startswith('__')}
        attrs['_autorises'] = set(s) | {'id'}
        attrs['__table__'] = _Table()
        setattr(M, nom, type(nom, (Strict,), attrs))
    # relations utiles
    M.Service.direction = property(lambda self: M.Direction.query.get(self.direction_id))
    M.Direction.pole = property(lambda self: M.Pole.query.get(self.pole_id))
    M.Pole.pays = property(lambda self: M.Pays.query.get(self.pays_id))
    M.User.set_password = lambda self, mdp, **k: object.__setattr__(self, '_mdp', mdp)
    M.User.is_authenticated = True
    M.User.has_permission = lambda self, p: bool((self.permissions or {}).get(p)) or self.role == 'admin'
    sys.modules['models'] = M
    return M
