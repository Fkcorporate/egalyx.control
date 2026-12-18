"""Matrices des risques (nouveau dessin) : images valides, robustes aux données incomplètes, branchées sur utils."""
import base64
import os
import sys
from types import SimpleNamespace as N

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
sys.path.append(os.path.join(RACINE, 'tests', 'stubs'))

from egalyx import matrices_dessin as md  # noqa: E402


def ev(i, impact, proba, net=None, niv=None, m=3, ref=None):
    return N(id=i, risque=N(id=i, reference=ref or f'R-{i:03d}', intitule=f'Risque {i}'), impact_conf=impact, impact_val=None,
             impact_pre=None, probabilite_conf=proba, probabilite_val=None, probabilite_pre=None,
             score_risque_brut=(impact or 0) * (proba or 0) or None, score_risque_net=net, score_risque=None,
             niveau_risque_net=niv, niveau_risque=None, niveau_risque_brut=None, niveau_maitrise_conf=m,
             niveau_maitrise_val=None, niveau_maitrise_pre=None)


def png(b64):
    o = base64.b64decode(b64)
    assert o[:8] == b'\x89PNG\r\n\x1a\n' and len(o) > 20000
    return o


def test_niveaux():
    assert md.normaliser_niveau('élevé') == md.normaliser_niveau('Eleve') == 'Élevé'
    assert md.normaliser_niveau('Très élevé') == md.normaliser_niveau('MAJEUR') == 'Critique'
    assert md.normaliser_niveau('Modéré') == 'Moyen' and md.normaliser_niveau(None, 18) == 'Critique'
    assert [md.niveau_du_score(s) for s in (4, 5, 10, 11, 16, 17)] == ['Faible', 'Moyen', 'Moyen', 'Élevé', 'Élevé', 'Critique']


def test_toutes_les_matrices():
    evs = [ev(i, 1 + i % 5, 1 + (i * 3) % 5, net=max(1, (1 + i % 5) * (1 + (i * 3) % 5) - 3), niv=None, m=1 + i % 5) for i in range(30)]
    evs += [ev(100 + i, 5, 5, net=20, niv='critique', m=1, ref=f'RSK-2026-{i:04d}') for i in range(12)]  # case surchargée
    evs += [ev(200, None, None), ev(201, 7, 2), ev(202, 'x', 3)]                                          # données invalides ignorées
    for mode in ('classique', 'criticite'):
        png(md.heatmap(evs, mode))
    png(md.heatmap(evs, 'surbrillance', evs[3].risque))
    png(md.heatmap(evs, 'surbrillance', N(id=999, reference='R-999', intitule='Non évalué')))
    png(md.priorisation(evs))
    png(md.heatmap([], 'classique'))
    png(md.priorisation([]))


def test_branche_sur_utils():
    src = open(os.path.join(RACINE, 'utils.py'), encoding='utf-8').read()
    fin = src[src.rindex('Matrices des risques — dessin lisible'):]
    for nom in ('generer_matrice_classique_propre', 'generer_matrice_criticite_propre', 'generer_matrice_priorisation_propre',
                'generer_matrice_risque_specifique'):
        assert f'def {nom}(' in fin
    assert "VERSION = 'm3'" in open(os.path.join(RACINE, 'egalyx', 'carto_rapide.py'), encoding='utf-8').read()
