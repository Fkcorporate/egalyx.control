"""Démonstration « administration publique » (egalyx/demo_ministere.py).
La création complète tourne dans un processus séparé sur un faux ORM strict dont les champs
sont lus dans le vrai models.py : un champ inexistant ou une étape en échec fait échouer le test."""
import os
import subprocess
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_toutes_les_etapes_reussissent_avec_les_vrais_champs():
    r = subprocess.run([sys.executable, os.path.join(RACINE, 'tests', 'simu_demo_ministere.py')],
                       capture_output=True, text=True, cwd=RACINE, timeout=300)
    assert r.returncode == 0, r.stderr[-2000:]
    assert 'KO 0' in r.stdout, r.stdout
    assert '5 plans régionaux' in r.stdout and 'dr_bouake direction' in r.stdout and 'agent_bouake service' in r.stdout


def test_regions_et_profils_coherents():
    sys.path.insert(0, RACINE)
    sys.path.insert(0, os.path.join(RACINE, 'tests', 'stubs'))
    from egalyx.demo_ministere import PROFILS, QUESTIONS_GRILLE, REGIONS
    assert len(REGIONS) == 5 and {p for _n, p in REGIONS} <= set(PROFILS)
    assert all(len(p['delai']) == 6 and len(p['satisf']) == 6 for p in PROFILS.values())
    assert len(QUESTIONS_GRILLE) == 10
