"""Lot 20 — finances publiques (2/2) et logiciels spécialisés."""

ARTICLES = [
dict(
    slug='comptable-public-risques-responsabilite',
    titre="Comptable public : risques, contrôles et responsabilité",
    description="Contrôles avant paiement, responsabilité personnelle et pécuniaire, caisse et comptes : maîtriser les risques du poste comptable public.",
    h1="Comptable public : les risques du poste, les contrôles et la responsabilité",
    chapo="Le comptable public est le dernier rempart avant le paiement. Sa responsabilité personnelle et pécuniaire, prévue par les règlements généraux de la comptabilité publique, en fait un acteur central de la maîtrise des risques financiers de l'État et des collectivités.",
    categorie='controle-interne', cible='afrique',
    mots="comptable public responsabilité, contrôles du comptable public, risques poste comptable, séparation ordonnateur comptable",
    corps="""
## Le principe de séparation

Les directives de l'UEMOA, transposées dans les règlements généraux de la comptabilité publique (en Côte d'Ivoire, le décret n° 2014-416), consacrent la séparation entre l'ordonnateur, qui engage, liquide et ordonnance, et le comptable, qui paie et tient la comptabilité. Cette séparation est un contrôle en soi.

## Les contrôles du comptable avant paiement

- qualité de l'ordonnateur et de son délégué ;
- disponibilité des crédits ;
- exacte imputation de la dépense ;
- validité de la créance : service fait, exactitude des calculs, pièces justificatives ;
- caractère libératoire du paiement (bon créancier, bon compte) ;
- application des règles de prescription et d'opposition.

## La responsabilité personnelle et pécuniaire

Le comptable est personnellement et pécuniairement responsable des contrôles qu'il doit exercer, de la conservation des fonds et valeurs, et de la tenue de la comptabilité. Sa responsabilité peut être mise en jeu par le juge des comptes. C'est une forte incitation à la rigueur.

## Les risques du poste comptable

| Risque | Exemples |
|---|---|
| paiement irrégulier | pièces incomplètes, bénéficiaire erroné, double paiement |
| caisse | écarts, détournements |
| comptabilité | écritures erronées, comptes d'attente non apurés |
| recouvrement | créances non recouvrées, prescription |
| fraude | faux mandats, comptes bancaires frauduleux |

## Le contrôle interne comptable

- nomenclature des pièces justificatives appliquée ;
- contrôle hiérarchisé (selon les montants et les risques) ;
- rapprochements bancaires et de caisse ;
- apurement des comptes d'attente ;
- revue des modifications de coordonnées bancaires des bénéficiaires ;
- analyse des doublons avant paiement.

## Le contrôle sélectif de la dépense

Plutôt que d'examiner toutes les dépenses avec la même intensité, le contrôle peut être modulé selon les risques : contrôle exhaustif des dépenses à risque, contrôle par échantillon des autres. Cette approche suppose une cartographie des risques et un dispositif documenté.

## Outiller

Cartographie des risques du poste, contrôles tracés, analyses de données (doublons, bénéficiaires) et suivi des observations du juge des comptes dans un même outil aident le comptable à maîtriser son risque personnel.
""",
    faq=[
        ("Le comptable public peut-il refuser de payer ?", "Oui, il suspend le paiement lorsque ses contrôles révèlent une irrégularité, dans les conditions prévues par les textes, sous réserve des procédures de réquisition."),
        ("Qui juge les comptes des comptables publics ?", "La juridiction financière compétente, en Côte d'Ivoire la Cour des comptes."),
    ],
    modules=['controle_interne', 'analyse', 'cartographie', 'recommandations'],
    liens=['controle-interne-comptable-financier-secteur-public', 'doubles-paiements-detection', 'cour-des-comptes-preparer-controle'],
),
dict(
    slug='tableau-de-bord-ministere-pilotage',
    titre="Tableau de bord d'un ministère : piloter budget et risques",
    description="Exécution budgétaire, performance, risques majeurs, recommandations : construire le tableau de bord de pilotage d'un ministère.",
    h1="Tableau de bord d'un ministère : piloter l'exécution, la performance et les risques",
    chapo="Ministres, secrétaires généraux et responsables de programmes ont besoin d'une vision synthétique et fiable de leur action. Un tableau de bord bien conçu rassemble l'exécution budgétaire, la performance, les risques et le suivi des contrôles.",
    categorie='kri', cible='afrique',
    mots="tableau de bord ministère, pilotage ministère, tableau de bord secrétaire général, tableau de bord performance publique",
    corps="""
## Les blocs du tableau de bord

### 1. Exécution budgétaire

| Indicateur | Niveau |
|---|---|
| taux d'engagement et de paiement | ministère, programme |
| écart au plan d'engagement | programme |
| restes à payer | ministère |
| exécution des investissements (physique et financière) | projet majeur |

### 2. Performance

Les indicateurs clés des programmes : valeur, cible, tendance, avec un commentaire du responsable de programme.

### 3. Risques majeurs

Les cinq à dix risques majeurs du ministère, leur évolution et l'état des plans d'action.

### 4. Contrôles et recommandations

- recommandations de l'inspection, de l'audit interne, de la Cour des comptes et des bailleurs ;
- recommandations en retard, nommées avec leur responsable.

### 5. Ressources

Effectifs, postes vacants critiques, formation.

## Les principes de conception

- une page de synthèse, des pages de détail ;
- les mêmes indicateurs d'un mois à l'autre ;
- des couleurs liées à des seuils explicites ;
- un commentaire pour chaque bloc ;
- des données issues des systèmes, pas ressaisies.

## Les usages

- réunion mensuelle de direction ;
- dialogue de gestion avec les responsables de programmes ;
- préparation des conférences budgétaires ;
- préparation du rapport annuel de performance.

## Les difficultés fréquentes

- données dispersées entre services ;
- consolidation manuelle longue et sujette aux erreurs ;
- indicateurs trop nombreux ;
- tableau de bord produit mais non discuté.

## Construire à partir d'un outil intégré

Lorsque l'exécution budgétaire, les risques, les indicateurs et les recommandations sont suivis dans un même outil, le tableau de bord se produit automatiquement et reste à jour. Le module pilotage d'Egalyx assemble ces informations selon les modules activés pour l'organisation.
""",
    faq=[
        ("Combien d'indicateurs dans le tableau de bord d'un ministre ?", "Une page de synthèse avec une quinzaine d'indicateurs clés est un bon repère ; le détail reste accessible."),
        ("Le tableau de bord doit-il intégrer les risques ?", "Oui : l'exécution et la performance ne suffisent pas, les risques majeurs et leur traitement éclairent les décisions."),
    ],
    modules=['pilotage', 'budget', 'kri', 'cartographie', 'recommandations'],
    liens=['taux-execution-budgetaire-indicateurs', 'audit-performance-programmes-budgetaires', 'logiciel-controle-budgetaire-finances-publiques'],
),
dict(
    slug='comptabilite-matieres-inventaire-etat',
    titre="Comptabilité des matières : inventorier le patrimoine public",
    description="Comptabilité des matières, inventaires, affectations, réformes : suivre et protéger le patrimoine mobilier des administrations publiques.",
    h1="Comptabilité des matières : suivre et protéger le patrimoine public",
    chapo="Véhicules, ordinateurs, mobilier, stocks : le patrimoine mobilier des administrations représente des montants importants et des risques de perte et de détournement. La comptabilité des matières est l'outil qui permet de le suivre.",
    categorie='controle-interne', cible='afrique',
    mots="comptabilité des matières, inventaire patrimoine public, gestion des biens de l'État, directive UEMOA comptabilité matières",
    corps="""
## Le cadre

La directive n° 03/2012/CM/UEMOA portant comptabilité des matières, transposée par les États membres, fixe les principes de la tenue de la comptabilité des matières (biens meubles et stocks) des administrations et organismes publics.

## Les principes

- chaque bien est enregistré à son entrée, avec ses caractéristiques et sa valeur ;
- un responsable (comptable des matières, détenteur) est désigné ;
- chaque mouvement (affectation, transfert, sortie) est documenté ;
- des inventaires périodiques sont réalisés et rapprochés des écritures ;
- les sorties (réforme, perte, vol) sont autorisées et tracées.

## Les risques

| Risque | Exemple |
|---|---|
| perte ou vol | ordinateurs portables non retrouvés |
| utilisation privée | véhicules utilisés hors service |
| doublons d'achat | achat d'équipements déjà en stock |
| réforme irrégulière | biens en bon état réformés puis cédés |
| stocks | péremption, détournement de consommables |

## Les contrôles clés

- enregistrement systématique des acquisitions à la réception ;
- étiquetage des biens (numéro d'inventaire, code-barres) ;
- fiches d'affectation signées par les détenteurs ;
- inventaire physique annuel, avec rapprochement et analyse des écarts ;
- commission de réforme et procès-verbaux ;
- carnets de bord et suivi du carburant pour les véhicules ;
- restitution des biens au départ des agents.

## Les indicateurs

- taux de biens inventoriés et étiquetés ;
- écarts d'inventaire en nombre et en valeur ;
- biens non localisés ;
- consommation de carburant par véhicule.

## L'enjeu de l'inventaire initial

Beaucoup d'administrations n'ont jamais réalisé d'inventaire complet. L'inventaire initial est un projet en soi : recensement, étiquetage, valorisation, enregistrement. Il conditionne la suite.

## Relier patrimoine et risques

Les écarts d'inventaire et les pertes sont des incidents à enregistrer, analyser et traiter. Un outil qui relie contrôles, incidents, plans d'action et recommandations d'audit aide à faire de la comptabilité des matières un dispositif vivant.
""",
    faq=[
        ("Qui tient la comptabilité des matières ?", "Un comptable des matières désigné selon les textes, distinct des détenteurs des biens."),
        ("À quelle fréquence inventorier ?", "Au moins une fois par an, avec des inventaires tournants pour les biens sensibles."),
    ],
    modules=['controle_interne', 'incidents', 'plans', 'audit'],
    liens=['directives-uemoa-finances-publiques-2009', 'controle-interne-etablissements-publics-nationaux', 'inspection-generale-audit-interne-administration'],
),
dict(
    slug='transparence-budgetaire-redevabilite',
    titre="Transparence budgétaire et redevabilité : les exigences",
    description="Code de transparence UEMOA, publication des documents budgétaires, contrôle externe : les exigences de transparence et leur mise en œuvre.",
    h1="Transparence budgétaire et redevabilité : les exigences et leur mise en œuvre",
    chapo="Les citoyens, les parlements et les partenaires attendent une information claire sur l'usage des fonds publics. Les codes de transparence dans la gestion des finances publiques en ont fait des obligations, que les administrations doivent pouvoir respecter avec des données fiables.",
    categorie='gouvernance-rse', cible='afrique',
    mots="transparence budgétaire, redevabilité publique, code de transparence finances publiques, publication documents budgétaires",
    corps="""
## Le cadre

La directive n° 01/2009/CM/UEMOA portant code de transparence dans la gestion des finances publiques, transposée notamment en Côte d'Ivoire par la loi n° 2014-337, fixe des principes : clarté des rôles, publication des informations budgétaires, sincérité des prévisions, intégrité des acteurs, contrôle externe.

## Les informations à publier

- projet de loi de finances et documents annexes ;
- budget citoyen (présentation simplifiée) ;
- rapports d'exécution infra-annuels ;
- loi de règlement et rapports de la Cour des comptes ;
- rapports annuels de performance ;
- informations sur la dette et les engagements.

## Les conditions de la transparence

La transparence n'est utile que si les données sont fiables. Cela suppose :

- une comptabilité budgétaire et générale tenue à jour ;
- des rapprochements entre systèmes ;
- des indicateurs documentés ;
- des contrôles internes sur la production de l'information.

## La redevabilité des gestionnaires

Avec le budget programme, chaque responsable de programme rend compte de l'usage des crédits et des résultats obtenus. Cette redevabilité s'appuie sur des données de performance fiables et sur une analyse des écarts.

## Le rôle du contrôle

- l'audit interne vérifie la fiabilité de l'information produite ;
- la Cour des comptes certifie ou contrôle les comptes et évalue la performance ;
- le parlement exerce le contrôle politique.

## Les bénéfices

- confiance des citoyens et des partenaires ;
- discipline budgétaire ;
- meilleure allocation des ressources ;
- accès facilité aux financements.

## Outiller la production de l'information

Un outil qui relie budget, indicateurs, risques et recommandations aide les administrations à produire une information fiable et cohérente, et à démontrer le suivi des observations des contrôles externes.
""",
    faq=[
        ("Qu'est-ce qu'un budget citoyen ?", "Une présentation simplifiée et accessible du budget, destinée au grand public."),
        ("Quel texte fixe le code de transparence en Côte d'Ivoire ?", "La loi n° 2014-337 du 5 juin 2014, qui transpose la directive de l'UEMOA de 2009."),
    ],
    modules=['budget', 'pilotage', 'kri', 'recommandations'],
    liens=['directives-uemoa-finances-publiques-2009', 'lolf-cote-divoire-budget-programme-controle', 'audit-performance-programmes-budgetaires'],
),
dict(
    slug='logiciel-gestion-risques-collectivites',
    titre="Logiciel de gestion des risques pour collectivités",
    description="Cartographie, contrôle interne, budget, audit, recommandations : ce qu'un logiciel de gestion des risques doit offrir à une collectivité.",
    h1="Logiciel de gestion des risques pour collectivités : les critères de choix",
    chapo="Départements, régions, communes et intercommunalités structurent leur maîtrise des risques sous l'effet des contrôles externes, des exigences de fiabilité des comptes et des attentes des élus. Un outil adapté facilite la démarche.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel gestion des risques collectivité, logiciel contrôle interne collectivité, logiciel audit interne département, maîtrise des risques collectivités",
    corps="""
## Les besoins des collectivités

- une cartographie des risques par direction et pour la collectivité ;
- un référentiel de contrôle interne (finances, commande publique, ressources humaines, subventions, régies) ;
- un suivi des missions d'audit et d'inspection ;
- un registre des recommandations, y compris celles des chambres régionales des comptes en France ou des juridictions financières en Afrique ;
- un suivi des plans d'action ;
- des tableaux de bord pour la direction générale et les élus.

## Les spécificités

- de nombreuses directions et services, avec des niveaux de maturité différents ;
- des satellites (établissements, sociétés d'économie mixte, associations subventionnées) ;
- des exigences de traçabilité et d'archivage ;
- des contraintes de commande publique pour l'acquisition de l'outil lui-même.

## Les critères de choix

| Critère | Question |
|---|---|
| simplicité | un agent non spécialiste peut-il mettre à jour ses actions ? |
| organisation | la structure par directions et services est-elle respectée ? |
| droits | chaque direction voit-elle ses éléments, la direction générale l'ensemble ? |
| liens | risques, contrôles, audits et recommandations sont-ils reliés ? |
| tableaux de bord | sont-ils produits automatiquement ? |
| sécurité | hébergement, double authentification, sauvegardes |
| accompagnement | paramétrage, formation, support en français |

## Les questions à poser en démonstration

1. Montrez-moi le parcours d'un chef de service qui met à jour une recommandation.
2. Comment la cartographie consolidée est-elle produite ?
3. Comment sont suivies les observations de la juridiction financière ?
4. Comment l'outil gère-t-il les satellites ?

## Egalyx pour les collectivités

Egalyx est utilisé par des acteurs publics en France et en Côte d'Ivoire. Ses modules (cartographie, contrôle interne, audit, recommandations, plans d'action, budget, pilotage) sont activés selon les besoins de chaque collectivité. Une démonstration permet de vérifier l'adéquation à votre organisation.
""",
    faq=[
        ("Une collectivité peut-elle acheter un logiciel en ligne ?", "Oui, dans le respect des règles de la commande publique et de ses exigences de sécurité et d'hébergement."),
        ("Les élus peuvent-ils avoir accès au tableau de bord ?", "Oui, avec des droits de consultation adaptés, selon l'organisation choisie par la collectivité."),
    ],
    modules=['cartographie', 'controle_interne', 'audit', 'recommandations', 'budget', 'pilotage'],
    liens=['controle-interne-collectivites-france', 'collectivites-territoriales-afrique-risques', 'demo-logiciel-grc-questions-a-poser'],
),
dict(
    slug='logiciel-audit-interne-banque',
    titre="Logiciel d'audit interne pour banque : critères de choix",
    description="Plan fondé sur les risques, missions, recommandations du superviseur, reporting : les critères pour choisir un logiciel d'audit interne bancaire.",
    h1="Logiciel d'audit interne pour banque : les critères de choix",
    chapo="L'audit interne d'une banque répond à des exigences réglementaires précises et rend compte au conseil et au superviseur. Son outil doit couvrir l'ensemble du cycle d'audit et s'intégrer au dispositif de contrôle de la banque.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel audit interne banque, outil audit bancaire, logiciel contrôle périodique banque, audit interne établissement de crédit",
    corps="""
## Les exigences propres aux banques

- un contrôle périodique indépendant, couvrant toutes les activités sur un cycle défini ;
- un plan d'audit fondé sur les risques, approuvé par le conseil ou son comité ;
- un suivi des recommandations de l'audit, des commissaires aux comptes et du superviseur ;
- un reporting régulier aux organes et au superviseur (dans l'UMOA, rapport annuel sur le contrôle interne) ;
- une documentation complète des missions.

## Les fonctionnalités indispensables

| Fonctionnalité | Pourquoi |
|---|---|
| univers d'audit et plan pluriannuel | couverture de toutes les activités sur le cycle |
| lien avec la cartographie des risques | priorisation objective |
| gestion des missions | lettres, programmes, feuilles de travail, revue |
| bibliothèque de programmes | crédit, opérations, monétique, LBC/FT, SI |
| analyse de données | tests sur toute la population |
| recommandations multi-origines | audit, CAC, Commission bancaire, inspection du groupe |
| reporting | comité d'audit, rapport annuel |
| multi-entités | filiales et succursales |
| sécurité | droits fins, double authentification, traçabilité |

## Les questions à poser en démonstration

1. Comment le plan d'audit s'appuie-t-il sur la cartographie des risques ?
2. Comment sont suivies les recommandations du superviseur ?
3. Comment produit-on les éléments du rapport annuel sur le contrôle interne ?
4. Comment l'audit interne du groupe consolide-t-il les filiales ?
5. Quelles options d'hébergement sont proposées (en ligne, sur site) ?

## L'intégration avec les autres fonctions

L'audit interne d'une banque s'appuie sur les travaux du contrôle permanent, de la gestion des risques et de la conformité. Un outil qui partage le référentiel de risques et de contrôles entre ces fonctions évite les doublons et donne au conseil une vision cohérente.

## Egalyx pour les banques

Egalyx couvre l'audit interne, la cartographie, le contrôle permanent, les incidents, les KRI, la conformité LCB-FT et les recommandations, avec une gestion multi-entités ; l'offre est en ligne, et une installation sur site s'étudie sur demande.
""",
    faq=[
        ("Un logiciel d'audit peut-il produire le rapport annuel au superviseur ?", "Il fournit les données (missions, constats, recommandations, couverture) ; la rédaction finale reste à la banque."),
        ("L'installation sur site est-elle possible ?", "Selon les éditeurs ; chez Egalyx, une installation sur site s'étudie sur demande, en complément de l'offre en ligne."),
    ],
    modules=['audit', 'cartographie', 'recommandations', 'analyse', 'multi', 'lcbft'],
    liens=['gestion-risques-banques-afrique-ouest', 'rapport-annuel-controle-interne-banque-umoa', 'logiciel-audit-interne-ia', 'logiciel-grc-cloud-ou-installation-locale'],
),
dict(
    slug='logiciel-plan-continuite-activite',
    titre="Logiciel de plan de continuité d'activité : bien choisir",
    description="BIA, activités critiques, ressources, scénarios, plans, tests, actions : ce qu'un logiciel de PCA doit offrir et comment le relier à la gestion des risques.",
    h1="Logiciel de plan de continuité d'activité : les critères de choix",
    chapo="Un plan de continuité tenu dans des documents isolés vieillit vite et se révèle inutilisable le jour où il faut l'activer. Un logiciel de PCA maintient les informations à jour et relie la continuité au reste du dispositif de risques.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel PCA, logiciel plan de continuité d'activité, outil BIA, logiciel continuité d'activité",
    corps="""
## Les besoins

- réaliser et mettre à jour le BIA (activités critiques, DMIA, PDMA) ;
- recenser les ressources nécessaires (personnes, systèmes, locaux, fournisseurs) ;
- formaliser les stratégies et les plans de continuité ;
- planifier et documenter les tests et exercices ;
- suivre les actions d'amélioration ;
- rendre compte à la direction et, le cas échéant, au superviseur.

## Les fonctionnalités à vérifier

| Fonctionnalité | Ce qu'il faut vérifier |
|---|---|
| BIA | questionnaire structuré, échelles d'impact, calcul des DMIA |
| activités et ressources | dépendances entre activités, applications, fournisseurs |
| plans | modèles, versions, responsables |
| tests | planification, résultats, écarts constatés |
| actions | plans d'action suivis jusqu'à la clôture |
| liens | avec la cartographie des risques et les incidents |
| accessibilité | consultation possible en situation de crise |

## La question de l'accès en crise

Un PCA doit être accessible quand les systèmes habituels sont indisponibles. Il faut donc prévoir un accès depuis l'extérieur, des exports à jour et des fiches réflexes disponibles hors ligne.

## Les questions à poser en démonstration

1. Comment se déroule un BIA dans l'outil ?
2. Comment les dépendances aux applications et aux fournisseurs sont-elles représentées ?
3. Comment un exercice est-il documenté, et ses écarts suivis ?
4. Comment le PCA est-il relié aux risques de continuité de la cartographie ?

## Les cadres qui l'exigent

DORA pour les entités financières européennes, les réglementations bancaires de l'UMOA et de la CEMAC, ISO 22301 pour les organisations certifiées : tous attendent un dispositif de continuité documenté et testé.

## Egalyx

Le module PCA d'Egalyx intègre le BIA, les activités critiques, les plans, les tests et les actions, en lien avec la cartographie des risques et les incidents. Il est activé selon les besoins de chaque client.
""",
    faq=[
        ("Un logiciel de PCA est-il utile pour une PME ?", "Pour une PME, un plan simple peut suffire ; l'outil devient utile quand les activités, les sites et les dépendances se multiplient."),
        ("Le PCA doit-il être relié à la cartographie des risques ?", "Oui : les risques de continuité y figurent, et le PCA est la principale mesure de leur traitement."),
    ],
    modules=['pca', 'cartographie', 'incidents', 'plans'],
    liens=['plan-continuite-activite-pca', 'bia-analyse-impact-activite', 'demo-logiciel-grc-questions-a-poser'],
),
dict(
    slug='logiciel-cartographie-processus',
    titre="Logiciel de cartographie des processus : critères de choix",
    description="Processus, procédures, risques et contrôles reliés, propriétaires, versions : choisir un logiciel de cartographie des processus.",
    h1="Logiciel de cartographie des processus : les critères pour le contrôle interne",
    chapo="Cartographier les processus est souvent la première étape d'une démarche de contrôle interne. Le logiciel doit permettre non seulement de décrire les processus, mais de les relier aux risques, aux contrôles et aux procédures.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel cartographie des processus, outil cartographie processus, référentiel de processus logiciel, logiciel procédures",
    corps="""
## Deux familles d'outils

- **les outils de modélisation** : dessin détaillé des flux, normes de notation, simulation ; adaptés aux projets d'organisation ;
- **les outils de gestion des risques et du contrôle interne** : référentiel de processus relié aux risques, contrôles, procédures, audits ; adaptés au pilotage du dispositif.

Pour le contrôle interne, l'essentiel n'est pas la finesse du dessin, mais les liens.

## Les fonctionnalités à vérifier

| Fonctionnalité | Ce qu'il faut vérifier |
|---|---|
| hiérarchie | macro-processus, processus, sous-processus, étapes |
| propriétaires | un responsable par processus |
| procédures | documents rattachés, versions, validation |
| risques | rattachement aux étapes |
| contrôles | rattachement aux risques et aux étapes |
| audits | missions rattachées aux processus |
| organisation | entités et directions concernées |
| historique | versions et modifications |

## Les questions à poser en démonstration

1. Comment je rattache un risque à une étape d'un processus ?
2. Si je modifie un processus, comment vois-je les risques et contrôles à revoir ?
3. Comment sont gérées les versions des procédures ?
4. Comment l'univers d'audit s'appuie-t-il sur les processus ?

## Les pièges

- un outil de dessin sans lien avec les risques, qui produit de beaux schémas vite obsolètes ;
- une cartographie trop détaillée, impossible à maintenir ;
- l'absence de propriétaires, qui fige le référentiel.

## Egalyx

Le module processus d'Egalyx gère le référentiel de processus, les procédures et leurs liens avec la cartographie des risques, les contrôles et l'audit interne. Il est activé selon les besoins de chaque client.
""",
    faq=[
        ("Faut-il un outil de modélisation BPMN pour le contrôle interne ?", "Pas nécessairement : un référentiel de processus relié aux risques et contrôles suffit souvent ; la modélisation détaillée relève d'autres besoins."),
        ("Combien de niveaux de processus prévoir ?", "Trois niveaux (macro-processus, processus, sous-processus) suffisent dans la plupart des organisations."),
    ],
    modules=['processus', 'cartographie', 'controle_interne', 'audit'],
    liens=['cartographie-processus-sipoc', 'logigramme-procedure-rediger', 'manuel-procedures-entreprise'],
),
dict(
    slug='logiciel-e-learning-conformite',
    titre="Logiciel e-learning conformité : former et prouver",
    description="Modules, quiz, affectation, relances, attestations, tableaux de bord : choisir une plateforme d'e-learning pour les formations de conformité.",
    h1="Plateforme e-learning pour la conformité : former, vérifier et prouver",
    chapo="Les formations de conformité doivent toucher tout le personnel concerné, vérifier la compréhension et laisser une preuve. Une plateforme d'e-learning adaptée répond à ces trois exigences sans mobiliser une équipe de formation importante.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel e-learning conformité, plateforme formation conformité, LMS compliance, formation LBC/FT en ligne",
    corps="""
## Les besoins

- créer ou importer des modules courts et adaptés aux métiers ;
- vérifier la compréhension par des quiz ;
- affecter les formations aux bonnes populations ;
- relancer automatiquement ;
- produire des attestations et des preuves de suivi ;
- suivre les taux de réalisation et de réussite.

## Les fonctionnalités à vérifier

| Fonctionnalité | Ce qu'il faut vérifier |
|---|---|
| création de contenu | simplicité, formats acceptés, mise à jour |
| quiz | banque de questions, seuil de réussite, tentatives |
| affectation | par service, fonction, entité, nouveaux arrivants |
| relances | automatiques, escalade au manager |
| preuves | attestations, historique conservé |
| tableaux de bord | par formation, service, entité |
| lien avec les risques | formation rattachée aux risques qu'elle réduit |
| accès | depuis un navigateur, sur ordinateur et téléphone |

## Les questions à poser en démonstration

1. Combien de temps pour créer un module avec un quiz ?
2. Comment affecter une formation à tous les nouveaux arrivants ?
3. Comment voir les retardataires d'un service ?
4. Quelle preuve puis-je présenter à un superviseur ou un auditeur ?

## Les pièges

- une plateforme générique sans lien avec le dispositif de conformité ;
- des modules longs et théoriques, peu suivis ;
- l'absence de quiz, qui empêche de mesurer la compréhension ;
- des preuves difficiles à extraire.

## Egalyx

Le module e-learning d'Egalyx permet de créer des formations et des quiz, de les affecter, de suivre la progression et les résultats, et de rattacher les formations au dispositif de risques et de conformité. Il est activé selon les besoins de chaque client.
""",
    faq=[
        ("Peut-on importer des contenus existants ?", "C'est un point à vérifier avec chaque éditeur ; la plupart acceptent des documents et vidéos."),
        ("Les preuves de formation sont-elles reconnues par les superviseurs ?", "Les superviseurs attendent des preuves de suivi et de compréhension ; un historique daté avec les résultats des quiz y répond."),
    ],
    modules=['elearning', 'conformite', 'lcbft', 'pilotage'],
    liens=['formation-conformite-e-learning-obligatoire', 'culture-du-risque-sensibilisation', 'demo-logiciel-grc-questions-a-poser'],
),
dict(
    slug='logiciel-controle-budgetaire-finances-publiques',
    titre="Logiciel de contrôle budgétaire pour les finances publiques",
    description="Exécution, anomalies, risques budgétaires, audit, recommandations, tableaux de bord : un outil de contrôle et de pilotage pour l'administration.",
    h1="Logiciel de contrôle et de pilotage budgétaire pour les administrations",
    chapo="Les systèmes intégrés de gestion budgétaire exécutent la dépense ; ils ne suffisent pas toujours à la contrôler et à la piloter. Un outil complémentaire permet d'analyser les données, de suivre les risques et de rendre compte.",
    categorie='choisir-un-logiciel', cible='afrique',
    mots="logiciel contrôle budgétaire, outil pilotage budgétaire ministère, logiciel finances publiques Afrique, contrôle de la dépense publique logiciel",
    corps="""
## Le besoin

Les ministères, établissements publics et collectivités disposent de systèmes d'exécution budgétaire. Les responsables de programmes, les contrôleurs, les inspections et les audits internes ont besoin en plus :

- d'analyser les données d'exécution pour détecter les anomalies ;
- de suivre les risques budgétaires et leurs plans d'action ;
- de mener et documenter leurs missions ;
- de suivre les recommandations de toutes origines ;
- de disposer de tableaux de bord synthétiques.

## Les fonctionnalités utiles

| Fonctionnalité | Usage |
|---|---|
| import des données d'exécution | extractions du système budgétaire |
| suivi par programme, action, nature | pilotage du responsable de programme |
| tests d'anomalies | dépassements, fractionnement, doublons, délais |
| cartographie des risques budgétaires | contrôle interne budgétaire |
| missions d'audit et d'inspection | programmes, feuilles de travail, rapports |
| recommandations | Cour des comptes, inspections, bailleurs |
| tableaux de bord | ministre, secrétaire général, responsables de programmes |

## La complémentarité avec le système budgétaire

L'outil de contrôle ne remplace pas le système d'exécution : il s'alimente de ses données, sans interférer avec la chaîne de la dépense. Cette séparation est saine : elle préserve l'indépendance du contrôle.

## Les questions à poser en démonstration

1. Comment les données d'exécution sont-elles importées, et à quelle fréquence ?
2. Quels tests d'anomalies sont disponibles, et peut-on les programmer ?
3. Comment le responsable de programme voit-il son exécution et ses risques ?
4. Comment les recommandations de la Cour des comptes sont-elles suivies ?

## Egalyx pour le secteur public

Egalyx propose un module budget, l'analyse de données avec analyses programmées, la cartographie, l'audit, les recommandations et le pilotage, activés selon les besoins de chaque administration. Il est utilisé par des acteurs publics en Côte d'Ivoire et en France, avec un représentant à Abidjan.
""",
    faq=[
        ("L'outil se connecte-t-il au système budgétaire national ?", "L'import d'extractions régulières est la solution la plus simple et la plus courante ; une connexion directe dépend du système et des autorisations."),
        ("Qui peut utiliser un tel outil ?", "Responsables de programmes, directions financières, contrôleurs, inspections générales, audits internes, selon les droits attribués."),
    ],
    modules=['budget', 'analyse', 'cartographie', 'audit', 'recommandations', 'pilotage'],
    liens=['controle-execution-budgetaire-tests-anomalies', 'controle-interne-budgetaire-ministere', 'tableau-de-bord-ministere-pilotage', 'logiciel-grc-secteur-public-afrique'],
),
dict(
    slug='logiciel-lcb-ft-conformite',
    titre="Logiciel LCB-FT : critères pour choisir son outil",
    description="Classification des risques, KYC, criblage, alertes, déclarations, formation : ce qu'un outil LCB-FT doit offrir aux assujettis.",
    h1="Logiciel LCB-FT : les critères pour choisir son outil de lutte contre le blanchiment",
    chapo="Les obligations de lutte contre le blanchiment et le financement du terrorisme se sont renforcées, en Afrique de l'Ouest avec les nouvelles lois uniformes et en Europe avec le paquet législatif européen. Les assujettis doivent démontrer une approche par les risques documentée.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel LCB-FT, outil anti-blanchiment, logiciel LBC/FT Afrique, logiciel KYC criblage, conformité anti-blanchiment logiciel",
    corps="""
## Les besoins des assujettis

- une classification des risques de blanchiment (clients, produits, canaux, zones) ;
- l'identification et la connaissance des clients (KYC) ;
- le criblage contre les listes de sanctions et de personnes politiquement exposées ;
- la surveillance des opérations et le traitement des alertes ;
- la déclaration des opérations suspectes à la cellule de renseignement financier ;
- la formation du personnel ;
- le contrôle et l'audit du dispositif.

## Deux familles d'outils

- **les outils transactionnels** : surveillance automatisée des opérations en temps réel, connectés au système central ; indispensables pour les grands volumes ;
- **les outils de pilotage du dispositif** : classification des risques, procédures, contrôles, formation, suivi des alertes et des déclarations, reporting à la direction et au superviseur.

Beaucoup d'assujettis ont besoin des deux ; les plus petits commencent souvent par le second.

## Les fonctionnalités à vérifier

| Fonctionnalité | Ce qu'il faut vérifier |
|---|---|
| classification des risques | critères paramétrables, notation des clients |
| KYC | dossiers, pièces, revues périodiques selon le risque |
| criblage | listes utilisées, gestion des homonymies |
| alertes | circuit de traitement, délais, justification des décisions |
| déclarations | suivi confidentiel, accès restreint |
| formation | modules, quiz, preuves |
| contrôle | plan de contrôle LCB-FT, résultats |
| reporting | indicateurs pour la direction et le superviseur |

## Les questions à poser en démonstration

1. Comment est calculée la classification de risque d'un client ?
2. Comment une alerte est-elle traitée et documentée ?
3. Comment la confidentialité des déclarations est-elle garantie ?
4. Quels indicateurs sont disponibles pour le rapport au conseil ?

## Egalyx

Le module LCB-FT d'Egalyx couvre le pilotage du dispositif : classification des risques, procédures, contrôles, suivi des dossiers et des alertes, formation via le module e-learning, et reporting. Il s'intègre aux modules de conformité et de cartographie, et est activé selon les besoins de chaque client.
""",
    faq=[
        ("Un SFD a-t-il besoin d'un logiciel LCB-FT ?", "Il doit respecter les obligations LBC/FT ; un outil adapté à sa taille facilite la classification des risques, le suivi des dossiers et la preuve de diligence."),
        ("Le criblage doit-il être automatisé ?", "Pour des volumes importants, oui ; pour de petits volumes, un criblage outillé mais semi-manuel peut suffire, à condition d'être documenté."),
    ],
    modules=['lcbft', 'conformite', 'elearning', 'controle_interne', 'pilotage'],
    liens=['approche-par-les-risques-lbc-ft', 'criblage-listes-sanctions-tiers', 'declaration-soupcon-centif-procedure-interne', 'lbc-ft-cote-divoire-ordonnance-2023-875'],
),
]
