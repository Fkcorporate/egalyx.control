"""Proposition de note de maîtrise (egalyx/maitrise_proposee.py), maîtrise au regard de la gravité, signaux de la supervision,
import de l'exécution par connecteur (egalyx/budget_connecteur.py)."""
import os
import re
import subprocess
import sys
from types import SimpleNamespace as N

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(ICI, 'stubs'))


def _src(*chemin):
    return open(os.path.join(RACINE, *chemin), encoding='utf-8').read()


def test_options_eteintes_par_defaut_et_pilotees_par_le_super_admin():
    from egalyx import options_client as oc
    codes = {o[0]: o for o in oc.OPTIONS}
    assert codes['budget_maitrise_proposee'][3] == ('controle_budgetaire',)
    assert codes['budget_import_connecteur'][3] == ('controle_budgetaire', 'analyse_donnees')
    assert oc.options(None)['budget_maitrise_proposee'] is False and oc.options(None)['budget_import_connecteur'] is False


def test_phases_et_note_effective():
    from egalyx import maitrise_proposee as mp
    assert mp._phase('evaluer_risque_triphase', {'submit_phase2': 'x'}) == ('val', 'niveau_maitrise_val')
    assert mp._phase('operateur_evaluer_risque', {'action': 'phase1'}) == ('pre', 'niveau_maitrise')
    assert mp._phase('operateur_evaluer_risque', {'action': 'a_revoir'}) is None
    ev = N(niveau_maitrise_pre=3, niveau_maitrise_val=None)
    assert mp.note_effective('val', 0, ev) == 3, '« identique » = la note de la phase précédente'
    assert mp.note_effective('conf', 0, N(niveau_maitrise_pre=3, niveau_maitrise_val=4)) == 4
    assert mp.note_effective('pre', 2, ev) == 2


def test_cinq_sur_cinq_jamais_propose_et_regle_documentee():
    src = _src('egalyx', 'maitrise_proposee.py')
    notes = set(int(x) for x in re.findall(r'note, motif = (\d)', src))
    assert notes == {2, 3, 4}
    assert "FRAUDE = {'BUD-04', 'BUD-05', 'BUD-07'}" in src and 'SEUIL_DEFAUT = 15' in src


def test_justification_obligatoire_et_tracee():
    src = _src('egalyx', 'maitrise_proposee.py')
    assert "retenue != prop['note'] and not justif" in src and 'Rien n’a été enregistré' in src
    assert "journaliser('maitrise_proposee'" in src
    assert "getattr(ev, COLONNE[t['phase']]) != t['retenue']" in src, 'tracé seulement si l’enregistrement a eu lieu'


def test_au_regard_du_risque_regle_par_defaut(monkeypatch):
    import types
    from egalyx import maitrise_proposee as mp
    import egalyx.parametres_risque as pr      # importé AVANT de remplacer « cotation » (il garde le vrai module)
    cot = types.ModuleType('cotation')
    valeurs = {}
    cot.depuis_evaluation = lambda ev: valeurs
    monkeypatch.setitem(sys.modules, 'cotation', cot)
    monkeypatch.setattr(pr, 'objet_parametres', lambda cid: None)
    r = N(client_id=1, categorie='Financier')
    valeurs.update(evalue=True, niveau_maitrise=3, niveau_brut='Élevé', score_net=12)
    assert 'au moins 4/5' in mp.au_regard_du_risque(r, object())['raison']
    valeurs.update(niveau_maitrise=4)
    assert mp.au_regard_du_risque(r, object()) is None
    valeurs.update(niveau_maitrise=2, niveau_brut='Moyen')
    assert 'au moins 3/5' in mp.au_regard_du_risque(r, object())['raison']
    valeurs.update(niveau_maitrise=1, niveau_brut='Faible')
    assert mp.au_regard_du_risque(r, object()) is None
    # appétence déclarée : comparaison au risque net
    monkeypatch.setattr(pr, 'objet_parametres', lambda cid: N(appetence_score_net=10, appetence_par_categorie=None))
    valeurs.update(niveau_maitrise=3, niveau_brut='Élevé', score_net=12)
    assert 'appétence' in mp.au_regard_du_risque(r, object())['raison']
    valeurs.update(score_net=8)
    assert mp.au_regard_du_risque(r, object()) is None


def test_encadre_dans_les_deux_ecrans_d_evaluation():
    t = _src('templates', 'cartographie', 'evaluation_triphase.html')
    for champ in ('niveau_maitrise_pre', 'niveau_maitrise_val', 'niveau_maitrise_conf'):
        assert f"champ='{champ}'" in t
    o = _src('templates', 'operateur', 'evaluer_risque.html')
    assert "champ='niveau_maitrise'" in o and "champ='niveau_maitrise_val'" in o
    p = _src('templates', 'egalyx', '_maitrise_proposee.html')
    assert 'name="justification_maitrise"' in p and 'data-eg-mp-reprendre' in p


def test_supervision_signaux():
    s = _src('egalyx', 'supervision.py')
    assert "s['a_renforcer']" in s and "s['incidents']" in s and 'kri_alerte' in s
    assert "def etat_kri(" in s
    from egalyx.supervision import etat_kri
    k = N(type_indicateur='kri', seuil_alerte=10, seuil_critique=20, sens_evaluation_seuil='superieur')
    assert etat_kri(k, 5) == 'normal' and etat_kri(k, 12) == 'alerte' and etat_kri(k, 25) == 'critique'
    k2 = N(type_indicateur='kpi', seuil_alerte=80, seuil_critique=50, sens_evaluation_seuil='inferieur')
    assert etat_kri(k2, 90) == 'dans_cible' and etat_kri(k2, 70) == 'sous_performance' and etat_kri(k2, 40) == 'hors_cible'


def test_connecteur_limite_aux_fichiers_et_requetes():
    from egalyx import analyse_connecteurs as ac
    src = _src('egalyx', 'budget_connecteur.py')       # lu sans l'importer : il ajoute ses routes au blueprint du budget
    EMPLACEMENT = set(re.findall(r"'(\w+)': \('\w+', '", src))
    assert EMPLACEMENT == {'requete', 'chemin', 'url', 'fichier'}
    ok = {c['code'] for c in ac.CONNECTEURS if c.get('extraction') in EMPLACEMENT}
    assert {'sftp', 'https', 'm365', 'google_drive', 'postgresql', 'sqlserver', 'oracle', 'mysql'} <= ok
    assert not ok & {'odoo', 'xero', 'quickbooks', 'zoho_books', 'business_central'}
    assert 'if not option_active(cid):\n        abort(404)' in src
    assert 'source.client_id != cid' in src and 'budget._cid(gestion=True)' in src
    assert "budget.creer_import(" in src, 'même chemin que le dépôt manuel'


def test_demo_avec_nouveautes_sur_le_faux_orm():
    r = subprocess.run([sys.executable, os.path.join(ICI, 'simu_supervision.py')], capture_output=True, text=True, cwd=RACINE, timeout=600)
    assert r.returncode == 0, r.stderr[-3000:]
    assert 'KO 0' in r.stdout
    tot = re.search(r"TOTAL (\{.*\})", r.stdout).group(1)
    assert "'incidents': 6" in tot and "'kri_alerte':" in tot and "'a_renforcer':" in tot
