"""Lot 10 — contrôle interne : méthodes et contrôles clés."""

ARTICLES = [
dict(
    slug='separation-des-taches-matrice',
    titre="Séparation des tâches : la matrice des incompatibilités",
    description="Autoriser, exécuter, enregistrer, contrôler : construire une matrice de séparation des tâches, détecter les conflits et compenser quand l'effectif est réduit.",
    h1="Séparation des tâches : construire et faire vivre la matrice des incompatibilités",
    chapo="La séparation des tâches est l'un des principes les plus anciens du contrôle interne : une même personne ne doit pas pouvoir engager, exécuter et dissimuler une opération. Encore faut-il savoir où sont les incompatibilités et les vérifier régulièrement.",
    categorie='controle-interne', cible='tous',
    mots="séparation des tâches, matrice séparation des tâches, incompatibilités contrôle interne, conflits de droits",
    corps="""
## Le principe

Quatre fonctions doivent, autant que possible, être confiées à des personnes différentes :

1. **autoriser** l'opération ;
2. **exécuter** l'opération (détenir le bien ou les fonds) ;
3. **enregistrer** l'opération en comptabilité ;
4. **contrôler** l'opération (rapprochement, vérification).

Lorsqu'une même personne cumule deux de ces fonctions sur le même flux, elle peut commettre une erreur ou une fraude et la dissimuler.

## Construire la matrice

La matrice croise les tâches sensibles d'un processus. Une case marquée signale une incompatibilité.

| Tâche | Créer un fournisseur | Saisir une facture | Valider un paiement | Émettre le virement | Rapprocher la banque |
|---|---|---|---|---|---|
| créer un fournisseur | | x | x | x | |
| saisir une facture | x | | x | | |
| valider un paiement | x | x | | x | |
| émettre le virement | x | | x | | x |
| rapprocher la banque | | | | x | |

On construit une matrice par processus sensible : achats, ventes, paie, trésorerie, stocks, gestion des accès.

## Vérifier les conflits réels

La matrice décrit ce qui est interdit. Il faut ensuite comparer avec la réalité :

- qui détient quels droits dans le système (extraction des profils) ;
- qui réalise effectivement quelles tâches (fiches de poste, journaux) ;
- quels conflits existent, et sont-ils justifiés ?

C'est l'objet de la revue des habilitations, à mener au moins une fois par an.

## Quand l'effectif ne permet pas la séparation

Dans une PME ou une petite agence, la séparation complète est souvent impossible. On met alors en place des **contrôles compensatoires** :

- revue mensuelle par le dirigeant des paiements et des relevés bancaires ;
- double signature au-delà d'un seuil ;
- rapprochement réalisé par une personne extérieure (expert-comptable) ;
- analyse périodique des opérations atypiques.

L'important est que le conflit soit connu, documenté et compensé.

## Les conflits les plus fréquents

- un comptable qui peut à la fois créer un fournisseur et émettre un virement ;
- un gestionnaire de paie qui peut modifier les données salariales et valider la paie ;
- un caissier qui tient la caisse et passe les écritures ;
- un administrateur informatique qui a aussi des droits métier.

## L'apport d'un outil

Une matrice de séparation des tâches documentée dans le référentiel de contrôle interne, reliée aux processus et aux contrôles clés, avec des contrôles compensatoires testés périodiquement, transforme un principe théorique en dispositif vérifiable.
""",
    faq=[
        ("La séparation des tâches est-elle obligatoire ?", "C'est un principe fondamental du contrôle interne, repris par les référentiels (COSO) et par de nombreux textes sectoriels, notamment bancaires."),
        ("Que faire dans une entreprise de cinq personnes ?", "Identifier les conflits inévitables et les compenser par une revue du dirigeant ou d'un tiers."),
    ],
    modules=['controle_interne', 'processus', 'analyse', 'cartographie'],
    liens=['revue-des-habilitations-acces', 'controle-interne-pme-sans-equipe-dediee', 'evaluer-efficacite-des-controles', 'delegations-pouvoirs-signatures'],
),
dict(
    slug='revue-des-habilitations-acces',
    titre="Revue des habilitations : méthode pour contrôler les accès",
    description="Extraire les droits, faire valider par les responsables, supprimer les comptes inutiles, traiter les conflits : une méthode de revue des accès.",
    h1="Revue des habilitations : une méthode pour contrôler qui a accès à quoi",
    chapo="Les comptes d'anciens salariés encore actifs, les droits accumulés au fil des mutations et les profils administrateurs trop nombreux sont parmi les constats les plus fréquents en audit. La revue des habilitations est le contrôle qui les traite.",
    categorie='controle-interne', cible='tous',
    mots="revue des habilitations, revue des accès, contrôle des droits utilisateurs, gestion des accès logiques",
    corps="""
## Les objectifs

- vérifier que chaque compte correspond à une personne présente et identifiée ;
- vérifier que les droits sont nécessaires à la fonction ;
- détecter les conflits de séparation des tâches ;
- limiter les comptes à privilèges.

## La méthode en six étapes

1. **Définir le périmètre** : applications critiques (comptabilité, paie, trésorerie, systèmes métier), annuaire, bases de données.
2. **Extraire** les comptes et leurs droits, avec la date de dernière connexion.
3. **Rapprocher** avec la liste du personnel (RH) : départs, mutations, prestataires.
4. **Faire valider** par chaque responsable hiérarchique les droits de son équipe.
5. **Corriger** : supprimer, désactiver ou modifier, puis vérifier que la correction est faite.
6. **Documenter** : qui a validé quoi, quelles corrections, quelles exceptions acceptées.

## Les anomalies à rechercher

| Anomalie | Exemple |
|---|---|
| compte orphelin | salarié parti depuis six mois, compte actif |
| compte générique | « compta1 » partagé par plusieurs personnes |
| droits excessifs | stagiaire avec droit de validation des paiements |
| conflit | même personne crée les fournisseurs et émet les virements |
| compte inactif | aucune connexion depuis un an |
| privilèges | trop d'administrateurs |

## La fréquence

Une revue annuelle est un minimum ; semestrielle ou trimestrielle pour les applications critiques et les comptes à privilèges. En complément, le processus d'arrivée, de mutation et de départ doit déclencher les modifications au fil de l'eau.

## Les pièges

- une validation « en bloc » par le responsable sans examen réel ;
- des corrections demandées mais jamais vérifiées ;
- des applications oubliées (outils annexes, solutions en ligne) ;
- des comptes techniques et de prestataires non revus.

## Documenter comme un contrôle clé

La revue des habilitations est un contrôle clé : elle doit figurer dans le plan de contrôle, avec son responsable, sa fréquence et ses preuves. Dans un outil de contrôle interne, chaque campagne de revue devient une exécution de contrôle, avec ses anomalies et ses plans d'action suivis jusqu'à la correction.

Côté Egalyx, les accès à la plateforme elle-même sont gérés par rôle, avec double authentification obligatoire pour les administrateurs.
""",
    faq=[
        ("Qui doit valider les habilitations ?", "Le responsable hiérarchique ou le propriétaire de l'application, pas l'équipe informatique seule."),
        ("La revue des habilitations concerne-t-elle les prestataires ?", "Oui, les comptes de prestataires et les comptes techniques doivent être inclus."),
    ],
    modules=['controle_interne', 'plans', 'rgpd', 'audit'],
    liens=['separation-des-taches-matrice', 'controles-generaux-informatiques-itgc', 'cartographie-risques-cyber', 'iso-27001-gestion-risques-securite-information'],
),
dict(
    slug='controle-caisse-tresorerie',
    titre="Contrôle de la caisse et de la trésorerie : les contrôles clés",
    description="Inventaire de caisse inopiné, plafonds, rapprochements bancaires, signatures, mobile money : les contrôles clés de la caisse et de la trésorerie.",
    h1="Caisse et trésorerie : les contrôles clés pour sécuriser l'argent de l'entreprise",
    chapo="La trésorerie concentre les risques de détournement les plus directs. Les contrôles qui la protègent sont connus et peu coûteux ; ils sont pourtant souvent incomplets, surtout dans les agences et les sites éloignés.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle de caisse, contrôle trésorerie, inventaire de caisse, rapprochement bancaire, sécuriser la trésorerie",
    corps="""
## Les risques

- détournement d'espèces ;
- paiements frauduleux (faux fournisseur, fraude au président, modification de coordonnées bancaires) ;
- erreurs de saisie non détectées ;
- manque de visibilité sur la trésorerie disponible ;
- vol ou perte matérielle.

## Les contrôles sur la caisse

| Contrôle | Fréquence |
|---|---|
| plafond d'encaisse et versement en banque au-delà | quotidien |
| arrêté de caisse signé par le caissier | quotidien |
| inventaire inopiné par une personne indépendante | mensuel ou aléatoire |
| pièces justificatives pour chaque décaissement | à chaque opération |
| plafond par décaissement en espèces | permanent |
| rapprochement caisse et comptabilité | mensuel |

Dans les contextes où les espèces restent très utilisées, le procès-verbal d'inventaire inopiné, signé par le caissier et le contrôleur, est un contrôle essentiel.

## Les contrôles sur la banque

- rapprochement bancaire mensuel, revu et signé ;
- apurement des suspens anciens ;
- double signature ou double validation électronique au-delà d'un seuil ;
- liste des signataires à jour auprès des banques ;
- contre-appel systématique pour toute modification de coordonnées bancaires d'un fournisseur ;
- séparation entre la préparation et la validation des virements.

## Les contrôles sur le mobile money

Lorsque l'entreprise encaisse ou paie par mobile money, les comptes marchands doivent être traités comme des comptes bancaires : rapprochement régulier avec les relevés de l'opérateur, habilitations limitées, plafonds, revue des opérations inhabituelles.

## Les indicateurs à suivre

- nombre de rapprochements en retard ;
- montant et ancienneté des suspens ;
- écarts constatés lors des inventaires de caisse ;
- nombre de modifications de coordonnées bancaires et part vérifiée par contre-appel.

## Organiser le contrôle dans les agences

Pour un réseau d'agences, le contrôle doit être homogène : même procédure, mêmes contrôles, mêmes preuves. Un outil où chaque agence exécute ses contrôles de caisse et dépose ses procès-verbaux, avec un tableau de bord consolidé au siège, permet de voir immédiatement l'agence qui décroche.
""",
    faq=[
        ("Faut-il faire des inventaires de caisse inopinés ?", "Oui, c'est l'un des contrôles les plus dissuasifs ; il doit être réalisé par une personne indépendante du caissier."),
        ("Comment se protéger de la fraude au changement de RIB ?", "Par un contre-appel systématique au fournisseur, à un numéro déjà connu, avant toute modification de coordonnées bancaires."),
    ],
    modules=['controle_interne', 'processus', 'incidents', 'kri', 'multi'],
    liens=['separation-des-taches-matrice', 'detection-fraude-analyse-donnees', 'doubles-paiements-detection', 'kri-exemples-par-processus'],
),
dict(
    slug='risques-achats-fraude-fournisseurs',
    titre="Risques achats : fraudes fournisseurs et contrôles clés",
    description="Fournisseurs fictifs, collusion, surfacturation, faux RIB, fractionnement : les risques du processus achats et les contrôles clés pour les maîtriser.",
    h1="Risques du processus achats : fraudes fournisseurs et contrôles clés",
    chapo="Le processus achats est l'un des plus exposés à la fraude et à la corruption. La cartographie de ses risques et la mise en place de quelques contrôles clés réduisent fortement l'exposition.",
    categorie='controle-interne', cible='tous',
    mots="risques achats, fraude fournisseurs, contrôle interne achats, cartographie risques achats, surfacturation",
    corps="""
## Les étapes et leurs risques

| Étape | Risques |
|---|---|
| expression du besoin | besoin fictif, surdimensionné, découpé pour éviter les seuils |
| sélection du fournisseur | favoritisme, collusion, conflit d'intérêts, fournisseur fictif |
| commande | engagement sans autorisation, prix non conforme |
| réception | réception fictive ou partielle non signalée |
| facturation | surfacturation, double facturation |
| paiement | faux RIB, double paiement, paiement sans service fait |

## Les contrôles clés

### Sur le fichier fournisseurs

- création et modification par une personne qui ne paie pas ;
- pièces justificatives (immatriculation, coordonnées bancaires attestées) ;
- contre-appel sur toute modification bancaire ;
- revue périodique des fournisseurs inactifs ou en doublon.

### Sur la sélection

- mise en concurrence au-delà de seuils définis ;
- déclaration d'absence de conflit d'intérêts par les acheteurs et les membres des commissions ;
- évaluation des fournisseurs sensibles (intégrité, solidité).

### Sur le cycle commande-réception-facture

- rapprochement à trois voies : commande, réception, facture ;
- respect des délégations pour la validation des commandes ;
- blocage des factures sans commande.

### Sur le paiement

- validation selon les délégations ;
- détection des doublons avant paiement ;
- revue des paiements urgents ou hors procédure.

## Les signaux d'alerte

- fournisseur dont l'adresse ou le compte bancaire correspond à un salarié ;
- concentration des achats sur un fournisseur sans justification ;
- commandes juste en dessous des seuils de mise en concurrence ;
- factures rondes, séquentielles, ou émises le week-end ;
- hausse de prix sans renégociation documentée.

L'analyse de données permet de tester ces signaux sur toute la population, et non sur un échantillon.

## Organiser le dispositif

Cartographie des risques achats, contrôles clés documentés et exécutés, tests d'analyse de données programmés, plans d'action suivis : ces briques, réunies dans un même outil, permettent à la direction financière et à l'audit de suivre le même référentiel.
""",
    faq=[
        ("Qu'est-ce que le rapprochement à trois voies ?", "Le contrôle de cohérence entre la commande, le bon de réception et la facture avant paiement."),
        ("Comment détecter un fournisseur fictif ?", "En rapprochant le fichier fournisseurs des données du personnel (adresses, comptes bancaires, téléphones) et en vérifiant l'existence légale des fournisseurs récents."),
    ],
    modules=['cartographie', 'controle_interne', 'analyse', 'processus', 'plans'],
    liens=['doubles-paiements-detection', 'detection-fraude-analyse-donnees', 'evaluation-risques-fournisseurs-tiers', 'marches-publics-risques-fraude-controles'],
),
dict(
    slug='risques-paie-fraude-controles',
    titre="Risques de la paie : fraudes, erreurs et contrôles clés",
    description="Salariés fictifs, primes indues, erreurs de calcul, déclarations : les risques du processus paie, les contrôles clés et les tests de données.",
    h1="Processus paie : les risques de fraude et d'erreur, et les contrôles clés",
    chapo="La paie représente souvent le premier poste de charges. Les fraudes y sont discrètes (salariés fictifs, primes indues) et les erreurs répétées chaque mois. Quelques contrôles bien choisis suffisent à réduire fortement le risque.",
    categorie='controle-interne', cible='tous',
    mots="risques paie, fraude paie, salariés fictifs, contrôle interne paie, audit de la paie",
    corps="""
## Les risques

| Risque | Exemple |
|---|---|
| salarié fictif | personne inexistante payée chaque mois |
| salarié sorti toujours payé | départ non saisi |
| éléments variables indus | primes, heures supplémentaires sans justification |
| modification frauduleuse | changement de salaire ou de compte bancaire non autorisé |
| erreur de calcul | mauvais paramétrage d'un taux, d'un barème |
| déclarations sociales et fiscales | retard, erreur, pénalités |
| confidentialité | fuite des données salariales |

## Les contrôles clés

- séparation entre la saisie des données (RH) et la validation de la paie (finance) ;
- validation des entrées, sorties et modifications de salaire par une personne habilitée, sur pièces ;
- contrôle de variation mensuelle : comparer la masse salariale et les effectifs au mois précédent, expliquer les écarts ;
- revue des éléments variables par le responsable hiérarchique ;
- contre-appel ou vérification pour tout changement de compte bancaire ;
- rapprochement annuel entre la paie et le registre du personnel ;
- contrôle des déclarations sociales et de leur paiement.

## Les tests par analyse de données

| Test | Ce qu'il détecte |
|---|---|
| même compte bancaire pour plusieurs salariés | salariés fictifs, détournement |
| salarié sans absence ni congé sur deux ans | salarié fictif possible |
| paie versée après la date de sortie | sortie non traitée |
| hausse de salaire supérieure à un seuil | modification à justifier |
| heures supplémentaires très élevées et récurrentes | abus ou erreur |
| comptes bancaires communs entre salariés et fournisseurs | conflit ou fraude |

## Le recensement physique

Dans les organisations où le risque de salariés fictifs est élevé (grands effectifs, sites dispersés, secteur public), un recensement physique périodique, avec contrôle d'identité et de présence, reste une mesure efficace.

## Suivre dans la durée

Ces contrôles et ces tests, programmés dans un outil (exécution mensuelle des contrôles, tests de données planifiés, anomalies suivies jusqu'à leur traitement), donnent à la direction et à l'audit une assurance continue sur la paie.
""",
    faq=[
        ("À quelle fréquence auditer la paie ?", "La paie est souvent auditée tous les deux ou trois ans, avec des contrôles et des tests de données mensuels entre deux audits."),
        ("Les données de paie sont-elles des données personnelles ?", "Oui ; leur traitement doit respecter la réglementation applicable (loi ivoirienne 2013-450, RGPD en France) et les accès doivent être limités."),
    ],
    modules=['controle_interne', 'analyse', 'cartographie', 'plans'],
    liens=['detection-fraude-analyse-donnees', 'separation-des-taches-matrice', 'tests-analyse-donnees-audit-interne', 'audit-continu-monitoring-continu'],
),
dict(
    slug='controles-generaux-informatiques-itgc',
    titre="Contrôles généraux informatiques (ITGC) : le guide",
    description="Accès, changements, exploitation, sauvegardes : les quatre familles de contrôles généraux informatiques (ITGC) et leurs tests.",
    h1="Contrôles généraux informatiques (ITGC) : les quatre familles et leurs tests",
    chapo="Les contrôles automatiques d'un système d'information ne valent que si le système lui-même est maîtrisé. C'est le rôle des contrôles généraux informatiques, examinés par les commissaires aux comptes et l'audit interne.",
    categorie='cybersecurite', cible='tous',
    mots="contrôles généraux informatiques, ITGC, audit informatique, contrôle interne système d'information",
    corps="""
## Pourquoi les ITGC comptent

Un contrôle automatique (blocage d'une facture sans commande, calcul de la paie) est fiable tant que personne ne peut le modifier sans autorisation et que le système fonctionne correctement. Les contrôles généraux informatiques sont la fondation sur laquelle reposent les contrôles applicatifs.

## Les quatre familles

### 1. Gestion des accès

- création, modification et suppression des comptes sur demande validée ;
- revue périodique des habilitations ;
- mots de passe robustes, double authentification pour les accès sensibles ;
- limitation et surveillance des comptes à privilèges.

### 2. Gestion des changements

- toute modification (paramétrage, développement, mise à jour) est demandée, testée, approuvée, puis mise en production ;
- séparation entre développement et production ;
- traçabilité des changements.

### 3. Exploitation

- surveillance des traitements (interfaces, traitements de nuit) ;
- gestion des incidents ;
- sauvegardes réalisées et testées par des restaurations.

### 4. Développement et acquisition

- projets encadrés : besoins, tests, recette par les utilisateurs, validation avant mise en service ;
- migration des données contrôlée.

## Les tests de l'auditeur

| Domaine | Test |
|---|---|
| accès | échantillon de nouveaux comptes : demande validée ? ; départs : comptes désactivés ? |
| privilèges | liste des administrateurs justifiée ? |
| changements | échantillon de changements : demande, test, approbation ? |
| sauvegardes | journal des sauvegardes ; preuve d'un test de restauration |
| incidents | incidents majeurs analysés et clos ? |

## Les applications en ligne

Pour une application en ligne (SaaS), une partie des ITGC est assurée par l'éditeur. L'entreprise reste responsable de la gestion de ses propres utilisateurs et de ses paramétrages, et doit obtenir de l'éditeur les éléments d'assurance sur le reste (sécurité, sauvegardes, hébergement).

## Les intégrer au contrôle interne

Les ITGC sont des contrôles comme les autres : responsable, fréquence, preuve, test. Les intégrer au référentiel de contrôle interne, aux côtés des contrôles métier, donne une vision complète et évite qu'ils restent l'affaire de la seule DSI.
""",
    faq=[
        ("Les commissaires aux comptes testent-ils les ITGC ?", "Oui, lorsqu'ils s'appuient sur les contrôles automatiques des systèmes pour leur audit des comptes."),
        ("Une PME est-elle concernée par les ITGC ?", "Oui, à son échelle : gestion des accès, sauvegardes testées et maîtrise des changements sont essentiels même avec un seul logiciel de gestion."),
    ],
    modules=['controle_interne', 'audit', 'cartographie', 'pca'],
    liens=['revue-des-habilitations-acces', 'cartographie-risques-cyber', 'iso-27001-gestion-risques-securite-information', 'commissaires-aux-comptes-attentes-controle-interne'],
),
dict(
    slug='delegations-pouvoirs-signatures',
    titre="Délégations de pouvoirs et de signature : bien les organiser",
    description="Différence entre délégation de pouvoirs et de signature, matrice des délégations, seuils, mise à jour et contrôle : organiser les délégations dans l'entreprise.",
    h1="Délégations de pouvoirs et de signature : les organiser et les contrôler",
    chapo="Qui peut engager l'entreprise, jusqu'à quel montant ? Une matrice de délégations claire et à jour est l'un des fondements du contrôle interne. Son absence est un constat d'audit fréquent.",
    categorie='controle-interne', cible='tous',
    mots="délégation de pouvoirs, délégation de signature, matrice des délégations, seuils d'engagement, contrôle interne délégations",
    corps="""
## Deux notions distinctes

- **La délégation de pouvoirs** transfère une responsabilité et l'autorité qui va avec ; en droit français, elle peut transférer la responsabilité pénale du délégant au délégataire si elle répond à certaines conditions (compétence, autorité, moyens).
- **La délégation de signature** autorise une personne à signer au nom d'une autre, qui conserve la responsabilité.

Les règles précises dépendent du droit applicable ; un conseil juridique est utile pour les délégations de pouvoirs.

## La matrice des délégations

| Opération | Jusqu'à 1 M FCFA | 1 à 10 M FCFA | 10 à 50 M FCFA | Au-delà |
|---|---|---|---|---|
| commande d'achat | chef de service | directeur | directeur financier | directeur général |
| paiement | comptable + chef comptable | directeur financier | directeur financier + DG | DG + président |
| recrutement | — | DRH | DRH + DG | — |
| contrat client | commercial | directeur commercial | DG | conseil |

Les montants sont fixés par chaque organisation selon sa taille et son appétence au risque.

## Les règles de bonne pratique

- une matrice unique, approuvée par la direction générale (et le conseil pour les seuils les plus élevés) ;
- des délégations nominatives, écrites, datées, acceptées par le délégataire ;
- des suppléances prévues en cas d'absence ;
- une diffusion aux personnes concernées et aux banques pour les signatures bancaires ;
- une mise à jour à chaque départ, arrivée ou réorganisation ;
- un paramétrage cohérent dans les systèmes (workflows de validation).

## Le contrôle des délégations

- vérifier sur échantillon que les engagements et paiements respectent la matrice ;
- détecter les fractionnements destinés à rester sous un seuil ;
- rapprocher la liste des signataires bancaires de la matrice et de l'effectif ;
- vérifier que les workflows des systèmes reflètent la matrice.

## Les anomalies fréquentes

- une matrice ancienne qui mentionne des personnes parties ;
- des signataires bancaires qui ne sont plus dans l'entreprise ;
- des engagements validés a posteriori ;
- des seuils contournés par découpage.

## L'intégrer au référentiel

La matrice des délégations est un document de référence du contrôle interne : elle est rattachée aux processus, citée dans les procédures, et son respect est testé comme un contrôle clé.
""",
    faq=[
        ("Faut-il communiquer la matrice aux banques ?", "La liste des signataires et leurs pouvoirs bancaires doivent être à jour auprès de chaque banque."),
        ("Comment éviter le contournement des seuils ?", "En analysant les engagements fractionnés (même fournisseur, même objet, dates proches) et en sanctionnant les contournements."),
    ],
    modules=['controle_interne', 'processus', 'analyse', 'audit'],
    liens=['separation-des-taches-matrice', 'fractionnement-commandes-publiques-detection', 'manuel-procedures-entreprise', 'gouvernance-conseil-administration-risques'],
),
dict(
    slug='manuel-procedures-entreprise',
    titre="Manuel de procédures : comment le rédiger et le faire vivre",
    description="Structure, niveau de détail, logigrammes, contrôles intégrés, mise à jour : rédiger un manuel de procédures utile, qui ne reste pas au tiroir.",
    h1="Manuel de procédures : le rédiger utilement et le faire vivre",
    chapo="Beaucoup d'entreprises ont un manuel de procédures rédigé par un cabinet, jamais mis à jour et peu lu. Pourtant, des procédures claires sont la base du contrôle interne. Voici comment les rendre utiles.",
    categorie='controle-interne', cible='afrique',
    mots="manuel de procédures, rédiger une procédure, manuel de procédures administratives financières comptables, procédures contrôle interne",
    corps="""
## Ce qu'est une procédure utile

Une procédure décrit qui fait quoi, quand, comment et avec quels contrôles, pour une activité donnée. Elle doit être compréhensible par un nouvel arrivant et vérifiable par un auditeur.

## La structure d'une fiche procédure

| Rubrique | Contenu |
|---|---|
| objet et périmètre | activité couverte, entités concernées |
| références | textes, politiques, délégations |
| acteurs | fonctions (pas de noms) |
| déroulement | étapes numérotées, avec logigramme |
| contrôles | contrôles intégrés, responsables, preuves |
| documents | formulaires, modèles, registres |
| indicateurs | mesures de suivi |
| historique | version, date, auteur, validation |

## Le bon niveau de détail

Trop détaillée, la procédure est obsolète dès le moindre changement d'outil ; trop générale, elle ne guide personne. Décrivez les étapes et les contrôles, renvoyez aux modes opératoires des logiciels pour le détail des écrans.

## Le manuel par cycles

En Afrique francophone, le manuel de procédures administratives, financières et comptables est souvent organisé par cycles :

- organisation et gouvernance ;
- achats et fournisseurs ;
- ventes et clients ;
- trésorerie ;
- personnel et paie ;
- immobilisations ;
- stocks ;
- comptabilité et états financiers (SYSCOHADA) ;
- systèmes d'information.

Les projets financés par des bailleurs exigent souvent un manuel spécifique, conforme à leurs règles.

## Faire vivre le manuel

- un propriétaire par procédure, chargé de sa mise à jour ;
- une revue au moins tous les deux ou trois ans, et à chaque changement ;
- une diffusion accessible (en ligne, à jour), pas un classeur ;
- une formation des nouveaux arrivants ;
- un contrôle du respect par le contrôle interne et l'audit.

## Relier procédures, risques et contrôles

L'intérêt d'un outil de contrôle interne : chaque procédure est reliée au processus, aux risques qu'elle traite et aux contrôles qui en vérifient le respect. Quand un audit relève un écart, on sait immédiatement quelle procédure est concernée et qui doit la mettre à jour.
""",
    faq=[
        ("Faut-il faire valider le manuel par le conseil d'administration ?", "La validation relève souvent de la direction générale ; certaines politiques structurantes sont approuvées par le conseil."),
        ("Combien de temps pour rédiger un manuel de procédures ?", "Cela dépend du nombre de cycles et de la taille de l'organisation ; procéder cycle par cycle, en commençant par les plus risqués, est plus efficace."),
    ],
    modules=['processus', 'controle_interne', 'cartographie', 'ia'],
    liens=['logigramme-procedure-rediger', 'cartographie-processus-sipoc', 'delegations-pouvoirs-signatures', 'guide-mise-en-place-controle-interne'],
),
dict(
    slug='logigramme-procedure-rediger',
    titre="Logigramme de procédure : règles et exemple pas à pas",
    description="Symboles, couloirs par acteur, points de contrôle, erreurs à éviter : comment dessiner un logigramme de procédure lisible, avec un exemple sur les achats.",
    h1="Logigramme de procédure : les règles et un exemple pas à pas",
    chapo="Un logigramme bien construit vaut plusieurs pages de texte : il montre qui fait quoi, dans quel ordre, et où sont les contrôles. Quelques règles simples suffisent pour qu'il soit lisible.",
    categorie='controle-interne', cible='tous',
    mots="logigramme procédure, logigramme exemple, diagramme de flux procédure, symboles logigramme",
    corps="""
## Les symboles de base

| Symbole | Signification |
|---|---|
| ovale | début ou fin |
| rectangle | tâche |
| losange | décision (oui/non) |
| document | pièce produite ou reçue |
| cylindre | enregistrement dans un système |
| flèche | enchaînement |

Un symbole distinctif (par exemple un rectangle coloré) peut signaler les points de contrôle.

## Les couloirs

Organisez le logigramme en couloirs verticaux ou horizontaux, un par acteur (demandeur, acheteur, magasin, comptabilité, trésorerie). On voit immédiatement les passages de relais, sources fréquentes d'erreurs et de délais.

## Exemple : achat courant

1. **Demandeur** : exprime le besoin (demande d'achat).
2. **Chef de service** : valide la demande ? Non → retour au demandeur. Oui → suite.
3. **Acheteur** : consulte les fournisseurs selon le seuil, choisit, émet la commande.
4. **Magasin** : réceptionne, établit le bon de réception.
5. **Comptabilité** : reçoit la facture, rapproche commande, réception, facture. Écart ? Oui → traitement de l'écart. Non → saisie.
6. **Trésorerie** : paiement à l'échéance après validation selon les délégations.

Points de contrôle à signaler : validation de la demande (2), mise en concurrence (3), rapprochement à trois voies (5), validation du paiement (6).

## Les règles de lisibilité

- une page par logigramme ; au-delà, découper en sous-processus ;
- un verbe d'action par tâche ;
- des décisions formulées en questions fermées ;
- toutes les branches aboutissent à une fin ;
- les contrôles sont visibles et numérotés, avec un renvoi au référentiel.

## Les erreurs à éviter

- dessiner le processus idéal plutôt que le processus réel ;
- oublier les cas d'exception (urgence, absence) ;
- mélanger plusieurs niveaux de détail ;
- ne pas faire valider le logigramme par les acteurs.

## Du logigramme au contrôle interne

Le logigramme sert de base à l'identification des risques : à chaque étape, que peut-il mal se passer ? Il permet ensuite de positionner les contrôles et de repérer les étapes sans contrôle. Dans un outil de cartographie des processus, les étapes sont reliées aux risques et aux contrôles du référentiel.
""",
    faq=[
        ("Quel outil utiliser pour dessiner un logigramme ?", "Un outil de dessin de diagrammes suffit ; l'essentiel est de relier ensuite les étapes aux risques et aux contrôles."),
        ("Logigramme ou texte ?", "Les deux sont complémentaires : le logigramme donne la vue d'ensemble, le texte précise les règles."),
    ],
    modules=['processus', 'controle_interne', 'cartographie'],
    liens=['manuel-procedures-entreprise', 'cartographie-processus-sipoc', 'risques-achats-fraude-fournisseurs'],
),
dict(
    slug='cartographie-processus-sipoc',
    titre="Cartographie des processus : la méthode SIPOC expliquée",
    description="Fournisseurs, entrées, processus, sorties, clients : utiliser le SIPOC pour cartographier les processus, puis y rattacher les risques et les contrôles.",
    h1="Cartographie des processus avec la méthode SIPOC",
    chapo="Avant d'identifier les risques d'un processus, il faut le comprendre. Le SIPOC est un outil simple pour décrire un processus en une page et fixer ses frontières.",
    categorie='controle-interne', cible='tous',
    mots="SIPOC, cartographie des processus, méthode SIPOC exemple, macro-processus, approche processus",
    corps="""
## Le principe du SIPOC

SIPOC est l'acronyme anglais de cinq colonnes :

| Lettre | Signification | Question |
|---|---|---|
| S | suppliers, fournisseurs | qui fournit les entrées ? |
| I | inputs, entrées | que reçoit le processus ? |
| P | process, processus | quelles sont les grandes étapes (5 à 7) ? |
| O | outputs, sorties | que produit le processus ? |
| C | customers, clients | qui reçoit les sorties ? |

## Exemple : processus de facturation client

| Fournisseurs | Entrées | Étapes | Sorties | Clients |
|---|---|---|---|---|
| commerciaux, logistique | contrat, bon de livraison, tarifs | 1. réception du bon de livraison ; 2. contrôle des prix ; 3. émission de la facture ; 4. envoi ; 5. comptabilisation | facture, écriture comptable | client, comptabilité, recouvrement |

## Les étapes de la cartographie

1. **Lister les macro-processus** : pilotage (stratégie, gouvernance), réalisation (vendre, produire, livrer), support (achats, RH, finance, informatique).
2. **Décrire chaque processus** avec un SIPOC.
3. **Désigner un propriétaire** pour chaque processus.
4. **Détailler** les processus les plus risqués en logigrammes.
5. **Rattacher** les risques et les contrôles à chaque étape.

## Pourquoi c'est utile pour la gestion des risques

- on identifie les risques étape par étape, sans oubli ;
- on voit les interfaces entre directions, où les risques se logent souvent ;
- on attribue chaque risque à un propriétaire clair ;
- on construit l'univers d'audit sur une base solide.

## Les erreurs fréquentes

- calquer les processus sur l'organigramme au lieu de suivre le flux ;
- descendre trop vite dans le détail ;
- oublier les processus de pilotage et de support ;
- ne pas associer les opérationnels.

## Une cartographie vivante

La cartographie des processus n'est pas un livrable de projet figé. Dans un outil où processus, risques, contrôles et procédures sont reliés, la mise à jour d'un processus montre immédiatement les risques et contrôles à revoir.
""",
    faq=[
        ("Combien de processus faut-il cartographier ?", "Une organisation moyenne compte souvent entre quinze et quarante processus ; l'essentiel est de couvrir toutes les activités."),
        ("Le SIPOC remplace-t-il le logigramme ?", "Non, il le précède : le SIPOC donne la vue d'ensemble, le logigramme détaille les étapes."),
    ],
    modules=['processus', 'cartographie', 'controle_interne'],
    liens=['logigramme-procedure-rediger', 'bibliotheque-risques-par-processus', 'univers-audit-construire', 'logiciel-cartographie-processus'],
),
]
