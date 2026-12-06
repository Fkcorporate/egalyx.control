"""Lot 17 — secteurs en Afrique (3/3) et premiers pays."""

ARTICLES = [
dict(
    slug='controle-interne-caisses-securite-sociale',
    titre="Caisses de sécurité sociale : contrôle interne et risques",
    description="Immatriculation, cotisations, prestations, fraude, placements : les risques et contrôles clés des organismes de sécurité sociale et de retraite.",
    h1="Organismes de sécurité sociale et de retraite : contrôle interne et risques",
    chapo="Les caisses de sécurité sociale et de retraite collectent des cotisations et versent des prestations à des centaines de milliers de personnes. Fraudes aux prestations, défauts de recouvrement et erreurs de liquidation y ont un coût direct et une portée sociale forte.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne sécurité sociale, risques caisse de retraite, fraude aux prestations sociales, recouvrement cotisations",
    corps="""
## Les risques par processus

| Processus | Risques |
|---|---|
| immatriculation | employeurs ou assurés non immatriculés, doublons |
| recouvrement | sous-déclaration des salaires, retards, créances anciennes |
| liquidation des droits | erreurs de calcul, carrières reconstituées sans preuve |
| paiement des prestations | bénéficiaires décédés toujours payés, bénéficiaires fictifs |
| contrôle des employeurs | contrôles insuffisants, arrangements |
| placements | rendement, concentration, gouvernance des investissements |
| systèmes | données de mauvaise qualité, droits d'accès excessifs |

## Les contrôles clés

- rapprochement des déclarations des employeurs avec d'autres sources (fiscales, sectorielles) ;
- relances et procédures de recouvrement graduées ;
- double contrôle de la liquidation des pensions au-delà d'un seuil ;
- contrôle d'existence périodique des pensionnés (certificats de vie, contrôle biométrique selon les organismes) ;
- détection des doublons de bénéficiaires et des comptes bancaires communs ;
- revue des modifications de coordonnées bancaires ;
- séparation des tâches entre liquidation, ordonnancement et paiement.

## L'analyse de données

Les volumes se prêtent à des tests systématiques :

- bénéficiaires d'un même compte bancaire ;
- pensionnés très âgés sans contrôle d'existence récent ;
- employeurs dont la masse salariale déclarée baisse brutalement ;
- prestations versées après un décès connu.

## Les indicateurs

- taux de recouvrement des cotisations ;
- créances sur employeurs par ancienneté ;
- taux d'erreurs de liquidation détectées par le contrôle ;
- délais de liquidation ;
- fraudes détectées et montants récupérés.

## La gouvernance

Ces organismes ont souvent un conseil d'administration tripartite (État, employeurs, salariés) et sont soumis à la tutelle et au contrôle des juridictions financières. Une cartographie des risques et un suivi des recommandations structurés facilitent le dialogue avec ces instances.

## Outiller

Un outil reliant cartographie, contrôles, analyses de données programmées et suivi des anomalies permet de passer d'un contrôle par sondage à une surveillance continue des risques de fraude et d'erreur.
""",
    faq=[
        ("Comment détecter les pensionnés décédés toujours payés ?", "Par des contrôles d'existence périodiques et le rapprochement avec les données d'état civil lorsque c'est possible."),
        ("L'analyse de données est-elle adaptée aux caisses sociales ?", "Oui, les volumes importants rendent les tests systématiques particulièrement efficaces."),
    ],
    modules=['controle_interne', 'analyse', 'cartographie', 'audit', 'recommandations'],
    liens=['detection-fraude-analyse-donnees', 'audit-continu-monitoring-continu', 'controle-interne-etablissements-publics-nationaux'],
),
dict(
    slug='gestion-risques-hotellerie-tourisme',
    titre="Hôtellerie et tourisme : gestion des risques et contrôles",
    description="Recettes, caisses, stocks, sécurité des clients, réputation en ligne, saisonnalité : cartographier et maîtriser les risques d'un hôtel.",
    h1="Hôtellerie et tourisme : cartographier et maîtriser les risques",
    chapo="Un hôtel est une petite ville : hébergement, restauration, événements, sécurité, personnel nombreux. Les recettes passent par de multiples points d'encaissement, et la réputation se joue sur les plateformes d'avis.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques hôtellerie, contrôle interne hôtel, risques tourisme, audit des recettes hôtel",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| recettes | nuitées non facturées, remises abusives, annulations frauduleuses |
| caisses | bar, restaurant, réception : écarts, détournements |
| stocks | boissons et denrées : vols, gaspillage, surfacturation des achats |
| sécurité | incendie, sécurité alimentaire, sûreté des clients |
| réputation | avis négatifs, incident médiatisé |
| conformité | hygiène, autorisations, déclaration des clients aux autorités |
| marché | saisonnalité, crises sanitaires ou sécuritaires |
| personnel | rotation, formation, dépendance au chef de cuisine |

## Le contrôle des recettes

Le contrôle des recettes (audit de nuit) rapproche chaque jour :

- l'occupation des chambres et les nuitées facturées ;
- les ventes des points de vente et les encaissements ;
- les remises, gratuités et annulations avec leurs autorisations ;
- les encaissements par moyen de paiement et les dépôts en banque.

## Le contrôle des stocks

- réception des marchandises contrôlée (quantités, prix, qualité) ;
- fiches techniques des plats et ratios de coût matière ;
- inventaires réguliers du bar et de la cave ;
- analyse des écarts entre consommation théorique et réelle.

## La sécurité

Exercices d'évacuation, maintenance des équipements incendie, plan de maîtrise sanitaire en cuisine, contrôle des accès : ces éléments relèvent de la gestion des risques et doivent être suivis comme des contrôles.

## Les indicateurs

- taux d'occupation et revenu par chambre disponible ;
- ratio de coût matière restauration et boissons ;
- écarts de caisse par point de vente ;
- remises et gratuités en pourcentage du chiffre d'affaires ;
- note moyenne sur les plateformes d'avis ;
- incidents de sécurité.

## Les groupes hôteliers

Pour un groupe de plusieurs établissements, un référentiel commun de contrôles, des indicateurs comparables et une consolidation au siège permettent de repérer rapidement l'établissement en dérive.
""",
    faq=[
        ("Qu'est-ce que l'audit de nuit ?", "Le contrôle quotidien des recettes de la journée : rapprochement des ventes, des encaissements et des autorisations."),
        ("Comment maîtriser le coût matière en restauration ?", "Par des fiches techniques, des inventaires réguliers et l'analyse des écarts entre consommation théorique et réelle."),
    ],
    modules=['cartographie', 'controle_interne', 'kri', 'incidents', 'multi'],
    liens=['controle-caisse-tresorerie', 'risque-reputation-reseaux-sociaux', 'kri-exemples-par-processus'],
),
dict(
    slug='gestion-risques-immobilier-promotion',
    titre="Immobilier et promotion : gestion des risques en Afrique",
    description="Foncier, permis, préventes, chantiers, financement, blanchiment, litiges : les risques des promoteurs immobiliers et comment les maîtriser.",
    h1="Promotion et gestion immobilière : maîtriser les risques",
    chapo="La promotion immobilière cumule des risques fonciers, techniques, financiers et réglementaires. En Afrique, la sécurisation du foncier et le financement par les préventes en font un métier où la maîtrise des risques conditionne la confiance des acquéreurs.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques promotion immobilière, gestion des risques immobilier Afrique, risque foncier, LBC/FT immobilier",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| foncier | titre contesté, double vente, occupation du terrain |
| autorisations | permis refusé ou retardé, non-conformité aux règles d'urbanisme |
| technique | défauts de construction, retards, sous-traitants défaillants |
| commercial | préventes insuffisantes, désistements, litiges avec les acquéreurs |
| financier | financement bancaire retardé, hausse des coûts, trésorerie |
| LBC/FT | achats en espèces, acquéreurs non identifiés, montages opaques |
| gestion locative | impayés, vacance, entretien |
| juridique | contrats de vente, garanties, contentieux |

## Les contrôles clés

- vérification approfondie du titre foncier avant toute acquisition ;
- obtention des autorisations avant le lancement des ventes ;
- suivi budgétaire par programme et marge à terminaison ;
- contrôle des appels de fonds et de leur utilisation sur le programme concerné ;
- identification des acquéreurs et vérification de l'origine des fonds ;
- réception des travaux et levée des réserves avant livraison ;
- suivi des réclamations et des garanties.

## La LBC/FT dans l'immobilier

Les professionnels de l'immobilier figurent parmi les assujettis aux obligations de lutte contre le blanchiment dans les législations de l'UEMOA, dont l'ordonnance ivoirienne de 2023. Ils doivent identifier leurs clients, vérifier l'origine des fonds pour les opérations importantes et déclarer les opérations suspectes.

## Les indicateurs

- taux de préventes par programme ;
- écart entre avancement des travaux et appels de fonds ;
- retard de livraison ;
- réclamations des acquéreurs ;
- impayés locatifs.

## La confiance des acquéreurs

Pour les acquéreurs, notamment de la diaspora qui achètent à distance, la transparence sur l'avancement des travaux (photos, procès-verbaux, calendrier) et sur l'utilisation des fonds est un argument commercial fort. Elle repose sur un dispositif de suivi rigoureux.

## Outiller le suivi

Cartographie par programme, conformité LBC/FT, plans d'action et tableaux de bord : un outil permet à la direction de suivre l'ensemble des programmes et de réagir avant qu'un retard ne devienne un litige.
""",
    faq=[
        ("Les promoteurs immobiliers sont-ils soumis à la LBC/FT ?", "Oui, les professionnels de l'immobilier sont assujettis aux obligations LBC/FT dans les législations de l'UEMOA, dont la Côte d'Ivoire."),
        ("Comment sécuriser le foncier ?", "Par une vérification approfondie des titres et de l'historique du terrain, avec l'appui des services compétents et d'un notaire."),
    ],
    modules=['cartographie', 'lcbft', 'plans', 'kri'],
    liens=['risques-projets-grands-chantiers', 'lbc-ft-cote-divoire-ordonnance-2023-875', 'gestion-risques-btp-afrique'],
),
dict(
    slug='gestion-risques-pharmacie-distribution-medicaments',
    titre="Distribution pharmaceutique : risques et contrôle interne",
    description="Contrefaçons, chaîne du froid, péremption, stocks, créances : les risques des distributeurs de médicaments en Afrique et leurs contrôles clés.",
    h1="Distribution de médicaments : maîtriser les risques de la chaîne pharmaceutique",
    chapo="Grossistes-répartiteurs, centrales d'achat et pharmacies manipulent des produits sensibles : un médicament contrefait, mal conservé ou périmé met en danger des patients. Les risques sanitaires s'ajoutent aux risques financiers classiques.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques distribution pharmaceutique, contrôle interne grossiste médicaments, chaîne du froid, médicaments contrefaits",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| qualité | contrefaçons, produits non autorisés, rupture de la chaîne du froid |
| stocks | péremption, vols, écarts d'inventaire |
| approvisionnement | ruptures de produits essentiels, dépendance à un fournisseur |
| réglementaire | autorisations, traçabilité des lots, produits sous contrôle |
| financier | créances sur pharmacies et établissements, marges encadrées |
| logistique | livraisons, conditions de transport |
| intégrité | ventes hors circuit, produits détournés |

## Les contrôles clés

- achats uniquement auprès de fournisseurs autorisés, produits enregistrés ;
- contrôle à réception (lots, dates de péremption, conditionnement, température) ;
- surveillance continue des températures des chambres froides et des transports, avec alarmes ;
- gestion des stocks selon la règle du premier périmé, premier sorti ;
- inventaires tournants et analyse des écarts ;
- traçabilité des lots jusqu'au client pour permettre les rappels ;
- contrôle d'accès renforcé aux produits sensibles ;
- suivi des créances clients et des limites de crédit.

## La procédure de rappel de lots

Un rappel de lot doit pouvoir être exécuté rapidement : identification des clients livrés, information, récupération, destruction tracée. La procédure doit être écrite et testée.

## Les indicateurs

- taux de rupture sur les produits essentiels ;
- valeur des produits périmés ;
- incidents de température ;
- écarts d'inventaire ;
- délai moyen de recouvrement.

## Les centrales d'achat publiques

Pour les centrales d'achat publiques de médicaments, s'ajoutent les règles des marchés publics, les financements des bailleurs et les exigences de redevabilité. Leur cartographie des risques est souvent examinée par les partenaires techniques et financiers.

## Outiller le dispositif

Cartographie, contrôles de réception et d'inventaire, incidents de température, plans d'action et indicateurs dans un même outil donnent à la direction et au pharmacien responsable une vue d'ensemble documentée.
""",
    faq=[
        ("Qui est responsable de la qualité dans un grossiste ?", "Le pharmacien responsable, selon la réglementation pharmaceutique applicable ; la direction met en place les moyens."),
        ("Comment gérer les produits périmés ?", "Par la rotation des stocks, des alertes avant péremption et une destruction tracée selon la réglementation."),
    ],
    modules=['cartographie', 'controle_interne', 'incidents', 'kri', 'plans'],
    liens=['gestion-risques-cliniques-hopitaux-afrique', 'evaluation-risques-fournisseurs-tiers', 'kri-exemples-par-processus'],
),
dict(
    slug='gestion-risques-export-zlecaf',
    titre="Exporter en Afrique avec la ZLECAf : les risques à maîtriser",
    description="Règles d'origine, douanes, change, crédit client, sanctions, logistique : les risques d'une entreprise qui exporte dans la ZLECAf.",
    h1="Exporter dans la ZLECAf : les risques à anticiper et à piloter",
    chapo="La Zone de libre-échange continentale africaine ouvre des marchés, mais exporter expose à de nouveaux risques : règles d'origine, procédures douanières, impayés, change, conformité. Les anticiper conditionne la réussite du développement régional.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques export Afrique, ZLECAf risques, règles d'origine ZLECAf, gestion des risques internationalisation",
    corps="""
## Le contexte

L'accord portant création de la ZLECAf, entré en vigueur en 2019 et opérationnel depuis le 1er janvier 2021, vise à réduire les droits de douane et les obstacles au commerce entre pays africains. Sa mise en œuvre est progressive, avec des calendriers de démantèlement tarifaire et des règles d'origine encore en cours de finalisation pour certains produits.

## Les risques à maîtriser

| Famille | Exemples |
|---|---|
| douane | règles d'origine non respectées, documents incomplets, redressements |
| crédit client | impayés d'un client étranger, recouvrement difficile |
| change | variation des devises hors zone franc |
| logistique | délais, pertes, corridors encombrés |
| conformité | sanctions, réglementations sanitaires et techniques, contrôle des changes |
| juridique | contrat soumis à un droit étranger, litiges |
| partenaires | distributeurs locaux non fiables |
| pays | instabilité politique, changements réglementaires |

## Les mesures de maîtrise

- vérification des règles d'origine et constitution des preuves pour bénéficier des préférences ;
- évaluation des clients et des distributeurs, garanties de paiement (crédit documentaire, assurance-crédit) ;
- couverture de change pour les devises hors zone franc ;
- contrats types avec clauses de droit applicable et de règlement des litiges ;
- criblage des clients et des destinataires ;
- suivi des réglementations des pays cibles.

## Les spécificités des zones monétaires

Les échanges au sein de l'UEMOA (franc CFA de l'Ouest) ou de la CEMAC (franc CFA d'Afrique centrale) limitent le risque de change ; au-delà, il devient significatif. Les réglementations des changes nationales et régionales s'appliquent aussi aux paiements.

## Les indicateurs

- part du chiffre d'affaires export par pays ;
- créances export échues ;
- redressements douaniers ;
- délais moyens de livraison ;
- exposition de change non couverte.

## Intégrer l'export à la cartographie

L'internationalisation fait naître des risques nouveaux qui doivent entrer dans la cartographie de l'entreprise, avec des propriétaires et des plans d'action. Un outil multi-entités facilite le suivi lorsque l'entreprise ouvre des filiales ou des bureaux dans d'autres pays.
""",
    faq=[
        ("La ZLECAf supprime-t-elle tous les droits de douane ?", "Non, le démantèlement est progressif et certains produits sont exclus ou soumis à des calendriers plus longs."),
        ("Comment se protéger des impayés à l'export ?", "Par l'évaluation des clients, des moyens de paiement sécurisés (crédit documentaire) et l'assurance-crédit."),
    ],
    modules=['cartographie', 'conformite', 'kri', 'multi', 'plans'],
    liens=['criblage-listes-sanctions-tiers', 'risque-credit-clients-impayes', 'gestion-risques-ports-logistique', 'logiciel-grc-afrique-francophone'],
),
dict(
    slug='gestion-risques-entreprise-senegal',
    titre="Gestion des risques et contrôle interne au Sénégal",
    description="OHADA, UEMOA, secteur financier, données personnelles (CDP), LBC/FT, secteur public : les repères de la gestion des risques au Sénégal.",
    h1="Gestion des risques et contrôle interne au Sénégal : les repères",
    chapo="Le Sénégal partage avec ses voisins de l'UEMOA un socle commun (OHADA, réglementation bancaire de l'UMOA, directives de finances publiques) et dispose de ses propres textes, notamment en matière de protection des données. Voici les repères utiles.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Sénégal, contrôle interne Sénégal, audit interne Dakar, conformité entreprise Sénégal",
    corps="""
## Le socle commun

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA, dont l'AUSCGIE révisé (comité d'audit) |
| comptabilité | SYSCOHADA révisé |
| banques | circulaires de la Commission bancaire de l'UMOA (2017) |
| microfinance | réglementation des SFD de l'UMOA |
| assurances | Code CIMA |
| finances publiques | directives de l'UEMOA de 2009, transposées |

## La protection des données

La loi n° 2008-12 sur la protection des données à caractère personnel et son décret d'application n° 2008-721 encadrent les traitements, sous le contrôle de la Commission de protection des données personnelles (CDP). Une réforme du cadre est en cours ; il convient de suivre son évolution.

## La lutte contre le blanchiment

Le Sénégal a adopté une loi uniforme LBC/FT dans le cadre de l'UEMOA, avec une cellule nationale de traitement des informations financières (CENTIF). Les assujettis (banques, assurances, SFD, professions non financières désignées) doivent mettre en place une approche par les risques.

## Le secteur public

Le Sénégal a transposé les directives de l'UEMOA sur la gestion budgétaire en mode programmes, avec un renforcement du contrôle interne et de l'audit interne dans les ministères. La Cour des comptes et les corps de contrôle de l'État assurent le contrôle externe.

## Les secteurs en croissance

L'exploitation pétrolière et gazière, les infrastructures et les services financiers numériques attirent investisseurs et partenaires internationaux, qui attendent des dispositifs de gestion des risques et de conformité structurés de la part de leurs partenaires locaux.

## Les priorités pour une organisation sénégalaise

1. Une cartographie des risques couvrant les obligations locales et régionales.
2. Un dispositif de conformité adapté (données, LBC/FT, anticorruption).
3. Un contrôle interne documenté sur les processus financiers.
4. Un audit interne indépendant pour les organisations d'une certaine taille.
5. Un suivi des recommandations de toutes origines.

## Un outil pour l'Afrique francophone

Egalyx est conçu pour les organisations d'Afrique francophone, avec un vocabulaire et des référentiels adaptés (OHADA, UMOA, CIMA, finances publiques UEMOA). Une démonstration permet de vérifier l'adéquation à votre contexte.
""",
    faq=[
        ("Quelle autorité contrôle les données personnelles au Sénégal ?", "La Commission de protection des données personnelles (CDP), en application de la loi 2008-12."),
        ("Les banques sénégalaises suivent-elles les mêmes règles qu'en Côte d'Ivoire ?", "Oui pour le socle réglementaire de l'UMOA, dont les circulaires de la Commission bancaire de 2017."),
    ],
    modules=['cartographie', 'conformite', 'controle_interne', 'audit', 'lcbft'],
    liens=['protection-donnees-senegal-cdp-entreprises', 'logiciel-grc-afrique-francophone', 'gestion-risques-banques-afrique-ouest', 'directives-uemoa-finances-publiques-2009'],
),
dict(
    slug='gestion-risques-entreprise-cameroun',
    titre="Gestion des risques et contrôle interne au Cameroun",
    description="Cadre OHADA et CEMAC, COBAC, CIMA, LBC/FT (ANIF), secteur public : les repères pour la gestion des risques et le contrôle interne des organisations au Cameroun.",
    h1="Gestion des risques et contrôle interne au Cameroun : les repères",
    chapo="Première économie de la CEMAC, le Cameroun réunit un secteur financier important, de grandes entreprises publiques et un tissu de PME. Le cadre réglementaire régional (COBAC, CIMA, OHADA) structure les attentes en matière de contrôle interne.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Cameroun, contrôle interne Cameroun, audit interne Douala Yaoundé, COBAC contrôle interne",
    corps="""
## Le cadre régional

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques | règlements de la COBAC, dont le règlement R-2016/04 sur le contrôle interne |
| microfinance | réglementation CEMAC des établissements de microfinance |
| assurances | Code CIMA |
| finances publiques | directives de la CEMAC |

## Le secteur bancaire

Le règlement COBAC R-2016/04 relatif au contrôle interne des établissements de crédit et des holdings financières a remplacé le règlement R-2001/07. Il prévoit un dispositif complet : contrôle permanent, contrôle périodique, gestion des risques, conformité, et un reporting aux organes et au superviseur.

## La lutte contre le blanchiment

Le règlement CEMAC relatif à la prévention et à la répression du blanchiment des capitaux et du financement du terrorisme s'applique, avec l'Agence nationale d'investigation financière (ANIF) comme cellule de renseignement financier au Cameroun.

## Le secteur public

Les réformes de la gestion des finances publiques (budget programme, renforcement des contrôles) et l'existence de nombreuses entreprises et établissements publics font de la gestion des risques et de l'audit interne des sujets importants pour l'administration camerounaise.

## Les risques fréquents

- délais de paiement des clients publics et arriérés ;
- risques de fraude dans les achats et la paie ;
- risques de change pour les échanges hors zone CEMAC ;
- risques sécuritaires dans certaines régions ;
- dépendance à quelques clients ou matières premières.

## Les priorités

1. Une cartographie des risques à jour, intégrant le contexte régional.
2. Un contrôle interne documenté, avec des contrôles clés testés.
3. Un audit interne rattaché au conseil.
4. Un dispositif LBC/FT pour les assujettis.
5. Un suivi rigoureux des recommandations du superviseur et des auditeurs.

## Un outil adapté à la CEMAC

Egalyx intègre les référentiels utiles aux organisations d'Afrique centrale (COBAC, CIMA, OHADA) et fonctionne en multi-entités pour les groupes présents dans plusieurs pays.
""",
    faq=[
        ("Quel texte encadre le contrôle interne des banques au Cameroun ?", "Le règlement COBAC R-2016/04, applicable dans toute la CEMAC."),
        ("Quelle est la cellule de renseignement financier au Cameroun ?", "L'Agence nationale d'investigation financière (ANIF)."),
    ],
    modules=['cartographie', 'controle_interne', 'audit', 'lcbft', 'multi'],
    liens=['reglement-cobac-r-2016-04-controle-interne', 'afrique-centrale-cemac-gestion-risques', 'logiciel-grc-afrique-francophone'],
),
dict(
    slug='afrique-centrale-cemac-gestion-risques',
    titre="CEMAC : risques et contrôle interne en Afrique centrale",
    description="COBAC, CIMA, OHADA, LBC/FT, finances publiques : le cadre de la gestion des risques et du contrôle interne dans les six pays de la CEMAC et les priorités.",
    h1="Afrique centrale (CEMAC) : le cadre de la gestion des risques et du contrôle interne",
    chapo="Les six États de la CEMAC (Cameroun, Centrafrique, Congo, Gabon, Guinée équatoriale, Tchad) partagent une monnaie, une banque centrale et un superviseur bancaire. Ce cadre commun facilite l'approche régionale des groupes et des institutions.",
    categorie='gestion-des-risques', cible='afrique',
    mots="CEMAC gestion des risques, COBAC contrôle interne, Afrique centrale audit interne, conformité CEMAC",
    corps="""
## Les institutions régionales

| Institution | Rôle |
|---|---|
| BEAC | banque centrale, politique monétaire, réglementation des changes |
| COBAC | supervision des établissements de crédit et de microfinance |
| CIMA | réglementation des assurances (avec d'autres États d'Afrique) |
| OHADA | droit des affaires harmonisé |
| GABAC | groupe d'action contre le blanchiment en Afrique centrale |

## Le contrôle interne des banques

Le règlement COBAC R-2016/04 fixe les exigences de contrôle interne des établissements de crédit et des holdings financières : organisation du contrôle permanent et périodique, gestion des risques (crédit, marché, liquidité, opérationnel), conformité, implication des organes délibérant et exécutif, et reporting au superviseur.

## La réglementation des changes

La réglementation des changes de la CEMAC encadre les opérations avec l'étranger. Son respect est un enjeu de conformité important pour les entreprises et les banques, avec des obligations documentaires et déclaratives.

## La LBC/FT

Le règlement CEMAC relatif à la prévention et à la répression du blanchiment des capitaux et du financement du terrorisme s'applique dans les six États, chacun disposant de son agence nationale d'investigation financière.

## Les risques régionaux

- dépendance aux matières premières (pétrole, bois, minerais) ;
- délais de paiement de l'État et arriérés intérieurs ;
- risques de conformité aux changes ;
- risques sécuritaires dans certaines zones ;
- intégration régionale encore partielle.

## Les priorités pour les organisations

1. Intégrer les exigences régionales (COBAC, CIMA, changes, LBC/FT) dans la cartographie et le plan de conformité.
2. Harmoniser le contrôle interne entre filiales de différents pays.
3. Suivre les recommandations des superviseurs régionaux et nationaux.
4. Renforcer l'audit interne de groupe.

## Un outil multi-pays

Pour un groupe bancaire, d'assurance ou industriel présent dans plusieurs pays de la CEMAC, un outil multi-entités permet d'appliquer un référentiel commun, de respecter les spécificités nationales et de consolider la vision des risques.
""",
    faq=[
        ("La COBAC supervise-t-elle aussi la microfinance ?", "Oui, la COBAC supervise les établissements de crédit et de microfinance de la CEMAC."),
        ("Le règlement COBAC R-2016/04 s'applique-t-il à tous les pays de la CEMAC ?", "Oui, c'est un règlement régional applicable dans les six États."),
    ],
    modules=['cartographie', 'controle_interne', 'conformite', 'lcbft', 'multi'],
    liens=['reglement-cobac-r-2016-04-controle-interne', 'gestion-risques-entreprise-cameroun', 'gestion-risques-entreprise-gabon', 'gestion-risques-entreprise-congo'],
),
dict(
    slug='gestion-risques-entreprise-gabon',
    titre="Gestion des risques et contrôle interne au Gabon",
    description="Cadre CEMAC et OHADA, COBAC, secteur pétrolier et minier, entreprises publiques, LBC/FT : les repères de la gestion des risques des organisations gabonaises.",
    h1="Gestion des risques et contrôle interne au Gabon : les repères",
    chapo="L'économie gabonaise repose largement sur le pétrole, le manganèse et le bois, avec un secteur public important. Le cadre régional de la CEMAC structure les exigences de contrôle interne des institutions financières, et les partenaires internationaux attendent des dispositifs robustes.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Gabon, contrôle interne Gabon, audit interne Libreville, conformité Gabon",
    corps="""
## Le cadre applicable

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques et microfinance | réglementation COBAC, dont R-2016/04 |
| assurances | Code CIMA |
| changes | réglementation des changes de la CEMAC |
| LBC/FT | règlement CEMAC, agence nationale d'investigation financière |

## Les secteurs et leurs risques

### Pétrole et mines

Risques environnementaux, de sécurité, de conformité aux conventions, de transparence des paiements à l'État, de dépendance aux cours.

### Bois

Traçabilité, légalité des approvisionnements, exigences des marchés d'exportation, notamment européens.

### Secteur public et parapublic

Gouvernance des entreprises publiques, marchés publics, arriérés, redevabilité vis-à-vis de la tutelle et de la Cour des comptes.

## Les risques transversaux

- dépendance aux matières premières et volatilité des recettes ;
- délais de paiement du secteur public ;
- conformité aux changes pour les opérations avec l'étranger ;
- risques de corruption dans les autorisations et les marchés ;
- risques sur les compétences et la rotation du personnel qualifié.

## Les priorités

1. Une cartographie des risques intégrant la dépendance sectorielle.
2. Un contrôle interne documenté sur les processus financiers et les achats.
3. Un programme de conformité (anticorruption, LBC/FT, changes).
4. Un audit interne indépendant.
5. Un suivi des recommandations des contrôles externes.

## Un outil pour les organisations gabonaises

Egalyx propose un outil en français, adapté aux référentiels de la CEMAC et de l'OHADA, utilisable en ligne. Les modules sont activés selon les besoins de chaque organisation.
""",
    faq=[
        ("Les banques gabonaises suivent-elles le règlement COBAC R-2016/04 ?", "Oui, comme toutes les banques de la CEMAC."),
        ("Le secteur pétrolier a-t-il des exigences de transparence ?", "Oui, notamment au titre des engagements de transparence des paiements aux États dans les industries extractives et des exigences des partenaires."),
    ],
    modules=['cartographie', 'controle_interne', 'conformite', 'audit'],
    liens=['afrique-centrale-cemac-gestion-risques', 'gestion-risques-secteur-minier-afrique', 'controle-interne-societes-etat'],
),
dict(
    slug='gestion-risques-entreprise-congo',
    titre="Gestion des risques et contrôle interne au Congo-Brazzaville",
    description="CEMAC, OHADA, COBAC, pétrole, entreprises publiques, arriérés, LBC/FT : les repères de la gestion des risques en République du Congo.",
    h1="Gestion des risques et contrôle interne en République du Congo",
    chapo="En République du Congo, le secteur pétrolier, les entreprises publiques et un secteur financier régi par les règles de la CEMAC structurent le paysage. La gestion des risques y est un enjeu de résilience autant que de conformité.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Congo Brazzaville, contrôle interne Congo, audit interne Brazzaville Pointe-Noire, conformité Congo",
    corps="""
## Le cadre applicable

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques et microfinance | réglementation COBAC |
| assurances | Code CIMA |
| changes et LBC/FT | réglementations de la CEMAC |

## Les risques marquants

- dépendance de l'économie aux recettes pétrolières ;
- arriérés de paiement de l'État envers les entreprises ;
- risques de change et de transfert pour les opérations hors zone ;
- risques de gouvernance dans le secteur public et parapublic ;
- risques de fraude dans les achats, la paie et les marchés publics.

## Les entreprises et la trésorerie

Pour les entreprises qui travaillent avec l'État, le suivi des créances publiques, de leur ancienneté et des procédures de paiement est un enjeu majeur. Il gagne à être suivi comme un risque, avec des indicateurs et des plans d'action.

## Le secteur financier

Les banques et établissements de microfinance doivent respecter le règlement COBAC R-2016/04 sur le contrôle interne, ainsi que les obligations LBC/FT. La qualité du portefeuille de crédit, dans une économie dépendante des cycles pétroliers, est un point d'attention.

## Les priorités

1. Une cartographie intégrant les risques macroéconomiques et de contrepartie publique.
2. Un contrôle interne robuste sur la trésorerie, les achats et la paie.
3. Une conformité organisée (changes, LBC/FT, anticorruption).
4. Un audit interne indépendant et un suivi des recommandations.

## Un outil en français pour l'Afrique centrale

Egalyx accompagne les organisations d'Afrique francophone avec un outil en ligne, en français, intégrant les référentiels régionaux. Une démonstration permet de vérifier son adéquation.
""",
    faq=[
        ("Le Congo-Brazzaville applique-t-il le SYSCOHADA ?", "Oui, comme les autres États membres de l'OHADA."),
        ("Comment suivre les créances sur l'État ?", "En les traitant comme un risque, avec un suivi par ancienneté, des relances documentées et des indicateurs présentés à la direction."),
    ],
    modules=['cartographie', 'controle_interne', 'conformite', 'kri', 'audit'],
    liens=['afrique-centrale-cemac-gestion-risques', 'risque-credit-clients-impayes', 'arrieres-paiement-etat-suivi'],
),
]
