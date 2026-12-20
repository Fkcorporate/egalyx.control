"""Tableau des risques de la page de détail d'une cartographie : compact sur ordinateur, cartes sur téléphone."""
import os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ------------------------------------------------------------------ 20/12 : tableau des risques de la cartographie, compact et adaptatif
def test_tableau_risques_cartographie_compact_et_adaptatif():
    src = open(os.path.join(RACINE, 'templates', 'cartographie', 'detail.html'), encoding='utf-8').read()
    debut = src.index('<table class="table-modern" id="tableauRisques">'); fin = src.index('</table>', debut)
    tab = src[debut:fin]
    actions = tab[tab.index('<td class="c-actions'):]
    visibles = actions[:actions.index('<div class="btn-group">')]
    assert visibles.count('class="btn-action') == 2                       # Voir + Évaluer, le reste dans le menu
    for libelle in ('Voir sur la matrice', 'Ajouter un dispositif', 'Créer un KRI', 'Archiver', 'Supprimer'):
        assert libelle in actions
    assert '"strategy":"fixed"' in actions                                # le menu n'est pas coupé par le cadre défilant
    assert 'class="impact-badge"' in tab and 'class="prob-badge"' in tab  # impact / probabilité conservés (et le tri par impact)
    assert 'data-score-net=' in tab and 'row.dataset.scoreNet' in src     # tri par score réparé
    assert 'overflow-x: auto;' in src and '@media (max-width: 991.98px)' in src and 'grid-template-areas' in src
