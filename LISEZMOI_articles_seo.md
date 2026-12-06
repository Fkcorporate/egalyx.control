# Egalyx Control — 200 articles SEO (blog)

## Ce qui est livré
| Élément | Où |
|---|---|
| **200 articles de blog** rédigés pour attirer des prospects (Côte d'Ivoire, Afrique francophone, France) : achat d'un logiciel GRC, réglementations (UMOA, COBAC, CIMA, OHADA, LBC/FT, ARTCI, LOLF, Sapin II, NIS2, DORA, CSRD…), méthodes d'audit / contrôle interne / risques, 25 secteurs, 15 pays, finances publiques | `templates/blog/<slug>.html` (générés) |
| **Le texte des articles** (à modifier ici, jamais dans les .html) | `egalyx/articles_seo/lot01.py` … `lot20.py` |
| **Le générateur** : sommaire, FAQ + données structurées FAQPage, encadré « Ce qu'Egalyx met à votre disposition », appel à la démo adapté à la cible, « À lire aussi » | `egalyx/articles_seo/__init__.py` |
| **Publication progressive** : un article daté dans le futur n'apparaît nulle part (liste, catégorie, page, sitemap) avant sa date ; le super admin connecté peut le relire à l'avance | `egalyx/blog.py` |
| Tests | `tests/test_articles_seo.py` |

## Calendrier
- 7 décembre 2026 : 40 articles (ceux qui sont les plus proches d'une demande de démo).
- Puis 1 article par jour jusqu'au 16 mai 2027.
- Pour changer : `DEBUT`, `PREMIERE_VAGUE`, `RYTHME_JOURS` dans `egalyx/articles_seo/__init__.py`, puis `python -m egalyx.articles_seo` et redéployer.

## Modifier un article
1. Modifier le texte dans le lot concerné.
2. `python -m egalyx.articles_seo` (régénère les 200 pages).
3. `pytest tests/test_articles_seo.py` (vérifie titres, descriptions, liens internes, pages à jour).

## Après le déploiement
- Google Search Console : soumettre `https://www.egalyx.com/sitemap.xml` (les articles y entrent le jour de leur publication).

