"""
egalyx/seo_logiciel — 30 pages « logiciel … » du site public (une page = une recherche commerciale distincte).

Pourquoi 30 et pas 200 : Google pénalise les sites qui publient en masse des pages presque identiques
(« contenu à grande échelle », « pages satellites »). Chaque page ici répond à une recherche différente, décrit
uniquement des fonctions qui existent dans Egalyx et renvoie vers les pages voisines et les articles du blog.

Même format que egalyx/seo_pages.py (servies par le même gabarit seo/page_cle.html, avec FAQ en données structurées).
Les trois anciennes adresses consolidées renvoient ici en 301 (voir ANCIENNES_ADRESSES).
"""
from egalyx.seo_logiciel.lot_a import PAGES as _A
from egalyx.seo_logiciel.lot_b import PAGES as _B
from egalyx.seo_logiciel.lot_c import PAGES as _C

from egalyx.seo_logiciel.complements import COMPLEMENTS, POUR_QUI

PAGES_LOGICIEL = {}
for _lot in (_A, _B, _C):
    PAGES_LOGICIEL.update(_lot)
for _slug, ((_id, _h2, _html), _faq) in COMPLEMENTS.items():      # une section concrète et deux questions de plus
    _p = PAGES_LOGICIEL[_slug]
    _p['sections'].append(dict(id=_id, h2=_h2, html=_html))
    _p['faq'] = list(_p['faq']) + list(_faq)
for _slug, _html in POUR_QUI.items():
    PAGES_LOGICIEL[_slug]['sections'].append(dict(id='pour-qui', h2='À qui s\'adresse ce dispositif ?', html=_html))
assert set(COMPLEMENTS) == set(PAGES_LOGICIEL) and set(POUR_QUI) <= set(PAGES_LOGICIEL)

ORDRE_LOGICIEL = list(PAGES_LOGICIEL)

# anciennes pages fusionnées dans une page plus forte, à l'adresse exacte du mot-clé (301 permanent)
ANCIENNES_ADRESSES = {
    'logiciel-audit-interne-ia': 'logiciel-audit-interne',
    'gestion-risques-entreprise-ia': 'logiciel-gestion-des-risques',
    'cartographie-risques-logiciel': 'logiciel-cartographie-des-risques',
}
