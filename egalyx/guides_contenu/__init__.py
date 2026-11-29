"""Contenu des guides publics (/guides/). Un fichier par lot de 10 articles ; THEMES décrit les rubriques.

Format d'un article : dict(slug, theme, titre, h1, description, intro, sections=[(titre H2, texte)], faq=[(question, réponse)],
retenir, liens=[slugs d'autres guides], page_produit=(libellé, adresse)).
Mise en forme du texte : paragraphes séparés par une ligne vide ; « - » liste ; « 1. » liste numérotée ; **gras** ;
« > Titre : texte » encadré ; tableau « | a | b | » (1re ligne = en-têtes) ; lien [texte](/guides/slug).
"""
from egalyx.guides_contenu.lot1 import ARTICLES as _L1
from egalyx.guides_contenu.lot2 import ARTICLES as _L2
from egalyx.guides_contenu.lot3 import ARTICLES as _L3
from egalyx.guides_contenu.lot4 import ARTICLES as _L4
from egalyx.guides_contenu.lot5 import ARTICLES as _L5

THEMES = {
    'controle-interne': ('Contrôle interne', 'Concevoir, documenter et tester les contrôles : séparation des tâches, COSO, déficiences, échantillons.'),
    'audit-interne': ('Audit interne', 'Charte, plan fondé sur les risques, papiers de travail, constats et suivi des recommandations.'),
    'gestion-des-risques': ('Gestion des risques', 'Appétence, cotation, registre, nœud papillon, risque opérationnel, continuité et fraude.'),
    'conformite': ('Conformité et LCB-FT', 'Approche par les risques, bénéficiaire effectif, PPE, sanctions, anticorruption et alerte.'),
    'processus-metiers': ('Processus et secteurs', 'Contrôles concrets sur la caisse, les stocks, la paie, les achats, la microfinance et la banque.'),
    'pilotage': ('Pilotage et outils', 'Tableaux de bord, rapport annuel, analyse de données et audit continu.'),
}

ARTICLES = _L1 + _L2 + _L3 + _L4 + _L5
