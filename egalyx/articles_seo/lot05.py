"""Lot 5 — secteur public, gouvernance et anticorruption en Afrique francophone."""

ARTICLES = [
dict(
    slug='directives-uemoa-finances-publiques-2009',
    titre="Directives UEMOA de 2009 sur les finances publiques",
    description="Code de transparence, lois de finances, comptabilité publique : les directives UEMOA de 2009 et ce qu'elles changent pour le contrôle interne et l'audit public.",
    h1="Les directives UEMOA de 2009 sur les finances publiques : ce qu'elles changent pour le contrôle",
    chapo="En 2009, le Conseil des ministres de l'UEMOA a adopté un ensemble de directives qui a fait basculer les États membres vers le budget-programme. Leur transposition a profondément modifié le rôle du contrôle interne et de l'audit dans l'administration.",
    categorie='audit-interne', cible='afrique',
    mots="directives UEMOA 2009, directive 06/2009 lois de finances, code de transparence UEMOA, finances publiques UEMOA contrôle interne",
    corps="""
## Le paquet de directives

| Directive | Objet |
|---|---|
| n° 01/2009/CM/UEMOA du 27 mars 2009 | Code de transparence dans la gestion des finances publiques |
| n° 06/2009/CM/UEMOA du 26 juin 2009 | lois de finances |
| n° 07/2009/CM/UEMOA du 26 juin 2009 | règlement général sur la comptabilité publique |
| n° 08/2009/CM/UEMOA du 26 juin 2009 | nomenclature budgétaire de l'État |
| n° 09/2009/CM/UEMOA du 26 juin 2009 | plan comptable de l'État |
| n° 10/2009/CM/UEMOA | tableau des opérations financières de l'État |

Elles ont été complétées par la directive n° 01/2011/CM/UEMOA relative au régime financier des collectivités territoriales et la directive n° 03/2012/CM/UEMOA portant comptabilité des matières.

## Les grandes innovations

### Le budget-programme

Les crédits sont présentés par programmes, chacun confié à un responsable, avec des objectifs et des indicateurs de performance. La logique de moyens laisse place à une logique de résultats.

### La pluriannualité

Documents de programmation budgétaire et économique pluriannuelle, autorisations d'engagement et crédits de paiement.

### La transparence

Le Code de transparence fixe des principes : information du public, clarté des rôles, contrôle externe, sincérité des comptes.

### Le développement du contrôle interne et du contrôle de gestion

Les directives encouragent le développement du contrôle interne et du contrôle de gestion au sein des administrations, et renforcent le rôle du Parlement et des Cours des comptes.

### La déconcentration de l'ordonnancement

Les ministres et responsables de programme deviennent ordonnateurs, ce qui accroît leur responsabilité et le besoin de maîtrise des risques dans chaque ministère.

## Ce que cela change pour les fonctions de contrôle

| Fonction | Évolution |
|---|---|
| inspection générale, audit interne | passer du contrôle de régularité à l'évaluation de la maîtrise des risques et de la performance |
| contrôle financier | contribution à la préparation budgétaire, à l'évaluation de la performance et au contrôle interne |
| responsable de programme | piloter ses risques et rendre compte de ses résultats |
| Cour des comptes | certification des comptes de l'État, contrôle de la performance |

## La transposition dans les États

Chaque État a transposé les directives dans sa loi organique relative aux lois de finances et ses décrets d'application, à son rythme. En Côte d'Ivoire : lois organiques n° 2014-336 et n° 2014-337 du 5 juin 2014, puis décrets du 9 juillet 2014. Le Sénégal, le Burkina Faso, le Bénin, le Mali, le Niger et le Togo ont mené des réformes comparables.

## Mettre en œuvre le contrôle interne dans un ministère

1. Cartographier les risques de chaque programme.
2. Formaliser les procédures clés (engagement, passation des marchés, liquidation, gestion des matières).
3. Définir les contrôles de premier et de second niveau.
4. Analyser régulièrement l'exécution budgétaire.
5. Faire évaluer le dispositif par l'audit interne ou l'inspection.
6. Rendre compte dans les rapports annuels de performance.
""",
    faq=[
        ("Les directives s'appliquent-elles directement ?", "Non : une directive fixe des objectifs que chaque État transpose dans son droit national ; ce sont les lois et décrets nationaux qui s'appliquent."),
        ("Les collectivités territoriales sont-elles concernées ?", "Oui, par la directive n° 01/2011/CM/UEMOA relative au régime financier des collectivités territoriales, transposée par chaque État."),
    ],
    modules=['budget', 'cartographie', 'audit', 'recommandations', 'processus', 'pilotage'],
    liens=['lolf-cote-divoire-budget-programme-controle', 'controle-financier-controle-budgetaire-cote-divoire', 'inspection-generale-audit-interne-administration', 'audit-performance-programmes-budgetaires'],
),
dict(
    slug='cour-des-comptes-preparer-controle',
    titre="Préparer un contrôle de la Cour des comptes : la méthode",
    description="Établissements publics, collectivités, ministères : comment préparer un contrôle de la Cour des comptes, organiser les pièces et suivre ses recommandations.",
    h1="Préparer un contrôle de la Cour des comptes : organisation, pièces et suivi",
    chapo="Un contrôle de la Cour des comptes se prépare bien avant l'arrivée des magistrats. Les organisations qui tiennent leur dispositif de contrôle interne à jour le vivent comme un exercice normal ; les autres, comme une course contre la montre.",
    categorie='audit-interne', cible='afrique',
    mots="contrôle Cour des comptes préparation, Cour des comptes Côte d'Ivoire contrôle, établissement public contrôle juridiction financière, suivi recommandations Cour des comptes",
    corps="""
## Ce que contrôle une juridiction financière

Selon les pays et les textes, la Cour des comptes juge les comptes des comptables publics, contrôle la gestion des ordonnateurs, certifie les comptes de l'État et évalue les politiques publiques. En Côte d'Ivoire, la Cour des comptes est régie par la loi n° 2018-525 du 6 juin 2018 et assiste le Parlement dans le contrôle de l'exécution des lois de finances. En France, la Cour et les chambres régionales et territoriales des comptes contrôlent l'État, ses établissements et les collectivités.

Dans tous les cas, les magistrats examinent la régularité, mais aussi la qualité de la gestion : procédures, contrôle interne, maîtrise des risques, performance.

## Avant l'annonce : tenir son dispositif à jour

- procédures écrites et appliquées ;
- délégations de signature à jour ;
- contrôles internes documentés, avec leurs preuves ;
- marchés publics complets (mise en concurrence, attribution, exécution, réception) ;
- inventaire des biens et comptabilité des matières ;
- suivi des recommandations des contrôles précédents.

## À l'annonce du contrôle

### Désigner un interlocuteur unique

Un coordonnateur qui reçoit les demandes, les répartit, suit les délais et vérifie la cohérence des réponses.

### Organiser les pièces

Un espace de partage structuré par thème, avec un registre des demandes et des réponses transmises.

### Préparer une note de présentation

Organisation, missions, chiffres clés, évolutions récentes, difficultés connues et actions engagées. Reconnaître une faiblesse déjà identifiée et en cours de correction est préférable à la laisser découvrir.

## Pendant le contrôle

| Bonne pratique | Pourquoi |
|---|---|
| répondre dans les délais, par écrit | traçabilité |
| fournir des pièces complètes | éviter les allers-retours |
| conserver une copie de tout ce qui est transmis | cohérence des réponses |
| signaler rapidement une pièce introuvable | crédibilité |

## Après le contrôle : la contradiction et le suivi

Le rapport provisoire est soumis à la contradiction : c'est le moment d'apporter des éléments factuels. Une fois le rapport définitif publié, chaque recommandation doit devenir une action avec un responsable, une échéance et un suivi jusqu'à sa mise en œuvre. Les juridictions financières vérifient de plus en plus les suites données à leurs recommandations.

## Les erreurs fréquentes

- découvrir à l'annonce du contrôle que les recommandations précédentes n'ont jamais été suivies ;
- fournir des pièces contradictoires selon les services ;
- laisser une seule personne détenir l'information sur un sujet sensible.

## Ce qu'apporte un outil de suivi

Recommandations de la Cour, de l'inspection générale, de l'audit interne et des commissaires aux comptes réunies au même endroit, avec responsables, échéances, relances et preuves de mise en œuvre : lors du contrôle suivant, l'état d'avancement se présente en quelques minutes.
""",
    faq=[
        ("Faut-il désigner un coordonnateur pour chaque contrôle ?", "Oui : un interlocuteur unique évite les réponses contradictoires et les délais dépassés."),
        ("Comment suivre les recommandations de plusieurs organes de contrôle ?", "Dans un registre unique, en indiquant l'origine de chaque recommandation, avec responsables, échéances et preuves de mise en œuvre."),
    ],
    modules=['recommandations', 'audit', 'controle_interne', 'processus', 'pilotage'],
    liens=['suivi-recommandations-taux-mise-en-oeuvre', 'logiciel-suivi-recommandations-audit', 'controle-interne-etablissements-publics-nationaux'],
),
dict(
    slug='marches-publics-risques-fraude-controles',
    titre="Marchés publics : cartographier les risques de fraude",
    description="Besoin, passation, attribution, exécution, paiement : les risques de fraude et de corruption d'un marché public et les contrôles clés.",
    h1="Marchés publics : les risques de fraude à chaque étape et les contrôles qui les réduisent",
    chapo="La commande publique concentre une part importante des risques de fraude et de corruption dans le secteur public. Une cartographie par étape permet de placer les contrôles là où ils sont utiles.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques marchés publics, fraude marchés publics, cartographie risques commande publique, contrôle interne passation des marchés",
    corps="""
## Pourquoi les marchés publics sont exposés

Montants élevés, nombreux intervenants, procédures complexes, pression sur les délais : la commande publique réunit les conditions d'apparition de la fraude et de la corruption. En Côte d'Ivoire, le Code des marchés publics a été refondu par l'ordonnance n° 2019-679 du 24 juillet 2019 ; chaque pays de la sous-région dispose de son code et d'une autorité de régulation. Les règles existent ; le risque se loge dans leur contournement.

## Les risques étape par étape

| Étape | Risques typiques | Signaux d'alerte |
|---|---|---|
| définition du besoin | besoin surévalué, spécifications taillées pour un fournisseur | marque citée sans équivalent, critères inhabituels |
| choix de la procédure | fractionnement pour éviter la mise en concurrence | commandes successives juste sous le seuil, même objet |
| publicité | délai trop court, diffusion restreinte | peu d'offres, toujours les mêmes candidats |
| évaluation des offres | collusion entre soumissionnaires, conflit d'intérêts | offres de prix très proches, rotation des attributaires |
| attribution | favoritisme | écart de notation inexpliqué |
| exécution | avenants injustifiés, sous-traitance occulte | montant final très supérieur au marché initial |
| réception | service fait certifié sans vérification | réception immédiate de travaux importants |
| paiement | double paiement, paiement à un tiers | même facture payée deux fois, changement de compte bancaire |

## Les contrôles qui réduisent ces risques

### En amont

- validation du besoin par une personne distincte du demandeur ;
- spécifications techniques revues pour éviter les marques imposées ;
- planification annuelle des achats pour prévenir le fractionnement.

### Pendant la passation

- déclarations d'absence de conflit d'intérêts des membres des commissions ;
- séparation entre l'ouverture des plis, l'évaluation et l'attribution ;
- archivage complet du dossier.

### Pendant l'exécution

- avenants soumis à validation et plafonnés ;
- réception contradictoire, avec procès-verbal et photographies pour les travaux ;
- contrôle des changements de coordonnées bancaires des fournisseurs.

### A posteriori

L'analyse des données d'achat et de paiement révèle ce qu'aucun contrôle unitaire ne voit : fractionnement, doubles paiements, concentration des attributions sur quelques fournisseurs, délais anormaux.

## Construire la cartographie

1. Décrire le processus achats en étapes.
2. Identifier les risques de chaque étape avec les acheteurs et les contrôleurs.
3. Les coter en probabilité et en impact.
4. Rattacher les contrôles existants et évaluer leur efficacité.
5. Décider des contrôles à ajouter.
6. Suivre les incidents et les résultats des audits.

## Le rôle de l'audit interne

Une mission annuelle sur un échantillon de marchés, orientée par la cartographie et par les résultats de l'analyse de données, est l'un des moyens les plus efficaces de dissuasion.
""",
    faq=[
        ("Comment détecter le fractionnement des commandes ?", "En regroupant les commandes par fournisseur, par objet et par période, puis en repérant les séries de montants juste sous le seuil de mise en concurrence."),
        ("La cartographie des risques de fraude doit-elle être confidentielle ?", "Sa diffusion détaillée doit être limitée, car elle décrit les vulnérabilités ; une synthèse peut être présentée aux instances de gouvernance."),
    ],
    modules=['cartographie', 'controle_interne', 'analyse', 'budget', 'audit', 'processus'],
    liens=['fractionnement-commandes-publiques-detection', 'risques-achats-fraude-fournisseurs', 'cartographie-risques-corruption-afrique', 'doubles-paiements-detection'],
),
dict(
    slug='inspection-generale-audit-interne-administration',
    titre="Inspection générale : moderniser l'audit dans l'administration",
    description="Inspections générales : passer du contrôle de conformité à l'audit fondé sur les risques, avec plan, méthodes et suivi des recommandations.",
    h1="Inspection générale d'un ministère : moderniser l'audit interne dans l'administration",
    chapo="Les inspections générales ont longtemps été des corps de contrôle intervenant sur saisine. La réforme des finances publiques et les normes professionnelles les poussent vers un audit interne planifié, fondé sur les risques et orienté vers l'amélioration.",
    categorie='audit-interne', cible='afrique',
    mots="inspection générale ministère, audit interne administration publique, inspection générale des finances méthodes, audit fondé sur les risques secteur public",
    corps="""
## D'un corps de contrôle à une fonction d'audit

Les inspections générales (des services d'un ministère, des finances, d'État) remplissent plusieurs rôles : enquêtes sur saisine, contrôles de régularité, évaluations. Avec le budget-programme, les ministères ont besoin en plus d'une assurance régulière sur la maîtrise de leurs risques : c'est le rôle de l'audit interne au sens des normes professionnelles, comme les Normes mondiales d'audit interne de l'IIA, en vigueur depuis le 9 janvier 2025.

## Les leviers de modernisation

### Une charte

Elle définit la mission, l'indépendance, les droits d'accès et le rattachement de l'inspection, ainsi que la distinction entre missions d'assurance, missions de conseil et enquêtes.

### Un univers d'audit

La liste des entités auditables du ministère : directions centrales, services déconcentrés, programmes budgétaires, projets, établissements sous tutelle, processus transversaux (marchés, paie, matières).

### Un plan fondé sur les risques

Chaque entité est priorisée selon son niveau de risque, son poids budgétaire, la date de la dernière mission et les signaux reçus. Le plan pluriannuel est validé par le ministre ou par le comité d'audit du ministère s'il existe.

### Une méthode commune

Lettre de mission, prise de connaissance, programme de travail, feuilles de travail, constats structurés (critère, constat, cause, conséquence, recommandation), réunion de clôture, rapport, réponses des audités.

### Un suivi des recommandations

C'est souvent le maillon faible. Une recommandation non suivie annule l'effet de la mission. Chaque recommandation doit avoir un responsable, une échéance et faire l'objet de relances jusqu'à sa mise en œuvre.

## Distinguer les types de missions

| Type | Déclencheur | Livrable |
|---|---|---|
| audit d'assurance | plan annuel | rapport, opinion sur la maîtrise des risques |
| mission de conseil | demande d'un responsable | recommandations, accompagnement |
| enquête | saisine, signalement | rapport d'enquête, suites disciplinaires ou judiciaires |
| évaluation | programme, politique publique | appréciation de la performance |

## Les indicateurs de pilotage de l'inspection

- taux de réalisation du plan annuel ;
- délai entre la fin des travaux et l'envoi du rapport ;
- taux de mise en œuvre des recommandations à leur échéance ;
- ancienneté moyenne des recommandations ouvertes ;
- couverture des entités à risque élevé sur trois ans.

## Les conditions de réussite

Un soutien explicite du ministre, des inspecteurs formés aux méthodes d'audit, un outil qui structure les missions et centralise le suivi des recommandations, et une communication régulière des résultats au cabinet.
""",
    faq=[
        ("L'inspection générale peut-elle s'appeler « audit interne » ?", "Le nom importe peu : ce qui compte, c'est la méthode, l'indépendance et le suivi. Egalyx peut d'ailleurs afficher « inspection » au lieu d'« audit » dans les écrans."),
        ("Faut-il un comité d'audit dans un ministère ?", "Ce n'est pas toujours prévu par les textes, mais un comité, même consultatif, renforce l'indépendance et le suivi des recommandations."),
    ],
    modules=['audit', 'recommandations', 'cartographie', 'pilotage', 'ia'],
    liens=['logiciel-grc-secteur-public-afrique', 'plan-audit-fonde-sur-les-risques', 'charte-audit-interne-modele', 'suivi-recommandations-taux-mise-en-oeuvre'],
),
dict(
    slug='controle-interne-etablissements-publics-nationaux',
    titre="Contrôle interne des établissements publics nationaux",
    description="EPN et sociétés d'État : organiser contrôle interne, comité d'audit et gestion des risques pour répondre à la tutelle et aux contrôles.",
    h1="Contrôle interne des établissements publics nationaux : un dispositif adapté à leur statut",
    chapo="Les établissements publics nationaux (EPN) gèrent des fonds publics avec une autonomie de gestion. Cette autonomie a une contrepartie : démontrer à la tutelle, au conseil de gestion et aux contrôles externes que leurs risques sont maîtrisés.",
    categorie='controle-interne', cible='ci',
    mots="contrôle interne établissement public, EPN Côte d'Ivoire contrôle interne, société d'État gestion des risques, comité d'audit établissement public",
    corps="""
## Un statut, des exigences multiples

Un EPN reçoit des subventions de l'État et parfois des ressources propres ; il a un conseil de gestion ou d'administration, une tutelle technique et une tutelle financière, un agent comptable, et il est soumis au contrôle financier, à l'inspection générale et à la Cour des comptes. En Côte d'Ivoire, les subventions aux EPN figurent en annexe de la loi de finances, et le contrôle financier et budgétaire des EPN est organisé par le décret n° 2019-222 du 13 mars 2019.

## Les risques caractéristiques

| Domaine | Risques |
|---|---|
| ressources | dépendance aux subventions, retards de versement, recouvrement des recettes propres |
| dépenses | dépassements, marchés irréguliers, paiements indus |
| personnel | effectifs non maîtrisés, paie (agents fictifs, cumuls) |
| patrimoine | biens non inventoriés, véhicules, immobilier mal entretenu |
| missions | objectifs non atteints, indicateurs non suivis |
| gouvernance | conseil peu informé, conflits d'intérêts |
| conformité | règles de la comptabilité publique, marchés publics, données personnelles |

## Les composantes du dispositif

### Des procédures écrites et appliquées

Manuel de procédures administratives, financières et comptables, délégations de signature à jour, séparation des fonctions d'ordonnateur et de comptable.

### Une cartographie des risques

Construite avec les directions, approuvée par la direction générale, présentée au conseil.

### Des contrôles de premier et de second niveau

Contrôles intégrés aux processus (validation, rapprochement) et contrôles de second niveau par une cellule de contrôle interne.

### Un audit interne

Même réduit à une ou deux personnes, avec un plan annuel fondé sur les risques et un suivi des recommandations.

### Un comité d'audit

Émanation du conseil, il examine les comptes, le contrôle interne, les rapports d'audit et les recommandations des contrôles externes.

## Un calendrier annuel type

| Période | Action |
|---|---|
| janvier | plan d'audit et de contrôle de l'année |
| mars-avril | comptes de l'exercice, rapport de l'agent comptable |
| juin | mise à jour de la cartographie des risques |
| septembre | point sur les recommandations au comité d'audit |
| décembre | bilan du contrôle interne, préparation du budget |

## Les écueils

- un manuel de procédures jamais mis à jour ;
- une cellule de contrôle interne absorbée par des tâches de gestion ;
- des recommandations de la Cour des comptes ou de l'inspection non suivies ;
- un conseil qui ne voit que le budget et les comptes.

## L'apport d'un outil unique

Risques, contrôles, audits et recommandations de toutes origines au même endroit : la direction générale prépare ses conseils et ses comités d'audit sans consolidation manuelle, et la tutelle reçoit une information homogène.
""",
    faq=[
        ("Un petit EPN a-t-il besoin d'une cellule de contrôle interne ?", "Le dispositif doit être proportionné : dans un petit établissement, une personne peut cumuler contrôle interne et audit, à condition d'être indépendante des opérations."),
        ("Le comité d'audit est-il obligatoire ?", "Cela dépend des textes applicables à l'établissement ; même facultatif, il améliore nettement la gouvernance."),
    ],
    modules=['controle_interne', 'cartographie', 'audit', 'recommandations', 'processus', 'pilotage'],
    liens=['cour-des-comptes-preparer-controle', 'logiciel-grc-secteur-public-afrique', 'gouvernance-entreprises-publiques-afrique', 'manuel-procedures-entreprise'],
),
dict(
    slug='prevention-corruption-cote-divoire-entreprises',
    titre="Prévenir la corruption en Côte d'Ivoire : guide entreprises",
    description="Ordonnance n° 2013-660, HABG, exigences des partenaires : comment une entreprise ivoirienne construit un programme de prévention de la corruption crédible.",
    h1="Prévenir la corruption en Côte d'Ivoire : un programme crédible pour les entreprises",
    chapo="La Côte d'Ivoire s'est dotée en 2013 d'un cadre de prévention et de lutte contre la corruption. Au-delà de la loi, les bailleurs, les banques et les partenaires internationaux exigent désormais des entreprises un programme anticorruption démontrable.",
    categorie='conformite', cible='ci',
    mots="prévention corruption Côte d'Ivoire, ordonnance 2013-660, HABG entreprises, programme anticorruption entreprise Afrique",
    corps="""
## Le cadre ivoirien

L'ordonnance n° 2013-660 du 20 septembre 2013 relative à la prévention et à la lutte contre la corruption et les infractions assimilées définit les infractions et prévoit notamment la déclaration de patrimoine de certains agents publics. L'ordonnance n° 2013-661 du même jour organise la Haute Autorité pour la Bonne Gouvernance (HABG), chargée d'élaborer et de mettre en œuvre la stratégie de lutte contre la corruption, de conseiller en matière de prévention et d'instruire les plaintes et dénonciations. Le pays a ratifié la Convention des Nations unies contre la corruption et la Convention de l'Union africaine sur la prévention et la lutte contre la corruption.

## Pourquoi les entreprises sont concernées

- la corruption active d'un agent public est une infraction pour l'entreprise et ses dirigeants ;
- les bailleurs de fonds et institutions financières internationales imposent des clauses d'intégrité et peuvent exclure les entreprises sanctionnées ;
- les entreprises françaises, américaines ou britanniques présentes en Côte d'Ivoire appliquent leurs propres lois extraterritoriales et les répercutent sur leurs partenaires ;
- les grands donneurs d'ordre évaluent l'intégrité de leurs fournisseurs.

## Les piliers d'un programme crédible

### 1. L'engagement de la direction

Une déclaration claire et visible du dirigeant : tolérance zéro, et les moyens qui vont avec.

### 2. La cartographie des risques de corruption

Où, dans votre activité, un collaborateur ou un intermédiaire pourrait-il être sollicité ou tenté ? Marchés publics, douanes, autorisations administratives, contrôles fiscaux, intermédiaires commerciaux, dons et sponsoring.

### 3. Un code de conduite

Cadeaux et invitations, conflits d'intérêts, paiements de facilitation, relations avec les agents publics, avec des exemples concrets.

### 4. L'évaluation des tiers

Intermédiaires, agents, distributeurs, sous-traitants : vérifier leur réputation, leurs bénéficiaires effectifs et leurs liens avec des agents publics.

### 5. Les contrôles comptables

Vérifier que les paiements correspondent à des prestations réelles, à des prix normaux, à des bénéficiaires identifiés.

### 6. La formation

Prioritairement pour les fonctions exposées : achats, ventes au secteur public, logistique et douane, direction.

### 7. Un dispositif d'alerte

Un canal confidentiel pour signaler un manquement, avec protection de l'auteur.

### 8. Le contrôle et l'amélioration

Audits réguliers, suivi des incidents, mise à jour de la cartographie.

## Par où commencer

| Priorité | Action |
|---|---|
| 1 | cartographie des risques de corruption sur les processus les plus exposés |
| 2 | code de conduite court et concret |
| 3 | évaluation des intermédiaires actuels |
| 4 | formation des fonctions exposées |
| 5 | canal d'alerte |
""",
    faq=[
        ("Une PME ivoirienne doit-elle avoir un programme anticorruption ?", "Aucune loi ne l'impose de façon générale, mais les clients, banques et bailleurs le demandent de plus en plus ; un programme proportionné à la taille de l'entreprise suffit."),
        ("Les cadeaux aux clients publics sont-ils interdits ?", "Le code de conduite doit fixer des règles claires ; en matière d'agents publics, la prudence s'impose et tout avantage doit pouvoir être justifié."),
    ],
    modules=['cartographie', 'lcbft', 'alerte', 'elearning', 'controle_interne', 'analyse'],
    liens=['cartographie-risques-corruption-afrique', 'programme-conformite-anticorruption-afrique', 'sapin-2-cartographie-risques-corruption', 'evaluation-risques-fournisseurs-tiers'],
),
dict(
    slug='cartographie-risques-corruption-afrique',
    titre="Cartographie des risques de corruption : méthode adaptée",
    description="Identifier, évaluer et traiter les risques de corruption par processus et par pays : une méthode de cartographie adaptée aux entreprises opérant en Afrique.",
    h1="Cartographie des risques de corruption : une méthode adaptée aux entreprises en Afrique",
    chapo="La cartographie des risques de corruption est la pierre angulaire de tout programme anticorruption. Pour être utile, elle doit partir des situations réelles vécues par les collaborateurs, pas d'une liste théorique.",
    categorie='conformite', cible='afrique',
    mots="cartographie risques corruption, évaluation risques corruption Afrique, risques corruption par processus, cartographie anticorruption méthode",
    corps="""
## Partir des situations réelles

Un risque de corruption, c'est une situation dans laquelle un collaborateur ou un tiers agissant pour l'entreprise pourrait offrir, promettre, solliciter ou accepter un avantage indu. La bonne question n'est pas « sommes-nous exposés à la corruption ? » mais « dans quelles situations, concrètement, quelqu'un pourrait-il être tenté ou sollicité ? ».

## Étape 1 : décrire les processus et les interactions

Listez les processus de l'entreprise et, pour chacun, les interactions avec l'extérieur : agents publics, clients, fournisseurs, intermédiaires.

| Processus | Interactions à risque |
|---|---|
| ventes au secteur public | appels d'offres, réception des prestations, paiements |
| achats | sélection des fournisseurs, réception |
| logistique et douane | dédouanement, inspections, transport |
| autorisations | permis, licences, agréments, contrôles techniques |
| fiscalité | contrôles fiscaux, remboursements de crédits de TVA |
| ressources humaines | recrutements de proches d'agents publics |
| mécénat et sponsoring | dons à des organisations liées à des décideurs |
| intermédiaires | agents commerciaux, consultants, transitaires |

## Étape 2 : formuler les scénarios

Pour chaque interaction, décrivez le scénario : « un agent des douanes sollicite un paiement pour accélérer le dédouanement d'un conteneur bloqué » ; « un intermédiaire commercial facture une commission élevée sans prestation identifiable ».

## Étape 3 : évaluer le risque brut

Probabilité (fréquence de la situation, environnement du pays, historique) et impact (pénal, financier, réputation, exclusion des marchés des bailleurs).

## Étape 4 : évaluer les mesures existantes

Procédures, séparation des tâches, validation à deux niveaux, contrôles comptables, évaluation des tiers, formation : existent-elles, sont-elles appliquées ?

## Étape 5 : coter le risque net et décider

Le risque net guide le plan d'action : nouvelles mesures, renforcement de mesures existantes, voire renoncement à certaines opérations ou à certains intermédiaires.

## Étape 6 : faire valider et mettre à jour

La direction générale valide la cartographie ; elle est mise à jour au moins une fois par an et à chaque changement significatif (nouveau pays, nouvelle activité, incident).

## Adapter la méthode au contexte africain

- associer les équipes locales, qui connaissent les situations réelles ;
- tenir compte de l'exposition aux paiements de facilitation, interdits par de nombreuses législations même lorsqu'ils semblent courants ;
- porter une attention particulière aux intermédiaires et aux transitaires ;
- intégrer les exigences des bailleurs pour les projets qu'ils financent.

## Les erreurs à éviter

- une cartographie générique copiée d'un modèle ;
- des risques formulés en termes abstraits (« risque de corruption ») ;
- aucun lien entre risques et mesures ;
- une cartographie validée mais jamais suivie.
""",
    faq=[
        ("Combien de risques une cartographie anticorruption doit-elle contenir ?", "Il n'y a pas de nombre idéal ; une trentaine de scénarios précis vaut mieux que des centaines de risques vagues."),
        ("Qui doit participer aux ateliers ?", "Les responsables des processus exposés (ventes, achats, logistique, finances) et des équipes locales, animés par la conformité ou la gestion des risques."),
    ],
    modules=['cartographie', 'controle_interne', 'lcbft', 'plans', 'alerte'],
    liens=['prevention-corruption-cote-divoire-entreprises', 'sapin-2-cartographie-risques-corruption', 'identifier-les-risques-ateliers', 'programme-conformite-anticorruption-afrique'],
),
dict(
    slug='gouvernance-entreprises-publiques-afrique',
    titre="Gouvernance des entreprises publiques en Afrique",
    description="Entreprises publiques : conseil d'administration, comité d'audit, contrôle interne et redevabilité envers l'État actionnaire.",
    h1="Gouvernance des entreprises publiques en Afrique : conseil, contrôle et redevabilité",
    chapo="Les entreprises publiques portent souvent des missions stratégiques : énergie, mines, transport, infrastructures, eau. Leur gouvernance conditionne leur performance et la confiance de l'État actionnaire, des bailleurs et des citoyens.",
    categorie='gouvernance-rse', cible='afrique',
    mots="gouvernance entreprise publique Afrique, société d'État gouvernance, conseil d'administration entreprise publique, comité d'audit société d'État",
    corps="""
## Des tensions propres aux entreprises publiques

Une entreprise publique doit concilier une mission d'intérêt général, des objectifs économiques, les attentes de l'État actionnaire (souvent représenté par plusieurs ministères) et parfois celles des bailleurs. Les risques de gouvernance sont connus : objectifs flous ou contradictoires, conseil peu indépendant, interventions directes dans la gestion, information insuffisante.

## Les principes reconnus

Les lignes directrices internationales sur la gouvernance des entreprises publiques, comme celles de l'OCDE, convergent sur quelques principes :

- séparer clairement la fonction d'actionnaire de l'État de ses fonctions de régulateur ;
- fixer des objectifs explicites, mesurables et rendus publics ;
- doter l'entreprise d'un conseil compétent, avec des administrateurs indépendants ;
- organiser l'audit interne, le contrôle interne et la gestion des risques ;
- publier une information financière et non financière de qualité.

## Le rôle central du conseil d'administration

| Responsabilité | Ce que le conseil doit recevoir |
|---|---|
| stratégie et objectifs | contrat de performance ou plan stratégique, indicateurs |
| risques | cartographie des risques majeurs, évolution |
| contrôle interne | résultats des contrôles, défaillances, actions |
| audit | plan d'audit, rapports, suivi des recommandations |
| comptes | états financiers, rapport des commissaires aux comptes |

## Le comité d'audit

Il prépare les travaux du conseil sur les comptes, le contrôle interne et l'audit. Il doit pouvoir entendre directement le responsable de l'audit interne et les commissaires aux comptes. Pour une société anonyme faisant appel public à l'épargne dans l'espace OHADA, il est obligatoire (article 829 de l'Acte uniforme révisé de 2014) ; pour les autres, il est vivement recommandé.

## Le contrat de performance

De nombreux États signent avec leurs entreprises publiques des contrats de performance fixant des objectifs et des engagements réciproques. Leur suivi suppose des indicateurs fiables et une analyse des risques qui menacent leur atteinte.

## Les chantiers prioritaires

1. Formaliser les objectifs et les indicateurs.
2. Construire la cartographie des risques et la présenter au conseil.
3. Renforcer l'audit interne et son rattachement au comité d'audit.
4. Centraliser le suivi des recommandations de toutes origines (audit interne, commissaires aux comptes, inspection générale d'État, Cour des comptes, bailleurs).
5. Produire un tableau de bord trimestriel pour le conseil.

## Ce qu'apporte un outil de pilotage commun

Le directeur général, le comité d'audit et le conseil disposent d'une information homogène, à jour et traçable. Lors des revues de l'État actionnaire ou des bailleurs, l'entreprise montre son dispositif plutôt que de le décrire.
""",
    faq=[
        ("Les recommandations des bailleurs doivent-elles être suivies comme celles de l'audit ?", "Oui : les centraliser dans le même registre, avec leur origine, évite les oublis et facilite les revues des bailleurs."),
        ("Le conseil doit-il approuver la cartographie des risques ?", "C'est une bonne pratique : le conseil valide au moins les risques majeurs et l'appétence au risque."),
    ],
    modules=['pilotage', 'cartographie', 'audit', 'recommandations', 'controle_interne', 'kri'],
    liens=['ohada-comite-audit-societe-anonyme', 'gouvernance-conseil-administration-risques', 'controle-interne-societes-etat', 'tableau-de-bord-comite-audit-indicateurs'],
),
dict(
    slug='programme-conformite-anticorruption-afrique',
    titre="Programme anticorruption pour une entreprise africaine",
    description="Les huit piliers d'un programme anticorruption pour les entreprises en Afrique, et comment le rendre démontrable aux bailleurs et partenaires.",
    h1="Construire un programme anticorruption démontrable pour une entreprise opérant en Afrique",
    chapo="Les partenaires internationaux ne se contentent plus d'une déclaration d'intégrité : ils demandent des preuves. Voici comment structurer un programme anticorruption que vous pourrez démontrer à un bailleur, une banque ou un grand client.",
    categorie='conformite', cible='afrique',
    mots="programme conformité anticorruption, compliance anticorruption Afrique, due diligence intégrité bailleurs, ISO 37001 Afrique",
    corps="""
## Ce que regardent les partenaires

Lors d'une due diligence, un bailleur, une banque de développement ou un grand groupe pose en général les mêmes questions : existe-t-il un engagement de la direction ? une évaluation des risques ? un code de conduite ? un contrôle des intermédiaires ? une formation ? un canal d'alerte ? des contrôles et audits ? Et surtout : pouvez-vous le prouver ?

## Les huit piliers

| Pilier | Preuve attendue |
|---|---|
| engagement de la direction | déclaration signée, communication interne |
| cartographie des risques | document approuvé, mis à jour |
| code de conduite | code diffusé, accusés de lecture |
| évaluation des tiers | fiches d'évaluation, criblage, clauses contractuelles |
| contrôles comptables | contrôles documentés sur les paiements sensibles |
| formation | programme, présences, résultats aux évaluations |
| dispositif d'alerte | procédure, registre confidentiel, délais de traitement |
| contrôle et amélioration | audits, suivi des incidents, plan d'action |

## Proportionner à sa taille

Une entreprise de cinquante personnes n'a pas besoin d'une direction de la conformité. Elle a besoin d'un responsable désigné, d'une cartographie simple, d'un code de quelques pages, d'une vérification des intermédiaires et d'une formation annuelle. Les référentiels comme la norme ISO 37001 (systèmes de management anticorruption) peuvent servir de guide, sans obligation de certification.

## Les intermédiaires, premier sujet d'attention

Dans la plupart des affaires de corruption internationale, un intermédiaire est en cause : agent commercial, consultant, transitaire. Avant de contracter : vérifier l'identité, les bénéficiaires effectifs, la réputation, les liens avec des agents publics, la justification de la rémunération. Pendant le contrat : exiger des comptes rendus de prestations et contrôler la cohérence des factures.

## Les contrôles comptables utiles

- paiements en espèces au-delà d'un seuil ;
- paiements vers des pays sans lien avec la prestation ;
- commissions supérieures aux pratiques du marché ;
- dons et sponsoring sans convention ;
- frais de réception et cadeaux au profit d'agents publics.

## La formation qui fonctionne

Courte, concrète, adaptée aux métiers exposés, avec des cas tirés du contexte local, et suivie d'une évaluation. La traçabilité des formations est une preuve demandée systématiquement.

## Rendre le programme démontrable

Le programme doit laisser des traces : versions datées de la cartographie, attestations de formation, fiches d'évaluation des tiers, résultats des contrôles, registre des alertes, rapports d'audit. Un outil qui centralise ces éléments transforme une due diligence de plusieurs semaines en quelques jours.
""",
    faq=[
        ("La certification ISO 37001 est-elle nécessaire ?", "Non, mais la norme est un bon guide ; certains donneurs d'ordre la valorisent."),
        ("Comment prouver que les collaborateurs ont été formés ?", "Par des campagnes tracées : participants, dates, résultats aux quiz, attestations."),
    ],
    modules=['cartographie', 'lcbft', 'elearning', 'alerte', 'controle_interne', 'audit'],
    liens=['cartographie-risques-corruption-afrique', 'iso-37001-systeme-management-anticorruption', 'prevention-corruption-cote-divoire-entreprises', 'evaluation-risques-fournisseurs-tiers'],
),
dict(
    slug='normes-iia-2024-afrique-francophone',
    titre="Normes IIA 2024 : les appliquer en Afrique francophone",
    description="Normes mondiales d'audit interne en vigueur depuis le 9 janvier 2025 : ce qui change et comment les appliquer en Afrique francophone.",
    h1="Normes mondiales d'audit interne de l'IIA : les appliquer en Afrique francophone",
    chapo="Publiées le 9 janvier 2024 et en vigueur depuis le 9 janvier 2025, les Normes mondiales d'audit interne de l'IIA remplacent le référentiel de 2017. Elles sont plus exigeantes, y compris pour les petites fonctions d'audit.",
    categorie='audit-interne', cible='afrique',
    mots="normes IIA 2024, Global Internal Audit Standards, normes mondiales audit interne, audit interne Afrique normes",
    corps="""
## La nouvelle architecture

Les Normes mondiales d'audit interne (Global Internal Audit Standards) sont organisées en cinq domaines, quinze principes et cinquante-deux normes :

| Domaine | Contenu |
|---|---|
| I. Raison d'être de l'audit interne | la mission de l'audit interne et les conditions de son efficacité |
| II. Éthique et professionnalisme | intégrité, objectivité, compétence, conscience professionnelle, confidentialité |
| III. Gouvernance de la fonction | mandat, soutien du conseil, indépendance, supervision |
| IV. Gestion de la fonction | stratégie, ressources, méthodologies, qualité, communication |
| V. Réalisation des missions | planification, travaux, communication des résultats, suivi |

Chaque norme comprend des exigences, des considérations de mise en œuvre et des exemples de preuves de conformité.

## Ce qui change concrètement

### Un rôle accru du conseil

Le domaine III précise les attentes envers le conseil (ou le comité d'audit) : approuver la charte et le mandat, soutenir l'indépendance, veiller aux ressources de la fonction.

### Une stratégie d'audit

Le responsable de l'audit doit élaborer une stratégie pour la fonction, pas seulement un plan de missions.

### La performance de la fonction

La mesure de la performance et l'amélioration continue de la fonction sont renforcées, avec un programme d'assurance et d'amélioration de la qualité.

### Le suivi des recommandations

La communication des résultats et le suivi des actions de la direction sont explicitement attendus.

## Appliquer les normes avec une petite équipe

Beaucoup de fonctions d'audit en Afrique francophone comptent une à cinq personnes. Les normes s'appliquent à toutes, avec proportionnalité. Les priorités :

1. **Une charte à jour**, approuvée par le conseil, qui reprend les éléments du domaine III.
2. **Un plan fondé sur les risques**, relié à la cartographie de l'organisation.
3. **Une méthodologie écrite** : lettre de mission, programme, feuilles de travail, rapport.
4. **Une documentation des missions** suffisante pour qu'un tiers comprenne le travail réalisé.
5. **Un suivi des recommandations** avec un taux de mise en œuvre présenté au comité d'audit.
6. **Une autoévaluation annuelle** de la conformité aux normes, et une évaluation externe tous les cinq ans.

## Les preuves de conformité

L'évaluation externe de la qualité examinera des preuves : charte signée, procès-verbaux du comité d'audit, plan approuvé, dossiers de missions, indicateurs de performance, enquêtes de satisfaction des audités. Un outil qui structure les missions et conserve ces éléments facilite grandement l'exercice.

## Une opportunité pour la profession

Pour les auditeurs internes de la région, les nouvelles normes sont l'occasion de renforcer leur positionnement auprès des conseils d'administration : un audit interne conforme aux normes, outillé et rendant compte régulièrement gagne en crédibilité.
""",
    faq=[
        ("Les normes s'appliquent-elles au secteur public ?", "Oui, elles s'appliquent à toutes les fonctions d'audit interne qui s'y réfèrent, avec des considérations spécifiques pour le secteur public."),
        ("Une évaluation externe est-elle obligatoire ?", "Les normes prévoient une évaluation externe au moins tous les cinq ans, en plus des évaluations internes."),
    ],
    modules=['audit', 'recommandations', 'cartographie', 'pilotage'],
    liens=['charte-audit-interne-modele', 'programme-assurance-qualite-audit-interne', 'plan-audit-fonde-sur-les-risques', 'audit-interne-normes-internationales'],
),
]
