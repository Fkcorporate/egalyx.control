"""Guides — lot 22 : logiciels d'analyse de données et d'audit continu (10 articles).

Ne décrire que des fonctions qui existent dans Egalyx (centre d'aide : analyse_donnees, analyse_sources, kri_sources).
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-audit-continu',
        theme='logiciels',
        titre='Logiciel d’audit continu : tester automatiquement, en permanence',
        h1='Logiciel d’audit continu : relancer les tests d’audit chaque jour, semaine ou mois',
        description='Choisir un logiciel d’audit continu : connexion aux systèmes, tests programmés, traitement des anomalies, lien avec le contrôle de 2e niveau et les KRI.',
        intro='L’audit ponctuel regarde le passé une fois par an ou tous les trois ans. L’audit continu relance les mêmes tests à intervalle régulier sur les données de production, pour détecter une anomalie quelques jours après qu’elle s’est produite, pas un an plus tard.',
        sections=[
            ('Les briques d’un audit continu', """1. **Connexion** aux systèmes sources, en lecture seule.
2. **Tests** paramétrés une fois : doublons, fractionnements, RIB modifiés, écritures inhabituelles…
3. **Programmation** : quotidienne, hebdomadaire ou mensuelle, sur une période glissante.
4. **Traitement** des anomalies par un contrôleur, validation par un tiers.
5. **Indicateurs** alimentés automatiquement."""),
            ('Ce que fait Egalyx', """- **Sources de données** : PostgreSQL, MySQL, SQL Server (dont Sage 100), Oracle, SFTP, lien https, SharePoint / OneDrive, Google Drive, Odoo, Business Central, Xero, QuickBooks, Zoho Books. Compte en lecture seule ; seules les requêtes SELECT sont acceptées ; identifiants chiffrés.
- **Analyse programmée** : source, données, tests, période glissante, fréquence.
- À chaque exécution, les **nouvelles** anomalies deviennent des éléments « en anomalie » de la planification de **contrôle de 2e niveau** : le contrôleur les examine, soumet, le validateur décide.
- Des **KRI** peuvent être alimentés par ces analyses."""),
            ('Sécurité de la connexion', """| Exigence | Pourquoi |
| Compte en lecture seule | Aucune écriture dans vos systèmes |
| Requêtes SELECT uniquement | Pas de modification possible |
| Pare-feu limité aux adresses du serveur Egalyx | Exposition minimale |
| Refus des adresses internes ou privées depuis le cloud | Protection contre les détournements de connexion |

Une base interne doit donc être joignable depuis Internet de façon sécurisée ; à défaut, l’[installation sur site](/guides/logiciel-grc-on-premise-licence) permet de rester dans votre réseau."""),
            ('Par où commencer', """Un ou deux tests à forte valeur (paiements fournisseurs, habilitations), une fréquence mensuelle, puis élargissement. Voir [audit continu et surveillance continue](/guides/audit-continu-surveillance-continue)."""),
        ],
        faq=[
            ('Quelle différence entre audit continu et surveillance continue ?', 'L’audit continu est mené par l’audit interne ; la surveillance continue par le management ou le contrôle interne. Les outils sont souvent les mêmes.'),
            ('Le logiciel peut-il modifier mes données ?', 'Non : dans Egalyx, la connexion est en lecture seule et seules les requêtes de lecture sont acceptées.'),
            ('Ma base est sur un serveur interne : est-ce possible ?', 'Oui si elle est joignable depuis Internet avec un pare-feu limité, ou avec une installation sur site.'),
        ],
        retenir='L’audit continu connecte le logiciel aux systèmes en lecture seule, relance les tests à fréquence fixe et confie chaque nouvelle anomalie à un contrôleur puis à un validateur.',
        liens=['audit-continu-surveillance-continue', 'logiciel-analyse-de-donnees-audit', 'connecteur-sage-odoo-audit-donnees'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-caat-audit-assiste-ordinateur',
        theme='logiciels',
        titre='Outil CAAT : techniques d’audit assistées par ordinateur',
        h1='CAAT (techniques d’audit assistées par ordinateur) : quel logiciel choisir ?',
        description='Les outils CAAT pour l’audit interne : tests sur population complète, extraction, échantillonnage reproductible, traçabilité ; alternatives aux outils spécialisés.',
        intro='Les techniques d’audit assistées par ordinateur (CAAT, pour Computer-Assisted Audit Techniques) permettent de tester 100 % d’une population plutôt qu’un échantillon. Longtemps réservées aux spécialistes équipés d’outils dédiés, elles deviennent accessibles à tout auditeur.',
        sections=[
            ('Ce qu’un outil CAAT doit faire', """| Fonction | Exemple |
| Importer des données | Grand livre, factures, paie, habilitations |
| Contrôler la complétude | Totaux rapprochés de la comptabilité |
| Lancer des tests | Doublons, trous de séquence, montants atypiques |
| Échantillonner | Tirage reproductible pour les tests de détail |
| Tracer | Empreinte des fichiers, paramètres, résultats |
| Documenter | Lien avec la feuille de travail et le constat |"""),
            ('Outil spécialisé ou intégré ?', """Les outils CAAT spécialisés sont puissants mais demandent une formation et restent souvent isolés du dossier d’audit. Un module intégré au logiciel d’audit rattache directement les résultats aux feuilles de travail et aux constats, ce qui évite la double documentation."""),
            ('Ce que fait Egalyx', """L’**analyse de données** d’Egalyx propose **63 tests** prêts à l’emploi (achats, comptabilité, ventes, paie, habilitations, crédit, LCB-FT, montants atypiques). Import Excel, CSV ou FEC, correspondance des colonnes proposée, contrôle de qualité (total à rapprocher), empreinte **SHA-256** de chaque fichier, fichiers chiffrés puis supprimés à l’échéance de conservation. Pour chaque test : **créer la feuille de travail**, **rédiger le constat** ou **tirer un échantillon** reproductible."""),
            ('Limites', """Une anomalie est un cas à examiner avec les pièces, pas une conclusion. Les CAAT ne remplacent pas l’entretien ni l’observation. Voir [analyse de données en audit](/guides/analyse-de-donnees-audit-tests) et [tests sur le journal](/guides/data-analytics-tests-journal)."""),
        ],
        faq=[
            ('Que signifie CAAT ?', 'Computer-Assisted Audit Techniques : techniques d’audit assistées par ordinateur, pour tester des populations entières.'),
            ('Faut-il savoir programmer ?', 'Non avec un outil à tests prêts à l’emploi : on importe les fichiers et on coche les tests.'),
            ('Les résultats sont-ils reproductibles ?', 'Oui dans Egalyx : mêmes fichiers et mêmes réglages donnent le même résultat, sans dépendre de l’IA.'),
        ],
        retenir='Un bon outil CAAT importe, contrôle la complétude, teste 100 % de la population, trace tout et rattache les résultats au dossier d’audit.',
        liens=['logiciel-analyse-de-donnees-audit', 'analyse-de-donnees-audit-tests', 'echantillonnage-statistique-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-detection-anomalies-comptables',
        theme='logiciels',
        titre='Logiciel de détection d’anomalies comptables',
        h1='Détecter les anomalies comptables avec un logiciel : tests et méthode',
        description='Logiciel de détection d’anomalies comptables : écritures déséquilibrées, tardives, contre-passées, comptes d’attente, montants atypiques, et méthode d’examen.',
        intro='Les anomalies comptables significatives se cachent rarement dans les grosses écritures que tout le monde regarde. Elles se trouvent dans les écritures manuelles passées tard, dans les comptes d’attente ou dans les contre-passations. Un logiciel qui analyse tout le grand livre les fait ressortir.',
        sections=[
            ('Les anomalies à rechercher', """- écritures **déséquilibrées** ou incomplètes ;
- écritures **tardives** (après la clôture) ou passées le week-end ;
- écritures **contre-passées** peu après la clôture ;
- soldes durables en **comptes d’attente** ;
- montants **ronds** ou **atypiques** ;
- écritures manuelles sur des comptes sensibles ;
- utilisateurs inhabituels."""),
            ('Ce que fait Egalyx', """Les tests **comptabilité** de l’analyse de données travaillent sur le grand livre importé (export SYSCOHADA ou fichier des écritures comptables). La **date de clôture** est proposée d’après les données ; les **comptes sensibles** et **jours fériés** suivent le profil réglementaire de l’organisation et restent modifiables. Les anomalies sont classées par priorité et s’exportent en Excel."""),
            ('Examiner les résultats', """| Étape | Action |
| Trier | Commencer par les anomalies cumulant plusieurs signaux |
| Justifier | Demander la pièce et l’explication |
| Conclure | Erreur, fraude, ou opération normale |
| Documenter | Feuille de travail et, si besoin, constat |"""),
            ('Pour aller plus loin', """Voir [contrôle des écritures manuelles](/guides/controle-des-ecritures-manuelles-comptables), [analyse du FEC](/guides/analyse-fec-audit-logiciel) et la [loi de Benford](/guides/benford-loi-detection-fraude)."""),
        ],
        faq=[
            ('Quelles données importer ?', 'Le grand livre ou fichier des écritures comptables, en Excel, CSV ou FEC.'),
            ('Le logiciel conclut-il à une fraude ?', 'Non : il signale des cas à examiner avec les pièces.'),
            ('Les jours fériés sont-ils pris en compte ?', 'Oui, selon le profil réglementaire de l’organisation, et modifiables.'),
        ],
        retenir='Analysez tout le grand livre pour faire ressortir écritures tardives, manuelles, contre-passées ou en comptes d’attente, puis examinez chaque cas avec ses pièces.',
        liens=['controle-des-ecritures-manuelles-comptables', 'data-analytics-tests-journal', 'analyse-fec-audit-logiciel'],
        page_produit=_DEMO,
    ),
    dict(
        slug='analyse-fec-audit-logiciel',
        theme='logiciels',
        titre='Analyser le FEC pour l’audit : logiciel et tests',
        h1='Analyse du fichier des écritures comptables (FEC) : tests d’audit et outil',
        description='Analyser le FEC en audit interne : import, contrôle de complétude, tests sur les écritures, interprétation et documentation dans le dossier.',
        intro='En France, le fichier des écritures comptables (FEC) est une source normalisée de toutes les écritures de l’exercice. Pour l’auditeur, c’est une mine : un seul fichier, une structure connue, des tests exhaustifs possibles en quelques minutes.',
        sections=[
            ('Pourquoi le FEC est idéal', """- format normalisé, quel que soit le logiciel comptable ;
- toutes les écritures de l’exercice, avec dates, journaux, comptes, montants et libellés ;
- informations de validation des écritures ;
- même fichier que celui qui peut être demandé en cas de contrôle fiscal."""),
            ('Les tests utiles', """| Test | Objectif |
| Équilibre par écriture | Détecter les écritures incomplètes |
| Dates hors exercice ou après clôture | Écritures tardives |
| Week-ends et jours fériés | Saisies inhabituelles |
| Comptes d’attente | Soldes non apurés |
| Contre-passations | Manipulations de résultat |
| Montants atypiques | Erreurs ou montants inventés |"""),
            ('Avec Egalyx', """Le FEC s’importe directement dans l’analyse de données d’une mission ; les colonnes sont reconnues, un contrôle de qualité affiche lignes et totaux à rapprocher de la comptabilité. Pour une organisation au **profil France / UE**, le référentiel est le plan comptable général et le FEC ; pour le profil **UEMOA**, l’export SYSCOHADA est accepté de la même manière."""),
            ('Documenter', """Conservez l’empreinte du fichier analysé (Egalyx en calcule une SHA-256), les paramètres et les résultats ; chaque test peut devenir une feuille de travail exhaustive. Voir [analyse du grand livre SYSCOHADA](/guides/analyse-grand-livre-syscohada-audit)."""),
        ],
        faq=[
            ('Qu’est-ce que le FEC ?', 'Le fichier des écritures comptables, format normalisé de l’ensemble des écritures d’un exercice, utilisé en France.'),
            ('Peut-on analyser un FEC sans outil spécialisé ?', 'Pour de petits volumes, un tableur suffit ; au-delà, un outil d’analyse est plus fiable et traçable.'),
            ('Le FEC suffit-il pour auditer ?', 'Il couvre les écritures ; les pièces justificatives restent nécessaires pour examiner les anomalies.'),
        ],
        retenir='Le FEC permet des tests exhaustifs sur toutes les écritures ; importez-le, contrôlez la complétude, lancez les tests et documentez empreinte et résultats.',
        liens=['logiciel-detection-anomalies-comptables', 'data-analytics-tests-journal', 'analyse-grand-livre-syscohada-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='analyse-grand-livre-syscohada-audit',
        theme='logiciels',
        titre='Analyser un grand livre SYSCOHADA pour l’audit',
        h1='Audit sur données en zone OHADA : analyser le grand livre SYSCOHADA',
        description='Analyser le grand livre SYSCOHADA en audit interne : extraction, colonnes, tests sur les écritures, comptes sensibles, spécificités des pays de l’OHADA.',
        intro='Dans les 17 pays de l’OHADA, la comptabilité suit le SYSCOHADA révisé. Les logiciels comptables utilisés (Sage, Odoo, solutions locales) exportent le grand livre dans des formats variés. Un outil d’audit doit savoir lire ces exports sans retraitement manuel.',
        sections=[
            ('Obtenir la bonne extraction', """Demandez à la comptabilité un export du grand livre de l’exercice avec au minimum : date, journal, numéro de pièce, compte, libellé, débit, crédit, et si possible l’utilisateur et la date de saisie. Rapprochez le total de la balance avant tout test."""),
            ('Les comptes à surveiller', """| Classe ou compte | Point d’attention |
| Comptes d’attente (classe 4) | Soldes non apurés |
| Caisse (57) | Soldes créditeurs, mouvements importants |
| Fournisseurs (40) | Paiements sans facture, avances anciennes |
| Charges diverses (6) | Libellés vagues, montants ronds |
| Comptes de régularisation | Écritures de fin d’exercice |"""),
            ('Avec Egalyx', """Pour une organisation au profil **Côte d’Ivoire / UEMOA (OHADA)**, l’analyse de données accepte l’**export SYSCOHADA** du grand livre ; les seuils sont proposés en **FCFA**, les jours fériés et comptes sensibles sont ceux du pays, et chaque réglage reste modifiable. Les modèles de fichiers indiquent les colonnes attendues, mais vos noms de colonnes peuvent être différents : la correspondance est proposée automatiquement."""),
            ('Exploiter les résultats', """Chaque anomalie s’examine avec la pièce ; les tests peuvent devenir feuilles de travail ou constats. Voir [détection d’anomalies comptables](/guides/logiciel-detection-anomalies-comptables) et [contrôle des écritures manuelles](/guides/controle-des-ecritures-manuelles-comptables)."""),
        ],
        faq=[
            ('Le logiciel lit-il les exports Sage ?', 'Les exports Excel ou CSV du grand livre sont acceptés ; une connexion directe à Sage 100 est aussi possible pour l’audit continu.'),
            ('Faut-il renommer les colonnes ?', 'Non : la correspondance des colonnes est proposée automatiquement et se corrige si besoin.'),
            ('Les seuils sont-ils en FCFA ?', 'Oui pour une organisation au profil UEMOA ; ils sont modifiables.'),
        ],
        retenir='Obtenez un export complet du grand livre, rapprochez-le de la balance, concentrez-vous sur les comptes sensibles SYSCOHADA et laissez l’outil tester toutes les écritures.',
        liens=['analyse-fec-audit-logiciel', 'logiciel-detection-anomalies-comptables', 'logiciel-grc-cote-d-ivoire'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-audit-achats-fournisseurs',
        theme='logiciels',
        titre='Logiciel d’audit des achats et des fournisseurs',
        h1='Auditer les achats avec un logiciel : doublons, fractionnements, RIB suspects',
        description='Logiciel d’audit des achats : doublons de factures, fractionnement sous le seuil, fournisseurs fictifs, RIB modifiés, séparation des tâches, paiements sans commande.',
        intro='Le cycle achats est le premier terrain de fraude et d’erreurs dans la plupart des organisations. Avec les fichiers fournisseurs, factures, paiements et bons de commande, un logiciel peut passer au crible toutes les opérations de l’année.',
        sections=[
            ('Les tests qui trouvent', """| Test | Ce qu’il révèle |
| Factures en double (même fournisseur, montant, date proche) | Paiement en double |
| Fractionnement sous le seuil d’approbation | Contournement des validations |
| Fournisseur partageant le RIB ou l’adresse d’un salarié | Fournisseur fictif |
| RIB modifié peu avant un paiement | Fraude au faux RIB |
| Facture sans bon de commande | Achat non autorisé |
| Même personne qui crée le fournisseur et le paie | Séparation des tâches |"""),
            ('Avec Egalyx', """Les tests **achats** de l’analyse de données s’appliquent aux fichiers fournisseurs, factures, paiements, bons de commande et salariés. Le **seuil d’approbation** et les **délégations** se règlent avant de lancer les tests. Les résultats s’examinent par priorité, s’exportent en Excel et deviennent feuilles de travail, constats ou échantillons."""),
            ('Données à demander', """- fichier fournisseurs (avec RIB et dates de modification) ;
- factures et paiements de la période ;
- bons de commande ;
- fichier des salariés (pour les rapprochements d’adresse et de RIB)."""),
            ('Aller plus loin', """Voir la [checklist d’audit des achats](/guides/checklist-audit-achats) et le [contrôle interne des achats](/guides/controle-interne-achats-procure-to-pay)."""),
        ],
        faq=[
            ('Comment détecter un fournisseur fictif ?', 'En rapprochant RIB, adresses et téléphones des fournisseurs avec ceux des salariés, et en repérant les fournisseurs sans historique.'),
            ('Le test des doublons donne-t-il des faux positifs ?', 'Oui parfois (acomptes, factures récurrentes) ; chaque cas s’examine avec la pièce.'),
            ('Faut-il un accès direct à l’ERP ?', 'Non, des exports Excel ou CSV suffisent ; une connexion directe permet l’audit continu.'),
        ],
        retenir='Avec quatre fichiers (fournisseurs, factures, paiements, commandes), un logiciel teste tout le cycle achats et fait ressortir doublons, fractionnements et faux fournisseurs.',
        liens=['checklist-audit-achats', 'controle-interne-achats-procure-to-pay', 'logiciel-analyse-de-donnees-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-audit-paie',
        theme='logiciels',
        titre='Logiciel d’audit de la paie : détecter salariés fictifs et doubles paies',
        h1='Auditer la paie avec un logiciel : salariés partis, inconnus, doubles paies',
        description='Logiciel d’audit de la paie : salariés partis encore payés, salariés inconnus du fichier RH, doubles paies, RIB partagés, variations anormales.',
        intro='La paie représente souvent le premier poste de charges. Les fraudes y sont connues — salariés fictifs, salariés partis encore payés, primes injustifiées — mais rarement recherchées de façon exhaustive. Le rapprochement automatique paie / fichier RH change la donne.',
        sections=[
            ('Les tests essentiels', """- salariés **payés après leur date de sortie** ;
- salariés **payés mais inconnus** du fichier du personnel ;
- **doubles paies** sur une même période ;
- plusieurs salariés sur un **même RIB** ;
- variations de salaire ou de primes **inhabituelles** ;
- paiements à des comptes de partants."""),
            ('Avec Egalyx', """L’analyse de données comprend des tests **paie** : salariés partis ou inconnus, doubles paies. Ils se combinent avec les tests **habilitations** (comptes de partants, droits incompatibles) pour couvrir le risque de bout en bout. Les fichiers sont chiffrés, conservés le temps prévu, puis supprimés ; les résultats restent dans le dossier."""),
            ('Confidentialité', """| Mesure | Pourquoi |
| Accès limité à l’équipe de mission | Données personnelles sensibles |
| Fichiers chiffrés et supprimés à échéance | Minimisation |
| Empreinte SHA-256 | Preuve d’intégrité |"""),
            ('Pour aller plus loin', """Voir [contrôle interne de la paie](/guides/controle-interne-paie-fraude) et la [checklist d’audit RH](/guides/checklist-audit-ressources-humaines)."""),
        ],
        faq=[
            ('Comment repérer un salarié fictif ?', 'En rapprochant les bulletins de paie du fichier RH et en recherchant RIB et adresses partagés.'),
            ('Quelles données faut-il ?', 'Le journal de paie de la période et le fichier du personnel avec dates d’entrée et de sortie.'),
            ('Les données de paie sont-elles protégées ?', 'Dans Egalyx, l’accès est limité à l’équipe de mission et les fichiers sont chiffrés puis supprimés à échéance.'),
        ],
        retenir='Rapprochez systématiquement paie et fichier RH pour trouver salariés partis, inconnus et doubles paies, en protégeant strictement ces données personnelles.',
        liens=['controle-interne-paie-fraude', 'checklist-audit-ressources-humaines', 'logiciel-audit-habilitations-acces'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-audit-habilitations-acces',
        theme='logiciels',
        titre='Logiciel d’audit des habilitations et des accès',
        h1='Auditer les habilitations : comptes de partants, comptes génériques, droits incompatibles',
        description='Logiciel d’audit des habilitations : comptes actifs de partants, comptes génériques, droits incompatibles, revue des accès, lien avec la séparation des tâches.',
        intro='Un salarié parti qui garde son accès à la banque en ligne, un compte « admin » partagé par toute l’équipe, une comptable qui peut créer un fournisseur et le payer : ces situations sont fréquentes et souvent invisibles sans analyse des fichiers d’habilitations.',
        sections=[
            ('Les tests à mener', """| Test | Risque |
| Comptes actifs de personnes parties | Accès frauduleux |
| Comptes génériques ou partagés | Absence de traçabilité |
| Droits incompatibles sur un même compte | Fraude sans complice |
| Comptes jamais utilisés | Surface d’attaque inutile |
| Droits d’administration nombreux | Contournement des contrôles |"""),
            ('Avec Egalyx', """Les tests **habilitations** de l’analyse de données rapprochent la liste des comptes d’une application avec le fichier du personnel : comptes de partants, comptes génériques, droits incompatibles. Programmés dans l’**audit continu**, ils deviennent un contrôle permanent : chaque nouvelle anomalie est confiée à un contrôleur de 2e niveau."""),
            ('Données nécessaires', """- extraction des comptes et profils de l’application (ERP, banque en ligne, paie) ;
- fichier du personnel avec dates de sortie ;
- matrice des droits incompatibles de l’organisation ([séparation des tâches](/guides/separation-des-taches-matrice))."""),
            ('Aller plus loin', """Voir [revue des habilitations](/guides/revue-des-habilitations-acces) et les [contrôles généraux informatiques](/guides/itgc-controles-generaux-informatiques)."""),
        ],
        faq=[
            ('À quelle fréquence revoir les habilitations ?', 'Au moins une fois par an, plus souvent pour les applications critiques ; l’audit continu permet un suivi mensuel.'),
            ('Comment définir les droits incompatibles ?', 'À partir de la matrice de séparation des tâches de chaque processus.'),
            ('Le test fonctionne-t-il pour toutes les applications ?', 'Oui dès lors qu’on dispose d’une extraction des comptes et droits.'),
        ],
        retenir='Rapprochez comptes applicatifs et fichier du personnel, cherchez comptes de partants, génériques et droits incompatibles, et programmez le test pour en faire un contrôle permanent.',
        liens=['revue-des-habilitations-acces', 'separation-des-taches-matrice', 'logiciel-separation-des-taches'],
        page_produit=_DEMO,
    ),
    dict(
        slug='connecteur-sage-odoo-audit-donnees',
        theme='logiciels',
        titre='Connecter Sage, Odoo ou son ERP à un logiciel d’audit',
        h1='Connecteurs d’audit : lire les données de Sage, Odoo, Business Central ou QuickBooks',
        description='Connecter un logiciel d’audit à Sage 100, Odoo, Business Central, Xero, QuickBooks ou une base SQL : sécurité, lecture seule, requêtes, fichiers partagés.',
        intro='Demander des exports à la DSI pour chaque mission est lent et source d’erreurs. Connecter le logiciel d’audit directement aux systèmes de gestion permet de lire les données au moment voulu, et d’automatiser les tests.',
        sections=[
            ('Les types de connexion', """| Source | Mode |
| Bases de données (PostgreSQL, MySQL, SQL Server, Oracle) | Requête de lecture (SELECT) |
| Sage 100 (SQL Server) | Modèles de requêtes fournis |
| Odoo, Business Central, Xero, QuickBooks, Zoho Books | Connecteur applicatif |
| SFTP, lien https | Dépôt de fichiers |
| SharePoint / OneDrive, Google Drive | Fichiers partagés |"""),
            ('Avec Egalyx', """L’administrateur déclare la source dans **Sources de données**, renseigne un compte **en lecture seule**, puis **Enregistre et teste**. Pour une base : une requête SELECT par type de données (des modèles Sage 100 et des « vues préparées par la DSI » sont fournis). Dans une analyse de mission, **Lire depuis une source** remplace l’import manuel, pour la période choisie."""),
            ('Les règles de sécurité', """- compte dédié, en **lecture seule** ;
- identifiants **chiffrés**, jamais réaffichés ;
- seules les requêtes de **lecture** sont acceptées ;
- serveur interne joignable depuis Internet avec un **pare-feu** limité aux adresses du serveur Egalyx, ou [installation sur site](/guides/logiciel-grc-on-premise-licence)."""),
            ('Ensuite : l’audit continu', """Une source connectée peut être utilisée par une analyse programmée chaque jour, semaine ou mois. Voir [logiciel d’audit continu](/guides/logiciel-audit-continu)."""),
        ],
        faq=[
            ('Le connecteur peut-il modifier ma comptabilité ?', 'Non : compte en lecture seule et requêtes de lecture uniquement.'),
            ('Ma DSI doit-elle intervenir ?', 'Oui pour créer le compte en lecture seule et, si besoin, des vues préparées ; ensuite l’audit est autonome.'),
            ('Et si je n’ai pas d’ERP connectable ?', 'Les imports Excel, CSV ou FEC restent toujours possibles.'),
        ],
        retenir='Connectez le logiciel d’audit à vos systèmes en lecture seule, avec des requêtes validées par la DSI, pour supprimer les exports manuels et ouvrir la voie à l’audit continu.',
        liens=['logiciel-audit-continu', 'logiciel-caat-audit-assiste-ordinateur', 'logiciel-analyse-de-donnees-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='alimenter-kri-automatiquement',
        theme='logiciels',
        titre='Alimenter ses KRI automatiquement',
        h1='KRI automatiques : alimenter les indicateurs de risque sans saisie manuelle',
        description='Alimenter les KRI automatiquement depuis une API, un fichier ou une base de données : intérêt, sources, fiabilité, alertes et lien avec l’audit continu.',
        intro='Un KRI saisi à la main arrive en retard, parfois arrondi, parfois oublié. Un KRI alimenté automatiquement depuis la source est à jour, fiable et déclenche ses alertes au bon moment.',
        sections=[
            ('Quels KRI automatiser ?', """| KRI | Source possible |
| Modifications de RIB fournisseurs | ERP |
| Créances échues à plus de 90 jours | Comptabilité clients |
| Comptes de partants encore actifs | Annuaire, fichier RH |
| Alertes LCB-FT non traitées | Outil de surveillance |
| Postes sans correctif de sécurité | Outil informatique |"""),
            ('Avec Egalyx', """Sur la fiche d’un KRI, **Sources de données** permet de déclarer d’où viennent les mesures (API, fichier, base de données) et d’en suivre l’état. Les analyses d’**audit continu** peuvent aussi alimenter des KRI. Les seuils et alertes fonctionnent comme pour une saisie manuelle, et les KRI en alerte remontent dans les tableaux de bord et le rapport au comité."""),
            ('Fiabiliser', """- documentez la définition et la requête de chaque KRI ;
- vérifiez la première mesure automatique avec une mesure manuelle ;
- surveillez l’état des sources (une source en panne ne doit pas passer inaperçue) ;
- revoyez les seuils après quelques mois."""),
            ('Aller plus loin', """Voir [indicateurs clés de risque](/guides/indicateurs-cles-de-risque-kri) et le [logiciel de suivi des KRI](/guides/logiciel-gestion-kri)."""),
        ],
        faq=[
            ('Tous les KRI peuvent-ils être automatisés ?', 'Non : certains reposent sur un jugement ou une source non informatisée ; automatisez d’abord les KRI issus des systèmes.'),
            ('Que se passe-t-il si la source ne répond plus ?', 'L’état de la source est visible ; il faut le surveiller pour éviter un KRI figé.'),
            ('Les alertes fonctionnent-elles de la même façon ?', 'Oui, les seuils s’appliquent quelle que soit l’origine de la mesure.'),
        ],
        retenir='Automatisez les KRI issus des systèmes, vérifiez la première mesure, surveillez l’état des sources et laissez les seuils déclencher les alertes.',
        liens=['logiciel-gestion-kri', 'indicateurs-cles-de-risque-kri', 'logiciel-audit-continu'],
        page_produit=_DEMO,
    ),
]
