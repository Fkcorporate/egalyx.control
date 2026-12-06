"""Lot 7 — référentiels (ISO, COSO), assurance et acteurs du contrôle en France."""

ARTICLES = [
dict(
    slug='solvabilite-2-fonctions-cles-gestion-risques',
    titre="Solvabilité II : les fonctions clés et la gestion des risques",
    description="Gestion des risques, conformité, audit interne, actuariat : le rôle des quatre fonctions clés de Solvabilité II et comment outiller leur coordination.",
    h1="Solvabilité II : organiser les quatre fonctions clés et le système de gestion des risques",
    chapo="Depuis 2016, la directive Solvabilité II impose aux assureurs européens un système de gouvernance comprenant quatre fonctions clés. Leur coordination est l'un des points d'attention constants de l'ACPR.",
    categorie='gestion-des-risques', cible='france',
    mots="Solvabilité II fonctions clés, gestion des risques assurance, ORSA, fonction conformité assurance, audit interne assurance",
    corps="""
## Le système de gouvernance de Solvabilité II

La directive 2009/138/CE, applicable depuis le 1er janvier 2016, repose sur trois piliers : exigences quantitatives de fonds propres, exigences qualitatives de gouvernance et de gestion des risques, et exigences d'information. Le deuxième pilier impose un système de gouvernance efficace, proportionné, avec quatre fonctions clés.

| Fonction clé | Mission principale |
|---|---|
| gestion des risques | faciliter la mise en œuvre du système de gestion des risques, vision globale |
| vérification de la conformité | conseiller sur le respect des textes, évaluer le risque de non-conformité |
| audit interne | évaluer l'adéquation et l'efficacité du contrôle interne et du système de gouvernance |
| actuariat | coordonner le calcul des provisions techniques, avis sur la souscription et la réassurance |

Chaque fonction a un responsable désigné, notifié à l'ACPR, qui doit satisfaire aux exigences de compétence et d'honorabilité.

## Le système de gestion des risques

Il couvre la souscription et le provisionnement, la gestion actif-passif, les investissements, la liquidité et la concentration, le risque opérationnel, la réassurance. Il s'appuie sur des politiques écrites approuvées par l'organe d'administration et sur l'évaluation interne des risques et de la solvabilité (ORSA).

## Le contrôle interne

Les organismes doivent disposer d'un système de contrôle interne efficace : procédures administratives et comptables, cadre de contrôle interne, dispositif de déclaration, fonction de conformité.

## Les difficultés de coordination

- chaque fonction tient sa propre cartographie, avec ses échelles ;
- les mêmes processus sont contrôlés plusieurs fois, ou pas du tout ;
- les recommandations de l'audit et les constats de la conformité sont suivis séparément ;
- l'organe d'administration reçoit des rapports hétérogènes.

## Une approche intégrée

1. **Une taxonomie de risques commune** aux quatre fonctions.
2. **Une cartographie unique**, enrichie par chaque fonction selon son angle.
3. **Un référentiel de contrôles partagé**, avec qui teste quoi.
4. **Une base d'incidents commune**, qui alimente le risque opérationnel et l'ORSA.
5. **Un suivi unique des recommandations et des actions**, quelle que soit leur origine.
6. **Un reporting coordonné** à l'organe d'administration.

## L'apport d'un outil commun

Les fonctions clés gardent leur indépendance, mais travaillent sur les mêmes données. L'audit interne évalue un dispositif qu'il voit entièrement ; la gestion des risques alimente l'ORSA avec des incidents et des résultats de contrôles fiables ; la conformité suit ses constats jusqu'à leur résolution.
""",
    faq=[
        ("Une petite mutuelle doit-elle avoir quatre responsables distincts ?", "Le principe de proportionnalité permet certains cumuls, sous conditions, sauf pour la fonction d'audit interne qui doit rester indépendante des autres fonctions opérationnelles."),
        ("L'ORSA est-il un rapport annuel ?", "L'ORSA est réalisé au moins annuellement et après tout changement significatif du profil de risque ; il donne lieu à un rapport à l'autorité de contrôle."),
    ],
    modules=['cartographie', 'controle_interne', 'audit', 'incidents', 'recommandations', 'pilotage'],
    liens=['gestion-risques-assurance-afrique', 'trois-lignes-modele-iia', 'base-incidents-collecte-pertes'],
),
dict(
    slug='iso-37001-systeme-management-anticorruption',
    titre="ISO 37001 : système de management anticorruption",
    description="Exigences de la norme ISO 37001, articulation avec la loi Sapin II et les attentes des bailleurs, étapes de mise en œuvre et intérêt d'une certification.",
    h1="ISO 37001 : mettre en place un système de management anticorruption",
    chapo="La norme ISO 37001, publiée en 2016, définit les exigences d'un système de management anticorruption. Certifiable, elle sert aussi de guide aux organisations qui veulent structurer leur programme sans viser la certification.",
    categorie='conformite', cible='tous',
    mots="ISO 37001, système de management anticorruption, certification anticorruption, norme anticorruption entreprise",
    corps="""
## Ce que couvre la norme

ISO 37001 suit la structure commune des normes de systèmes de management (contexte, leadership, planification, support, réalisation, évaluation, amélioration). Elle traite de la corruption sous toutes ses formes : publique et privée, active et passive, directe ou par intermédiaire.

## Les exigences principales

| Thème | Exigences |
|---|---|
| leadership | engagement de l'organe de direction, politique anticorruption, fonction de conformité anticorruption |
| évaluation des risques | évaluation documentée, régulièrement revue |
| contrôles | contrôles financiers et non financiers adaptés aux risques |
| tiers | diligence raisonnable sur les partenaires commerciaux, clauses contractuelles |
| cadeaux et avantages | règles et procédures |
| personnel | vérifications au recrutement, formation, sensibilisation |
| signalement | dispositif de signalement des soupçons |
| enquêtes | procédure d'enquête et de traitement |
| surveillance | audits internes, revue de direction, amélioration continue |

## ISO 37001 et la loi Sapin II

Les deux référentiels convergent largement : cartographie des risques, évaluation des tiers, contrôles comptables, formation, alerte, contrôle interne du programme. Une organisation soumise à l'article 17 de la loi Sapin II peut s'appuyer sur ISO 37001 pour structurer son programme ; la certification ne garantit pas pour autant à elle seule la conformité aux recommandations de l'AFA.

## Pour les entreprises en Afrique

Pour une entreprise qui répond aux appels d'offres de bailleurs de fonds ou travaille avec des groupes internationaux, une démarche ISO 37001 apporte un langage commun et une preuve structurée de sérieux. La certification peut constituer un avantage dans certaines consultations.

## Les étapes de mise en œuvre

1. Définir le périmètre (entités, activités, pays).
2. Obtenir l'engagement formel de la direction.
3. Désigner la fonction de conformité anticorruption.
4. Réaliser l'évaluation des risques de corruption.
5. Rédiger la politique et les procédures (tiers, cadeaux, conflits d'intérêts, contrôles financiers).
6. Former et sensibiliser.
7. Mettre en place le signalement et les enquêtes.
8. Conduire un audit interne du système et une revue de direction.
9. Engager, si souhaité, l'audit de certification par un organisme accrédité.

## Les preuves documentées

La norme exige des informations documentées : évaluation des risques, résultats des diligences, formations réalisées, signalements traités, audits internes, revues de direction. Un outil qui conserve ces éléments, datés et reliés entre eux, facilite autant les audits de certification que les contrôles des autorités.
""",
    faq=[
        ("La certification ISO 37001 protège-t-elle contre les poursuites ?", "Non : elle atteste qu'un système conforme à la norme a été mis en place à la date de l'audit ; elle ne garantit pas l'absence de corruption."),
        ("Combien de temps pour se préparer ?", "Selon la maturité de départ, de quelques mois à plus d'un an ; une organisation qui applique déjà un programme de type Sapin II part avec une bonne longueur d'avance."),
    ],
    modules=['cartographie', 'lcbft', 'controle_interne', 'alerte', 'elearning', 'audit'],
    liens=['sapin-2-cartographie-risques-corruption', 'programme-conformite-anticorruption-afrique', 'iso-37301-systeme-management-conformite'],
),
dict(
    slug='iso-37301-systeme-management-conformite',
    titre="ISO 37301 : bâtir un système de management de la conformité",
    description="ISO 37301 : obligations, risques, contrôles, culture et amélioration continue. Les exigences de la norme et une démarche de mise en œuvre.",
    h1="ISO 37301 : structurer la conformité comme un système de management",
    chapo="Publiée en 2021, la norme ISO 37301 fixe les exigences d'un système de management de la conformité certifiable. Elle aide à passer d'une conformité réactive, texte par texte, à un dispositif piloté.",
    categorie='conformite', cible='tous',
    mots="ISO 37301, système de management de la conformité, compliance management system, norme conformité entreprise",
    corps="""
## L'idée centrale

La conformité ne consiste pas à réagir à chaque nouveau texte. Elle consiste à connaître ses obligations, à évaluer les risques de ne pas les respecter, à mettre en place des contrôles, à développer une culture de conformité et à s'améliorer en continu. ISO 37301 organise ces éléments selon la structure des normes de systèmes de management.

## Les exigences clés

### Le contexte et les obligations

Identifier les obligations de conformité : exigences légales et réglementaires, mais aussi engagements volontaires (codes professionnels, contrats, engagements publics).

### L'évaluation des risques de conformité

Pour chaque obligation, évaluer le risque de non-respect et ses conséquences.

### Le leadership et la culture

Engagement de l'organe de direction, politique de conformité, fonction de conformité indépendante, culture de conformité encouragée à tous les niveaux.

### La planification et les contrôles

Objectifs de conformité, contrôles opérationnels, gestion des changements, externalisation.

### Le support

Compétences, formation, sensibilisation, communication, informations documentées.

### L'évaluation et l'amélioration

Surveillance, mesure, audit interne, revue de direction, traitement des non-conformités, amélioration continue.

## Une démarche pas à pas

| Étape | Livrable |
|---|---|
| inventaire des obligations | registre des obligations par domaine |
| évaluation des risques | cartographie des risques de non-conformité |
| attribution | un responsable par obligation |
| contrôles | plan de contrôle de conformité |
| formation | programme par population |
| traitement des écarts | non-conformités, actions correctives |
| pilotage | indicateurs, rapport à la direction |

## Les bénéfices au-delà de la certification

- une vue d'ensemble des obligations, au lieu d'une approche par silos (RGPD, LCB-FT, anticorruption, droit de la concurrence) ;
- des contrôles mutualisés ;
- un reporting homogène à la direction et au conseil ;
- une base solide pour répondre aux superviseurs et aux partenaires.

## Articulation avec les autres normes

ISO 37301 se combine naturellement avec ISO 37001 (anticorruption), ISO 27001 (sécurité de l'information) et ISO 31000 (lignes directrices de management du risque). Une organisation peut construire un dispositif unique qui répond à plusieurs référentiels, à condition de partager les mêmes données de base : obligations, risques, contrôles, preuves, actions.
""",
    faq=[
        ("ISO 37301 est-elle adaptée à une PME ?", "Oui, avec une mise en œuvre proportionnée ; la norme ne fixe pas de taille minimale."),
        ("Quelle différence avec ISO 37001 ?", "ISO 37001 porte spécifiquement sur la corruption ; ISO 37301 couvre l'ensemble des obligations de conformité."),
    ],
    modules=['conformite', 'cartographie', 'controle_interne', 'elearning', 'plans', 'pilotage'],
    liens=['iso-37001-systeme-management-anticorruption', 'logiciel-conformite-reglementaire-choisir', 'plan-de-controle-conformite', 'veille-reglementaire-organiser'],
),
dict(
    slug='iso-27001-gestion-risques-securite-information',
    titre="ISO 27001 : la gestion des risques de sécurité de l'information",
    description="Appréciation et traitement des risques, déclaration d'applicabilité, annexe A : la démarche ISO 27001:2022 reliée aux risques de l'entreprise.",
    h1="ISO 27001 : conduire la gestion des risques de sécurité de l'information",
    chapo="La norme ISO/IEC 27001, révisée en 2022, place l'appréciation et le traitement des risques au cœur du système de management de la sécurité de l'information. C'est aussi un bon point d'appui pour NIS2 et DORA.",
    categorie='cybersecurite', cible='tous',
    mots="ISO 27001 gestion des risques, appréciation des risques sécurité information, déclaration d'applicabilité, ISO 27001 2022 annexe A",
    corps="""
## Le principe

ISO/IEC 27001 demande à l'organisation d'établir, de mettre en œuvre, de maintenir et d'améliorer un système de management de la sécurité de l'information (SMSI). Le cœur du système est un processus d'appréciation des risques (identification, analyse, évaluation) suivi d'un traitement des risques, documenté dans un plan et dans une déclaration d'applicabilité.

## L'appréciation des risques

### 1. Définir la méthode

Critères d'acceptation des risques, échelles de vraisemblance et de conséquences, règles de calcul. La méthode doit produire des résultats cohérents, valides et comparables d'une appréciation à l'autre.

### 2. Identifier les risques

Risques de perte de confidentialité, d'intégrité et de disponibilité des informations, avec leurs propriétaires.

### 3. Analyser et évaluer

Conséquences potentielles, vraisemblance, niveau de risque, comparaison aux critères d'acceptation.

## Le traitement des risques

Pour chaque risque : réduire (mesures de sécurité), éviter, partager (assurance, sous-traitance) ou accepter. Les mesures sont comparées à l'annexe A de la norme, qui en compte 93 dans la version 2022, réparties en quatre thèmes : organisationnelles, liées aux personnes, physiques, technologiques.

| Document | Contenu |
|---|---|
| déclaration d'applicabilité | mesures retenues, justification, état de mise en œuvre, exclusions justifiées |
| plan de traitement des risques | actions, responsables, échéances |
| acceptation des risques résiduels | validation par les propriétaires des risques |

## Les erreurs fréquentes

- une appréciation des risques purement technique, déconnectée des métiers ;
- des centaines de risques impossibles à suivre ;
- une déclaration d'applicabilité qui coche toutes les mesures sans preuve de mise en œuvre ;
- une gestion des risques de sécurité séparée de la gestion des risques de l'entreprise.

## Relier sécurité de l'information et risques de l'entreprise

Les risques majeurs de sécurité de l'information (indisponibilité du système central, fuite de données clients, rançongiciel) sont aussi des risques de l'entreprise. Ils doivent remonter dans la cartographie générale, avec la même échelle de criticité, pour que la direction arbitre en connaissance de cause. Les incidents de sécurité, les résultats d'audit et les plans d'action gagnent à être suivis dans le même outil que les autres risques.

## Un socle pour NIS2 et DORA

Les mesures de gestion des risques demandées par NIS2 et le cadre de gestion des risques TIC de DORA recoupent largement ISO 27001. Une organisation qui a construit un SMSI part avec une avance réelle, à condition que sa documentation et ses preuves soient à jour.
""",
    faq=[
        ("Faut-il être certifié ISO 27001 pour NIS2 ?", "Non ; la certification n'est pas exigée par NIS2, mais un SMSI conforme à la norme facilite la démonstration des mesures attendues."),
        ("Combien de mesures de l'annexe A faut-il appliquer ?", "Celles que votre appréciation des risques rend nécessaires ; les exclusions doivent être justifiées dans la déclaration d'applicabilité."),
    ],
    modules=['cartographie', 'incidents', 'controle_interne', 'plans', 'pca'],
    liens=['cartographie-risques-cyber', 'nis2-france-loi-resilience-entreprises', 'dora-gestion-risques-tic-secteur-financier', 'securite-donnees-logiciel-grc'],
),
dict(
    slug='coso-2013-17-principes-controle-interne',
    titre="COSO 2013 : les 17 principes du contrôle interne expliqués",
    description="Le référentiel COSO 2013 en pratique : cinq composantes, dix-sept principes, et comment évaluer son dispositif de contrôle interne avec une grille simple.",
    h1="COSO 2013 : les 17 principes du contrôle interne, expliqués simplement",
    chapo="Le référentiel COSO, mis à jour en 2013, est la référence internationale la plus utilisée pour décrire et évaluer un dispositif de contrôle interne. Ses dix-sept principes forment une grille d'autoévaluation très pratique.",
    categorie='controle-interne', cible='tous',
    mots="COSO 2013, 17 principes COSO, référentiel contrôle interne, évaluation contrôle interne COSO",
    corps="""
## Cinq composantes, dix-sept principes

| Composante | Principes |
|---|---|
| environnement de contrôle | 1. intégrité et valeurs éthiques ; 2. indépendance et supervision du conseil ; 3. structures, délégations et responsabilités ; 4. compétences ; 5. responsabilisation |
| évaluation des risques | 6. objectifs clairs ; 7. identification et analyse des risques ; 8. risque de fraude ; 9. identification des changements significatifs |
| activités de contrôle | 10. choix et développement des contrôles ; 11. contrôles généraux informatiques ; 12. politiques et procédures |
| information et communication | 13. information pertinente et de qualité ; 14. communication interne ; 15. communication externe |
| pilotage | 16. évaluations continues et ponctuelles ; 17. communication et correction des défaillances |

Un dispositif est jugé efficace lorsque chacune des cinq composantes et chacun des dix-sept principes sont présents et fonctionnent, et que les composantes fonctionnent ensemble.

## Comment s'en servir concrètement

### Pour une autoévaluation

Pour chaque principe, posez deux questions : existe-t-il (présence) ? fonctionne-t-il (fonctionnement) ? Notez, documentez la preuve, identifiez les faiblesses.

### Pour structurer un dispositif

Les principes servent de plan de construction : on ne commence pas par les activités de contrôle si l'environnement de contrôle (délégations, compétences, éthique) est défaillant.

### Pour dialoguer avec les auditeurs

Commissaires aux comptes, auditeurs internes et superviseurs connaissent COSO. S'y référer facilite les échanges.

## Les principes souvent négligés

- **le principe 8 (risque de fraude)** : beaucoup de cartographies oublient d'évaluer spécifiquement les scénarios de fraude ;
- **le principe 9 (changements)** : réorganisations, nouveaux systèmes, nouvelles activités sont rarement accompagnés d'une revue des contrôles ;
- **le principe 11 (contrôles informatiques)** : habilitations, gestion des changements, sauvegardes ;
- **le principe 17 (correction des défaillances)** : constater ne suffit pas, il faut corriger et vérifier.

## Une grille d'autoévaluation simple

| Principe | Présent ? | Fonctionne ? | Preuve | Action |
|---|---|---|---|---|
| 3. délégations et responsabilités | oui | partiellement | délégations de 2022 non mises à jour | réviser les délégations |
| 8. risque de fraude | non | — | aucune évaluation | atelier fraude par processus |
| 17. correction des défaillances | oui | non | 40 % des recommandations en retard | suivi avec relances |

## COSO et les autres référentiels

COSO ERM (2017) étend la démarche à la gestion des risques d'entreprise et à la stratégie ; ISO 31000 propose des lignes directrices de management du risque. Ces référentiels sont complémentaires : beaucoup d'organisations utilisent COSO pour le contrôle interne et ISO 31000 pour la méthode de gestion des risques.
""",
    faq=[
        ("COSO est-il obligatoire ?", "Non, c'est un référentiel volontaire ; il est toutefois largement utilisé par les auditeurs et certains textes s'en inspirent."),
        ("Quelle différence entre COSO 2013 et COSO ERM ?", "COSO 2013 porte sur le contrôle interne ; COSO ERM (2017) sur la gestion des risques à l'échelle de l'entreprise, en lien avec la stratégie et la performance."),
    ],
    modules=['controle_interne', 'cartographie', 'processus', 'plans', 'audit'],
    liens=['evaluer-efficacite-des-controles', 'controles-generaux-informatiques-itgc', 'trois-lignes-modele-iia', 'meilleures-pratiques-controle-interne-entreprise'],
),
dict(
    slug='commissaires-aux-comptes-attentes-controle-interne',
    titre="Ce que les commissaires aux comptes attendent du contrôle interne",
    description="Prise de connaissance, tests, lettre de recommandations : comment le commissaire aux comptes évalue votre contrôle interne et comment s'y préparer.",
    h1="Commissaires aux comptes : ce qu'ils attendent de votre contrôle interne",
    chapo="Le commissaire aux comptes s'appuie sur votre contrôle interne pour organiser son audit des comptes. Un dispositif documenté réduit ses travaux, ses questions de fin d'exercice et le risque de réserves.",
    categorie='controle-interne', cible='tous',
    mots="commissaire aux comptes contrôle interne, lettre de recommandations audit légal, tests de contrôles audit comptes, préparer audit des comptes",
    corps="""
## Pourquoi le contrôle interne intéresse le commissaire aux comptes

Les normes d'audit demandent au commissaire aux comptes de prendre connaissance de l'entité et de son contrôle interne pertinent pour l'audit, afin d'identifier et d'évaluer les risques d'anomalies significatives dans les comptes. S'il compte s'appuyer sur certains contrôles, il doit tester leur efficacité. Plus le contrôle interne est fiable et documenté, plus il peut alléger ses contrôles de détail.

## Ce qu'il examine en priorité

| Cycle | Contrôles examinés |
|---|---|
| ventes et clients | facturation de toutes les livraisons, séparation des exercices, suivi des créances |
| achats et fournisseurs | rapprochement commande-réception-facture, validation des paiements |
| trésorerie | rapprochements bancaires, signatures, sécurité des paiements |
| paie | contrôle des entrées et sorties, des variables, des virements |
| stocks | inventaire, valorisation, dépréciations |
| immobilisations | autorisation des investissements, inventaire |
| clôture | écritures d'inventaire, revue analytique, provisions |
| informatique | habilitations, gestion des changements, sauvegardes |

## Les preuves qu'il demande

Pour tester un contrôle, le commissaire aux comptes sélectionne un échantillon d'opérations et vérifie que le contrôle a été réalisé : signature, visa, rapprochement documenté, trace dans le système. Un contrôle « fait mais non documenté » est, pour lui, un contrôle qu'il ne peut pas tester.

## La lettre de recommandations

À l'issue de ses travaux, il communique les faiblesses de contrôle interne relevées, souvent dans une lettre de recommandations adressée à la direction, et informe le comité d'audit lorsqu'il en existe un. Ces recommandations doivent être suivies : il vérifiera l'année suivante ce qui a été fait.

## Se préparer efficacement

1. **Documenter les contrôles clés** de chaque cycle, avec la preuve attendue.
2. **Conserver les preuves** de façon organisée, par période.
3. **Suivre les recommandations** de l'année précédente et préparer un état d'avancement.
4. **Anticiper la clôture** : calendrier, responsables, revue analytique interne.
5. **Désigner un interlocuteur** qui coordonne les demandes.

## Le dialogue avec l'audit interne

Lorsque l'entité dispose d'une fonction d'audit interne, le commissaire aux comptes peut, sous conditions prévues par les normes, tenir compte de ses travaux. Un plan d'audit interne qui couvre les cycles significatifs et des dossiers de missions bien documentés favorisent cette coordination.

## Le gain concret

Un dispositif tenu à jour dans un outil commun permet de fournir en quelques minutes la liste des contrôles réalisés sur un cycle, leurs résultats et leurs preuves, ainsi que l'état des recommandations antérieures. Le temps gagné à la clôture est souvent considérable, pour les équipes comptables comme pour le commissaire aux comptes.
""",
    faq=[
        ("Le commissaire aux comptes certifie-t-il le contrôle interne ?", "Non, il certifie les comptes ; il évalue le contrôle interne dans la mesure nécessaire à son audit et communique les faiblesses relevées."),
        ("Faut-il suivre les recommandations de la lettre de recommandations ?", "Oui : elles signalent des faiblesses réelles, et le commissaire aux comptes vérifiera leur traitement lors de l'audit suivant."),
    ],
    modules=['controle_interne', 'processus', 'recommandations', 'analyse', 'audit'],
    liens=['syscohada-revise-controle-interne-comptable', 'tests-de-controle-echantillonnage', 'suivi-recommandations-taux-mise-en-oeuvre', 'separation-des-taches-matrice'],
),
dict(
    slug='controle-interne-collectivites-france',
    titre="Contrôle interne des collectivités territoriales en France",
    description="Communes, départements, régions : bâtir un contrôle interne financier proportionné, cartographier les risques et préparer la fiabilisation des comptes.",
    h1="Contrôle interne des collectivités territoriales : une démarche proportionnée",
    chapo="Les collectivités territoriales gèrent des budgets importants, des compétences sensibles et une relation directe avec les citoyens. Le contrôle interne y progresse, sous l'effet de la fiabilisation des comptes, des chambres régionales des comptes et des risques de gestion.",
    categorie='controle-interne', cible='france',
    mots="contrôle interne collectivité territoriale, contrôle interne financier commune département, cartographie risques collectivité, chambre régionale des comptes contrôle interne",
    corps="""
## Pourquoi les collectivités s'y mettent

- **la qualité des comptes** : la fiabilisation et, pour certaines, la certification des comptes demandent un contrôle interne comptable et financier documenté ;
- **les contrôles externes** : les chambres régionales des comptes examinent la gestion et la fiabilité des comptes ;
- **les risques de gestion** : subventions aux associations, commande publique, ressources humaines, systèmes d'information, recettes ;
- **la responsabilité des gestionnaires publics**, réformée en 2022 avec le nouveau régime de responsabilité financière.

## Les processus prioritaires

| Processus | Risques |
|---|---|
| commande publique | non-respect des procédures, fractionnement, conflits d'intérêts |
| subventions | absence de convention, contrôle insuffisant de l'emploi des fonds |
| paie | erreurs de calcul, primes irrégulières |
| recettes | non-émission de titres, prescription, régies mal contrôlées |
| immobilisations et patrimoine | inventaire incomplet, biens non valorisés |
| régies | manipulation d'espèces, absence de contrôle du régisseur |
| systèmes d'information | habilitations, sauvegardes, cyberattaques |

## La démarche

### 1. Un portage politique et administratif

Le maire ou le président et le directeur général des services soutiennent la démarche ; un référent contrôle interne est désigné.

### 2. Une cartographie des risques

Construite avec les directions, sur les processus prioritaires, cotée et validée.

### 3. Des contrôles proportionnés

Quelques contrôles clés par processus, avec responsables, fréquences et preuves.

### 4. Un plan d'action

Corrections des faiblesses identifiées, avec échéances.

### 5. Un suivi régulier

Point semestriel au comité de direction ; rapport annuel à l'exécutif, éventuellement à l'assemblée délibérante.

## L'articulation avec le comptable public

Ordonnateur et comptable public partagent la responsabilité de la qualité des comptes. La démarche gagne à être menée conjointement avec le service de gestion comptable de la DGFiP : partage de la cartographie, contrôles complémentaires, plan d'action commun.

## Les erreurs à éviter

- un projet porté par une seule personne, sans relais dans les directions ;
- une cartographie trop large pour être suivie ;
- des contrôles prévus mais jamais documentés ;
- l'absence de suivi des observations de la chambre régionale des comptes.

## L'apport d'un outil

Une collectivité, même moyenne, compte des dizaines de services. Un outil commun permet à chacun de documenter ses contrôles, à la direction de suivre l'avancement du plan d'action, et à l'exécutif de disposer d'un tableau de bord clair.
""",
    faq=[
        ("Une petite commune a-t-elle besoin d'un contrôle interne ?", "Oui, de façon proportionnée : quelques contrôles sur la commande publique, les régies et la paie apportent déjà une sécurité réelle."),
        ("Les observations de la chambre régionale des comptes doivent-elles être suivies ?", "Oui, et la collectivité doit pouvoir rendre compte des suites données ; un suivi centralisé facilite cette redevabilité."),
    ],
    modules=['controle_interne', 'cartographie', 'processus', 'recommandations', 'pilotage'],
    liens=['controle-interne-comptable-financier-secteur-public', 'cour-des-comptes-preparer-controle', 'logiciel-gestion-risques-collectivites'],
),
dict(
    slug='comite-audit-france-missions-code-commerce',
    titre="Comité d'audit en France : missions et bonnes pratiques",
    description="Comité d'audit en France : missions légales, composition, calendrier et informations à lui fournir pour qu'il joue pleinement son rôle.",
    h1="Comité d'audit en France : missions légales et bonnes pratiques de fonctionnement",
    chapo="En France, le code de commerce impose un comité d'audit aux entités d'intérêt public et en fixe les missions. Au-delà de l'obligation, c'est un levier de gouvernance précieux, à condition d'être bien informé.",
    categorie='gouvernance-rse', cible='france',
    mots="comité d'audit missions code de commerce, comité d'audit entité d'intérêt public, fonctionnement comité d'audit, reporting comité d'audit",
    corps="""
## Qui doit avoir un comité d'audit

Le code de commerce (article L. 821-67) impose un comité spécialisé chargé d'assurer le suivi des questions relatives à l'élaboration et au contrôle des informations comptables et financières aux entités d'intérêt public : sociétés cotées sur un marché réglementé, établissements de crédit, entreprises d'assurance, notamment, sous réserve des exemptions prévues. De nombreuses autres sociétés, mutuelles, associations et établissements publics se dotent volontairement d'un comité d'audit.

## Les missions légales

Le comité d'audit assure notamment le suivi :

- du processus d'élaboration de l'information financière ;
- de l'efficacité des systèmes de contrôle interne et de gestion des risques, ainsi que, le cas échéant, de l'audit interne ;
- de la réalisation par les commissaires aux comptes de leur mission ;
- de l'indépendance des commissaires aux comptes.

Il émet une recommandation sur les commissaires aux comptes proposés à la désignation et rend compte régulièrement à l'organe d'administration ou de surveillance.

## La composition

Membres de l'organe d'administration ou de surveillance, à l'exclusion de ceux exerçant des fonctions de direction, dont au moins un membre présentant des compétences particulières en matière financière, comptable ou de contrôle légal des comptes et étant indépendant.

## Un calendrier annuel type

| Séance | Thèmes |
|---|---|
| février-mars | comptes annuels, rapport des commissaires aux comptes, contrôle interne de l'exercice |
| mai-juin | cartographie des risques, plan d'audit, suivi des recommandations |
| septembre | comptes semestriels, missions d'audit réalisées |
| novembre-décembre | plan d'audit de l'année suivante, budget de l'audit, revue des risques |

## L'information dont il a besoin

- une synthèse des risques majeurs et de leur évolution ;
- les résultats des missions d'audit interne, avec leur notation ;
- l'état des recommandations, en particulier celles en retard ;
- les incidents significatifs et les fraudes ;
- les points d'attention des commissaires aux comptes ;
- l'avancement du plan d'audit.

## Les bonnes pratiques

1. Des dossiers envoyés au moins une semaine avant la séance.
2. Un format stable d'une séance à l'autre.
3. Un temps d'échange avec l'audit interne et les commissaires aux comptes hors de la présence de la direction.
4. Un suivi des demandes du comité d'une séance à l'autre.
5. Une autoévaluation annuelle du fonctionnement du comité.

## Produire le dossier sans effort

Lorsque risques, missions, recommandations et incidents sont suivis dans un même outil, le dossier du comité se génère à partir de données à jour, toujours dans la même structure. Le temps de préparation passe de plusieurs jours à quelques heures, consacrées à l'analyse.
""",
    faq=[
        ("Le comité d'audit peut-il auditionner le responsable de l'audit interne seul ?", "C'est une bonne pratique largement recommandée : elle garantit l'indépendance de l'audit interne."),
        ("Combien de séances par an ?", "Quatre séances constituent une pratique courante ; la fréquence dépend de la taille et de la complexité de l'entité."),
    ],
    modules=['pilotage', 'audit', 'recommandations', 'cartographie', 'incidents'],
    liens=['tableau-de-bord-comite-audit-indicateurs', 'ohada-comite-audit-societe-anonyme', 'commissaires-aux-comptes-attentes-controle-interne'],
),
dict(
    slug='audit-rgpd-mission-audit-interne',
    titre="Audit RGPD : conduire une mission d'audit interne",
    description="Objectifs, programme de travail, tests et constats types : comment l'audit interne conduit une mission sur la conformité au RGPD et à la protection des données.",
    h1="Audit RGPD : conduire une mission d'audit interne sur la protection des données",
    chapo="La conformité au RGPD est désormais un domaine d'audit à part entière. Voici comment l'audit interne peut conduire une mission utile, centrée sur les risques et sur l'effectivité des mesures, pas seulement sur la documentation.",
    categorie='audit-interne', cible='france',
    mots="audit RGPD, mission audit protection des données, programme de travail audit RGPD, audit interne conformité RGPD",
    corps="""
## Les objectifs de la mission

Donner à la direction une assurance raisonnable que :

- les traitements de données personnelles sont identifiés et documentés ;
- les principes du RGPD (licéité, minimisation, limitation de la conservation, sécurité) sont appliqués ;
- les droits des personnes sont respectés dans les délais ;
- les sous-traitants sont encadrés ;
- les violations de données sont détectées, traitées et notifiées si nécessaire ;
- la gouvernance (délégué à la protection des données, politique, formation) fonctionne.

## La préparation

Recueillir le registre des traitements, les analyses d'impact, la politique de protection des données, les contrats de sous-traitance, le registre des violations, les rapports du délégué à la protection des données. Identifier les traitements à risque élevé : données de santé, données de mineurs, surveillance, profilage, transferts hors de l'Union.

## Un programme de travail type

| Thème | Tests |
|---|---|
| registre | comparer le registre aux traitements réellement observés dans deux directions |
| base légale | vérifier pour un échantillon de traitements la base légale et l'information des personnes |
| conservation | tester la purge effective des données au-delà des durées prévues |
| sécurité | revue des habilitations sur deux applications sensibles |
| sous-traitants | vérifier les clauses de cinq contrats de sous-traitance |
| droits | tester le traitement de demandes d'accès reçues sur la période |
| violations | rapprocher incidents de sécurité et registre des violations |
| gouvernance | entretien avec le délégué, examen de ses rapports et de son positionnement |

## Les constats les plus fréquents

- registre incomplet, ne couvrant pas les traitements locaux (fichiers Excel, outils métiers) ;
- durées de conservation définies mais non appliquées ;
- habilitations trop larges, comptes d'anciens collaborateurs actifs ;
- contrats de sous-traitance anciens, sans clauses à jour ;
- incidents de sécurité non analysés sous l'angle des données personnelles.

## Rédiger des recommandations utiles

Chaque constat suit la structure critère, constat, cause, conséquence, recommandation. Les recommandations doivent être concrètes, priorisées et confiées à un responsable avec une échéance. Les plus importantes concernent souvent la purge des données et la revue des habilitations, car elles réduisent directement l'exposition.

## Suivre et réutiliser

La mission sera reconduite : un programme de travail conservé dans l'outil d'audit, réutilisable et améliorable, et un suivi des recommandations jusqu'à leur clôture, permettent de mesurer les progrès d'une mission à l'autre.
""",
    faq=[
        ("L'audit interne peut-il auditer le délégué à la protection des données ?", "Oui : il évalue l'efficacité du dispositif dans son ensemble, y compris la fonction de délégué, tout en respectant son indépendance."),
        ("Faut-il des compétences techniques ?", "Pour les tests de sécurité, un appui de la sécurité informatique ou d'un expert est utile ; le reste relève des méthodes classiques d'audit."),
    ],
    modules=['audit', 'rgpd', 'recommandations', 'controle_interne'],
    liens=['conformite-rgpd-logiciel', 'revue-des-habilitations-acces', 'rediger-constat-audit-critere-cause-consequence', 'programme-de-travail-audit'],
),
]
