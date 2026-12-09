"""Lot 1 — choisir et acheter un logiciel GRC (intention d'achat forte)."""

ARTICLES = [
dict(
    slug='logiciel-grc-cote-divoire',
    titre="Logiciel GRC en Côte d'Ivoire : le guide pour bien choisir",
    description="Banques, assurances, entreprises publiques et privées : les critères pour choisir un logiciel de gouvernance, risques et conformité adapté à la Côte d'Ivoire.",
    h1="Logiciel GRC en Côte d'Ivoire : comment choisir un outil vraiment adapté",
    chapo="Gouvernance, gestion des risques et conformité (GRC) : les organisations ivoiriennes doivent répondre à des exigences locales précises. Voici les critères qui comptent avant de signer.",
    categorie='choisir-un-logiciel', cible='ci',
    mots="logiciel GRC Côte d'Ivoire, logiciel gestion des risques Abidjan, logiciel conformité Côte d'Ivoire, logiciel audit interne Abidjan",
    corps="""
## Pourquoi la question se pose maintenant en Côte d'Ivoire

Les exigences de contrôle se sont multipliées en quelques années. Les banques et compagnies financières appliquent les circulaires de 2017 de la Commission bancaire de l'UMOA sur la gouvernance, le contrôle interne, la gestion des risques et la conformité. Les compagnies d'assurance relèvent de l'article 331-15 du Code CIMA, réécrit en décembre 2024. Toutes les entités assujetties doivent appliquer l'ordonnance n° 2023-875 du 23 novembre 2023 relative à la lutte contre le blanchiment de capitaux, le financement du terrorisme et de la prolifération. Et toute organisation qui traite des données personnelles relève de la loi n° 2013-450 et de l'ARTCI.

Dans le secteur public, la loi organique n° 2014-336 relative aux lois de finances a installé le budget-programme : chaque responsable de programme doit rendre compte de résultats, ce qui suppose un contrôle interne et un suivi des risques documentés.

Face à cela, beaucoup d'équipes travaillent encore avec des classeurs Excel, des documents Word et des courriels. Cela tient tant que l'équipe est petite et que personne ne demande de preuves. Dès qu'un superviseur, un commissaire aux comptes ou un bailleur demande « montrez-moi », le tableur montre ses limites.

## Les 7 critères qui font la différence

### 1. Le périmètre fonctionnel réellement couvert

Un logiciel GRC utile relie au minimum la cartographie des risques, les contrôles, les incidents, les plans d'action et l'audit interne. Si ces briques sont dans des outils séparés, vous recopierez les mêmes informations à la main, et c'est précisément ce que vous voulez éviter.

### 2. L'adaptation au contexte ivoirien

Vérifiez que l'outil gère le franc CFA, le plan SYSCOHADA pour les tests comptables, les jours fériés ivoiriens, et qu'il ne vous impose pas des notions purement européennes. Demandez à voir comment il traite un exemple local : un contrôle sur les comptes d'attente, une vérification de dépôts fractionnés, un suivi d'arriérés de paiement.

### 3. La langue et la prise en main

Les utilisateurs métiers (directeurs régionaux, chefs d'agence, responsables de processus) doivent pouvoir déclarer un incident ou répondre à une autoévaluation sans formation lourde. Un outil entièrement en français, simple à l'écran, fait la différence sur le taux d'utilisation réel.

### 4. Le cloisonnement des accès

Un groupe avec plusieurs filiales, ou une administration avec des directions régionales, doit pouvoir donner à chacun l'accès à son seul périmètre. Testez-le pendant la démonstration : connectez-vous avec un profil de direction régionale et vérifiez ce qu'il voit.

### 5. Les preuves et la traçabilité

Chaque contrôle doit garder sa preuve, chaque modification sa trace (qui, quand, quoi). C'est ce que demandent les superviseurs et les auditeurs externes.

### 6. Le mode d'accès

Une application web évite les installations sur chaque poste et fonctionne sur une connexion modeste. Vérifiez les performances sur mobile si vos équipes sont sur le terrain.

### 7. L'accompagnement local

Un interlocuteur joignable aux heures d'Abidjan, qui comprend vos textes, vaut mieux qu'un support lointain. Demandez qui fera le paramétrage initial et la formation.

## Les erreurs fréquentes à éviter

- choisir sur une liste de fonctions sans tester ses propres cas ;
- acheter un outil anglophone « qu'on traduira plus tard » ;
- sous-estimer la reprise de l'existant (cartographie Excel, recommandations en cours) ;
- ne pas impliquer les futurs utilisateurs métiers dans la démonstration ;
- oublier de prévoir qui administrera l'outil au quotidien.

## Comment organiser votre sélection

1. Listez vos obligations (circulaires, Code CIMA, LBC-FT, données personnelles, LOLF) et vos livrables (rapport annuel de contrôle interne, rapport au comité d'audit).
2. Rédigez un cahier des charges court : cinq à dix cas concrets que l'outil doit traiter.
3. Demandez une démonstration sur ces cas, pas une présentation générale.
4. Faites tester l'outil par deux ou trois utilisateurs métiers pendant quelques jours.
5. Comparez le coût total sur trois ans : abonnement, paramétrage, formation, temps interne.

## Le bon moment pour se lancer

Le meilleur moment est en général avant la prochaine échéance : rapport annuel de contrôle interne, mission de la Commission bancaire ou de la CRCA, audit des comptes, revue d'un bailleur. Un déploiement progressif (cartographie et plans d'action d'abord, audit et contrôles ensuite) donne des résultats visibles dès les premières semaines.
""",
    faq=[
        ("Un logiciel GRC est-il réservé aux banques ?", "Non. Les banques en ont un besoin réglementaire fort, mais les assurances, les entreprises publiques, les industriels, les ONG et les administrations l'utilisent pour piloter leurs risques, leurs contrôles et leurs audits."),
        ("Peut-on reprendre une cartographie des risques existante sous Excel ?", "Oui. La reprise de l'existant est une étape normale du déploiement : risques, cotations et plans d'action sont importés puis complétés dans l'outil."),
        ("Faut-il installer le logiciel sur nos serveurs ?", "Pas nécessairement : Egalyx est une application web accessible depuis un navigateur. Les besoins particuliers d'hébergement se discutent au cas par cas."),
    ],
    modules=['cartographie', 'controle_interne', 'audit', 'incidents', 'plans', 'lcbft', 'multi'],
    liens=['cote-divoire', 'cahier-des-charges-logiciel-grc', 'grc-excel-ou-logiciel-quand-changer', 'logiciel-grc-afrique-francophone'],
),
dict(
    slug='logiciel-grc-afrique-francophone',
    titre="Logiciel GRC pour l'Afrique francophone : les critères clés",
    description="UMOA, CEMAC, CIMA, OHADA : ce qu'un logiciel de gouvernance, risques et conformité doit savoir faire pour les organisations d'Afrique francophone.",
    h1="Logiciel GRC pour l'Afrique francophone : ce qu'il doit vraiment savoir faire",
    chapo="Les outils GRC du marché sont souvent pensés pour l'Europe ou l'Amérique du Nord. En Afrique francophone, le cadre réglementaire, la monnaie, la langue et les conditions d'usage sont différents. Voici comment faire le tri.",
    categorie='choisir-un-logiciel', cible='afrique',
    mots="logiciel GRC Afrique, logiciel gestion des risques Afrique francophone, logiciel conformité UEMOA CEMAC, logiciel audit interne Afrique",
    corps="""
## Un cadre réglementaire régional qui structure les besoins

En Afrique de l'Ouest, les établissements de crédit de l'UMOA appliquent depuis 2018 les circulaires n° 01 à 05-2017/CB/C de la Commission bancaire (gouvernance, dirigeants, contrôle interne, gestion des risques, conformité). En Afrique centrale, le règlement COBAC R-2016/04 encadre le contrôle interne des établissements de crédit et des holdings financières. Dans les quatorze États de la CIMA, le Code des assurances impose un dispositif permanent de contrôle interne et un rapport annuel approuvé par le conseil d'administration.

S'y ajoutent l'OHADA pour le droit des sociétés et la comptabilité (SYSCOHADA révisé), les lois nationales de lutte contre le blanchiment issues des textes communautaires, et les lois de protection des données personnelles adoptées pays par pays.

Un bon logiciel GRC ne « contient » pas ces textes à votre place : il vous donne une structure pour démontrer que vous les respectez — risques identifiés, contrôles réalisés, preuves conservées, actions suivies.

## Ce qui distingue un outil adapté

### La monnaie et la comptabilité

Montants en franc CFA (XOF ou XAF) ou dans votre monnaie, tests comptables fondés sur le plan SYSCOHADA : écritures sur comptes d'attente, écritures manuelles de fin de période, mouvements sur comptes sensibles.

### Le multi-pays et le multi-entités

Beaucoup de groupes africains opèrent dans plusieurs pays. L'outil doit gérer pays, filiales, pôles et directions dans un même espace, avec des droits d'accès cloisonnés et une consolidation pour la direction du groupe.

### La sobriété technique

Connexions variables, postes anciens, usage mobile : une application web légère, sans installation, qui reste utilisable avec un débit modeste, évite bien des déceptions.

### Le français partout

Écrans, rapports, modèles de documents, aide en ligne : tout doit être en français, y compris les libellés que verront le conseil d'administration et le comité d'audit.

### Le coût adapté

Les budgets ne sont pas ceux des grands groupes européens. Privilégiez un abonnement proportionné à votre taille, sans frais de licence initiaux massifs.

## Les cas d'usage les plus fréquents

| Organisation | Besoin principal | Briques utiles |
|---|---|---|
| Banque, établissement financier | circulaires CB-UMOA ou COBAC, rapport annuel de contrôle interne | contrôle interne, risques, conformité, LCB-FT |
| Microfinance (SFD) | maîtrise du risque de crédit et de fraude en agence | contrôles de 1er et 2e niveau, incidents, KRI |
| Assurance | article 331-15 du Code CIMA, rapport au conseil | contrôle interne, risques, audit |
| Entreprise publique | redevabilité envers l'État, comité d'audit | audit interne, recommandations, tableau de bord |
| Administration, ministère | budget-programme, contrôle de l'exécution | contrôle budgétaire, audit, plans d'action |
| ONG, projet sur financement | exigences des bailleurs | audit, contrôles, suivi des recommandations |

## Comment évaluer un éditeur

1. Demandez une démonstration sur vos propres données, avec vos libellés.
2. Vérifiez la présence d'un interlocuteur dans votre fuseau horaire.
3. Interrogez l'éditeur sur l'hébergement des données et la sauvegarde.
4. Faites préciser le périmètre exact de l'abonnement : modules, nombre d'utilisateurs, formation.
5. Prévoyez un démarrage progressif plutôt qu'un projet de dix-huit mois.

## Ce qu'il faut préparer en interne

Un sponsor à la direction générale, un administrateur fonctionnel (souvent le responsable du contrôle interne ou des risques), et une liste de livrables attendus à six mois. Avec ces trois éléments, un déploiement se mesure en semaines.
""",
    faq=[
        ("Un même logiciel peut-il servir à une filiale au Sénégal et une autre au Cameroun ?", "Oui, si l'outil gère le multi-entités : chaque filiale travaille sur son périmètre, avec ses références (UMOA ou CEMAC), et le groupe consolide."),
        ("Les textes réglementaires sont-ils intégrés dans l'outil ?", "Un logiciel GRC structure votre dispositif (risques, contrôles, preuves, actions) ; vous y rattachez les exigences de vos textes. Egalyx propose une veille réglementaire pour suivre leurs évolutions."),
    ],
    modules=['cartographie', 'controle_interne', 'conformite', 'lcbft', 'audit', 'multi'],
    liens=['logiciel-grc-cote-divoire', 'conformite-ohada-logiciel', 'circulaire-03-2017-cb-c-controle-interne-banques-umoa', 'reglement-cobac-r-2016-04-controle-interne'],
),
dict(
    slug='logiciel-grc-pme-eti-france',
    titre="Logiciel GRC pour PME et ETI en France : par où commencer",
    description="PME et ETI : démarrer avec un logiciel de gestion des risques, de contrôle interne et de conformité sans projet lourd ni budget de grand groupe.",
    h1="Logiciel GRC pour PME et ETI : démarrer simplement, sans projet lourd",
    chapo="Sapin II, dispositif d'alerte, RGPD, exigences des banques et des assureurs : les PME et ETI françaises ont désormais besoin d'un dispositif de maîtrise des risques documenté. Un logiciel GRC bien choisi le rend tenable avec une petite équipe.",
    categorie='choisir-un-logiciel', cible='france',
    mots="logiciel GRC PME, logiciel gestion des risques ETI, logiciel contrôle interne PME France, logiciel conformité PME",
    corps="""
## Pourquoi les PME et ETI s'équipent aujourd'hui

Pendant longtemps, les logiciels de gouvernance, risques et conformité étaient réservés aux grands groupes et aux banques. Trois évolutions ont changé la donne pour les entreprises de taille intermédiaire :

- **la conformité s'est étendue** : programme anticorruption pour les entreprises entrant dans le champ de la loi Sapin II (au moins 500 salariés et 100 millions d'euros de chiffre d'affaires), dispositif d'alerte interne obligatoire dès 50 salariés (loi Sapin II, procédure refondue par la loi Waserman de 2022), registre des traitements RGPD pour tous ;
- **les partenaires demandent des preuves** : banques, assureurs, grands clients et fonds d'investissement envoient des questionnaires sur la gestion des risques, la cybersécurité et l'éthique ;
- **les outils sont devenus accessibles** : abonnements en ligne, sans infrastructure à installer, à un coût proportionné.

## Ce qu'une PME doit couvrir en priorité

### Une cartographie des risques vivante

Pas un document annuel rangé dans un tiroir : une liste de risques cotés, avec leurs responsables, mise à jour quand un incident survient ou qu'une action se termine.

### Les contrôles clés et leurs preuves

Quelques dizaines de contrôles bien choisis (achats, paiements, paie, accès informatiques, stocks) valent mieux que des centaines jamais réalisés. L'important est de pouvoir montrer qu'ils ont été faits.

### Les plans d'action suivis

Chaque faiblesse identifiée doit devenir une action avec un responsable et une échéance, suivie jusqu'à sa clôture.

### Le dispositif d'alerte

Canal de signalement confidentiel, accusé de réception, délais de traitement : la loi Waserman du 21 mars 2022 et son décret d'application du 3 octobre 2022 fixent des exigences précises.

## Les pièges à éviter

- acheter une solution de grand groupe, trop complexe, que personne n'utilisera ;
- confondre logiciel GRC et outil de gestion documentaire ;
- lancer un projet de douze mois avant le moindre résultat visible ;
- oublier les utilisateurs opérationnels, qui doivent pouvoir déclarer un incident en deux minutes.

## Une trajectoire réaliste en trois étapes

| Étape | Durée indicative | Résultat |
|---|---|---|
| 1. Socle | 2 à 4 semaines | cartographie des risques reprise, plans d'action en cours suivis |
| 2. Maîtrise | 1 à 2 mois | contrôles clés documentés, incidents déclarés, premiers indicateurs |
| 3. Assurance | ensuite | missions d'audit, rapport au comité ou au conseil, conformité Sapin II et alerte |

## Comment justifier l'investissement

Le gain ne se mesure pas seulement en temps de consolidation économisé. Il se mesure aussi en réponses plus rapides aux questionnaires des clients et des banques, en incidents mieux compris, en préparation plus sereine des contrôles (commissaire aux comptes, Agence française anticorruption, URSSAF, CNIL) et en décisions de direction fondées sur une vision claire des risques.

## Ce qu'il faut demander lors d'une démonstration

1. Montrez-moi comment un responsable de site déclare un incident.
2. Montrez-moi comment une faiblesse de contrôle devient un plan d'action.
3. Montrez-moi le tableau de bord que je présenterai au comité de direction.
4. Combien de temps pour reprendre ma cartographie Excel ?
5. Qui me forme, et en combien de temps ?
""",
    faq=[
        ("Une PME de 80 salariés a-t-elle besoin d'un logiciel GRC ?", "Pas obligatoirement, mais dès qu'il faut un dispositif d'alerte (50 salariés et plus), une cartographie des risques à jour et des réponses aux questionnaires des partenaires, un outil commun fait gagner du temps et évite les oublis."),
        ("Combien de temps faut-il pour démarrer ?", "Quelques semaines pour un premier périmètre : reprise de la cartographie, des actions en cours et des contrôles clés."),
    ],
    modules=['cartographie', 'controle_interne', 'incidents', 'plans', 'alerte', 'rgpd', 'pilotage'],
    liens=['controle-interne-logiciel-pme', 'dispositif-alerte-interne-entreprise-50-salaries', 'sapin-2-cartographie-risques-corruption', 'grc-excel-ou-logiciel-quand-changer'],
),
dict(
    slug='cahier-des-charges-logiciel-grc',
    titre="Cahier des charges d'un logiciel GRC : modèle et conseils",
    description="Rédiger le cahier des charges d'un logiciel de gestion des risques et d'audit : structure, exigences, cas de test et grille de notation.",
    h1="Cahier des charges d'un logiciel GRC : la structure qui permet de bien choisir",
    chapo="Un bon cahier des charges ne liste pas cent fonctions : il décrit vos cas concrets et permet de comparer les offres sur des bases objectives. Voici une structure éprouvée, à adapter.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="cahier des charges logiciel GRC, cahier des charges logiciel audit interne, cahier des charges gestion des risques, expression de besoin logiciel contrôle interne",
    corps="""
## Les principes d'un cahier des charges utile

Un cahier des charges trop long décourage les éditeurs sérieux et noie l'essentiel. Un cahier des charges trop vague produit des réponses impossibles à comparer. Le bon équilibre tient en une quinzaine de pages, organisées autour de vos usages réels.

Trois règles simples :

- **décrire des situations, pas des fonctions** : « un chef d'agence déclare une fraude à la caisse et la direction des risques est alertée » plutôt que « module incidents » ;
- **hiérarchiser** : obligatoire, important, souhaitable ;
- **prévoir des cas de test** que chaque éditeur devra dérouler en démonstration.

## La structure recommandée

### 1. Contexte

Votre organisation (activité, effectifs, pays, filiales), votre cadre réglementaire (par exemple circulaires de la Commission bancaire de l'UMOA, Code CIMA, Sapin II), l'existant (fichiers Excel, outils actuels) et les utilisateurs prévus (nombre, profils, localisation).

### 2. Objectifs

Ce que vous voulez obtenir à six mois et à deux ans : un rapport annuel de contrôle interne produit sans consolidation manuelle, un taux de mise en œuvre des recommandations suivi, un comité d'audit alimenté par des données fiables.

### 3. Exigences fonctionnelles

| Domaine | Exemples d'exigences |
|---|---|
| Risques | cotation brute et nette, échelles paramétrables, appétence, historique des cotations |
| Contrôles | référentiel de contrôles, autoévaluation, tests de 2e niveau, preuves jointes |
| Incidents | déclaration simple, qualification, coût, causes, lien au risque |
| Plans d'action | responsable, échéance, avancement, relances automatiques |
| Audit | univers d'audit, plan pluriannuel, missions, feuilles de travail, rapport, suivi des recommandations |
| Conformité | veille, obligations, contrôles de conformité, alerte, LCB-FT |
| Pilotage | tableaux de bord, rapport au comité, exports |

### 4. Exigences techniques et de sécurité

Mode d'accès (application web), authentification forte, cloisonnement des données par entité, journalisation des actions, sauvegardes, hébergement, réversibilité des données (export complet en fin de contrat).

### 5. Exigences de service

Paramétrage initial, reprise des données, formation, support (langue, horaires, délais), évolutions incluses.

### 6. Modalités de réponse

Format de l'offre, grille tarifaire sur trois ans, références, calendrier de démonstration.

## Les cas de test à imposer

1. Importer une cartographie des risques existante et l'afficher en matrice.
2. Créer un contrôle, l'affecter, saisir un test avec une preuve.
3. Déclarer un incident depuis un profil opérationnel et le rattacher à un risque.
4. Transformer un constat d'audit en recommandation suivie jusqu'à sa clôture.
5. Produire le tableau de bord du comité d'audit.
6. Montrer ce que voit un utilisateur limité à une filiale.

## La grille de notation

Pondérez : adéquation fonctionnelle (40 %), facilité d'utilisation (20 %), coût sur trois ans (20 %), service et accompagnement (10 %), sécurité et réversibilité (10 %). Faites noter la facilité d'utilisation par de futurs utilisateurs, pas seulement par l'équipe projet.

## Les erreurs à éviter

- copier le cahier des charges d'un grand groupe ;
- oublier la reprise des données existantes ;
- ne pas prévoir l'administration de l'outil après le démarrage ;
- choisir sur la présentation commerciale plutôt que sur les cas de test.
""",
    faq=[
        ("Faut-il lancer un appel d'offres pour un logiciel GRC ?", "Les organismes publics y sont souvent tenus par le code des marchés publics. Les entreprises privées peuvent procéder par consultation de trois à cinq éditeurs, avec le même cahier des charges et les mêmes cas de test."),
        ("Combien d'éditeurs consulter ?", "Trois à cinq suffisent. Au-delà, la comparaison devient difficile et les démonstrations prennent trop de temps."),
    ],
    modules=['cartographie', 'controle_interne', 'incidents', 'plans', 'audit', 'recommandations', 'pilotage'],
    liens=['appel-offres-logiciel-audit-interne', 'demo-logiciel-grc-questions-a-poser', 'logiciel-grc-cote-divoire', 'budget-projet-grc-chiffrer'],
),
dict(
    slug='appel-offres-logiciel-audit-interne',
    titre="Appel d'offres logiciel d'audit interne : réussir le DAO",
    description="Organismes publics et entreprises : rédiger le DAO d'un logiciel d'audit interne et de gestion des risques, puis analyser les offres reçues.",
    h1="Appel d'offres pour un logiciel d'audit interne : réussir le dossier et l'analyse des offres",
    chapo="Pour une entreprise publique, une administration ou une banque, l'acquisition d'un logiciel d'audit et de gestion des risques passe souvent par un appel d'offres. Bien rédigé, le dossier vous protège d'un mauvais choix ; mal rédigé, il vous y condamne.",
    categorie='choisir-un-logiciel', cible='afrique',
    mots="appel d'offres logiciel audit interne, DAO logiciel gestion des risques, marché public logiciel GRC, termes de référence logiciel audit",
    corps="""
## Ce qui rend ces appels d'offres difficiles

Un logiciel d'audit interne n'est pas une fourniture standard. Les offres reçues mélangent souvent des progiciels internationaux coûteux, des développements sur mesure promis mais pas encore réalisés et des solutions locales de maturité variable. Sans critères précis, l'offre la moins chère ou la mieux présentée l'emporte, pas forcément la plus adaptée.

## Les pièces techniques à soigner

### Les termes de référence

Ils décrivent le contexte, les objectifs et le périmètre : nombre d'auditeurs et de contrôleurs, directions et sites concernés, référentiels appliqués (Normes mondiales d'audit interne de l'IIA en vigueur depuis le 9 janvier 2025, COSO, ISO 31000), textes sectoriels (circulaires de la Commission bancaire de l'UMOA, Code CIMA, loi organique relative aux lois de finances pour le secteur public).

### Les spécifications fonctionnelles

Rédigez-les en exigences vérifiables, numérotées, classées en obligatoires et souhaitables. Par exemple :

- EF-01 : gestion de l'univers d'audit et du plan d'audit pluriannuel fondé sur les risques (obligatoire) ;
- EF-02 : feuilles de travail avec pièces justificatives jointes et revue par le superviseur (obligatoire) ;
- EF-03 : suivi des recommandations avec relances automatiques et taux de mise en œuvre (obligatoire) ;
- EF-04 : cartographie des risques avec cotation brute et nette (obligatoire) ;
- EF-05 : tests d'analyse de données sur fichiers importés (souhaitable).

### Les spécifications techniques

Application web, compatibilité des navigateurs, authentification, cloisonnement des accès, journalisation, sauvegarde, hébergement, réversibilité, langue française.

### Les prestations associées

Installation ou mise à disposition, paramétrage, reprise des données, formation des administrateurs et des utilisateurs, assistance, maintenance et évolutions, durée de garantie.

## Les critères d'évaluation

Privilégiez une évaluation technique notée avant l'ouverture des offres financières, avec un seuil minimal. Une démonstration obligatoire sur des cas imposés, notée par un comité, est le meilleur rempart contre les offres « sur papier ».

| Critère | Pondération indicative |
|---|---|
| Couverture des exigences obligatoires | 35 % |
| Démonstration sur cas imposés | 25 % |
| Méthodologie de déploiement et planning | 15 % |
| Références comparables | 10 % |
| Équipe et support local | 15 % |

## Les clauses qui protègent l'acheteur

- **réversibilité** : export complet des données dans un format exploitable, à tout moment ;
- **pénalités** sur les délais de mise en service et de correction des anomalies bloquantes ;
- **propriété des données** clairement attribuée à l'acheteur ;
- **niveau de service** : délais de réponse et de rétablissement ;
- **recette** fondée sur les cas de test du dossier.

## Après l'attribution

Le marché n'est pas le projet. Désignez un chef de projet interne, planifiez la reprise des données dès la notification et fixez une première mise en service partielle à quelques semaines : plan d'audit et suivi des recommandations, par exemple. Le reste suit plus facilement une fois que les équipes ont adopté l'outil.
""",
    faq=[
        ("Peut-on demander une démonstration dans un marché public ?", "Oui, si le règlement de la consultation le prévoit, avec des cas identiques pour tous les candidats et une grille de notation connue à l'avance."),
        ("Faut-il exiger une installation sur les serveurs de l'organisme ?", "Seulement si une règle interne ou nationale l'impose. Une application hébergée réduit les coûts d'infrastructure et de maintenance ; dans les deux cas, exigez la réversibilité des données."),
    ],
    modules=['audit', 'recommandations', 'cartographie', 'analyse', 'pilotage'],
    liens=['cahier-des-charges-logiciel-grc', 'logiciel-audit-interne', 'logiciel-grc-secteur-public-afrique', 'demo-logiciel-grc-questions-a-poser'],
),
dict(
    slug='logiciel-grc-cloud-ou-installation-locale',
    titre="Logiciel GRC : cloud ou installation sur vos serveurs ?",
    description="Hébergement en ligne ou installation locale d'un logiciel de gestion des risques et d'audit : avantages, contraintes, sécurité et coûts.",
    h1="Logiciel GRC en ligne ou installé chez vous : comment trancher",
    chapo="La question revient dans presque tous les projets, surtout dans le secteur public et bancaire. La bonne réponse dépend de vos contraintes réelles, pas d'un principe général.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel GRC cloud, logiciel GRC on premise, hébergement logiciel audit interne, SaaS gestion des risques sécurité",
    corps="""
## Deux modèles, deux logiques

**En ligne (SaaS)** : l'éditeur héberge et exploite l'application ; vous y accédez par un navigateur, sur abonnement. **Installation locale (on-premise)** : l'application est installée sur vos serveurs ; votre informatique l'exploite, généralement avec une licence et un contrat de maintenance.

## Ce que change le choix

| Sujet | En ligne | Installation locale |
|---|---|---|
| Démarrage | en quelques jours | plusieurs semaines (serveurs, installation, tests) |
| Mises à jour | automatiques | à planifier et installer par vos équipes |
| Coût initial | faible | élevé (matériel, licence, installation) |
| Exploitation | assurée par l'éditeur | assurée par votre DSI |
| Localisation des données | chez l'hébergeur de l'éditeur | dans vos murs |
| Accès hors du bureau | natif | à organiser (VPN, publication) |

## Les vraies questions à se poser

### Une règle vous impose-t-elle la localisation des données ?

Certains organismes publics ou financiers ont des règles internes ou nationales sur l'hébergement des données. Vérifiez le texte exact : il impose parfois une localisation, parfois seulement des garanties (chiffrement, contrat, droit d'audit). En France, par exemple, les données de santé relèvent d'un hébergement certifié HDS.

### Avez-vous les moyens d'exploiter une application ?

Une installation locale suppose des serveurs sauvegardés, des mises à jour de sécurité régulières, une supervision et quelqu'un pour s'en occuper. Une application non mise à jour devient vite un risque de sécurité.

### Vos utilisateurs sont-ils dispersés ?

Directions régionales, agences, filiales dans plusieurs pays : une application en ligne est accessible partout sans infrastructure supplémentaire.

## La sécurité : comparer ce qui est comparable

Une installation locale n'est pas plus sûre par nature. Elle l'est si votre exploitation est rigoureuse. Pour une offre en ligne, demandez : chiffrement des échanges, authentification à deux facteurs, cloisonnement entre clients, journalisation, sauvegardes et tests de restauration, localisation de l'hébergeur, procédure en cas d'incident, réversibilité.

## Le coût complet sur cinq ans

Pour comparer honnêtement, additionnez pour l'installation locale : matériel, licences système et base de données, temps d'administration, mises à jour, sauvegardes, plan de reprise. Pour le modèle en ligne : abonnement, paramétrage et formation. Les écarts sont souvent moins favorables à l'installation locale qu'on ne le pense.

## Une voie intermédiaire

Certains organismes commencent en ligne pour obtenir des résultats rapidement, puis étudient une installation dédiée si une contrainte apparaît. L'essentiel est de garantir dès le contrat la réversibilité des données, quel que soit le modèle.

## Notre recommandation

Si aucune règle ne l'interdit et que votre DSI est déjà très sollicitée, commencez en ligne. Si une contrainte de localisation est avérée, discutez-en avec l'éditeur dès le départ : la solution se construit au cas par cas.
""",
    faq=[
        ("Une application en ligne est-elle accessible avec une connexion lente ?", "Une application web sobre reste utilisable avec un débit modeste. Testez-la depuis un site éloigné pendant l'évaluation."),
        ("Que se passe-t-il à la fin du contrat ?", "Exigez par contrat un export complet de vos données dans un format exploitable. C'est la meilleure garantie, quel que soit le mode d'hébergement."),
    ],
    modules=['multi', 'pilotage', 'cartographie', 'audit'],
    liens=['securite-donnees-logiciel-grc', 'cahier-des-charges-logiciel-grc', 'logiciel-grc-secteur-public-afrique'],
),
dict(
    slug='grc-excel-ou-logiciel-quand-changer',
    titre="Excel ou logiciel GRC : les 8 signes qu'il est temps de changer",
    description="Cartographie, contrôles et audits sur Excel : à partir de quand passer à un logiciel GRC ? Huit signes qui ne trompent pas et la méthode pour migrer.",
    h1="Excel ou logiciel de gestion des risques : les 8 signes qu'il est temps de changer",
    chapo="Excel est un excellent outil pour démarrer. Il devient un risque lorsqu'il porte à lui seul votre dispositif de maîtrise des risques. Voici comment savoir si vous avez franchi le seuil.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="cartographie des risques Excel, gestion des risques Excel limites, remplacer Excel audit interne, passer d'Excel à un logiciel GRC",
    corps="""
## Excel n'est pas le problème, l'usage l'est

Un tableur permet de lister des risques, de calculer une criticité, de tenir un plan d'action. Le problème apparaît quand plusieurs personnes doivent le mettre à jour, quand il faut garder des preuves et quand la direction veut une vue consolidée fiable.

## Les 8 signes

### 1. Plusieurs versions du même fichier circulent

« Cartographie_v12_final_DG_corrigé.xlsx » : si personne ne sait quelle version fait foi, votre dispositif n'est plus maîtrisé.

### 2. La consolidation prend des jours

Chaque trimestre, quelqu'un rassemble les fichiers des directions, harmonise les formats, corrige les formules cassées. Ce temps n'est pas passé à analyser les risques.

### 3. Les preuves sont ailleurs

Les contrôles sont cochés dans le tableur, mais les pièces justificatives sont dans des dossiers partagés, des courriels ou nulle part. Le jour d'une inspection, il faut tout reconstituer.

### 4. Les recommandations d'audit se perdent

Le suivi tient dans un onglet que personne ne met à jour. Les mêmes constats reviennent d'une mission à l'autre.

### 5. Personne ne sait qui a modifié quoi

Une cotation a changé, une action a été clôturée : par qui, quand, sur quelle base ? Le tableur ne le dit pas.

### 6. Les incidents ne remontent pas

Les opérationnels ne déclarent pas, ou par courriel, et l'information n'arrive jamais jusqu'à la cartographie des risques.

### 7. Les liens entre les éléments sont manuels

Un risque, ses contrôles, ses incidents, ses actions, les audits qui l'ont couvert : dans Excel, ces liens sont des copier-coller fragiles.

### 8. Le comité d'audit demande des chiffres que vous ne pouvez pas produire vite

Taux de réalisation des contrôles, ancienneté des recommandations ouvertes, évolution des risques critiques : si chaque question déclenche une demi-journée de travail, il est temps de changer.

## Ce que vous gagnez concrètement

- une seule version de la vérité, accessible selon les droits de chacun ;
- des relances automatiques pour les actions et les recommandations ;
- des preuves attachées au contrôle qu'elles justifient ;
- un historique complet des modifications ;
- des tableaux de bord à jour sans consolidation.

## Comment migrer sans tout perdre

1. **Nettoyez** votre fichier : supprimez les doublons, harmonisez les échelles de cotation.
2. **Importez** les risques, puis les plans d'action en cours.
3. **Reliez** progressivement les contrôles existants aux risques.
4. **Ouvrez** l'outil aux opérationnels pour la déclaration d'incidents.
5. **Gardez** l'ancien fichier en archive, en lecture seule.

Ce travail prend quelques semaines pour une organisation moyenne. Il est aussi l'occasion de remettre à plat une cartographie qui avait vieilli.
""",
    faq=[
        ("Peut-on garder Excel pour certaines analyses ?", "Oui : les exports d'un logiciel GRC alimentent très bien des analyses ponctuelles dans un tableur. L'important est que la référence soit dans l'outil."),
        ("La migration fait-elle perdre l'historique ?", "Les cotations et actions passées peuvent être reprises ; l'ancien fichier reste archivé pour mémoire."),
    ],
    modules=['cartographie', 'controle_interne', 'incidents', 'plans', 'recommandations', 'pilotage'],
    liens=['migrer-cartographie-risques-excel-logiciel', 'logiciel-grc-pme-eti-france', 'logiciel-cartographie-des-risques'],
),
dict(
    slug='deployer-logiciel-grc-30-jours',
    titre="Déployer un logiciel GRC en 30 jours : le plan détaillé",
    description="Un plan concret pour mettre en service un logiciel de gestion des risques et d'audit en quatre semaines, avec les livrables de chaque étape.",
    h1="Déployer un logiciel GRC en 30 jours : le plan semaine par semaine",
    chapo="Les projets GRC qui échouent sont souvent ceux qui durent trop longtemps avant de produire un résultat. Voici un plan en quatre semaines pour une première mise en service utile.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="déploiement logiciel GRC, mise en place logiciel gestion des risques, projet logiciel audit interne, planning déploiement GRC",
    corps="""
## Le principe : un premier périmètre utile, vite

Plutôt que de tout paramétrer avant d'ouvrir, choisissez un périmètre qui produit un résultat visible en un mois : la cartographie des risques et les plans d'action, par exemple, ou le suivi des recommandations d'audit. Le reste s'ajoute ensuite par vagues.

## Semaine 1 : cadrer et préparer

- désigner le sponsor (direction générale) et l'administrateur fonctionnel ;
- choisir le premier périmètre et les utilisateurs pilotes ;
- rassembler les données existantes : cartographie Excel, plans d'action, recommandations ouvertes, organigramme ;
- définir les échelles de cotation (probabilité, impact) et les niveaux de criticité ;
- créer l'organisation dans l'outil : entités, directions, sites.

**Livrable** : note de cadrage d'une page et données prêtes à importer.

## Semaine 2 : paramétrer et importer

- importer les risques et leurs cotations ;
- importer les plans d'action en cours avec responsables et échéances ;
- créer les comptes des utilisateurs pilotes avec leurs droits ;
- adapter les libellés à votre vocabulaire ;
- vérifier l'import avec les propriétaires des risques.

**Livrable** : cartographie consultable dans l'outil, vérifiée par les directions.

## Semaine 3 : former et ouvrir

- former l'administrateur (une demi-journée) ;
- former les utilisateurs par séances courtes, centrées sur leur geste principal : mettre à jour une action, déclarer un incident, coter un risque ;
- ouvrir l'outil aux pilotes ;
- recueillir les premières remarques et ajuster.

**Livrable** : utilisateurs pilotes autonomes.

## Semaine 4 : piloter et présenter

- activer les relances automatiques sur les actions ;
- construire le tableau de bord de la direction ;
- présenter les premiers résultats au comité de direction ou au comité d'audit ;
- planifier la vague suivante (contrôles, incidents, audit).

**Livrable** : premier tableau de bord présenté à la direction.

## Les facteurs de réussite

| Facteur | Pourquoi |
|---|---|
| Sponsor visible | les directions répondent quand la direction générale suit |
| Données nettoyées avant import | un outil rempli de doublons perd sa crédibilité |
| Formation courte et ciblée | chacun apprend son geste, pas tout l'outil |
| Premier résultat présenté | l'adhésion vient en voyant l'utilité |

## Et après le premier mois

Deuxième vague (mois 2 et 3) : référentiel de contrôles, campagnes d'autoévaluation, registre des incidents. Troisième vague : audit interne complet, indicateurs de risque, conformité. À chaque vague, le même principe : un résultat visible avant d'élargir.
""",
    faq=[
        ("Faut-il un prestataire pour le déploiement ?", "Pas forcément. Avec un administrateur interne disponible et l'accompagnement de l'éditeur pour le paramétrage et la formation, un premier périmètre se déploie en interne."),
        ("Combien de temps l'administrateur doit-il y consacrer ?", "Pendant le premier mois, comptez une part importante de son temps ; ensuite, quelques heures par semaine suffisent généralement."),
    ],
    modules=['cartographie', 'plans', 'controle_interne', 'incidents', 'pilotage'],
    liens=['migrer-cartographie-risques-excel-logiciel', 'cahier-des-charges-logiciel-grc', 'grc-excel-ou-logiciel-quand-changer'],
),
dict(
    slug='demo-logiciel-grc-questions-a-poser',
    titre="Démonstration de logiciel GRC : 15 questions à poser",
    description="Préparez la démonstration d'un logiciel de gestion des risques ou d'audit : les 15 questions qui révèlent ce que l'outil sait vraiment faire.",
    h1="Démonstration d'un logiciel GRC : les 15 questions qui font la différence",
    chapo="Une démonstration commerciale montre toujours le meilleur de l'outil. Ces questions vous aident à voir ce qui compte pour vous : votre quotidien, vos contraintes, vos livrables.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="démonstration logiciel GRC, questions éditeur logiciel audit, évaluer logiciel gestion des risques, choisir logiciel contrôle interne",
    corps="""
## Avant la démonstration

Envoyez à l'éditeur trois à cinq cas concrets tirés de votre activité, avec vos libellés : un risque de votre cartographie, un contrôle que vous réalisez, une recommandation d'audit en retard. Demandez qu'ils soient montrés en direct. Invitez un ou deux futurs utilisateurs opérationnels : ce sont eux qui feront vivre l'outil.

## Les questions sur l'usage quotidien

1. **Montrez-moi comment un responsable opérationnel déclare un incident.** Combien de clics, quels champs obligatoires, sur mobile ?
2. **Comment une faiblesse de contrôle devient-elle une action ?** Le lien est-il automatique ou faut-il ressaisir ?
3. **Comment les relances sont-elles envoyées ?** Peut-on régler la fréquence et les destinataires ?
4. **Que voit un utilisateur limité à une direction ou une filiale ?** Faites la démonstration avec ce profil.
5. **Comment joint-on une preuve à un contrôle ?** Formats acceptés, taille, conservation.

## Les questions sur les livrables

6. **Montrez-moi le tableau de bord du comité d'audit.** Est-il produit automatiquement ?
7. **Comment obtient-on le taux de mise en œuvre des recommandations ?** Par entité, par ancienneté ?
8. **Peut-on exporter la cartographie en matrice et en liste ?** Dans quels formats ?
9. **Comment produit-on un rapport d'audit ?** Modèle modifiable, en français ?

## Les questions sur le paramétrage

10. **Peut-on adapter les échelles de cotation et les niveaux de criticité ?** Sans développement ?
11. **Comment importe-t-on notre cartographie Excel actuelle ?** Qui le fait, en combien de temps ?
12. **Peut-on renommer les libellés à notre vocabulaire ?** (« inspection » au lieu d'« audit », par exemple).

## Les questions sur le service et la sécurité

13. **Où sont hébergées les données, et comment sont-elles sauvegardées ?**
14. **Comment récupère-t-on toutes nos données en fin de contrat ?**
15. **Qui nous forme, nous assiste, dans quelle langue et à quels horaires ?**

## Les signaux d'alerte

- « Cette fonction arrive dans la prochaine version » pour un besoin obligatoire ;
- une démonstration uniquement sur des données de démonstration, jamais sur vos cas ;
- des réponses floues sur la réversibilité des données ;
- un paramétrage qui nécessite systématiquement un développement payant.

## Après la démonstration

Notez immédiatement chaque cas sur une grille identique pour tous les éditeurs. Demandez un accès d'essai de quelques jours pour vos utilisateurs pilotes. Et vérifiez par une référence comparable que les promesses tiennent en production.
""",
    faq=[
        ("Combien de temps doit durer une démonstration ?", "Une heure environ : quarante-cinq minutes sur vos cas, quinze minutes de questions. Au-delà, l'attention baisse."),
        ("Faut-il demander un accès d'essai ?", "Oui, si possible. Quelques jours d'usage par vos pilotes révèlent ce qu'aucune démonstration ne montre."),
    ],
    modules=['incidents', 'plans', 'recommandations', 'pilotage', 'multi'],
    liens=['cahier-des-charges-logiciel-grc', 'appel-offres-logiciel-audit-interne', 'comment-choisir-logiciel-audit-2026'],
),
dict(
    slug='budget-projet-grc-chiffrer',
    titre="Budget d'un projet GRC : comment l'estimer sans surprise",
    description="Abonnement, paramétrage, reprise de données, formation, temps interne : chiffrer le coût complet d'un logiciel GRC sur trois ans.",
    h1="Budget d'un projet GRC : les postes à prévoir pour éviter les surprises",
    chapo="Le prix de l'abonnement n'est qu'une partie du coût d'un logiciel GRC. Voici les postes à additionner pour comparer les offres honnêtement et présenter un budget solide à votre direction.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="budget logiciel GRC, coût logiciel gestion des risques, prix logiciel audit interne, coût total de possession GRC",
    corps="""
## Raisonner en coût complet sur trois ans

Comparer deux offres sur le seul prix annuel conduit souvent à de mauvaises surprises : frais de paramétrage facturés à part, formation en supplément, modules indispensables vendus séparément. La bonne unité de comparaison est le coût complet sur trois ans.

## Les postes à chiffrer

### 1. L'abonnement ou la licence

Selon le modèle : abonnement annuel (logiciel en ligne) ou licence initiale plus maintenance annuelle (installation locale). Vérifiez ce qui détermine le prix : nombre d'utilisateurs, modules, entités, volume de données.

### 2. Le paramétrage initial

Création de l'organisation, échelles de cotation, référentiels, modèles de rapport. Il peut être inclus, forfaitaire ou facturé au temps passé.

### 3. La reprise des données

Import de la cartographie, des plans d'action, des recommandations, des contrôles existants. Le nettoyage préalable des fichiers est souvent le poste le plus sous-estimé.

### 4. La formation

Administrateurs et utilisateurs, en présentiel ou à distance. Prévoyez aussi la formation des nouveaux arrivants les années suivantes.

### 5. Le temps interne

Le chef de projet, l'administrateur fonctionnel, les directions qui valident leurs risques. Ce temps n'apparaît sur aucune facture, mais il conditionne la réussite.

### 6. L'infrastructure (installation locale seulement)

Serveurs, systèmes, base de données, sauvegardes, temps de la DSI.

### 7. Les évolutions

Nouveaux modules, nouvelles entités, développements spécifiques éventuels.

## Un modèle de tableau de comparaison

| Poste | Année 1 | Année 2 | Année 3 | Total |
|---|---|---|---|---|
| Abonnement ou licence et maintenance | | | | |
| Paramétrage et reprise des données | | | | |
| Formation | | | | |
| Infrastructure | | | | |
| Temps interne (jours × coût) | | | | |
| **Total** | | | | |

Remplissez-le pour chaque offre, avec les mêmes hypothèses d'utilisateurs et de périmètre.

## Comment présenter le budget à la direction

Mettez le coût en regard de ce qu'il permet d'éviter ou de gagner, sans chiffres inventés :

- le temps de consolidation trimestrielle économisé (estimez-le avec vos équipes) ;
- les observations des superviseurs ou des commissaires aux comptes sur le contrôle interne ;
- les recommandations d'audit restées sans suite et les pertes associées aux incidents récents ;
- la capacité à répondre vite aux questionnaires des partenaires et des bailleurs.

## Les questions à poser aux éditeurs

1. Quels modules sont inclus dans le prix annoncé ?
2. Le paramétrage et la formation sont-ils inclus ?
3. Comment évolue le prix si nous ajoutons des utilisateurs ou une filiale ?
4. Y a-t-il des frais pour récupérer nos données en fin de contrat ?
5. Quelles hausses de prix annuelles sont prévues au contrat ?
""",
    faq=[
        ("Le prix dépend-il du nombre d'utilisateurs ?", "Souvent, mais pas toujours de la même façon : certains éditeurs distinguent les contributeurs occasionnels des utilisateurs principaux. Faites préciser la règle."),
        ("Où trouver les tarifs d'Egalyx ?", "Les formules sont présentées sur la page Tarifs ; un devis précis tient compte de votre périmètre et de votre nombre d'utilisateurs."),
    ],
    modules=['cartographie', 'audit', 'controle_interne', 'pilotage'],
    liens=['convaincre-direction-generale-logiciel-grc', 'cahier-des-charges-logiciel-grc', 'logiciel-grc-cloud-ou-installation-locale'],
),
]
