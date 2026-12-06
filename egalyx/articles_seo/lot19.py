"""Lot 19 — finances publiques (1/2)."""

ARTICLES = [
dict(
    slug='controle-execution-budgetaire-tests-anomalies',
    titre="Exécution budgétaire : 12 tests pour détecter les anomalies",
    description="Dépassements de crédits, engagements fractionnés, paiements sans service fait, doublons, fin d'exercice : douze tests sur les données d'exécution budgétaire.",
    h1="Contrôle de l'exécution budgétaire : douze tests pour détecter les anomalies",
    chapo="Les systèmes intégrés de gestion budgétaire produisent des données riches sur chaque étape de la dépense. Les analyser permet aux contrôleurs, inspecteurs et auditeurs internes de détecter les anomalies sur toute la population, et non sur quelques dossiers.",
    categorie='audit-interne', cible='afrique',
    mots="contrôle exécution budgétaire, tests anomalies dépense publique, audit dépense publique, analyse données budgétaires",
    corps="""
## Les données utiles

- crédits ouverts et modifications (virements, transferts, annulations) ;
- engagements, liquidations, ordonnancements, paiements, avec dates, montants, bénéficiaires, imputations ;
- référentiel des fournisseurs et bénéficiaires ;
- marchés et bons de commande.

## Douze tests

| N° | Test | Anomalie recherchée |
|---|---|---|
| 1 | engagements supérieurs aux crédits disponibles | dépassement de crédits |
| 2 | engagements successifs au même fournisseur, même objet, juste sous un seuil | fractionnement |
| 3 | liquidation sans attestation de service fait | paiement sans service fait |
| 4 | même bénéficiaire, même montant, même référence | double paiement |
| 5 | engagements concentrés dans les dernières semaines de l'exercice | précipitation de fin d'année |
| 6 | dépenses imputées sur des lignes sans rapport avec leur objet | imputation erronée |
| 7 | délais anormalement courts entre engagement et paiement | contournement des contrôles |
| 8 | délais anormalement longs entre service fait et paiement | arriérés |
| 9 | bénéficiaires créés puis payés rapidement | bénéficiaire fictif possible |
| 10 | paiements à des bénéficiaires partageant un compte bancaire | fraude possible |
| 11 | dépenses payées sans engagement préalable (régularisations) | procédure non respectée |
| 12 | virements de crédits répétés vers les mêmes lignes | contournement de l'autorisation budgétaire |

## Le traitement des résultats

Chaque alerte est examinée : explication légitime (urgence documentée, procédure dérogatoire autorisée), erreur à corriger, ou anomalie à approfondir. Les conclusions sont documentées et les faiblesses de contrôle donnent lieu à des recommandations.

## Qui peut utiliser ces tests

- les services d'audit interne des ministères et des institutions ;
- les inspections générales ;
- les contrôleurs budgétaires et financiers, dans le cadre de leur contrôle a posteriori ;
- les responsables de programmes, pour piloter leur exécution.

## Du contrôle ponctuel à la surveillance continue

Les tests les plus utiles gagnent à être programmés mensuellement : les anomalies sont détectées en cours d'exercice, quand il est encore possible de corriger. Dans Egalyx, le module d'analyse de données et les analyses programmées permettent cette surveillance, en complément du module budget.
""",
    faq=[
        ("Faut-il un accès direct au système budgétaire ?", "Des extractions régulières suffisent pour la plupart des tests, à condition d'en contrôler l'exhaustivité."),
        ("Une alerte prouve-t-elle une irrégularité ?", "Non, elle signale une opération à examiner ; seule l'analyse permet de conclure."),
    ],
    modules=['analyse', 'budget', 'audit', 'recommandations'],
    liens=['fractionnement-commandes-publiques-detection', 'doubles-paiements-detection', 'controle-financier-controle-budgetaire-cote-divoire', 'logiciel-controle-budgetaire-finances-publiques'],
),
dict(
    slug='fractionnement-commandes-publiques-detection',
    titre="Fractionnement des commandes publiques : le détecter",
    description="Qu'est-ce que le fractionnement, pourquoi il est interdit, comment le détecter par analyse de données et quels contrôles le préviennent dans les achats publics.",
    h1="Fractionnement des commandes publiques : le comprendre, le détecter, le prévenir",
    chapo="Découper un achat en plusieurs commandes pour rester sous les seuils de mise en concurrence est une irrégularité fréquente dans les achats publics. Elle prive l'administration de la concurrence et peut masquer du favoritisme.",
    categorie='audit-interne', cible='afrique',
    mots="fractionnement commandes publiques, saucissonnage marchés publics, détection fractionnement, seuils marchés publics",
    corps="""
## Le principe

Les codes des marchés publics fixent des seuils au-delà desquels une procédure de mise en concurrence formalisée est obligatoire. Le fractionnement consiste à diviser un besoin homogène en plusieurs commandes inférieures aux seuils. Les codes l'interdisent généralement explicitement ; en Côte d'Ivoire, le code des marchés publics issu de l'ordonnance 2019-679 encadre les seuils et les procédures.

## Pourquoi c'est un risque

- perte du bénéfice de la concurrence (prix, qualité) ;
- favoritisme envers un fournisseur ;
- contournement des contrôles a priori associés aux procédures formalisées ;
- risque de corruption.

## Les signaux d'alerte

- plusieurs commandes au même fournisseur, pour des objets similaires, sur une courte période, chacune juste sous un seuil ;
- commandes de même objet passées par plusieurs services pour le même besoin ;
- montants cumulés annuels par fournisseur et par nature dépassant largement le seuil ;
- concentration de commandes en fin d'exercice.

## La détection par analyse de données

1. Regrouper les engagements par fournisseur et par nature de dépense (ou code de la nomenclature).
2. Calculer les cumulés sur des périodes glissantes (un mois, un trimestre, l'exercice).
3. Repérer les groupes dont chaque commande est sous le seuil et dont le cumul le dépasse.
4. Examiner les dossiers correspondants : besoin homogène ou réellement distinct ?

## La prévention

- une programmation annuelle des achats par nature, pour apprécier les seuils sur l'ensemble du besoin ;
- une nomenclature des achats homogènes ;
- un contrôle des cumuls par le service des marchés ;
- une sensibilisation des services acheteurs ;
- des tests d'analyse de données réguliers.

## Les suites

Un fractionnement avéré donne lieu à une recommandation de programmation et de contrôle ; s'il révèle un favoritisme ou une corruption, il relève des procédures disciplinaires ou judiciaires prévues.

## Programmer le test

Le test de fractionnement est l'un des plus utiles pour l'audit interne des ministères et des établissements publics. Programmé mensuellement, il détecte les dérives en cours d'exercice.
""",
    faq=[
        ("Le fractionnement est-il toujours intentionnel ?", "Pas toujours : il résulte parfois d'une mauvaise programmation des besoins ; il reste une irrégularité à corriger."),
        ("Sur quelle période apprécier le fractionnement ?", "Selon les règles du code applicable, souvent sur l'exercice budgétaire et pour des besoins de même nature."),
    ],
    modules=['analyse', 'audit', 'budget', 'controle_interne'],
    liens=['controle-execution-budgetaire-tests-anomalies', 'marches-publics-risques-fraude-controles', 'detection-fraude-analyse-donnees'],
),
dict(
    slug='audit-performance-programmes-budgetaires',
    titre="Audit de performance des programmes budgétaires : méthode",
    description="Objectifs, indicateurs, fiabilité des données, efficacité, efficience : la méthode d'audit de performance des programmes budgétaires.",
    h1="Audit de performance des programmes budgétaires : la méthode",
    chapo="Avec le budget programme, les responsables de programmes s'engagent sur des objectifs et des indicateurs de performance. L'audit de performance vérifie que ces engagements sont pertinents, mesurés de façon fiable et atteints de façon efficiente.",
    categorie='audit-interne', cible='afrique',
    mots="audit de performance programme budgétaire, budget programme performance, rapport annuel de performance, audit LOLF",
    corps="""
## Le cadre

Les directives de l'UEMOA de 2009, transposées notamment en Côte d'Ivoire par la LOLF n° 2014-336, ont instauré le budget en mode programmes : chaque programme a un responsable, des objectifs, des indicateurs et rend compte dans un rapport annuel de performance. Le contrôle de la performance relève des corps de contrôle, des services d'audit interne et de la Cour des comptes.

## Les questions de l'audit de performance

1. **Pertinence** : les objectifs reflètent-ils la finalité du programme ?
2. **Qualité des indicateurs** : mesurent-ils réellement l'atteinte de l'objectif ? sont-ils sensibles à l'action du programme ?
3. **Fiabilité des données** : les valeurs déclarées sont-elles exactes et documentées ?
4. **Efficacité** : les objectifs sont-ils atteints ?
5. **Efficience** : les résultats sont-ils obtenus à un coût raisonnable ?
6. **Pilotage** : le responsable de programme dispose-t-il des moyens et informations pour piloter ?

## La vérification de la fiabilité des données

C'est souvent le point faible : des indicateurs calculés de façon variable d'une année à l'autre, sans source documentée. L'auditeur vérifie :

- la fiche de documentation de l'indicateur (définition, formule, source, fréquence) ;
- la chaîne de collecte, du terrain au rapport ;
- un échantillon de données sources ;
- la cohérence entre années.

## Les constats fréquents

- trop d'indicateurs, peu exploités ;
- indicateurs d'activité plutôt que de résultat ;
- cibles non fondées ;
- données non fiables ou non documentées ;
- absence de lien entre performance et allocation des crédits.

## Les recommandations type

- réduire et recentrer les indicateurs ;
- documenter chaque indicateur ;
- instaurer un contrôle de la qualité des données ;
- intégrer les indicateurs au dialogue de gestion.

## Outiller le pilotage

Un outil où les objectifs, indicateurs, valeurs, sources, risques du programme et recommandations d'audit sont reliés aide les responsables de programmes à piloter et à rendre compte, et les auditeurs à vérifier.
""",
    faq=[
        ("Qui réalise les audits de performance ?", "Selon les pays : inspections générales, services d'audit interne, Cour des comptes."),
        ("Un indicateur d'activité est-il un mauvais indicateur ?", "Il est utile au pilotage interne, mais ne suffit pas à mesurer la performance au sens des résultats obtenus."),
    ],
    modules=['audit', 'budget', 'kri', 'pilotage', 'recommandations'],
    liens=['lolf-cote-divoire-budget-programme-controle', 'directives-uemoa-finances-publiques-2009', 'taux-execution-budgetaire-indicateurs', 'tableau-de-bord-ministere-pilotage'],
),
dict(
    slug='arrieres-paiement-etat-suivi',
    titre="Arriérés de paiement de l'État : les suivre et les prévenir",
    description="Définition, causes, mesure, prévention, apurement : maîtriser les arriérés de paiement intérieurs, côté administration et côté entreprises.",
    h1="Arriérés de paiement de l'État : les mesurer, les prévenir, les apurer",
    chapo="Les arriérés de paiement intérieurs pèsent sur la trésorerie des entreprises, sur l'économie et sur la crédibilité de l'État. Leur maîtrise repose sur une bonne information et sur des contrôles tout au long de la chaîne de la dépense.",
    categorie='gouvernance-rse', cible='afrique',
    mots="arriérés de paiement État, arriérés intérieurs, délais de paiement administration, dette fournisseurs État",
    corps="""
## Qu'est-ce qu'un arriéré

Un arriéré est une dépense dont le service a été fait et liquidé, mais qui n'a pas été payée dans le délai réglementaire ou contractuel. Les définitions précises (délai retenu, étapes concernées) varient selon les cadres nationaux et les programmes avec les partenaires financiers.

## Les causes

- engagements au-delà des ressources de trésorerie disponibles ;
- dépenses engagées hors du circuit budgétaire ;
- programmation de la trésorerie insuffisante ;
- retards dans la chaîne (liquidation, ordonnancement, prise en charge comptable) ;
- contentieux et dossiers incomplets.

## Les mesurer

- recensement des dépenses liquidées non payées, par ancienneté ;
- recensement des dettes hors circuit (factures non engagées) ;
- délais moyens par étape de la chaîne de la dépense ;
- suivi par ministère, par programme, par catégorie de créanciers.

## Les prévenir

- plan d'engagement aligné sur le plan de trésorerie ;
- régulation des engagements en cours d'année ;
- interdiction et contrôle des engagements hors circuit ;
- suivi des délais à chaque étape ;
- publication régulière des données sur les arriérés.

## Les apurer

Un plan d'apurement fondé sur un audit des créances (pour écarter les créances non fondées), une priorisation transparente et un calendrier tenu.

## Pour les entreprises créancières

- suivre les créances publiques par ancienneté et par administration ;
- conserver les preuves de service fait et les dossiers complets ;
- suivre l'avancement des dossiers dans la chaîne ;
- intégrer le risque à la cartographie et au plan de trésorerie.

## Les indicateurs

- stock d'arriérés et évolution ;
- délais moyens de paiement ;
- part des dépenses hors circuit ;
- dossiers en attente par étape.

## Outiller le suivi

Côté administration, l'analyse des données d'exécution budgétaire et des tableaux de bord par ministère ; côté entreprise, un suivi du risque client dans l'outil de gestion des risques. Dans les deux cas, la visibilité est la première condition de la maîtrise.
""",
    faq=[
        ("À partir de quand une dépense devient-elle un arriéré ?", "Selon la définition retenue dans le cadre national, en général au-delà d'un délai après la liquidation ou l'échéance contractuelle."),
        ("Une entreprise peut-elle réclamer des intérêts de retard à l'État ?", "Cela dépend du cadre juridique et des contrats ; un conseil juridique est nécessaire."),
    ],
    modules=['budget', 'analyse', 'kri', 'pilotage'],
    liens=['controle-execution-budgetaire-tests-anomalies', 'risque-credit-clients-impayes', 'comptable-public-risques-responsabilite'],
),
dict(
    slug='taux-execution-budgetaire-indicateurs',
    titre="Taux d'exécution budgétaire : indicateurs et pièges",
    description="Taux d'engagement, de liquidation, de paiement, délais, concentration en fin d'année : les indicateurs d'exécution budgétaire et la manière de les interpréter.",
    h1="Taux d'exécution budgétaire : les bons indicateurs et leurs pièges",
    chapo="Le taux d'exécution est l'indicateur le plus suivi des finances publiques, mais aussi l'un des plus mal interprétés. Un taux élevé n'est pas toujours une bonne nouvelle ; un taux faible n'est pas toujours une mauvaise gestion.",
    categorie='kri', cible='afrique',
    mots="taux d'exécution budgétaire, indicateurs exécution du budget, suivi exécution budgétaire, pilotage budgétaire ministère",
    corps="""
## Les indicateurs de base

| Indicateur | Calcul |
|---|---|
| taux d'engagement | engagements / crédits ouverts |
| taux de liquidation | liquidations / crédits ouverts |
| taux d'ordonnancement | ordonnancements / crédits ouverts |
| taux de paiement | paiements / crédits ouverts |
| taux de consommation des crédits de paiement | paiements / crédits de paiement |

## Les indicateurs complémentaires

- **profil infra-annuel** : répartition de l'exécution par mois ou trimestre ;
- **concentration de fin d'année** : part des engagements du dernier trimestre ;
- **délais** : entre engagement et liquidation, liquidation et paiement ;
- **restes à payer** : liquidé non payé ;
- **taux d'exécution physique** des projets d'investissement, comparé au taux financier.

## Les pièges d'interprétation

1. **Un taux élevé peut cacher une précipitation de fin d'année** : engagements en masse en décembre, dépenses peu utiles ou mal préparées.
2. **Un taux d'engagement élevé avec un taux de paiement faible** signale des arriérés en formation.
3. **Un taux financier élevé avec un taux physique faible** sur un projet signale des avances non justifiées ou des travaux surévalués.
4. **Un taux faible** peut résulter de régulations décidées par les finances, de crédits ouverts tardivement, ou de difficultés de passation, et pas d'une mauvaise gestion.

## Les bonnes pratiques de suivi

- suivre mensuellement, par programme et par nature de dépense ;
- comparer avec le plan d'engagement ;
- analyser les écarts avec les responsables de programmes ;
- croiser exécution financière et résultats (indicateurs de performance).

## Le lien avec les risques

Une sous-exécution persistante peut révéler des risques : passation des marchés bloquée, capacités insuffisantes, projet mal préparé. Une surexécution peut révéler des engagements hors programmation. Ces signaux alimentent la cartographie des risques du ministère.

## Des tableaux de bord à jour

Un module budget qui suit l'exécution par programme, action et nature, avec des alertes sur les écarts au plan, et un tableau de bord pour le responsable de programme et le ministre, transforme ces indicateurs en outils de pilotage.
""",
    faq=[
        ("Quel est le bon taux d'exécution ?", "Il n'existe pas de taux idéal ; il faut l'interpréter avec le profil infra-annuel, les délais et les résultats obtenus."),
        ("Pourquoi suivre le profil mensuel ?", "Pour repérer la concentration de fin d'année et les retards de démarrage, qui sont des risques de mauvaise utilisation des crédits."),
    ],
    modules=['budget', 'kri', 'pilotage', 'alerte'],
    liens=['tableau-de-bord-ministere-pilotage', 'audit-performance-programmes-budgetaires', 'arrieres-paiement-etat-suivi'],
),
dict(
    slug='controle-interne-budgetaire-ministere',
    titre="Contrôle interne budgétaire dans un ministère : mise en place",
    description="Risques budgétaires, acteurs, contrôles clés, contrôle modulé : mettre en place le contrôle interne budgétaire d'un ministère.",
    h1="Mettre en place le contrôle interne budgétaire dans un ministère",
    chapo="Le budget programme donne plus de liberté aux gestionnaires, en contrepartie d'une responsabilité accrue. Le contrôle interne budgétaire est le dispositif qui leur permet de maîtriser les risques de la programmation, de l'exécution et de la reddition des comptes.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne budgétaire, contrôle interne ministère, maîtrise des risques budgétaires, responsable de programme contrôle interne",
    corps="""
## Les objectifs

- la qualité de la programmation et de la budgétisation ;
- la soutenabilité de l'exécution (pas d'engagement au-delà des ressources) ;
- la régularité des opérations ;
- la fiabilité de la comptabilité budgétaire et des informations de performance.

## Les acteurs

| Acteur | Rôle |
|---|---|
| responsable de programme | pilote son programme et le contrôle interne associé |
| direction des affaires administratives et financières | coordonne, met en œuvre les procédures |
| contrôle financier ou budgétaire | contrôle selon les textes (a priori, modulé) |
| audit interne ou inspection | évalue le dispositif |
| comptable public | contrôle la régularité avant paiement |

## La démarche

### 1. Cartographier les risques budgétaires

Par étape : programmation, mise en place des crédits, engagement, liquidation, paiement, reddition des comptes. Exemples : sous-estimation des dépenses obligatoires, engagements hors programmation, service fait non vérifié, imputations erronées.

### 2. Définir les contrôles clés

- validation de la programmation par le responsable de programme ;
- plan d'engagement et suivi mensuel ;
- contrôle de disponibilité des crédits ;
- certification du service fait par une personne habilitée ;
- revue des imputations ;
- rapprochements périodiques entre comptabilité budgétaire et comptable.

### 3. Organiser et documenter

Organigramme fonctionnel, délégations, procédures écrites, traçabilité des contrôles.

### 4. Piloter

Indicateurs d'exécution, anomalies détectées, plans d'action, reporting au responsable de programme et au secrétaire général.

### 5. Évaluer

Missions d'audit interne sur les processus budgétaires, suivi des recommandations.

## Le contrôle modulé

Dans les cadres issus des directives de l'UEMOA, le contrôle financier a priori peut être allégé pour les gestionnaires dont le contrôle interne est jugé fiable. Un contrôle interne documenté devient donc un levier d'autonomie pour les ministères.

## Outiller

Cartographie, contrôles, exécution budgétaire, audits et recommandations dans un même outil permettent au responsable de programme de démontrer la qualité de son dispositif, condition d'un contrôle allégé.
""",
    faq=[
        ("Qui est responsable du contrôle interne budgétaire ?", "Le responsable de programme pour son programme, avec la coordination de la direction financière du ministère."),
        ("Le contrôle interne remplace-t-il le contrôle financier ?", "Non, mais un contrôle interne fiable peut justifier un allègement du contrôle a priori selon les textes."),
    ],
    modules=['budget', 'controle_interne', 'cartographie', 'audit', 'pilotage'],
    liens=['controle-financier-controle-budgetaire-cote-divoire', 'lolf-cote-divoire-budget-programme-controle', 'controle-interne-comptable-financier-secteur-public', 'logiciel-controle-budgetaire-finances-publiques'],
),
dict(
    slug='collectivites-territoriales-afrique-risques',
    titre="Collectivités territoriales en Afrique : risques et contrôle",
    description="Budget, recettes propres, marchés, patrimoine, état civil, gouvernance locale : les risques des communes et régions d'Afrique francophone et les contrôles clés.",
    h1="Collectivités territoriales en Afrique francophone : risques et contrôle interne",
    chapo="Communes, régions, districts : avec la décentralisation, les collectivités gèrent des budgets et des services de plus en plus importants. Leurs moyens de contrôle restent souvent limités, alors que les risques sont réels.",
    categorie='controle-interne', cible='afrique',
    mots="risques collectivités territoriales Afrique, contrôle interne commune, gestion des risques mairie, audit collectivités locales",
    corps="""
## Le cadre

La directive de l'UEMOA n° 01/2011 portant régime financier des collectivités territoriales, transposée par les États membres, fixe les principes de la gestion financière locale. Les collectivités sont soumises à la tutelle de l'État et au contrôle des juridictions financières.

## Les risques principaux

| Domaine | Risques |
|---|---|
| budget | prévisions de recettes surestimées, dépenses obligatoires sous-évaluées |
| recettes propres | assiette mal recensée, recouvrement faible, détournements de régies |
| dépenses | engagements hors budget, paiements sans service fait |
| marchés | fractionnement, favoritisme |
| patrimoine | biens non inventoriés, occupations sans titre |
| état civil et services | actes irréguliers, recettes non reversées |
| gouvernance | conflits d'intérêts, décisions non conformes |

## Les contrôles clés

- budget fondé sur des recettes réalistes (historique d'exécution) ;
- recensement de l'assiette fiscale locale ;
- contrôle des régies de recettes (carnets à souches, versements, inventaires de caisse) ;
- engagement préalable et certification du service fait ;
- programmation des achats et respect des seuils ;
- inventaire du patrimoine ;
- comptes rendus réguliers au conseil.

## Les indicateurs

- taux de réalisation des recettes propres ;
- taux d'exécution des dépenses d'investissement ;
- écarts constatés dans les régies ;
- délais de paiement des fournisseurs ;
- recommandations de la tutelle et des juridictions en retard.

## Démarrer avec des moyens limités

1. Identifier les dix risques principaux avec l'exécutif et le receveur.
2. Sécuriser en priorité les recettes et les régies.
3. Mettre en place un suivi mensuel de l'exécution budgétaire.
4. Suivre les recommandations des contrôles.

## Un outil adapté aux collectivités

Un outil en ligne, simple, qui relie risques, contrôles, budget et recommandations, permet à une collectivité de structurer son dispositif sans équipe dédiée importante. Egalyx est utilisé par des acteurs publics en France et en Côte d'Ivoire, et se paramètre selon le contexte de chaque collectivité.
""",
    faq=[
        ("Quel texte encadre les finances des collectivités dans l'UEMOA ?", "La directive n° 01/2011/CM/UEMOA portant régime financier des collectivités territoriales, transposée dans chaque État."),
        ("Par où commencer le contrôle interne d'une commune ?", "Souvent par les recettes propres et les régies, où les risques de pertes sont les plus directs."),
    ],
    modules=['budget', 'controle_interne', 'cartographie', 'recommandations'],
    liens=['recettes-propres-collectivites-mobilisation', 'logiciel-gestion-risques-collectivites', 'directives-uemoa-finances-publiques-2009'],
),
dict(
    slug='recettes-propres-collectivites-mobilisation',
    titre="Recettes propres des collectivités : mobiliser et sécuriser",
    description="Recensement de l'assiette, régies, mobile money, contrôles des encaissements, indicateurs : mobiliser et sécuriser les recettes propres des communes et régions.",
    h1="Recettes propres des collectivités : mieux les mobiliser et les sécuriser",
    chapo="Les recettes propres (taxes locales, droits de marché, redevances) conditionnent l'autonomie des collectivités. Elles souffrent souvent d'une assiette mal connue et de pertes au recouvrement. Des mesures simples améliorent nettement les rendements.",
    categorie='controle-interne', cible='afrique',
    mots="recettes propres collectivités, mobilisation recettes locales, régies de recettes, taxes communales recouvrement",
    corps="""
## Les causes de faibles recettes

- assiette incomplète : contribuables et activités non recensés ;
- tarifs non actualisés ;
- recouvrement insuffisant ;
- pertes dans les régies (tickets non remis, encaissements non reversés) ;
- exonérations non justifiées.

## Connaître l'assiette

- recensement des activités économiques, des marchés, des panneaux, des occupations du domaine public ;
- fichier des contribuables à jour ;
- croisement avec d'autres sources (registres, services de l'État).

## Sécuriser les encaissements

| Mesure | Effet |
|---|---|
| tickets et quittances numérotés, contrôlés | traçabilité de chaque encaissement |
| paiement par mobile money ou banque | réduction des espèces |
| versements fréquents des régisseurs | limitation des encaisses |
| contrôles inopinés des régies | dissuasion |
| rotation des collecteurs | réduction des collusions |
| rapprochement tickets émis / encaissements / versements | détection des écarts |

## Le paiement numérique

Le paiement des taxes locales par mobile money se développe dans plusieurs pays d'Afrique de l'Ouest. Il réduit les manipulations d'espèces, améliore la traçabilité et facilite le suivi en temps réel, à condition de rapprocher régulièrement les relevés de l'opérateur et la comptabilité.

## Les indicateurs

- recettes propres par habitant et évolution ;
- taux de recouvrement par catégorie de taxe ;
- écarts constatés dans les régies ;
- part des encaissements numériques ;
- nombre de contribuables recensés.

## Suivre comme un risque

La faiblesse des recettes propres est un risque majeur pour une collectivité : elle doit figurer dans sa cartographie, avec des actions, des responsables et des indicateurs suivis par l'exécutif. Un outil simple permet de suivre ces actions et les contrôles des régies dans la durée.
""",
    faq=[
        ("Le mobile money supprime-t-il les risques de fraude ?", "Il les réduit fortement sur les espèces, mais impose de nouveaux contrôles : rapprochements, gestion des comptes marchands, habilitations."),
        ("Qui contrôle les régies de recettes ?", "Le comptable public de rattachement et l'ordonnateur, avec les contrôles prévus par les textes."),
    ],
    modules=['controle_interne', 'budget', 'kri', 'plans'],
    liens=['collectivites-territoriales-afrique-risques', 'controle-caisse-tresorerie', 'logiciel-gestion-risques-collectivites'],
),
dict(
    slug='depenses-investissement-public-suivi',
    titre="Investissement public : suivre l'exécution et les risques",
    description="Maturité des projets, passation, exécution physique et financière, réception : suivre l'investissement public et maîtriser ses risques.",
    h1="Dépenses d'investissement public : suivre l'exécution et maîtriser les risques",
    chapo="Routes, écoles, centres de santé : les investissements publics conditionnent le développement, mais leur exécution est souvent lente et coûteuse. Le suivi conjoint de l'exécution physique, financière et des risques améliore leur efficacité.",
    categorie='gouvernance-rse', cible='afrique',
    mots="suivi investissement public, exécution des projets d'investissement, gestion des investissements publics, PIP",
    corps="""
## Les risques par phase

| Phase | Risques |
|---|---|
| sélection | projets non matures, études insuffisantes, choix non fondés |
| budgétisation | coûts sous-estimés, financement incomplet |
| passation | retards, contentieux, offres anormalement basses |
| exécution | retards, avenants, qualité, avances non justifiées |
| réception | réserves non levées, ouvrage non conforme |
| exploitation | absence de budget d'entretien et de fonctionnement |

## La maturité des projets

Inscrire au budget un projet dont les études, le foncier et le financement ne sont pas prêts conduit à des crédits non consommés et à des retards. Une grille de maturité, appliquée avant l'inscription, est une mesure simple et efficace.

## Le suivi physique et financier

- avancement physique mesuré par des rapports de contrôle indépendants ;
- avancement financier issu de l'exécution budgétaire ;
- écart entre les deux, analysé ;
- avenants cumulés et leur justification ;
- respect du calendrier.

## Les indicateurs du portefeuille

- taux d'exécution des crédits d'investissement ;
- projets en retard de plus de six mois ;
- coût final comparé au coût initial ;
- projets réceptionnés avec réserves non levées ;
- projets sans budget d'entretien prévu.

## La redevabilité

Les citoyens, les parlements et les bailleurs attendent des informations sur l'avancement des projets. Une publication régulière, appuyée sur des données fiables, renforce la confiance et la discipline.

## Relier projets et risques

Chaque projet majeur a son registre de risques ; les risques significatifs remontent dans la cartographie du ministère. L'audit interne cible ses missions sur les projets les plus risqués. Un outil qui relie budget, risques, indicateurs et recommandations facilite ce pilotage.
""",
    faq=[
        ("Qu'est-ce qu'un projet mature ?", "Un projet dont les études, le foncier, le financement et les procédures sont suffisamment avancés pour démarrer l'exécution dans l'année."),
        ("Pourquoi comparer avancement physique et financier ?", "Un écart important peut révéler des avances non justifiées, des surévaluations ou des retards masqués."),
    ],
    modules=['budget', 'cartographie', 'kri', 'audit', 'pilotage'],
    liens=['risques-projets-grands-chantiers', 'taux-execution-budgetaire-indicateurs', 'gestion-risques-infrastructures-routieres-entretien'],
),
dict(
    slug='audit-subventions-etablissements-publics',
    titre="Audit des subventions aux établissements publics",
    description="Conventions, octroi, utilisation des fonds, justification, résultats : la méthode d'audit des subventions versées aux organismes publics.",
    h1="Auditer les subventions versées aux établissements publics et organismes",
    chapo="Une part importante des budgets publics transite par des subventions à des établissements publics, des agences, des associations. Leur utilisation conforme et efficace est un enjeu de bonne gestion souvent insuffisamment contrôlé.",
    categorie='audit-interne', cible='afrique',
    mots="audit des subventions, contrôle subventions établissements publics, utilisation des fonds publics, convention de subvention",
    corps="""
## Les risques

- subvention versée sans convention ni objectifs ;
- utilisation des fonds pour d'autres objets ;
- cumul de financements pour la même action ;
- justification insuffisante ou tardive ;
- absence de suivi des résultats ;
- trésorerie excédentaire accumulée par le bénéficiaire.

## Les points de contrôle

### Côté administration qui subventionne

- existence d'une convention précisant objet, montant, conditions, indicateurs, modalités de justification ;
- conformité de l'octroi aux règles (autorisation budgétaire, compétence) ;
- versements échelonnés selon l'avancement ;
- réception et examen des comptes rendus ;
- suivi des résultats et décision sur les subventions suivantes.

### Côté bénéficiaire

- comptabilisation et suivi distinct des fonds ;
- dépenses conformes à l'objet ;
- respect des règles d'achat applicables ;
- production des comptes rendus financiers et d'activité ;
- reversement des fonds non utilisés si prévu.

## La démarche d'audit

1. Recenser les subventions de la période et les classer par montant et risque.
2. Sélectionner un échantillon.
3. Examiner les conventions et le suivi par l'administration.
4. Vérifier chez le bénéficiaire l'utilisation des fonds (pièces, comptes, réalisations).
5. Apprécier les résultats au regard des objectifs.
6. Formuler des recommandations à l'administration et au bénéficiaire.

## Les constats fréquents

- conventions absentes ou imprécises ;
- comptes rendus non exigés ;
- subventions reconduites automatiquement ;
- trésorerie dormante chez les bénéficiaires.

## Outiller le suivi

Un registre des subventions, relié aux risques, aux contrôles et aux recommandations, permet à l'administration de suivre les conventions et les justifications, et à l'audit de cibler ses contrôles.
""",
    faq=[
        ("Une subvention doit-elle toujours faire l'objet d'une convention ?", "C'est une bonne pratique au-delà d'un certain montant, et souvent une obligation fixée par les textes applicables."),
        ("Que faire des fonds non utilisés ?", "Ils sont reversés ou reportés selon les termes de la convention et les règles applicables."),
    ],
    modules=['audit', 'budget', 'recommandations', 'controle_interne'],
    liens=['controle-interne-etablissements-publics-nationaux', 'inspection-generale-audit-interne-administration', 'cour-des-comptes-preparer-controle'],
),
]
