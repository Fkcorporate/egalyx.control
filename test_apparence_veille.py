"""egalyx/apparence.py : 3e apparence « Interface Veille » (classes posées sur <html>, choix possibles)."""
import os
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, 'tests', 'stubs'))

from egalyx import apparence as A  # noqa: E402


def test_choix_et_alias():
    assert 'veille' in A.CHOIX and A.LIBELLES['veille'] == 'Interface Veille'
    assert A._valeur('Veille') == 'veille' and A._valeur('prestige') == 'veille' and A._valeur('autre') is None


def test_classes_liste_fiche_et_modules():
    assert A.classes_veille('/veille-reglementaire') == 'ui-v ui-v-liste'
    assert A.classes_veille('/veille/12') == 'ui-v ui-v-detail'
    assert A.classes_veille('/audits') == 'ui-v ui-v-liste ui-v-m-audit'
    assert A.classes_veille('/audit/7') == 'ui-v ui-v-detail ui-v-m-audit'
    assert A.classes_veille('/audit/nouveau') == 'ui-v ui-v-detail ui-v-m-audit'
    assert A.classes_veille('/controle-interne-n2/planification/3') == 'ui-v ui-v-detail ui-v-m-ci'
    assert A.classes_veille('/incidents') == 'ui-v ui-v-liste'
    assert A.classes_veille('/dashboard-audit-global') == 'ui-v ui-v-liste ui-v-m-audit'
    assert A.classes_veille('/programme-audit') == 'ui-v ui-v-liste ui-v-m-audit'
