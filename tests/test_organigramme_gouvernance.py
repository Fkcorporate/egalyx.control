"""Organigramme : niveau de gouvernance (CA, DG, fonctions rattachées, pôles en rangée)."""
import os
import sys
from types import SimpleNamespace as N

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)

from egalyx import organigramme_gouvernance as og  # noqa: E402


class F(dict):
    def get(self, k, d=None):
        return super().get(k, d)


def test_desactive_par_defaut():
    r = og.normaliser({})
    assert r['actif'] is False and r['niveaux'] == [] and not og.visible(r)


def test_formulaire_niveaux_vides_ignores_et_rattachement_recale():
    form = F({'gouv_actif': '1', 'gouv_rattache_a': '2',
              'niveau_intitule_1': "Conseil d'administration", 'niveau_style_1': 'contour',
              'niveau_intitule_2': '', 'niveau_intitule_3': 'Direction générale', 'niveau_responsable_3': 'K. Kouakou',
              'gauche_intitule_1': 'Audit interne', 'gauche_responsable_1': 'A. Koné', 'gauche_intitule_2': '   ',
              'droite_intitule_1': 'Secrétariat général', 'gouv_poles': '1'})
    r = og.depuis_formulaire(form)
    assert [n['intitule'] for n in r['niveaux']] == ["Conseil d'administration", 'Direction générale']
    assert r['niveaux'][0]['style'] == 'contour' and r['niveaux'][1]['style'] == 'plein'
    assert r['rattache_a'] == 1                       # 3e ligne du formulaire = 2e niveau réellement rempli
    assert r['gauche'] == [{'intitule': 'Audit interne', 'responsable': 'A. Koné'}]
    assert r['poles_en_rangee'] and og.visible(r)


def test_limites_et_nettoyage():
    r = og.normaliser({'actif': True, 'niveaux': [{'intitule': 'N%d' % i} for i in range(6)],
                       'droite': [{'intitule': 'F%d' % i} for i in range(9)], 'rattache_a': 99,
                       'gauche': [{'intitule': '  Audit   interne ' + 'x' * 200}]})
    assert len(r['niveaux']) == og.MAX_NIVEAUX and len(r['droite']) == og.MAX_RATTACHEES
    assert r['rattache_a'] == og.MAX_NIVEAUX - 1
    assert r['gauche'][0]['intitule'].startswith('Audit interne x') and len(r['gauche'][0]['intitule']) == 80


def test_groupes_poles():
    p1, p2 = N(id=1, nom='Support', is_archived=False), N(id=2, nom='Exploitation', is_archived=False)
    d = [N(nom='DRH', pole=p1), N(nom='DSI', pole=None), N(nom='Production', pole=p2), N(nom='DAF', pole=p1)]
    r = og.normaliser({'actif': True, 'poles_en_rangee': True, 'niveaux': [{'intitule': 'DG'}]})
    g = og.groupes_poles(d, r)
    assert [(p.nom if p else None, [x.nom for x in lst]) for p, lst in g] == [
        ('Exploitation', ['Production']), ('Support', ['DRH', 'DAF']), (None, ['DSI'])]
    assert og.groupes_poles(d, og.normaliser({'actif': True})) == []            # option coupée
    assert og.groupes_poles([N(nom='X', pole=None)], r) == []                    # aucun pôle : affichage habituel
