"""Contenu des guides publics (/guides/). Un fichier par lot de 10 articles ; THEMES décrit les rubriques. Lots 6 à 10 et 19 : pages « solution »
(logiciels), modèles et checklists, secteurs — orientées conversion, reliées aux guides pratiques par VERS_SOLUTION.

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
from egalyx.guides_contenu.lot6 import ARTICLES as _L6
from egalyx.guides_contenu.lot7 import ARTICLES as _L7
from egalyx.guides_contenu.lot8 import ARTICLES as _L8
from egalyx.guides_contenu.lot9 import ARTICLES as _L9
from egalyx.guides_contenu.lot10 import ARTICLES as _L10
from egalyx.guides_contenu.lot11 import ARTICLES as _L11
from egalyx.guides_contenu.lot12 import ARTICLES as _L12
from egalyx.guides_contenu.lot13 import ARTICLES as _L13
from egalyx.guides_contenu.lot14 import ARTICLES as _L14
from egalyx.guides_contenu.lot15 import ARTICLES as _L15
from egalyx.guides_contenu.lot16 import ARTICLES as _L16
from egalyx.guides_contenu.lot17 import ARTICLES as _L17
from egalyx.guides_contenu.lot18 import ARTICLES as _L18
from egalyx.guides_contenu.lot19 import ARTICLES as _L19
from egalyx.guides_contenu.lot20 import ARTICLES as _L20
from egalyx.guides_contenu.lot21 import ARTICLES as _L21
from egalyx.guides_contenu.lot22 import ARTICLES as _L22
from egalyx.guides_contenu.lot23 import ARTICLES as _L23
from egalyx.guides_contenu.lot24 import ARTICLES as _L24
from egalyx.guides_contenu.lot25 import ARTICLES as _L25
from egalyx.guides_contenu.lot26 import ARTICLES as _L26
from egalyx.guides_contenu.lot27 import ARTICLES as _L27
from egalyx.guides_contenu.lot28 import ARTICLES as _L28
from egalyx.guides_contenu.lot29 import ARTICLES as _L29
from egalyx.guides_contenu.lot30 import ARTICLES as _L30

THEMES = {
    'logiciels': ('Logiciels et outils', 'Ce qu’un logiciel doit faire pour chaque besoin : risques, KRI, incidents, recommandations, conformité, KYC, PCA, contrôle interne, audit, fraude, déploiement.'),
    'modeles': ('Modèles et checklists', 'Modèles prêts à adapter : cartographie, plan d’action, FRAP, plan d’audit, politiques, chartes, rapport d’audit, checklists d’audit.'),
    'controle-interne': ('Contrôle interne', 'Concevoir, documenter et tester les contrôles : trois lignes, contrôles clés, habilitations, COSO, RCSA, déficiences, échantillons.'),
    'audit-interne': ('Audit interne', 'Normes 2024, univers d’audit, plan, réunions, causes racines, types de missions, qualité et suivi des recommandations.'),
    'gestion-des-risques': ('Gestion des risques', 'Cartographie, ISO 31000, COSO ERM, KRI, appétence, scénarios, risques émergents, crise, continuité et fraude.'),
    'conformite': ('Conformité et LCB-FT', 'Fonction conformité, KYC, GAFI, UEMOA, données personnelles, anticorruption, enquêtes et alerte.'),
    'processus-metiers': ('Processus et secteurs', 'Contrôles concrets sur la trésorerie, les ventes, les stocks, la paie, les achats, le crédit et par secteur.'),
    'pilotage': ('Pilotage et outils', 'Tableaux de bord, reporting au conseil, KPI d’audit, GRC intégrée, IA, analyse de données et audit continu.'),
}

ARTICLES = (_L1 + _L2 + _L3 + _L4 + _L5 + _L6 + _L7 + _L8 + _L9 + _L10
            + _L11 + _L12 + _L13 + _L14 + _L15 + _L16 + _L17 + _L18 + _L19 + _L20
            + _L21 + _L22 + _L23 + _L24 + _L25 + _L26 + _L27 + _L28 + _L29 + _L30)

# Maillage vers les pages « solution » : chaque guide pratique renvoie vers la page logiciel de son sujet (ancre = mot-clé).
VERS_SOLUTION = {
    'separation-des-taches-matrice': 'logiciel-controle-permanent-niveau-2', 'tester-efficacite-controle-cle': 'logiciel-controle-permanent-niveau-2',
    'taille-echantillon-test-controle': 'logiciel-controle-permanent-niveau-2', 'controle-preventif-detectif-correctif': 'logiciel-controle-permanent-niveau-2',
    'itgc-controles-generaux-informatiques': 'logiciel-analyse-de-donnees-audit', 'rapprochement-bancaire-controle': 'logiciel-analyse-de-donnees-audit',
    'delegation-de-pouvoirs-signature': 'logiciel-cartographie-des-processus', 'coso-2013-17-principes': 'logiciel-autoevaluation-controle-interne',
    'fiche-de-controle-modele': 'logiciel-cartographie-des-processus', 'deficience-controle-interne-classement': 'logiciel-gestion-plans-d-action',
    'charte-audit-interne-modele': 'logiciel-papiers-de-travail-audit', 'plan-audit-fonde-sur-les-risques': 'logiciel-papiers-de-travail-audit',
    'lettre-de-mission-audit-interne': 'logiciel-papiers-de-travail-audit', 'feuille-de-travail-audit': 'logiciel-papiers-de-travail-audit',
    'rediger-un-constat-d-audit': 'logiciel-papiers-de-travail-audit', 'suivi-des-recommandations-audit': 'logiciel-suivi-des-recommandations',
    'comite-d-audit-role-missions': 'logiciel-rapport-comite-d-audit', 'evaluation-externe-qualite-audit-interne': 'logiciel-papiers-de-travail-audit',
    'echantillonnage-statistique-audit': 'logiciel-analyse-de-donnees-audit', 'entretien-audit-techniques': 'logiciel-papiers-de-travail-audit',
    'appetence-au-risque-definition': 'logiciel-rapport-comite-d-audit', 'risque-inherent-risque-residuel': 'remplacer-excel-controle-interne',
    'echelle-probabilite-impact-cotation': 'remplacer-excel-controle-interne', 'registre-des-risques-modele': 'remplacer-excel-controle-interne',
    'analyse-noeud-papillon-bowtie': 'logiciel-gestion-des-incidents', 'risque-operationnel-categories-bale': 'logiciel-gestion-des-incidents',
    'base-incidents-pertes-operationnelles': 'logiciel-gestion-des-incidents', 'plan-continuite-activite-bia': 'logiciel-plan-de-continuite-activite',
    'evaluation-risque-fournisseur-tiers': 'logiciel-evaluation-fournisseurs', 'triangle-de-la-fraude-cressey': 'plateforme-signalement-lanceur-alerte',
    'approche-par-les-risques-lcb-ft': 'logiciel-kyc-lcb-ft', 'beneficiaire-effectif-identification': 'logiciel-kyc-lcb-ft',
    'personne-politiquement-exposee-ppe': 'logiciel-kyc-lcb-ft', 'declaration-de-soupcon-blanchiment': 'logiciel-kyc-lcb-ft',
    'gel-des-avoirs-listes-sanctions': 'outil-criblage-listes-sanctions', 'cartographie-risques-corruption-sapin-2': 'formation-conformite-e-learning-entreprise',
    'dispositif-d-alerte-lanceur': 'plateforme-signalement-lanceur-alerte', 'analyse-impact-protection-donnees-aipd': 'logiciel-veille-reglementaire',
    'conflit-d-interets-declaration': 'formation-conformite-e-learning-entreprise', 'veille-reglementaire-organiser': 'logiciel-veille-reglementaire',
    'controle-interne-caisse-especes': 'logiciel-controle-permanent-niveau-2', 'controle-interne-stocks-inventaire': 'logiciel-analyse-de-donnees-audit',
    'controle-interne-paie-fraude': 'logiciel-analyse-de-donnees-audit', 'controle-interne-achats-procure-to-pay': 'logiciel-analyse-de-donnees-audit',
    'controle-interne-microfinance-sfd': 'logiciel-grc-banque-microfinance', 'controle-permanent-periodique-banque': 'logiciel-grc-banque-microfinance',
    'tableau-de-bord-risques-comite': 'logiciel-rapport-comite-d-audit', 'rapport-annuel-controle-interne': 'logiciel-rapport-comite-d-audit',
    'analyse-de-donnees-audit-tests': 'logiciel-analyse-de-donnees-audit', 'audit-continu-surveillance-continue': 'logiciel-analyse-de-donnees-audit',
}
_PAR = {a['slug']: a for a in ARTICLES}
for _a in ARTICLES:
    _cible = _PAR.get(VERS_SOLUTION.get(_a['slug'], ''))
    if _cible is not None:
        _a['page_produit'] = (_cible['titre'].split(' :')[0], '/guides/' + _cible['slug'])
