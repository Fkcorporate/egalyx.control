"""Lot 11 — fraude, analyse de données, incidents, continuité."""

ARTICLES = [
dict(
    slug='detection-fraude-analyse-donnees',
    titre="Détecter la fraude par l'analyse de données : 15 tests",
    description="Doublons, fournisseurs fictifs, loi de Benford, opérations hors heures : quinze tests de données pour détecter la fraude en entreprise.",
    h1="Détecter la fraude par l'analyse de données : quinze tests concrets",
    chapo="Les fraudes laissent des traces dans les données. Là où un échantillon de vingt-cinq pièces passe à côté, un test sur toute la population les fait apparaître. Voici quinze tests éprouvés, classés par processus.",
    categorie='audit-interne', cible='tous',
    mots="détection fraude analyse de données, tests anti-fraude, loi de Benford audit, data analytics fraude",
    corps="""
## Pourquoi l'analyse de données

- elle couvre 100 % des opérations ;
- elle est répétable chaque mois à faible coût ;
- elle fait apparaître des schémas invisibles à l'œil nu ;
- elle oriente les investigations vers les opérations réellement suspectes.

## Achats et fournisseurs

1. **Doublons de paiement** : même fournisseur, même montant, même référence ou dates proches.
2. **Fournisseurs en doublon** : même compte bancaire, même adresse ou même téléphone sous deux noms.
3. **Fournisseurs liés au personnel** : coordonnées communes avec des salariés.
4. **Fractionnement** : commandes successives juste sous un seuil.
5. **Factures sans commande** ou commande postérieure à la facture.
6. **Montants ronds** inhabituels et répétés.

## Paie

7. **Comptes bancaires partagés** entre plusieurs salariés.
8. **Paie après la sortie**.
9. **Variations de salaire** supérieures à un seuil sans pièce.

## Trésorerie et comptabilité

10. **Écritures manuelles** passées hors heures ou le week-end.
11. **Écritures passées par des utilisateurs inhabituels** sur des comptes sensibles.
12. **Loi de Benford** : distribution anormale des premiers chiffres des montants, signal d'éventuelles manipulations.
13. **Modifications de coordonnées bancaires** suivies d'un paiement dans les jours qui suivent.

## Ventes et stocks

14. **Avoirs** anormalement fréquents pour un client ou un commercial.
15. **Ajustements de stock** concentrés sur un site ou un utilisateur.

## De l'alerte à l'investigation

Une alerte n'est pas une preuve. Chaque résultat doit être examiné : explication légitime, erreur, ou anomalie à investiguer. Documentez le traitement de chaque alerte et suivez les résultats : un test qui produit trop de faux positifs doit être affiné.

## Organiser les tests dans la durée

Les tests les plus utiles gagnent à être programmés (mensuellement, par exemple) avec un suivi des alertes et de leur traitement. C'est le principe de l'audit continu : l'audit interne ou le contrôle permanent reçoit les anomalies au fil de l'eau, au lieu de les découvrir lors d'une mission annuelle.
""",
    faq=[
        ("Faut-il être data scientist pour faire ces tests ?", "Non : la plupart reposent sur des rapprochements, des filtres et des regroupements accessibles avec un outil adapté."),
        ("Quelles données faut-il ?", "Les extractions des fichiers fournisseurs, des paiements, de la paie et du grand livre suffisent pour la majorité des tests."),
    ],
    modules=['analyse', 'audit', 'incidents', 'controle_interne'],
    liens=['doubles-paiements-detection', 'tests-analyse-donnees-audit-interne', 'audit-continu-monitoring-continu', 'risques-achats-fraude-fournisseurs'],
),
dict(
    slug='doubles-paiements-detection',
    titre="Doubles paiements : les détecter et les prévenir",
    description="Pourquoi les doubles paiements arrivent, comment les détecter par analyse de données (correspondances exactes et approchées) et quels contrôles mettre en place.",
    h1="Doubles paiements : comment les détecter et les prévenir",
    chapo="Le double paiement d'une facture fournisseur est une erreur fréquente, parfois une fraude. Les montants récupérés lors d'une analyse rétrospective justifient souvent à eux seuls l'exercice.",
    categorie='audit-interne', cible='tous',
    mots="doubles paiements, détecter doublons factures, double paiement fournisseur, analyse doublons comptabilité",
    corps="""
## Pourquoi les doubles paiements arrivent

- une facture reçue par courrier et par courriel, saisie deux fois ;
- une relance du fournisseur traitée comme une nouvelle facture ;
- une saisie avec une référence légèrement différente (espace, tiret, zéro en tête) ;
- un fournisseur présent deux fois dans le fichier ;
- un paiement manuel en urgence, puis le paiement normal ;
- une fraude délibérée, avec récupération du trop-perçu.

## La détection par analyse de données

### Correspondances exactes

Même fournisseur, même référence de facture, même montant.

### Correspondances approchées

Les doublons réels échappent souvent aux contrôles exacts. Il faut chercher :

| Critère | Variante |
|---|---|
| référence | sans caractères spéciaux, sans zéros en tête |
| fournisseur | fournisseurs différents mais même compte bancaire |
| montant | identique, à quelques unités près |
| date | factures émises à moins de 30 jours d'intervalle |

On combine ces critères et on classe les résultats par probabilité de doublon.

## Le traitement des résultats

1. Examiner chaque cas : pièces, relevés, échanges avec le fournisseur.
2. Distinguer vrais doublons et opérations légitimes (acomptes, factures récurrentes).
3. Demander le remboursement ou un avoir pour les vrais doublons.
4. Identifier la cause et corriger le processus.
5. Signaler les cas suspects de fraude selon la procédure interne.

## Les contrôles préventifs

- contrôle d'unicité de la référence par fournisseur dans le système ;
- rapprochement commande, réception, facture ;
- interdiction des paiements sans facture originale saisie ;
- dédoublonnage du fichier fournisseurs ;
- analyse des doublons avant chaque campagne de paiement.

## Le secteur public

Dans le secteur public, l'analyse des doublons porte sur les mandats et ordres de paiement : même bénéficiaire, même objet, même montant, sur des exercices ou des ordonnateurs différents. C'est un test utile pour l'inspection, le contrôle financier et l'audit interne des ministères.

## Programmer le test

Le test de doublons est l'un des meilleurs candidats à l'audit continu : exécuté avant chaque paiement ou chaque mois, il transforme une détection a posteriori en prévention.
""",
    faq=[
        ("Sur quelle période analyser les doubles paiements ?", "Une analyse rétrospective porte souvent sur deux à trois exercices ; ensuite, un test mensuel suffit."),
        ("Les doublons sont-ils toujours des fraudes ?", "Non, la plupart sont des erreurs ; ils révèlent néanmoins des faiblesses de contrôle à corriger."),
    ],
    modules=['analyse', 'controle_interne', 'audit', 'plans'],
    liens=['detection-fraude-analyse-donnees', 'risques-achats-fraude-fournisseurs', 'audit-continu-monitoring-continu', 'controle-execution-budgetaire-tests-anomalies'],
),
dict(
    slug='tests-analyse-donnees-audit-interne',
    titre="Analyse de données en audit interne : démarrer en 5 étapes",
    description="Choisir les tests, obtenir les données, les fiabiliser, analyser, documenter : démarrer l'analyse de données en audit interne sans équipe de data scientists.",
    h1="Analyse de données en audit interne : démarrer en cinq étapes",
    chapo="L'analyse de données n'est plus réservée aux grandes équipes d'audit. Une démarche simple, quelques tests bien choisis et un outil adapté suffisent pour en tirer des résultats dès la première mission.",
    categorie='audit-interne', cible='tous',
    mots="analyse de données audit interne, data analytics audit, tests de données audit, audit assisté par ordinateur",
    corps="""
## Étape 1 : choisir les tests selon les risques

Partez des risques de la mission, pas des données disponibles. Pour un audit des achats : doublons, fournisseurs liés au personnel, fractionnement, factures sans commande. Trois à cinq tests bien choisis valent mieux que vingt tests génériques.

## Étape 2 : obtenir les données

- identifier les tables nécessaires (fournisseurs, factures, paiements, commandes) ;
- demander des extractions complètes sur la période, avec les champs utiles ;
- privilégier des formats exploitables (CSV, Excel) ;
- conserver la trace de la demande et de la réception.

## Étape 3 : fiabiliser les données

Avant toute analyse :

- **exhaustivité** : rapprocher les totaux de la comptabilité ;
- **cohérence** : formats de dates, montants, codes ;
- **doublons techniques** : lignes répétées par l'extraction.

Une analyse sur des données incomplètes produit des conclusions fausses.

## Étape 4 : analyser

- appliquer les tests ;
- trier les résultats par importance ;
- examiner les exceptions avec les opérationnels ;
- distinguer erreurs, anomalies légitimes et cas suspects.

## Étape 5 : documenter

| Élément | Contenu |
|---|---|
| objectif | risque testé |
| source | système, table, période, date d'extraction |
| contrôle d'exhaustivité | totaux rapprochés |
| logique du test | critères appliqués |
| résultats | nombre d'exceptions, montants |
| traitement | exceptions examinées, conclusions |

## Les bénéfices constatés par les équipes

- des constats chiffrés, plus convaincants ;
- des échantillons ciblés sur les opérations à risque ;
- des missions plus courtes sur les tests de détail ;
- des tests réutilisables d'une année sur l'autre.

## Passer à l'audit continu

Les tests qui produisent des résultats utiles peuvent être programmés pour s'exécuter régulièrement, hors mission. L'audit interne reçoit alors les anomalies au fil de l'eau. Dans Egalyx, l'analyse de données et les analyses programmées sont rattachées à l'audit interne.
""",
    faq=[
        ("Quel volume de données peut-on analyser ?", "Cela dépend de l'outil ; des centaines de milliers de lignes sont courantes pour des données de paiements."),
        ("Faut-il l'accord de la DSI pour obtenir les données ?", "La charte d'audit donne le droit d'accès ; la DSI est un partenaire indispensable pour réaliser les extractions."),
    ],
    modules=['analyse', 'audit', 'ia'],
    liens=['detection-fraude-analyse-donnees', 'audit-continu-monitoring-continu', 'programme-de-travail-audit', 'feuille-de-travail-audit-documenter'],
),
dict(
    slug='audit-continu-monitoring-continu',
    titre="Audit continu et monitoring continu : différence et mise en place",
    description="Audit continu (3e ligne) et monitoring continu (1re et 2e lignes) : définitions, tests à programmer, traitement des alertes et étapes de mise en place.",
    h1="Audit continu et monitoring continu : comprendre la différence et démarrer",
    chapo="Plutôt qu'un contrôle ponctuel une fois par an, l'audit continu exécute des tests à intervalles réguliers et signale les anomalies au fil de l'eau. Bien conçu, il change la relation de l'audit avec les risques.",
    categorie='audit-interne', cible='tous',
    mots="audit continu, monitoring continu, continuous auditing, contrôle continu, analyses programmées",
    corps="""
## Deux notions proches

| | Audit continu | Monitoring continu |
|---|---|---|
| qui | audit interne (3e ligne) | management et fonctions de contrôle (1re et 2e lignes) |
| objectif | évaluer en continu l'efficacité des contrôles et détecter les anomalies | piloter et corriger les opérations au quotidien |
| exemples | test mensuel des doublons de paiement | alerte immédiate sur un paiement au-dessus du seuil |

Les deux se complètent : lorsque le management met en place un monitoring continu, l'audit peut s'appuyer dessus et concentrer ses tests sur la vérification de son bon fonctionnement.

## Les tests à programmer en priorité

- doublons de paiement ;
- fournisseurs créés puis payés rapidement ;
- modifications de coordonnées bancaires ;
- paiements hors délégations ;
- écritures manuelles sur des comptes sensibles ;
- conflits de séparation des tâches dans les droits ;
- dépassements de crédits budgétaires.

## Les étapes de mise en place

1. **Choisir trois à cinq tests** à fort enjeu et à données disponibles.
2. **Automatiser l'alimentation** des données (extractions régulières).
3. **Fixer la fréquence** : quotidienne, hebdomadaire, mensuelle.
4. **Définir le circuit des alertes** : qui reçoit, qui traite, dans quel délai.
5. **Mesurer** : nombre d'alertes, part de faux positifs, délai de traitement, anomalies confirmées.
6. **Affiner** les tests pour réduire les faux positifs.

## Les écueils

- trop d'alertes, qui finissent ignorées ;
- des tests mis en place sans propriétaire pour traiter les résultats ;
- des données d'entrée de mauvaise qualité ;
- l'absence de lien avec le plan d'audit.

## Le lien avec le plan d'audit

Les résultats de l'audit continu alimentent le plan d'audit : une entité qui accumule les anomalies devient prioritaire ; un contrôle qui fonctionne bien peut être audité moins souvent.

## Dans Egalyx

Les analyses programmées (menu Audit interne) exécutent automatiquement des tests de données à la fréquence choisie, et les anomalies détectées peuvent être suivies jusqu'à leur traitement.
""",
    faq=[
        ("L'audit continu remplace-t-il les missions d'audit ?", "Non, il les complète : les missions restent nécessaires pour les sujets qualitatifs (gouvernance, culture, conception des contrôles)."),
        ("Une petite équipe d'audit peut-elle faire de l'audit continu ?", "Oui, en commençant par quelques tests à fort enjeu ; c'est même un moyen de démultiplier une petite équipe."),
    ],
    modules=['analyse', 'audit', 'controle_interne', 'alerte'],
    liens=['tests-analyse-donnees-audit-interne', 'detection-fraude-analyse-donnees', 'doubles-paiements-detection', 'plan-audit-fonde-sur-les-risques'],
),
dict(
    slug='base-incidents-collecte-pertes',
    titre="Base incidents : collecter les incidents et pertes opérationnels",
    description="Définition, seuil de déclaration, champs à collecter, rôle des déclarants, analyse : mettre en place une base d'incidents et de pertes opérationnels utile.",
    h1="Base incidents et pertes : la mettre en place et l'exploiter",
    chapo="Une cartographie des risques sans base d'incidents repose sur des opinions. La collecte des incidents apporte des faits : ce qui s'est réellement produit, combien cela a coûté, et pourquoi.",
    categorie='gestion-des-risques', cible='tous',
    mots="base incidents, collecte des pertes opérationnelles, déclaration d'incidents, base de données incidents risque opérationnel",
    corps="""
## Qu'est-ce qu'un incident

Un événement qui a causé, ou aurait pu causer, une perte financière, une interruption d'activité, un préjudice à un client, une atteinte à la réputation ou un manquement réglementaire. Les quasi-incidents (évités de justesse) sont aussi riches d'enseignements.

## Les informations à collecter

| Champ | Exemple |
|---|---|
| date de survenance et de détection | 12 mars, 3 avril |
| entité, processus | agence de Bouaké, trésorerie |
| description | paiement à un faux fournisseur après modification de RIB |
| catégorie | fraude externe |
| impact financier | brut, récupéré, net |
| autres impacts | client, réglementaire, réputation |
| cause | absence de contre-appel |
| risque de la cartographie | R-TRE-04 |
| actions | contre-appel systématique, formation |
| statut | ouvert, en analyse, clos |

## Fixer un seuil de déclaration

Déclarer tout incident est impossible ; un seuil trop élevé fait perdre les signaux faibles. Un seuil financier modéré, complété par l'obligation de déclarer tout incident ayant un impact client ou réglementaire, quel que soit son montant, est une pratique courante.

## Faire déclarer

La difficulté n'est pas l'outil, c'est la culture :

- rendre la déclaration simple et rapide ;
- distinguer clairement déclaration et sanction ;
- faire un retour aux déclarants sur les actions prises ;
- valoriser les équipes qui déclarent ;
- rapprocher périodiquement la base des écritures comptables de pertes, pour détecter les sous-déclarations.

## Exploiter la base

- analyser les causes racines des incidents significatifs ;
- relier chaque incident à un risque de la cartographie et réviser sa cotation ;
- suivre des indicateurs (nombre, pertes, délai de détection) ;
- présenter les incidents majeurs au comité des risques ;
- alimenter le plan d'audit.

## Dans les établissements financiers

Pour les banques, la collecte des pertes opérationnelles est attendue par les superviseurs, notamment dans le cadre du dispositif de gestion des risques prévu par les circulaires de la Commission bancaire de l'UMOA. Les catégories d'événements de Bâle servent souvent de référence.

## L'outil

Un module incidents relié à la cartographie, avec formulaire de déclaration simple, circuit de validation, plans d'action et tableaux de bord, rend la démarche durable.
""",
    faq=[
        ("Faut-il déclarer les quasi-incidents ?", "C'est recommandé : ils révèlent des faiblesses avant qu'elles ne coûtent."),
        ("Qui doit déclarer un incident ?", "La personne ou l'équipe qui le constate, avec validation par le responsable et analyse par la fonction risques."),
    ],
    modules=['incidents', 'cartographie', 'plans', 'kri', 'pilotage'],
    liens=['analyse-causes-racines-incident', 'logiciel-gestion-incidents-operationnels', 'gestion-risques-banques-afrique-ouest', 'risque-brut-risque-net-calcul'],
),
dict(
    slug='analyse-causes-racines-incident',
    titre="Analyse des causes racines : méthodes 5 pourquoi et Ishikawa",
    description="5 pourquoi, diagramme d'Ishikawa, arbre des causes : analyser les causes racines d'un incident ou d'un constat d'audit, avec un exemple pas à pas.",
    h1="Analyse des causes racines : 5 pourquoi, Ishikawa et exemple pas à pas",
    chapo="Corriger le symptôme d'un incident garantit qu'il se reproduira. L'analyse des causes racines remonte jusqu'à l'origine du problème, pour une action corrective qui le règle durablement.",
    categorie='gestion-des-risques', cible='tous',
    mots="analyse causes racines, méthode 5 pourquoi, diagramme Ishikawa, root cause analysis, arbre des causes",
    corps="""
## Pourquoi chercher la cause racine

Un paiement frauduleux après un changement de RIB : la réponse symptomatique est de récupérer les fonds et de sanctionner. La réponse à la cause racine est de comprendre pourquoi le changement a pu être fait sans vérification, et de corriger le processus.

## La méthode des 5 pourquoi

On pose la question « pourquoi ? » successivement, jusqu'à atteindre une cause sur laquelle on peut agir.

1. Pourquoi a-t-on payé un faux fournisseur ? Parce que le RIB a été modifié sur la base d'un courriel frauduleux.
2. Pourquoi le courriel a-t-il été accepté ? Parce qu'aucun contre-appel n'a été fait.
3. Pourquoi aucun contre-appel ? Parce que la procédure ne le prévoit pas explicitement.
4. Pourquoi la procédure ne le prévoit-elle pas ? Parce qu'elle n'a pas été revue depuis cinq ans.
5. Pourquoi n'a-t-elle pas été revue ? Parce qu'aucun propriétaire n'est désigné pour les procédures de trésorerie.

Actions : contre-appel obligatoire, révision de la procédure, désignation d'un propriétaire.

## Le diagramme d'Ishikawa

Pour les problèmes à causes multiples, le diagramme en arêtes de poisson classe les causes possibles par familles :

| Famille | Questions |
|---|---|
| méthodes | procédures absentes, inadaptées, non appliquées ? |
| personnes | formation, charge, compétences, intégrité ? |
| outils | système inadapté, contrôle automatique absent ? |
| environnement | pression, organisation, changements récents ? |
| mesure | indicateurs, contrôles de détection absents ? |
| matières | données ou pièces d'entrée de mauvaise qualité ? |

## Les règles de l'analyse

- partir des faits, pas des suppositions ;
- associer les personnes qui connaissent le processus ;
- chercher des causes de système, pas des coupables ;
- s'arrêter à une cause sur laquelle l'organisation peut agir ;
- vérifier que l'action proposée aurait évité l'incident.

## Les causes qui reviennent souvent

- procédure inexistante ou obsolète ;
- absence de suppléance ;
- contrôle prévu mais non réalisé faute de temps ;
- outil qui permet de contourner le contrôle ;
- formation insuffisante ;
- objectifs qui incitent à prendre des raccourcis.

## Relier causes et dispositif

Les causes racines identifiées alimentent la cartographie (risques à recoter, contrôles à créer), le plan d'action et le plan d'audit. Une cause qui revient dans plusieurs incidents signale une faiblesse systémique à traiter en priorité.
""",
    faq=[
        ("Faut-il faire une analyse de causes pour chaque incident ?", "Non : réservez-la aux incidents significatifs ou répétitifs."),
        ("Les 5 pourquoi suffisent-ils toujours ?", "Pour les problèmes simples, oui ; pour les problèmes complexes, combinez-les avec un diagramme d'Ishikawa."),
    ],
    modules=['incidents', 'plans', 'cartographie', 'recommandations'],
    liens=['base-incidents-collecte-pertes', 'rediger-constat-audit-critere-cause-consequence', 'plan-action-correctif-logiciel'],
),
dict(
    slug='plan-continuite-activite-pca',
    titre="Plan de continuité d'activité (PCA) : méthode en 7 étapes",
    description="BIA, scénarios, stratégies de continuité, plan de crise, tests : élaborer un plan de continuité d'activité proportionné, en sept étapes concrètes.",
    h1="Plan de continuité d'activité : une méthode en sept étapes",
    chapo="Incendie, cyberattaque, coupure prolongée d'électricité, inondation, indisponibilité d'un prestataire : le plan de continuité d'activité prépare l'organisation à continuer ses activités essentielles lorsque l'imprévu survient.",
    categorie='gestion-des-risques', cible='tous',
    mots="plan de continuité d'activité, PCA, élaborer un PCA, continuité d'activité entreprise, plan de reprise",
    corps="""
## Étape 1 : cadrer

Fixer le périmètre (sites, activités), le sponsor (direction générale), le responsable du PCA et le calendrier. Le PCA est un projet de direction, pas un projet informatique.

## Étape 2 : analyser les impacts (BIA)

Pour chaque activité, évaluer les impacts d'une interruption dans le temps et déterminer :

- la durée maximale d'interruption admissible ;
- la perte de données maximale admissible ;
- les ressources nécessaires (personnes, locaux, systèmes, prestataires).

## Étape 3 : identifier les scénarios

Plutôt que de lister toutes les causes possibles, on raisonne sur les effets :

| Scénario | Exemples de causes |
|---|---|
| indisponibilité des locaux | incendie, inondation, troubles |
| indisponibilité des systèmes | cyberattaque, panne, coupure électrique |
| indisponibilité du personnel | épidémie, grève, impossibilité de circuler |
| défaillance d'un prestataire critique | faillite, panne, sinistre chez lui |

## Étape 4 : choisir les stratégies de continuité

- site de repli ou travail à distance ;
- sauvegardes externalisées et plan de reprise informatique ;
- polyvalence et suppléances ;
- prestataires de secours ;
- stocks de sécurité ;
- groupes électrogènes et redondance des liaisons.

## Étape 5 : rédiger les plans

- plan de gestion de crise (cellule, alerte, communication) ;
- plans de continuité par activité ;
- plan de reprise informatique ;
- annuaires et fiches réflexes.

## Étape 6 : tester

Exercices sur table, tests de restauration des sauvegardes, bascule sur site de repli, exercice de cellule de crise. Un PCA jamais testé est une hypothèse.

## Étape 7 : maintenir

Mise à jour après chaque changement significatif et chaque exercice, revue annuelle, formation des nouveaux acteurs.

## Les attentes réglementaires

Les établissements de crédit et les entités financières soumises à DORA en Europe doivent disposer de dispositifs de continuité formalisés et testés ; dans l'UMOA, les circulaires de la Commission bancaire sur la gestion des risques couvrent aussi la continuité. Pour les autres organisations, le PCA est une bonne pratique de plus en plus attendue par les clients et les assureurs.

## Le module PCA

Un module qui relie BIA, activités critiques, ressources, plans, tests et actions correctives au reste du dispositif de risques évite que le PCA vive dans un document isolé.
""",
    faq=[
        ("PCA et PRA, quelle différence ?", "Le PRA (plan de reprise d'activité) porte sur la reprise, souvent informatique ; le PCA couvre la continuité de l'ensemble des activités essentielles."),
        ("À quelle fréquence tester le PCA ?", "Au moins une fois par an pour les éléments critiques, avec des exercices variés."),
    ],
    modules=['pca', 'cartographie', 'plans', 'incidents'],
    liens=['bia-analyse-impact-activite', 'gestion-de-crise-cellule', 'logiciel-plan-continuite-activite', 'dora-gestion-risques-tic-secteur-financier'],
),
dict(
    slug='bia-analyse-impact-activite',
    titre="BIA : réaliser l'analyse d'impact sur l'activité",
    description="Activités critiques, impacts dans le temps, DMIA, PDMA, ressources nécessaires : réaliser un bilan d'impact sur l'activité (BIA), avec une grille d'entretien.",
    h1="Analyse d'impact sur l'activité (BIA) : méthode et grille d'entretien",
    chapo="Le BIA est le cœur du plan de continuité : il détermine quelles activités doivent être reprises en priorité, dans quel délai, et avec quelles ressources. Sans lui, la continuité se décide au hasard.",
    categorie='gestion-des-risques', cible='tous',
    mots="BIA, analyse d'impact sur l'activité, business impact analysis, DMIA, PDMA, activités critiques",
    corps="""
## Les notions clés

- **DMIA** (durée maximale d'interruption admissible) : au-delà, les conséquences deviennent inacceptables.
- **PDMA** (perte de données maximale admissible) : quantité de données que l'on peut perdre, exprimée en temps.
- **Niveau minimal de service** : ce qu'il faut assurer en mode dégradé.

## La grille d'entretien

Pour chaque activité, avec son responsable :

| Question | Exemple de réponse |
|---|---|
| que fait l'activité ? | paiement des fournisseurs et des salaires |
| quels impacts en cas d'arrêt à 4 h, 1 jour, 3 jours, 1 semaine ? | faible, modéré, fort (retard de salaires), très fort |
| quelles échéances critiques ? | paie le 25, déclarations fiscales le 15 |
| quelle DMIA ? | 2 jours, 1 jour autour du 25 |
| quelles données, et quelle perte acceptable ? | 1 jour de saisie |
| quelles ressources minimales ? | 2 personnes, accès à la banque en ligne, logiciel de paie |
| quels prestataires ? | banque, éditeur du logiciel de paie |
| quelles solutions de contournement ? | paiements manuels via l'agence bancaire |

## L'échelle d'impact

Utilisez une échelle commune à toutes les activités, sur plusieurs dimensions : financière, clients, réglementaire, réputation, sécurité des personnes. C'est ce qui permet de comparer et de prioriser.

## Les résultats

- la liste des activités critiques, classées par DMIA ;
- les ressources nécessaires pour chacune (personnes, systèmes, locaux, fournisseurs) ;
- les dépendances entre activités ;
- les exigences pour l'informatique (délais de reprise par application).

## Les erreurs fréquentes

- considérer toutes les activités comme critiques ;
- oublier les pics saisonniers (clôture, campagne agricole, paie) ;
- ignorer les dépendances aux prestataires ;
- ne pas faire valider les résultats par la direction.

## Du BIA au PCA

Le BIA validé fixe les objectifs : les stratégies de continuité doivent permettre de respecter les DMIA des activités critiques. Si un écart est constaté (par exemple, une application critique dont la reprise demande cinq jours pour une DMIA d'un jour), il devient un risque à traiter. Le module PCA d'Egalyx intègre le BIA et relie ses résultats aux plans et aux tests.
""",
    faq=[
        ("Qui doit participer au BIA ?", "Les responsables d'activités, avec l'appui de la fonction risques ou du responsable du PCA ; la direction valide les résultats."),
        ("Faut-il refaire le BIA chaque année ?", "Une revue annuelle est recommandée, et une mise à jour à chaque changement significatif d'activité ou d'organisation."),
    ],
    modules=['pca', 'processus', 'cartographie'],
    liens=['plan-continuite-activite-pca', 'gestion-de-crise-cellule', 'evaluation-risques-fournisseurs-tiers'],
),
dict(
    slug='gestion-de-crise-cellule',
    titre="Gestion de crise : organiser la cellule de crise",
    description="Déclenchement, composition, rôles, main courante, communication, retour d'expérience : organiser une cellule de crise efficace et l'entraîner.",
    h1="Gestion de crise : organiser et entraîner la cellule de crise",
    chapo="Une crise se gère dans les premières heures. Les organisations qui s'en sortent le mieux ne sont pas celles qui ont le plan le plus épais, mais celles qui savent qui décide, qui fait quoi, et qui se sont entraînées.",
    categorie='gestion-des-risques', cible='tous',
    mots="cellule de crise, gestion de crise entreprise, plan de gestion de crise, communication de crise, exercice de crise",
    corps="""
## Le déclenchement

Définissez à l'avance :

- les critères de déclenchement (événements ou seuils) ;
- qui peut déclencher (une liste courte, avec suppléants) ;
- le moyen d'alerte des membres (téléphone, messagerie, liste de diffusion de secours) ;
- le lieu de réunion physique et une solution à distance.

## La composition

| Rôle | Mission |
|---|---|
| directeur de crise | décide, arbitre |
| coordinateur | anime, tient l'agenda des points de situation |
| main courante | consigne chronologiquement faits, décisions, actions |
| opérations | met en œuvre la continuité |
| communication | messages internes et externes |
| RH | personnel, familles, sécurité des personnes |
| juridique et conformité | obligations de notification, assurance |
| informatique | systèmes, sécurité |

## Le fonctionnement

1. **Évaluer** la situation : que sait-on, que ne sait-on pas ?
2. **Décider** des priorités : personnes, clients, activités critiques, obligations.
3. **Agir** : lancer les plans de continuité concernés.
4. **Communiquer** : collaborateurs, clients, autorités, partenaires, médias.
5. **Faire des points réguliers**, à heure fixe.
6. **Clôturer** la crise et organiser le retour d'expérience.

## La communication

- un porte-parole unique ;
- des messages factuels, réguliers, sans spéculation ;
- les collaborateurs informés avant ou en même temps que l'extérieur ;
- une veille des réseaux sociaux.

Les obligations de notification (autorité de protection des données, superviseur, assureur) ont des délais courts : elles doivent figurer dans les fiches réflexes.

## S'entraîner

Un exercice sur table de deux heures, une fois par an, sur un scénario réaliste (cyberattaque, incendie d'un site, indisponibilité du dirigeant), révèle plus de failles que des mois de rédaction. Variez les scénarios et testez les suppléants.

## Le retour d'expérience

Après chaque crise ou exercice : ce qui a fonctionné, ce qui n'a pas fonctionné, les actions d'amélioration, leur responsable et leur échéance. Ces actions doivent être suivies comme des recommandations d'audit.
""",
    faq=[
        ("Une PME a-t-elle besoin d'une cellule de crise ?", "Oui, à son échelle : savoir qui décide et qui communique est utile quelle que soit la taille."),
        ("Combien de membres dans une cellule de crise ?", "Un noyau restreint (cinq à huit personnes), complété selon la nature de la crise."),
    ],
    modules=['pca', 'incidents', 'plans', 'alerte'],
    liens=['plan-continuite-activite-pca', 'bia-analyse-impact-activite', 'risque-reputation-reseaux-sociaux'],
),
dict(
    slug='evaluation-risques-fournisseurs-tiers',
    titre="Évaluation des risques fournisseurs et tiers : la méthode",
    description="Classer les tiers, questionnaires, criblage, due diligence, suivi : une méthode proportionnée pour évaluer fournisseurs et partenaires.",
    h1="Évaluation des risques fournisseurs et tiers : une méthode proportionnée",
    chapo="Fournisseurs, sous-traitants, distributeurs, intermédiaires : une part croissante des risques vient des tiers. Corruption, défaillance, cybersécurité, conformité sociale et environnementale : l'évaluation des tiers est attendue par la loi Sapin II, le devoir de vigilance, DORA ou les bailleurs.",
    categorie='conformite', cible='tous',
    mots="évaluation des tiers, risques fournisseurs, due diligence fournisseurs, évaluation sous-traitants, third party risk",
    corps="""
## Étape 1 : recenser et classer les tiers

Tous les tiers ne présentent pas le même risque. Classez-les selon des critères simples :

| Critère | Exemple de facteur aggravant |
|---|---|
| criticité pour l'activité | prestataire informatique unique |
| montant | parmi les principaux fournisseurs |
| pays | pays à risque élevé de corruption |
| nature de la relation | intermédiaire en contact avec des agents publics |
| accès aux données | traite des données personnelles ou sensibles |

On obtient trois ou quatre niveaux de risque, avec des diligences proportionnées.

## Étape 2 : collecter l'information

- questionnaire adapté au niveau de risque ;
- documents légaux (immatriculation, bénéficiaires effectifs) ;
- criblage contre les listes de sanctions et la presse négative ;
- références, certifications, états financiers ;
- pour les tiers critiques : entretien ou visite.

## Étape 3 : évaluer et décider

Le résultat de l'évaluation conduit à une décision : accepter, accepter avec mesures (clauses, audit, garanties), ou refuser. La décision et sa justification sont documentées.

## Étape 4 : contractualiser

Clauses anticorruption, de confidentialité et de protection des données, droit d'audit, obligations de notification d'incident, plan de réversibilité pour les prestataires critiques.

## Étape 5 : suivre

- réévaluation périodique selon le niveau de risque ;
- surveillance des signaux (incidents, presse, retards, difficultés financières) ;
- plans d'action en cas d'écart ;
- revue des tiers inactifs.

## Les cadres qui l'exigent

- loi Sapin II : évaluation de l'intégrité des clients, fournisseurs de premier rang et intermédiaires ;
- devoir de vigilance : sous-traitants et fournisseurs avec relation commerciale établie ;
- DORA : prestataires de services TIC des entités financières ;
- RGPD : sous-traitants de données personnelles ;
- dispositifs LBC/FT : connaissance de la clientèle et des correspondants.

## Outiller l'évaluation

Questionnaires envoyés aux tiers ou remplis en interne, notation automatique, plans d'action et rappels de réévaluation : un module de questionnaires relié aux risques et aux plans d'action évite de gérer des centaines d'évaluations dans des tableurs.
""",
    faq=[
        ("Faut-il évaluer tous les fournisseurs ?", "Tous doivent être classés ; les diligences approfondies sont réservées aux tiers à risque élevé."),
        ("À quelle fréquence réévaluer un tiers ?", "Selon son niveau de risque : annuellement pour les plus risqués, tous les deux ou trois ans pour les autres."),
    ],
    modules=['conformite', 'cartographie', 'plans', 'lcbft'],
    liens=['criblage-listes-sanctions-tiers', 'sapin-2-cartographie-risques-corruption', 'devoir-de-vigilance-cartographie-risques', 'dora-gestion-risques-tic-secteur-financier'],
),
]
