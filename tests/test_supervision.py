"""Supervision consolidée (egalyx/supervision.py, module sur activation) : règles de lecture, droits, cloisonnement,
circuit du RAP, démonstration complète sur le faux ORM strict."""
import ast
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


def test_categories_memes_seuils_que_la_performance():
    from egalyx.supervision import categorie
    from egalyx.budget_performance import EXEC_HAUT, PERF_HAUT
    assert (EXEC_HAUT, PERF_HAUT) == (75, 75)
    assert categorie(90, 90) == 'efficient'
    assert categorie(90, 20) == 'sans_resultat'
    assert categorie(30, 20) == 'retard'
    assert categorie(30, 90) == 'sous_conso'
    assert categorie(60, 60) == 'intermediaire'
    assert categorie(None, 80) == 'inconnu' and categorie(80, None) == 'inconnu'


def test_niveau_de_maitrise():
    from egalyx.supervision import _maitrise
    ev = lambda **k: N(**dict(dict(niveau_maitrise_conf=None, niveau_maitrise_val=None, niveau_maitrise_pre=None), **k))  # noqa: E731
    assert _maitrise(ev(niveau_maitrise_pre=4)) == 'maitrise'
    assert _maitrise(ev(niveau_maitrise_pre=3)) == 'partielle'
    assert _maitrise(ev(niveau_maitrise_pre=2)) == 'insuffisante'
    assert _maitrise(ev(niveau_maitrise_pre=2, niveau_maitrise_val=4)) == 'maitrise', 'la valeur validée prime sur la pré-évaluation'
    assert _maitrise(ev()) is None


def test_module_sur_activation_et_distinct_du_secteur_public():
    from egalyx.modules_client import CATALOGUE, SUR_ACTIVATION
    m = next(x for x in CATALOGUE if x[0] == 'supervision')
    assert 'supervision' in SUR_ACTIVATION, 'désactivé par défaut : seul le super admin l’ouvre'
    assert m[4] == ('can_view_supervision', 'can_manage_supervision')
    assert 'supervision' not in _src('egalyx', 'profil_reglementaire.py'), 'pas lié au profil « secteur public »'
    from egalyx.permissions_grille import IMPLIQUE, LIBELLES
    assert IMPLIQUE['can_manage_supervision'] == 'can_view_supervision'
    assert 'can_view_supervision' in LIBELLES and 'can_manage_supervision' in LIBELLES


def test_migration_et_modeles():
    mig = _src('migrations', 'versions', '20261221_0027_supervision_consolidee.py')
    assert "down_revision = 'egalyx_0026_performance_programmes'" in mig
    for t in ('supervision_groupes', 'supervision_membres', 'budget_rap_etats'):
        assert t in mig and t in _src('models.py')
    assert 'alter_table' not in mig, 'aucune table existante modifiée'


def test_routes_superviseur_protegees():
    src = _src('egalyx', 'supervision.py')
    arbre = ast.parse(src)
    vues = {f.name: ast.get_source_segment(src, f) for f in arbre.body if isinstance(f, ast.FunctionDef)
            and any('bp.route' in ast.get_source_segment(src, d) for d in f.decorator_list)}
    for nom in ('index', 'organisation', 'decision_rap', 'relance', 'export_excel'):
        assert '_cid_superviseur()' in vues[nom], nom
    for nom in ('organisation', 'decision_rap', 'relance'):
        assert '_membre_ou_404(cid, cid_membre)' in vues[nom], f'{nom} : appartenance au groupe vérifiée'
    for nom in ('decision_rap', 'relance'):
        assert 'peut_gerer(cid=cid)' in vues[nom]
    adm = next(f for f in arbre.body if getattr(f, 'name', '') == 'administration')
    assert any(getattr(d, 'id', None) == 'super_admin_requis' for d in adm.decorator_list), 'groupes composés par le super admin seul'
    assert 'budget._cid(gestion=True)' in vues['soumettre_rap'] and 'superviseurs_de(cid)' in vues['soumettre_rap']


def test_levee_du_cloisonnement_limitee_aux_calculs():
    """Le cloisonnement automatique n'est suspendu que pour des calculs déjà limités aux membres autorisés, jamais pendant
    le rendu de la page (menu, compteurs)."""
    src = _src('egalyx', 'supervision.py')
    blocs = re.findall(r'with lecture_autorisee\(\):\n((?:\s{8,}.*\n)+)', src)
    assert blocs and not any('render_template' in b or 'send_file' in b for b in blocs)
    assert 'sans_cloisonnement' in src and "g.eg_perimetre_pause = True" in src
    # la page de chaque superviseur et de chaque fiche n'est jamais masquée par le filtre des modules non souscrits
    for t in ('supervision.html', 'supervision_organisation.html'):
        assert 'data-sans-masquage' in _src('templates', 'egalyx', t)


def test_renvoi_exige_un_commentaire_et_seul_un_rap_soumis_se_decide():
    v = _src('egalyx', 'supervision.py')
    assert "code != 'soumis'" in v and "action == 'renvoyer' and not commentaire" in v


def test_bandeau_de_transparence_cote_membre():
    t = _src('templates', 'egalyx', 'budget_performance.html')
    assert 'supervision_partage(exercice=exercice)' in t and "url_for('supervision.soumettre_rap')" in t
    assert 'en lecture seule' in t


def test_demo_complete_sur_les_vrais_champs():
    r = subprocess.run([sys.executable, os.path.join(ICI, 'simu_supervision.py')], capture_output=True, text=True, cwd=RACINE, timeout=600)
    assert r.returncode == 0, r.stderr[-3000:]
    out = r.stdout
    assert 'KO 0' in out, out[-4000:]
    diag = dict(re.findall(r'DIAG Ministère (\w) .*? (efficient|sans_resultat|intermediaire|retard|sous_conso) ', out))
    assert diag == {'A': 'efficient', 'B': 'sans_resultat', 'C': 'intermediaire', 'D': 'retard', 'E': 'sous_conso'}, out[-3000:]
    assert "'valide': 1" in out and "'soumis': 1" in out and "'renvoye': 1" in out
    assert "membres 5 ['synthese', 'detail', 'detail', 'detail', 'detail']" in out
    assert 'dépense sans résultat' in out and 'plan(s) d’action en retard' in out


def test_exercice_controle_et_journal_des_groupes():
    from egalyx.supervision import _exercice_valide
    assert _exercice_valide(None) is None and _exercice_valide(15) is None and _exercice_valide(2025) == 2025
    src = _src('egalyx', 'supervision.py')
    assert src.count('_exercice_valide(request.form.get(') == 2, 'soumission et décision refusent un exercice absent'
    assert "journaliser('supervision_administration', f'{msg} (super admin)', client_id=c)" in src, \
        'les opérations du super admin sont tracées chez le superviseur et chez le ministère'
