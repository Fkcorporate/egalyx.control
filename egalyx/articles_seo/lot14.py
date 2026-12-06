"""Lot 14 — organisation des fonctions de contrôle et logiciels spécialisés."""

ARTICLES = [
dict(
    slug='creer-fonction-gestion-des-risques',
    titre="Créer une fonction gestion des risques : par où commencer",
    description="Politique, rattachement, méthode, première cartographie, propriétaires, reporting : les étapes pour créer une fonction de gestion des risques crédible.",
    h1="Créer une fonction de gestion des risques : les premières étapes",
    chapo="Nommer un risk manager ne suffit pas à créer une gestion des risques. La fonction a besoin d'un mandat, d'une méthode partagée et d'un lien direct avec les décisions de la direction.",
    categorie='gestion-des-risques', cible='tous',
    mots="créer fonction gestion des risques, mettre en place gestion des risques, risk management démarrage, ERM mise en place",
    corps="""
## 1. Obtenir le mandat

- une politique de gestion des risques approuvée par la direction générale et le conseil ;
- un rattachement à la direction générale, avec un accès au comité d'audit ou des risques ;
- des moyens, même modestes, et un calendrier.

## 2. Choisir le référentiel

ISO 31000 ou COSO ERM fournissent les principes ; l'essentiel est de les traduire en une méthode simple, adaptée à l'organisation :

- échelles de probabilité et d'impact (financier, opérationnel, réglementaire, réputation) ;
- matrice de criticité ;
- règles de cotation brute et nette ;
- typologie des risques.

## 3. Réaliser la première cartographie

- entretiens avec les membres de la direction ;
- ateliers par processus pour les risques opérationnels ;
- consolidation, cotation, validation par la direction générale.

Mieux vaut une première cartographie de quarante risques bien évalués qu'une liste de trois cents risques non hiérarchisés.

## 4. Responsabiliser les propriétaires

Chaque risque majeur a un propriétaire au niveau de la direction, chargé des mesures de maîtrise et des plans d'action. La fonction risques anime, conseille et challenge ; elle ne porte pas les risques à la place des opérationnels.

## 5. Mettre en place le suivi

- plans d'action avec responsables et échéances ;
- premiers indicateurs clés de risque sur les risques majeurs ;
- collecte des incidents significatifs ;
- reporting trimestriel à la direction, annuel au conseil.

## 6. Articuler avec les autres fonctions

- contrôle interne : les contrôles clés sont reliés aux risques ;
- audit interne : le plan d'audit s'appuie sur la cartographie ;
- conformité : les risques de non-conformité sont intégrés.

## Les erreurs à éviter

- un exercice annuel déconnecté des décisions ;
- une cartographie tenue uniquement par la fonction risques ;
- une méthode trop complexe ;
- des tableurs multiples, impossibles à consolider.

## Outiller dès le début

Un outil qui porte la méthode (échelles, matrice, cotation), la cartographie, les plans d'action, les KRI et les incidents évite de reconstruire un dispositif sur tableur qu'il faudra migrer ensuite.
""",
    faq=[
        ("Combien de temps pour une première cartographie ?", "Quelques semaines à quelques mois selon la taille de l'organisation et la disponibilité des dirigeants."),
        ("La fonction risques peut-elle être cumulée avec la conformité ?", "Dans les organisations de taille moyenne, c'est fréquent ; il faut veiller à préserver l'indépendance vis-à-vis des opérationnels."),
    ],
    modules=['cartographie', 'plans', 'kri', 'incidents', 'pilotage'],
    liens=['fiche-de-poste-risk-manager', 'identifier-les-risques-ateliers', 'matrice-criticite-risques-5x5', 'logiciel-gestion-risques-iso-31000'],
),
dict(
    slug='fiche-de-poste-risk-manager',
    titre="Fiche de poste risk manager : missions et compétences",
    description="Missions, compétences, positionnement et indicateurs du risk manager : une fiche de poste type à adapter pour recruter ou faire évoluer la fonction.",
    h1="Fiche de poste du risk manager : missions, compétences et positionnement",
    chapo="Le risk manager anime le dispositif de gestion des risques et éclaire les décisions de la direction. Voici une fiche de poste type, à adapter à la taille et au secteur de l'organisation.",
    categorie='gestion-des-risques', cible='tous',
    mots="fiche de poste risk manager, missions risk manager, compétences gestionnaire des risques, recrutement risk manager",
    corps="""
## Positionnement

- rattachement : direction générale ;
- accès au comité d'audit ou des risques ;
- interlocuteurs : direction, propriétaires des risques, contrôle interne, conformité, audit interne, assureurs.

## Missions principales

1. **Méthode** : proposer et maintenir la politique et la méthodologie de gestion des risques.
2. **Cartographie** : animer l'identification et l'évaluation des risques, consolider la cartographie, la faire valider.
3. **Appétence** : contribuer à la définition de l'appétence au risque et des limites.
4. **Suivi** : suivre les plans d'action, les indicateurs clés de risque et les incidents.
5. **Reporting** : préparer le reporting à la direction générale et au comité.
6. **Conseil** : éclairer les décisions (projets, investissements, nouveaux produits) sur les risques.
7. **Culture** : sensibiliser et former les managers.
8. **Assurances** : selon les organisations, piloter le programme d'assurances.
9. **Continuité** : selon les organisations, coordonner le plan de continuité d'activité.

## Compétences

| Domaine | Attendus |
|---|---|
| technique | référentiels (ISO 31000, COSO), méthodes de cotation, indicateurs |
| métier | compréhension des activités et du secteur |
| analyse | synthèse, chiffres, scénarios |
| relationnel | animation d'ateliers, conviction, diplomatie |
| communication | présentation au comité, rédaction claire |
| outils | maîtrise d'un outil de gestion des risques, tableurs |

## Profil

Formation supérieure en gestion, finance, ingénierie ou audit ; expérience en audit, contrôle de gestion, conformité ou opérations. Une certification en gestion des risques est un atout.

## Indicateurs de performance

- cartographie à jour et validée dans les délais ;
- part des risques majeurs dotés d'un plan d'action et d'un KRI ;
- plans d'action réalisés dans les délais ;
- qualité perçue du reporting par la direction et le comité ;
- nombre de décisions éclairées par une analyse de risque.

## Les pièges du poste

- devenir le propriétaire de tous les risques à la place des opérationnels ;
- produire une cartographie sans lien avec les décisions ;
- passer son temps à consolider des tableurs au lieu d'analyser.

Ce dernier point est souvent la raison pour laquelle les organisations s'équipent d'un outil : le risk manager se consacre à l'animation et à l'analyse, pas à la collecte.
""",
    faq=[
        ("Risk manager et contrôleur interne, quelle différence ?", "Le risk manager anime l'identification et le pilotage des risques ; le contrôleur interne s'assure que les contrôles qui les maîtrisent sont en place et fonctionnent."),
        ("Le risk manager peut-il dépendre du directeur financier ?", "C'est fréquent, mais un rattachement à la direction générale renforce sa vision transversale et son indépendance."),
    ],
    modules=['cartographie', 'kri', 'plans', 'pilotage'],
    liens=['creer-fonction-gestion-des-risques', 'fiche-de-poste-controleur-interne', 'responsable-conformite-missions'],
),
dict(
    slug='fiche-de-poste-controleur-interne',
    titre="Fiche de poste contrôleur interne : missions et compétences",
    description="Missions, compétences, positionnement et indicateurs du contrôleur interne : une fiche de poste type pour recruter ou structurer la fonction.",
    h1="Fiche de poste du contrôleur interne : missions, compétences et indicateurs",
    chapo="Le contrôleur interne veille à ce que les contrôles qui maîtrisent les risques existent, soient appliqués et soient efficaces. Voici une fiche de poste type, à adapter au contexte de chaque organisation.",
    categorie='controle-interne', cible='tous',
    mots="fiche de poste contrôleur interne, missions contrôleur interne, compétences contrôle interne, recrutement contrôleur interne",
    corps="""
## Positionnement

- rattachement : direction générale, direction financière ou direction des risques selon l'organisation ;
- fonction de deuxième niveau, distincte des opérationnels et de l'audit interne ;
- interlocuteurs : managers, propriétaires de processus, risk manager, conformité, audit interne, commissaires aux comptes.

## Missions principales

1. **Référentiel** : construire et maintenir le référentiel de contrôle interne (processus, risques, contrôles clés).
2. **Procédures** : accompagner la rédaction et la mise à jour des procédures.
3. **Contrôles de deuxième niveau** : réaliser ou coordonner les contrôles permanents selon un plan.
4. **Supervision du premier niveau** : vérifier que les contrôles opérationnels sont exécutés et documentés.
5. **Anomalies** : analyser les anomalies, proposer des actions, suivre leur mise en œuvre.
6. **Autoévaluation** : animer les campagnes d'autoévaluation du contrôle interne.
7. **Reporting** : rendre compte à la direction et au comité.
8. **Sensibilisation** : former les opérationnels au contrôle interne.

## Compétences

| Domaine | Attendus |
|---|---|
| technique | COSO, contrôle interne comptable et financier, processus |
| comptabilité et finance | SYSCOHADA ou plan comptable, cycles comptables |
| analyse | tests, échantillonnage, analyse de données |
| rédaction | procédures, rapports, constats |
| relationnel | pédagogie, fermeté, diplomatie |
| outils | outil de contrôle interne, tableurs, extraction de données |

## Profil

Formation en finance, comptabilité, audit ou gestion ; expérience en cabinet d'audit, en comptabilité ou en contrôle de gestion.

## Indicateurs de performance

- part des processus couverts par le référentiel ;
- taux d'exécution des contrôles clés ;
- délai de traitement des anomalies ;
- plans d'action réalisés dans les délais ;
- constats d'audit portant sur des contrôles déjà identifiés comme faibles (mesure de la qualité du deuxième niveau).

## Dans les banques et établissements financiers

Le contrôle permanent est une exigence réglementaire (dans l'UMOA, circulaire 03-2017/CB/C ; en France, arrêté du 3 novembre 2014). Le contrôleur permanent s'inscrit alors dans une organisation prescrite, avec un reporting au superviseur.

## L'outil, prolongement du poste

Un outil où chaque contrôle a son responsable, sa fréquence et ses preuves, où les exécutions et les anomalies sont tracées, permet au contrôleur interne de piloter des centaines de contrôles sans perdre le fil.
""",
    faq=[
        ("Le contrôleur interne réalise-t-il lui-même tous les contrôles ?", "Non : les opérationnels réalisent les contrôles de premier niveau ; le contrôleur interne réalise ceux de deuxième niveau et supervise l'ensemble."),
        ("Contrôleur interne et auditeur interne peuvent-ils être la même personne ?", "C'est déconseillé : l'audit interne doit pouvoir évaluer de façon indépendante le travail du contrôle interne."),
    ],
    modules=['controle_interne', 'processus', 'plans', 'pilotage'],
    liens=['controle-premier-deuxieme-niveau', 'fiche-de-poste-risk-manager', 'circulaire-03-2017-cb-c-controle-interne-banques-umoa', 'evaluer-efficacite-des-controles'],
),
dict(
    slug='responsable-conformite-missions',
    titre="Responsable conformité : missions, positionnement et outils",
    description="Veille, cartographie des risques de non-conformité, contrôle, formation, conseil, reporting : les missions du responsable conformité et les outils qui l'aident.",
    h1="Responsable conformité : missions, positionnement et outils",
    chapo="Le responsable conformité veille à ce que l'organisation respecte les lois, règlements et engagements qui s'appliquent à elle. Sa fonction est obligatoire dans les secteurs régulés et de plus en plus présente ailleurs.",
    categorie='conformite', cible='tous',
    mots="responsable conformité, missions compliance officer, fonction conformité, déontologue missions",
    corps="""
## Positionnement

- rattachement à la direction générale, avec un accès direct au conseil ou à son comité ;
- indépendance vis-à-vis des activités commerciales ;
- dans les banques de l'UMOA, la fonction conformité est encadrée par la circulaire 05-2017/CB/C ; en France, par l'arrêté du 3 novembre 2014 pour les établissements de crédit.

## Les missions

1. **Veille réglementaire** et analyse d'impact des nouveaux textes.
2. **Cartographie des risques de non-conformité**.
3. **Politiques et procédures** : rédaction et mise à jour (LBC/FT, anticorruption, conflits d'intérêts, protection des données selon l'organisation).
4. **Conseil** : avis sur les nouveaux produits, projets, partenariats.
5. **Contrôle** : plan de contrôle de conformité et suivi des anomalies.
6. **Formation** : programme de formations obligatoires.
7. **Alertes** : gestion ou supervision du dispositif d'alerte.
8. **Relations avec les autorités** : réponses aux demandes, déclarations, suivi des recommandations.
9. **Reporting** : direction, conseil, superviseur.

## Les domaines couverts

Selon les secteurs : LBC/FT et sanctions, anticorruption, protection de la clientèle, protection des données, conflits d'intérêts, déontologie, réglementations sectorielles.

## Compétences

Juridiques, connaissance du secteur, rigueur, sens de la pédagogie et capacité à dire non avec diplomatie. Une certification en conformité ou en LBC/FT est un atout.

## Les indicateurs

- obligations nouvelles analysées dans les délais ;
- taux de réalisation du plan de contrôle ;
- formations obligatoires réalisées ;
- anomalies et plans d'action ;
- signalements reçus et traités ;
- recommandations des autorités en retard.

## Les outils

Le responsable conformité gère de nombreux objets reliés entre eux : textes, obligations, risques, contrôles, formations, alertes, déclarations, plans d'action. Un outil de conformité qui les relie évite la dispersion entre tableurs et messageries, et permet de démontrer la diligence lors d'un contrôle.

Dans Egalyx, les modules conformité, LCB-FT, dispositif d'alerte et e-learning sont activés selon les besoins de chaque client.
""",
    faq=[
        ("Une entreprise non régulée a-t-elle besoin d'un responsable conformité ?", "Pas toujours d'un poste dédié, mais d'une personne en charge des obligations (anticorruption, données, sanctions) dès que l'activité l'exige."),
        ("Le responsable conformité peut-il être le juriste ?", "C'est fréquent dans les organisations de taille moyenne ; les deux rôles sont complémentaires mais distincts."),
    ],
    modules=['conformite', 'lcbft', 'alerte', 'elearning', 'plans'],
    liens=['veille-reglementaire-organiser', 'plan-de-controle-conformite', 'circulaire-05-2017-cb-c-conformite-banques-umoa', 'logiciel-conformite-reglementaire-choisir'],
),
dict(
    slug='audit-interne-equipe-reduite',
    titre="Audit interne avec une petite équipe : comment s'organiser",
    description="Prioriser, s'appuyer sur les autres sources d'assurance, analyser les données, co-sourcer : un audit interne efficace à une, deux ou trois personnes.",
    h1="Faire un audit interne efficace avec une petite équipe",
    chapo="Beaucoup de fonctions d'audit interne comptent une à trois personnes. Elles ne peuvent pas tout couvrir, mais elles peuvent apporter beaucoup de valeur si elles s'organisent bien.",
    categorie='audit-interne', cible='tous',
    mots="petite équipe audit interne, auditeur interne seul, audit interne PME, organisation audit interne réduite",
    corps="""
## Accepter de ne pas tout couvrir

Un plan d'audit fondé sur les risques assume des choix : les entités et processus à risque élevé sont audités souvent, les autres plus rarement. Ces choix sont présentés et approuvés par le comité d'audit, qui connaît ainsi les zones non couvertes.

## S'appuyer sur les autres sources d'assurance

- contrôle interne et contrôle permanent ;
- conformité ;
- commissaires aux comptes ;
- inspections et superviseurs ;
- certifications (ISO, sécurité).

Une cartographie de l'assurance (qui couvre quoi) évite les doublons et oriente l'audit vers les zones peu couvertes.

## Des missions plus courtes et plus ciblées

Plutôt qu'un audit complet du processus achats sur huit semaines, des missions ciblées de deux à trois semaines sur les risques majeurs (fichier fournisseurs, délégations, doublons).

## L'analyse de données

Elle démultiplie la petite équipe : un test sur toute la population remplace des jours d'examen de pièces, et des tests programmés surveillent les risques entre deux missions.

## Le co-sourcing

Pour les sujets pointus (systèmes d'information, cybersécurité, actuariat, fraude complexe), faire appel ponctuellement à un expert externe plutôt que de renoncer.

## Les autoévaluations

Faire réaliser par les managers une autoévaluation de leurs contrôles, puis tester un échantillon, permet de couvrir plus large avec moins de ressources.

## Gagner du temps administratif

Dans une petite équipe, le temps passé à mettre en forme les rapports, relancer les recommandations et consolider les tableaux de bord est du temps en moins pour l'audit. C'est là qu'un outil apporte le plus :

- modèles de documents ;
- rapports générés à partir des constats ;
- relances automatiques des recommandations ;
- tableau de bord du comité produit en quelques minutes.

## Préserver l'indépendance

Dans une petite organisation, l'auditeur est souvent sollicité pour des tâches opérationnelles. Il peut conseiller, mais ne doit pas prendre de responsabilités de gestion qu'il aurait ensuite à auditer.
""",
    faq=[
        ("Un auditeur seul peut-il respecter les normes ?", "Oui, les normes s'appliquent quelle que soit la taille ; la supervision peut être organisée avec un pair externe ou le comité d'audit."),
        ("Combien de missions par an pour une petite équipe ?", "Cela dépend de la taille des missions ; mieux vaut moins de missions bien menées et suivies d'effet."),
    ],
    modules=['audit', 'analyse', 'recommandations', 'controle_interne', 'pilotage'],
    liens=['plan-audit-fonde-sur-les-risques', 'externaliser-audit-interne-cosourcing', 'audit-continu-monitoring-continu', 'creer-fonction-audit-interne'],
),
dict(
    slug='controle-interne-pme-sans-equipe-dediee',
    titre="Contrôle interne en PME sans équipe dédiée : l'essentiel",
    description="Les dix contrôles essentiels d'une PME, le rôle du dirigeant et de l'expert-comptable, et comment les suivre sans service de contrôle interne.",
    h1="Contrôle interne en PME sans équipe dédiée : les dix contrôles essentiels",
    chapo="Une PME n'a pas besoin d'un service de contrôle interne pour se protéger. Une dizaine de contrôles bien choisis, réalisés régulièrement par le dirigeant et quelques collaborateurs, couvrent l'essentiel des risques.",
    categorie='controle-interne', cible='tous',
    mots="contrôle interne PME, contrôles essentiels PME, contrôle interne petite entreprise, dirigeant PME contrôle",
    corps="""
## Les dix contrôles essentiels

| N° | Contrôle | Qui | Fréquence |
|---|---|---|---|
| 1 | revue des relevés bancaires et des paiements | dirigeant | mensuelle |
| 2 | double signature au-delà d'un seuil | dirigeant + responsable financier | à chaque paiement |
| 3 | contre-appel avant toute modification de RIB fournisseur | comptabilité | à chaque modification |
| 4 | rapprochement bancaire | comptable, revu par le dirigeant | mensuelle |
| 5 | inventaire de caisse inopiné | dirigeant | mensuelle |
| 6 | suivi des créances clients échues | dirigeant, commercial | mensuelle |
| 7 | revue de la paie (effectifs, variations) | dirigeant | mensuelle |
| 8 | inventaire physique des stocks | équipe, avec un contrôle croisé | annuelle ou plus |
| 9 | sauvegardes testées | prestataire informatique | trimestrielle |
| 10 | revue des comptes utilisateurs des logiciels | dirigeant | semestrielle |

## Le rôle du dirigeant

Dans une PME, le dirigeant est le principal contrôle compensatoire : sa revue régulière des opérations remplace la séparation des tâches impossible à mettre en place avec un petit effectif. Encore faut-il qu'elle soit réelle et régulière.

## Le rôle de l'expert-comptable

L'expert-comptable peut assurer certains contrôles (rapprochements, revue des comptes sensibles) et alerter sur les anomalies. Les missions et les points d'attention gagnent à être définis par écrit.

## Formaliser sans alourdir

- une page de règles simples (seuils, signatures, contre-appel) ;
- une liste des contrôles avec responsable et fréquence ;
- une trace de chaque contrôle réalisé (signature, date, commentaire) ;
- un suivi des anomalies et des actions.

## Les signaux qui doivent alerter

- une baisse de marge inexpliquée ;
- des écarts de caisse répétés ;
- un collaborateur qui ne prend jamais de congés ;
- des fournisseurs nouveaux et inconnus ;
- des retards inhabituels dans la production des états financiers.

## Grandir sans tout reconstruire

Lorsque la PME grandit, ces contrôles deviennent la base d'un référentiel plus complet. Un outil simple, où chaque contrôle a son responsable et sa fréquence et où chaque exécution est tracée, accompagne cette croissance sans imposer la lourdeur d'un grand groupe.
""",
    faq=[
        ("Une PME a-t-elle une obligation de contrôle interne ?", "Pas toujours de façon formalisée, mais le dirigeant a la responsabilité de protéger les actifs de l'entreprise, et les commissaires aux comptes, banques et investisseurs y sont attentifs."),
        ("Combien de temps par mois pour ces contrôles ?", "Quelques heures par mois pour le dirigeant suffisent généralement si les contrôles sont bien organisés."),
    ],
    modules=['controle_interne', 'processus', 'plans'],
    liens=['separation-des-taches-matrice', 'controle-caisse-tresorerie', 'controle-interne-logiciel-pme', 'gestion-risques-pme-cote-divoire'],
),
dict(
    slug='indicateurs-performance-fonction-audit',
    titre="Indicateurs de performance de l'audit interne : lesquels suivre",
    description="Réalisation du plan, délais, mise en œuvre des recommandations, satisfaction, compétences : les indicateurs de performance d'une fonction d'audit interne.",
    h1="Indicateurs de performance de la fonction d'audit interne",
    chapo="L'audit interne évalue la performance des autres ; il doit aussi mesurer la sienne. Quelques indicateurs bien choisis, présentés au comité d'audit, renforcent la crédibilité de la fonction.",
    categorie='audit-interne', cible='tous',
    mots="indicateurs performance audit interne, KPI audit interne, mesurer performance audit, tableau de bord audit interne",
    corps="""
## Les quatre familles d'indicateurs

### 1. Réalisation

| Indicateur | Calcul |
|---|---|
| taux de réalisation du plan | missions réalisées / missions prévues |
| respect du budget temps | jours réels / jours prévus par mission |
| missions non prévues | nombre et part du temps consacré |

### 2. Délais

- délai entre la fin des travaux et le rapport provisoire ;
- délai entre le rapport provisoire et le rapport définitif ;
- délai de réponse des audités.

### 3. Influence

- taux de mise en œuvre des recommandations à l'échéance ;
- part des recommandations acceptées par les audités ;
- recommandations majeures en retard ;
- constats répétés d'une mission à l'autre.

### 4. Qualité et compétences

- satisfaction des audités (enquête après mission) ;
- satisfaction du comité d'audit ;
- résultats de l'évaluation externe de la qualité ;
- heures de formation par auditeur ;
- part des auditeurs certifiés.

## Les pièges

- privilégier le nombre de missions au détriment de leur pertinence ;
- mesurer le nombre de recommandations émises (qui pousse à multiplier les recommandations mineures) ;
- ignorer la qualité perçue ;
- présenter des indicateurs sans analyse.

## Présenter au comité d'audit

Une page annuelle, avec une comparaison sur deux ou trois ans, et un commentaire sur les écarts. Les indicateurs servent aussi au programme d'assurance et d'amélioration de la qualité.

## Les produire sans effort

Lorsque les missions (dates, temps passé, rapports) et les recommandations (échéances, statuts) sont gérées dans un outil, ces indicateurs se calculent automatiquement. Le responsable de l'audit se consacre à leur analyse.
""",
    faq=[
        ("Quel est le meilleur indicateur de l'audit interne ?", "Aucun ne suffit seul ; le taux de mise en œuvre des recommandations est souvent considéré comme le plus révélateur de l'influence de la fonction."),
        ("Faut-il fixer des objectifs chiffrés ?", "Oui, avec prudence : ils doivent encourager la qualité et la pertinence, pas seulement le volume."),
    ],
    modules=['audit', 'recommandations', 'pilotage'],
    liens=['programme-assurance-qualite-audit-interne', 'suivi-recommandations-taux-mise-en-oeuvre', 'tableau-de-bord-comite-audit-indicateurs'],
),
dict(
    slug='logiciel-suivi-recommandations-audit',
    titre="Logiciel de suivi des recommandations d'audit : le guide",
    description="Registre unique, relances, preuves, tableaux de bord : ce qu'un logiciel de suivi des recommandations d'audit doit offrir, et comment le choisir.",
    h1="Logiciel de suivi des recommandations d'audit : fonctionnalités et choix",
    chapo="Le suivi des recommandations est souvent la première raison pour laquelle une fonction d'audit s'équipe : les tableurs ne tiennent plus quand les recommandations se comptent par centaines et viennent de plusieurs sources.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel suivi des recommandations, outil suivi recommandations audit, logiciel plan d'action audit, suivi recommandations Cour des comptes",
    corps="""
## Les signes qu'il est temps de s'équiper

- plusieurs fichiers de suivi qui ne concordent pas ;
- des relances manuelles par courriel qui prennent des jours ;
- des recommandations déclarées réalisées sans preuve ;
- un tableau de bord du comité qui demande une semaine de consolidation ;
- des recommandations des superviseurs ou de la Cour des comptes suivies à part.

## Les fonctionnalités indispensables

| Fonctionnalité | Pourquoi |
|---|---|
| registre unique multi-origines | audit interne, commissaires aux comptes, superviseurs, inspections, bailleurs |
| responsables et échéances | responsabilisation |
| accès des audités | ils mettent à jour eux-mêmes leurs actions |
| relances automatiques | avant et après échéance |
| preuves jointes | clôture fondée sur des éléments |
| circuit de validation | l'audit vérifie avant de clôturer |
| historique | reports, commentaires, changements de statut |
| tableaux de bord | taux de mise en œuvre, retards, par entité |
| lien avec les missions | du constat à la recommandation, sans ressaisie |

## Les questions à poser lors d'une démonstration

1. Comment un responsable audité met-il à jour une recommandation ? Combien de clics ?
2. Comment gérez-vous les reports d'échéance ?
3. Le tableau de bord du comité est-il produit automatiquement ?
4. Peut-on suivre plusieurs entités ou filiales séparément et en consolidé ?
5. Comment les droits d'accès sont-ils gérés ?
6. Quelles notifications sont envoyées, et sont-elles paramétrables ?

## Les pièges

- un outil où seul l'audit a accès, qui reproduit les relances par courriel ;
- l'absence de preuve exigée à la déclaration de réalisation ;
- une reprise des recommandations existantes non prévue.

## Ce que propose Egalyx

Le module recommandations d'Egalyx relie constats et recommandations, donne accès aux responsables pour la mise à jour, gère les relances, les preuves et les tableaux de bord, et fonctionne en multi-entités. Il s'intègre au module d'audit interne et au module plans d'action. Une démonstration permet de le tester sur vos propres cas.
""",
    faq=[
        ("Peut-on reprendre les recommandations existantes ?", "Oui, une reprise depuis un fichier est généralement prévue au démarrage ; c'est un point à vérifier avec l'éditeur."),
        ("Les audités doivent-ils avoir un compte ?", "C'est préférable : ils mettent à jour leurs actions et joignent les preuves eux-mêmes."),
    ],
    modules=['recommandations', 'audit', 'plans', 'pilotage', 'multi'],
    liens=['suivi-recommandations-taux-mise-en-oeuvre', 'plan-action-correctif-logiciel', 'demo-logiciel-grc-questions-a-poser'],
),
dict(
    slug='logiciel-gestion-incidents-operationnels',
    titre="Logiciel de gestion des incidents opérationnels : le guide",
    description="Déclaration simple, validation, pertes, causes, lien avec la cartographie, tableaux de bord : choisir un logiciel de gestion des incidents.",
    h1="Logiciel de gestion des incidents opérationnels : comment le choisir",
    chapo="La collecte des incidents ne fonctionne que si la déclaration est simple et si les incidents servent à quelque chose. Le logiciel doit répondre à ces deux exigences.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel gestion des incidents, outil déclaration incidents, logiciel risque opérationnel, base incidents logiciel",
    corps="""
## Les besoins

- permettre à tout collaborateur habilité de déclarer un incident rapidement ;
- qualifier l'incident (catégorie, impacts, causes) ;
- le valider et l'analyser ;
- suivre les actions correctives ;
- le relier aux risques de la cartographie ;
- produire des statistiques et des tableaux de bord.

## Les fonctionnalités à vérifier

| Fonctionnalité | Ce qu'il faut vérifier |
|---|---|
| formulaire de déclaration | court, compréhensible par un non-spécialiste |
| circuit de validation | déclarant, responsable, fonction risques |
| impacts | financier (brut, récupéré, net), clients, réglementaire, réputation |
| causes | catégories paramétrables, analyse des causes racines |
| lien avec la cartographie | rattachement à un risque, impact sur la cotation |
| actions | plans d'action avec responsables et échéances |
| notifications | alerte des responsables selon la gravité |
| statistiques | par entité, catégorie, période, cause |
| confidentialité | accès restreint aux incidents sensibles |

## Les questions à poser en démonstration

1. Combien de temps faut-il pour déclarer un incident simple ?
2. Comment un incident fait-il évoluer la cotation d'un risque ?
3. Comment les incidents sont-ils présentés au comité des risques ?
4. Peut-on importer un historique d'incidents ?
5. Les catégories sont-elles paramétrables (par exemple, catégories bâloises pour une banque) ?

## Les pièges

- un formulaire trop long, qui décourage la déclaration ;
- une base d'incidents déconnectée de la cartographie et des plans d'action ;
- l'absence de retour aux déclarants.

## Ce que propose Egalyx

Le module incidents d'Egalyx permet la déclaration, la qualification, le suivi des pertes et des actions, avec un lien vers la cartographie des risques et les tableaux de bord. Il est activé selon les besoins de chaque client. Une démonstration sur vos propres catégories d'incidents permet de juger de sa simplicité.
""",
    faq=[
        ("Un logiciel d'incidents convient-il hors secteur financier ?", "Oui : industrie, santé, services, secteur public ont tous intérêt à collecter et analyser leurs incidents."),
        ("Les incidents de sécurité informatique peuvent-ils y être suivis ?", "Oui, en complément des outils techniques de la DSI, pour leur dimension risque et action."),
    ],
    modules=['incidents', 'cartographie', 'plans', 'pilotage', 'alerte'],
    liens=['base-incidents-collecte-pertes', 'analyse-causes-racines-incident', 'demo-logiciel-grc-questions-a-poser'],
),
dict(
    slug='logiciel-kri-tableau-de-bord-risques',
    titre="Logiciel KRI et tableau de bord des risques : bien choisir",
    description="Collecte des valeurs, seuils, alertes, tendances, lien avec la cartographie, tableaux de bord : ce qu'un logiciel de suivi des KRI doit offrir.",
    h1="Logiciel de suivi des KRI et tableau de bord des risques : bien choisir",
    chapo="Suivre quelques KRI dans un tableur est possible. Suivre des dizaines d'indicateurs, sur plusieurs entités, avec des seuils, des alertes et un historique, demande un outil.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="logiciel KRI, outil indicateurs de risque, tableau de bord des risques logiciel, suivi KRI",
    corps="""
## Les besoins

- définir les indicateurs (formule, source, fréquence, propriétaire) ;
- collecter les valeurs (saisie ou import) ;
- comparer aux seuils et alerter ;
- visualiser les tendances ;
- relier chaque KRI aux risques qu'il surveille ;
- produire les tableaux de bord de la direction et du comité.

## Les fonctionnalités à vérifier

| Fonctionnalité | Ce qu'il faut vérifier |
|---|---|
| fiche indicateur | définition, formule, source, propriétaire, fréquence |
| seuils | vert, orange, rouge ; sens (à la hausse ou à la baisse) |
| collecte | saisie simple, import de fichiers, rappels de saisie |
| alertes | notification du propriétaire en cas de franchissement |
| historique et tendance | graphiques sur plusieurs périodes |
| lien avec la cartographie | KRI rattachés aux risques ; affichage dans la fiche risque |
| multi-entités | mêmes KRI par filiale, consolidation |
| tableaux de bord | vue direction, vue comité, export |

## Les questions à poser en démonstration

1. Comment un propriétaire saisit-il la valeur mensuelle de son indicateur ?
2. Que se passe-t-il quand un seuil est franchi ?
3. Comment voit-on la tendance sur douze mois ?
4. Comment le KRI apparaît-il dans la fiche du risque et dans le tableau de bord du comité ?
5. Peut-on importer les valeurs depuis un fichier extrait d'un autre système ?

## Les pièges

- un outil de visualisation sans lien avec les risques ;
- des indicateurs sans propriétaire ni rappel de saisie ;
- des tableaux de bord qui demandent une mise en forme manuelle.

## Ce que propose Egalyx

Le module KRI d'Egalyx gère la définition des indicateurs, la saisie des valeurs, les seuils et les alertes, les tendances et le lien avec la cartographie ; le module pilotage produit les tableaux de bord de la direction, en fonction des modules attribués au client.
""",
    faq=[
        ("Un logiciel KRI se connecte-t-il automatiquement aux systèmes ?", "Selon les outils ; l'import de fichiers extraits des systèmes est la solution la plus courante et la plus simple à mettre en place."),
        ("Combien de KRI peut-on suivre ?", "Techniquement beaucoup ; en pratique, la limite est la capacité des équipes à les analyser."),
    ],
    modules=['kri', 'cartographie', 'pilotage', 'alerte', 'multi'],
    liens=['kri-exemples-par-processus', 'seuils-kri-alerte', 'indicateurs-risques-kri', 'demo-logiciel-grc-questions-a-poser'],
),
]
