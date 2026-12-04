"""Photo de profil : gardée en base pour survivre aux déploiements (scénario sur le faux ORM strict, processus à part)."""
import os
import subprocess
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_photo_profil_gardee_en_base():
    r = subprocess.run([sys.executable, os.path.join(RACINE, 'tests', 'simu_photo_profil.py')], capture_output=True, text=True,
                       cwd=RACINE, timeout=120)
    assert r.returncode == 0 and 'FIN' in r.stdout, (r.stdout[-3000:], r.stderr[-3000:])


def test_migration_0021():
    src = open(os.path.join(RACINE, 'migrations', 'versions', '20261204_0021_photos_profil.py'), encoding='utf-8').read()
    assert "down_revision = 'egalyx_0020_controle_budgetaire'" in src and "'photos_profil'" in src and 'ondelete' in src
