"""Guides — lot 11 : contrôle interne, les fondamentaux (10 articles)."""

ARTICLES = [
    dict(
        slug='controle-interne-definition-objectifs',
        theme='controle-interne',
        titre='Contrôle interne : définition, objectifs et limites',
        h1='Qu’est-ce que le contrôle interne ? Définition, objectifs et limites',
        description='Le contrôle interne expliqué simplement : définition, les trois objectifs, les cinq composantes du COSO, qui en est responsable et ce qu’il ne peut pas garantir.',
        intro='Le contrôle interne n’est ni un service ni un audit : c’est l’ensemble des règles, des contrôles et des comportements qui permettent à une organisation d’atteindre ses objectifs en maîtrisant ses risques. Bien compris, il protège l’entreprise sans l’alourdir.',
        sections=[
            ('Une définition opérationnelle', """Selon le référentiel COSO, le contrôle interne est un **processus mis en œuvre par la direction, le conseil et le personnel**, destiné à fournir une assurance raisonnable quant à l’atteinte des objectifs.

Trois idées à retenir :

- c’est un **processus continu**, pas un document rangé dans une armoire ;
- il est l’affaire de **tout le personnel**, pas seulement des contrôleurs ;
- il donne une **assurance raisonnable**, jamais absolue."""),
            ('Les trois familles d’objectifs', """| Objectif | Exemples |
| Opérations | Efficacité des processus, protection des actifs, qualité du service |
| Reporting | Fiabilité des comptes et des informations transmises à la direction |
| Conformité | Respect des lois, règlements, contrats et politiques internes |

Un même contrôle peut servir plusieurs objectifs : le rapprochement bancaire protège la trésorerie (opérations) et fiabilise les comptes (reporting)."""),
            ('Les cinq composantes', """Le COSO 2013 organise le dispositif en cinq composantes, déclinées en [17 principes](/guides/coso-2013-17-principes) :

1. l’environnement de contrôle (culture, éthique, organisation) ;
2. l’évaluation des risques ;
3. les activités de contrôle ;
4. l’information et la communication ;
5. le pilotage (surveillance du dispositif).

Si l’une manque, les autres perdent leur efficacité : des contrôles parfaits dans une culture qui tolère les contournements ne protègent pas grand-chose."""),
            ('Qui est responsable ?', """La **direction générale** est responsable du dispositif ; le **conseil** (et son comité d’audit) le surveille. Les **opérationnels** exécutent les contrôles au quotidien, les fonctions de **contrôle permanent** (risques, conformité) les encadrent, et l’**audit interne** en évalue l’efficacité de façon indépendante. C’est la logique du [modèle des trois lignes](/guides/trois-lignes-de-maitrise-modele-iia)."""),
            ('Ce que le contrôle interne ne peut pas faire', """- empêcher toute erreur humaine ou tout jugement erroné ;
- résister à une collusion entre plusieurs personnes ;
- résister durablement à un contournement par la direction ;
- coûter plus cher que le risque qu’il couvre (il doit rester proportionné).

> À retenir : un bon dispositif réduit fortement la probabilité et l’impact des problèmes ; il ne les rend pas impossibles. C’est pourquoi il se complète d’une surveillance et d’un audit."""),
        ],
        faq=[
            ('Quelle est la définition du contrôle interne ?', 'C’est le processus mis en œuvre par la direction, le conseil et le personnel pour donner une assurance raisonnable que les objectifs d’opérations, de reporting et de conformité seront atteints.'),
            ('Quelle différence entre contrôle interne et audit interne ?', 'Le contrôle interne est le dispositif de maîtrise lui-même ; l’audit interne évalue de façon indépendante si ce dispositif est bien conçu et fonctionne.'),
            ('Le contrôle interne est-il obligatoire ?', 'Il est imposé dans de nombreux secteurs (banque, assurance, microfinance, sociétés cotées) et reste une bonne pratique de gestion pour toutes les organisations.'),
        ],
        retenir='Le contrôle interne est un processus continu, porté par la direction et exécuté par tous, qui donne une assurance raisonnable — pas absolue — sur les opérations, le reporting et la conformité.',
        liens=['coso-2013-17-principes', 'trois-lignes-de-maitrise-modele-iia', 'environnement-de-controle-tone-at-the-top'],
        page_produit=('Logiciel de contrôle interne', '/guides/logiciel-controle-interne'),
    ),
    dict(
        slug='trois-lignes-de-maitrise-modele-iia',
        theme='controle-interne',
        titre='Le modèle des trois lignes : rôles et responsabilités',
        h1='Le modèle des trois lignes (IIA) : qui fait quoi dans la maîtrise des risques',
        description='Le modèle des trois lignes de l’IIA : rôle du management, des fonctions risques et conformité, de l’audit interne et du conseil, et les erreurs à éviter.',
        intro='Qui est responsable d’un risque : l’opérationnel, le risk manager ou l’auditeur ? Le modèle des trois lignes, publié par l’IIA en 2020 pour succéder aux « trois lignes de défense », répond à cette question et évite à la fois les trous et les doublons.',
        sections=[
            ('Les acteurs du modèle', """| Acteur | Rôle principal |
| Organe de gouvernance (conseil, comité d’audit) | Fixe l’orientation, surveille, rend compte aux parties prenantes |
| Première ligne : le management opérationnel | Possède les risques, met en œuvre les contrôles au quotidien |
| Deuxième ligne : risques, conformité, contrôle permanent | Apporte expertise, cadre méthodologique, surveillance et remise en question |
| Troisième ligne : audit interne | Donne une assurance indépendante et objective |
| Prestataires externes d’assurance | Commissaires aux comptes, régulateur, certificateurs |"""),
            ('Ce qui a changé en 2020', """La version 2020 met l’accent sur la **coopération** plutôt que sur la « défense » : les lignes ne sont pas des murs mais des rôles qui collaborent. Elle rappelle aussi que la deuxième ligne peut être intégrée aux opérations (un contrôleur de gestion rattaché à une direction) et que la troisième ligne doit rester **indépendante** du management, avec un accès direct à l’organe de gouvernance."""),
            ('Exemple concret : le risque de fraude aux achats', """- **1re ligne** : l’acheteur vérifie trois devis, le responsable valide la commande, la comptabilité rapproche commande, réception et facture.
- **2e ligne** : le contrôle permanent teste chaque trimestre un échantillon de commandes et suit les [indicateurs](/guides/indicateurs-cles-de-risque-kri) (fournisseurs créés sans validation, commandes fractionnées).
- **3e ligne** : l’audit interne évalue tous les deux ou trois ans si l’ensemble est bien conçu et efficace."""),
            ('Les erreurs fréquentes', """- confier à la deuxième ligne l’exécution des contrôles de la première (elle devient alors juge et partie) ;
- considérer l’audit interne comme un « contrôleur de plus » qui repasse derrière tout le monde ;
- laisser des risques sans propriétaire clairement désigné ;
- ne pas coordonner les travaux : trois fonctions testent le même contrôle pendant qu’un autre n’est jamais revu. Une [cartographie des assurances](/guides/cartographie-des-assurances-assurance-map) évite ce piège."""),
        ],
        faq=[
            ('Quelle différence entre trois lignes de défense et trois lignes ?', 'Le modèle de 2020 garde les mêmes acteurs mais insiste sur la collaboration, le rôle de l’organe de gouvernance et l’indépendance de l’audit interne, plutôt que sur une logique de défense.'),
            ('Le contrôle permanent est-il la deuxième ligne ?', 'Oui, en règle générale : il encadre, surveille et teste les contrôles de la première ligne, sans les exécuter à sa place.'),
            ('L’audit interne peut-il gérer les risques ?', 'Non : il peut conseiller, mais il ne doit pas prendre de décisions de gestion des risques, sous peine de perdre son indépendance.'),
        ],
        retenir='La première ligne possède les risques, la deuxième encadre et surveille, la troisième donne une assurance indépendante ; l’organe de gouvernance supervise le tout.',
        liens=['controle-interne-definition-objectifs', 'controle-permanent-periodique-banque', 'cartographie-des-assurances-assurance-map'],
        page_produit=('Logiciel de contrôle permanent de niveau 2', '/guides/logiciel-controle-permanent-niveau-2'),
    ),
    dict(
        slug='environnement-de-controle-tone-at-the-top',
        theme='controle-interne',
        titre='Environnement de contrôle et « tone at the top »',
        h1='Environnement de contrôle : construire une culture qui rend les contrôles efficaces',
        description='L’environnement de contrôle, première composante du COSO : exemplarité de la direction, éthique, organisation, compétences et comment l’évaluer.',
        intro='Les meilleurs contrôles ne résistent pas longtemps à une direction qui les contourne ou à une culture où « on s’arrange ». L’environnement de contrôle — le fameux « tone at the top » — est la fondation de tout le dispositif.',
        sections=[
            ('Ce que recouvre l’environnement de contrôle', """Le COSO le décline en cinq principes :

- l’engagement en faveur de l’**intégrité et de l’éthique** ;
- la **surveillance** exercée par le conseil, indépendant de la direction ;
- une **organisation** claire : structures, délégations, lignes de reporting ;
- l’engagement à attirer, former et retenir des personnes **compétentes** ;
- la **responsabilisation** de chacun sur ses contrôles."""),
            ('Les signaux d’un environnement faible', """| Signal | Ce qu’il révèle |
| Dérogations fréquentes accordées par la direction | Les règles sont négociables |
| Absence de suites après une fraude découverte | L’impunité est possible |
| Délégations de pouvoirs inexistantes ou périmées | Personne ne sait qui décide |
| Postes clés sans suppléant, congés non pris | Concentration et dissimulation possibles |
| Objectifs commerciaux sans garde-fous | Pression pouvant pousser à la fraude |"""),
            ('Comment l’évaluer', """L’environnement de contrôle ne se teste pas comme un rapprochement bancaire. On combine :

1. des **entretiens** avec la direction et les administrateurs ;
2. une **revue documentaire** : code de conduite, [délégations de pouvoirs](/guides/delegation-de-pouvoirs-signature), procès-verbaux du conseil ;
3. un **questionnaire anonyme** au personnel sur la perception de l’éthique et de la sanction ;
4. l’analyse des **incidents** et des signalements reçus, et de la façon dont ils ont été traités."""),
            ('Les leviers d’amélioration', """- une direction qui applique les règles à elle-même, visiblement ;
- un [code de conduite](/guides/modele-code-de-conduite-anticorruption) connu, signé et commenté en réunion ;
- un [dispositif d’alerte](/guides/dispositif-d-alerte-lanceur) qui protège réellement ceux qui signalent ;
- des sanctions cohérentes et connues après une faute avérée ;
- la rotation des postes sensibles et la prise effective des congés."""),
        ],
        faq=[
            ('Que signifie « tone at the top » ?', 'C’est l’exemple donné par la direction : son attitude envers l’éthique, les règles et les contrôles, qui se diffuse dans toute l’organisation.'),
            ('Peut-on auditer la culture d’une entreprise ?', 'Oui, de manière indirecte : entretiens, questionnaires anonymes, analyse des dérogations, des incidents et des suites données aux fautes.'),
            ('Pourquoi l’environnement de contrôle est-il la première composante du COSO ?', 'Parce qu’il conditionne l’efficacité des quatre autres : sans culture d’intégrité, les contrôles sont contournés.'),
        ],
        retenir='La culture et l’exemplarité de la direction déterminent l’efficacité de tous les autres contrôles : évaluez-les par les entretiens, les dérogations et les suites données aux fautes.',
        liens=['coso-2013-17-principes', 'ethique-des-affaires-programme', 'culture-du-risque-diffuser'],
        page_produit=('Logiciel d’autoévaluation du contrôle interne', '/guides/logiciel-autoevaluation-controle-interne'),
    ),
    dict(
        slug='manuel-de-procedures-rediger',
        theme='controle-interne',
        titre='Rédiger un manuel de procédures utile',
        h1='Rédiger un manuel de procédures que les équipes utilisent vraiment',
        description='Méthode pour rédiger un manuel de procédures : structure type d’une procédure, logigramme, contrôles intégrés, validation, diffusion et mise à jour.',
        intro='Beaucoup de manuels de procédures dorment dans un classeur. Un manuel utile est court, à jour, illustré par des logigrammes et montre clairement où se trouvent les contrôles. Voici une méthode éprouvée.',
        sections=[
            ('Partir des processus, pas de l’organigramme', """Commencez par la [cartographie des processus](/guides/logiciel-cartographie-des-processus) : achats, ventes, paie, trésorerie… Chaque processus se découpe en procédures (« créer un fournisseur », « payer une facture »). Rédiger par service conduit à des trous aux interfaces, là où se logent justement les risques."""),
            ('La structure type d’une procédure', """| Rubrique | Contenu |
| Objet et périmètre | À quoi sert la procédure, à qui elle s’applique |
| Références | Textes, politiques, autres procédures liées |
| Acteurs | Rôles (pas des noms) et responsabilités |
| Déroulement | Étapes numérotées, avec logigramme |
| Contrôles clés | Qui contrôle quoi, quand, avec quelle preuve |
| Documents et outils | Formulaires, écrans, modèles |
| Historique | Version, date, auteur, validateur |

Le [modèle de fiche de contrôle](/guides/fiche-de-controle-modele) complète la rubrique « contrôles clés »."""),
            ('Rendre visibles les contrôles', """Sur le logigramme, matérialisez chaque contrôle par un symbole distinct et indiquez s’il est préventif ou détectif, manuel ou automatique. Un lecteur doit pouvoir répondre en dix secondes à la question : « où, dans cette procédure, une erreur ou une fraude serait-elle arrêtée ? »"""),
            ('Valider, diffuser, mettre à jour', """1. **Relecture** par les opérationnels qui appliquent la procédure.
2. **Validation** par le propriétaire du processus, et par la conformité si un texte est en jeu.
3. **Diffusion** avec accusé de lecture pour les personnes concernées.
4. **Revue** au moins tous les deux ans, et à chaque changement d’outil, d’organisation ou de réglementation.

Une procédure qui décrit un ancien logiciel est pire qu’aucune procédure : elle installe l’habitude de ne pas suivre l’écrit."""),
            ('Les pièges à éviter', """- des procédures de trente pages que personne ne lit : visez deux à cinq pages ;
- des noms de personnes au lieu de fonctions ;
- des contrôles décrits sans preuve attendue ;
- une seule version papier, impossible à tenir à jour."""),
        ],
        faq=[
            ('Combien de pages doit faire une procédure ?', 'Idéalement deux à cinq pages, avec un logigramme ; les détails techniques vont dans des modes opératoires séparés.'),
            ('Qui doit valider une procédure ?', 'Le propriétaire du processus, après relecture par les utilisateurs, et la conformité lorsqu’une obligation réglementaire est concernée.'),
            ('À quelle fréquence mettre à jour le manuel ?', 'À chaque changement significatif (outil, organisation, réglementation) et au minimum lors d’une revue tous les deux ans.'),
        ],
        retenir='Une procédure utile est courte, construite à partir des processus, illustrée par un logigramme où les contrôles et leurs preuves sont visibles, et revue régulièrement.',
        liens=['fiche-de-controle-modele', 'controle-cle-identifier', 'modele-politique-gestion-des-risques'],
        page_produit=('Logiciel de cartographie des processus', '/guides/logiciel-cartographie-des-processus'),
    ),
    dict(
        slug='controle-cle-identifier',
        theme='controle-interne',
        titre='Identifier les contrôles clés d’un processus',
        h1='Contrôle clé : comment identifier les contrôles qui comptent vraiment',
        description='Qu’est-ce qu’un contrôle clé, comment le distinguer d’un contrôle secondaire, critères de sélection et exemple sur le processus achats.',
        intro='Un processus comporte souvent des dizaines de vérifications. Les tester toutes serait coûteux et inutile. Les contrôles clés sont ceux dont la défaillance laisserait passer une erreur ou une fraude significative : c’est sur eux que se concentrent la documentation et les tests.',
        sections=[
            ('Définition', """Un contrôle clé est un contrôle qui, à lui seul ou combiné à d’autres, **couvre un risque significatif** et dont l’absence ou la défaillance ne serait pas compensée par un autre contrôle. Il est donc testé en priorité, par le contrôle permanent comme par l’audit."""),
            ('Les critères de sélection', """| Critère | Question à se poser |
| Importance du risque couvert | Le risque est-il élevé en brut ? |
| Absence de compensation | Un autre contrôle rattraperait-il l’erreur ? |
| Position dans le processus | Le contrôle intervient-il avant l’engagement ou le paiement ? |
| Couverture | Couvre-t-il toutes les opérations ou seulement certaines ? |
| Fiabilité | Est-il automatique, ou dépend-il fortement de la personne ? |"""),
            ('Exemple : le processus achats', """| Risque | Contrôle | Clé ? |
| Paiement d’un fournisseur fictif | Création des fournisseurs validée par une personne indépendante | Oui |
| Facture payée deux fois | Contrôle automatique des doublons avant paiement | Oui |
| Prix non conforme | Rapprochement commande, réception, facture | Oui |
| Erreur de libellé | Relecture de la commande par l’acheteur | Non |

Voir aussi le guide sur le [cycle achats](/guides/controle-interne-achats-procure-to-pay)."""),
            ('Documenter un contrôle clé', """Pour chaque contrôle clé, notez : le risque couvert, l’objectif, l’exécutant, la fréquence, la nature (préventif ou détectif, manuel ou automatique), la preuve produite et la population concernée. Ces informations alimentent la [matrice risques-contrôles](/guides/modele-matrice-risques-controles) et les tests d’[efficacité](/guides/tester-efficacite-controle-cle)."""),
        ],
        faq=[
            ('Combien de contrôles clés par processus ?', 'Il n’y a pas de nombre fixe : souvent trois à huit par processus significatif, chacun rattaché à un risque important.'),
            ('Un contrôle automatique peut-il être clé ?', 'Oui, et c’est souvent préférable : il est fiable et se teste une fois, à condition que les contrôles généraux informatiques soient efficaces.'),
            ('Qui décide qu’un contrôle est clé ?', 'Le propriétaire du processus avec la deuxième ligne, en s’appuyant sur la cartographie des risques ; l’audit peut challenger ce choix.'),
        ],
        retenir='Un contrôle clé couvre un risque significatif sans être compensé par un autre : concentrez sur lui la documentation, la preuve et les tests.',
        liens=['tester-efficacite-controle-cle', 'modele-matrice-risques-controles', 'controle-automatique-vs-manuel'],
        page_produit=('Logiciel de contrôle permanent de niveau 2', '/guides/logiciel-controle-permanent-niveau-2'),
    ),
    dict(
        slug='controle-automatique-vs-manuel',
        theme='controle-interne',
        titre='Contrôle automatique ou manuel : avantages et limites',
        h1='Contrôles automatiques, manuels et semi-automatiques : lequel choisir ?',
        description='Différences entre contrôle automatique, manuel et dépendant de l’informatique ; fiabilité, coût, tests à mener et rôle des contrôles généraux informatiques.',
        intro='Un blocage paramétré dans le logiciel et une signature sur un bordereau ne protègent pas de la même manière. Savoir classer ses contrôles selon leur degré d’automatisation permet de mieux les concevoir et de mieux les tester.',
        sections=[
            ('Trois catégories', """| Type | Exemple | Point fort | Point faible |
| Automatique | Le logiciel refuse un paiement au-delà du plafond | Systématique, sans fatigue | Dépend du paramétrage et des accès |
| Manuel dépendant de l’informatique | Revue d’un état d’exception produit par le système | Jugement humain sur une sélection fiable | L’état doit être complet et exact |
| Manuel | Signature d’un bon de commande papier | Simple à mettre en place | Oublis, complaisance, preuves fragiles |"""),
            ('Pourquoi privilégier l’automatique', """Un contrôle automatique s’applique à 100 % des opérations, sans exception ni fatigue. Testé une fois, il reste efficace tant que le paramétrage ne change pas. C’est pourquoi on teste un seul cas pour un contrôle automatique, contre un [échantillon](/guides/taille-echantillon-test-controle) de 25 ou plus pour un contrôle manuel quotidien."""),
            ('La condition : des contrôles généraux informatiques solides', """L’efficacité d’un contrôle automatique repose sur les [ITGC](/guides/itgc-controles-generaux-informatiques) :

- la gestion des **accès** (qui peut modifier le paramétrage ?) ;
- la gestion des **changements** (une modification est-elle testée et validée ?) ;
- l’**exploitation** (sauvegardes, traitements batch suivis).

Si un administrateur peut désactiver le blocage sans trace, le contrôle n’est plus fiable."""),
            ('Les états d’exception : le meilleur des deux mondes', """Le contrôle manuel dépendant de l’informatique est souvent le plus efficace : le système produit la liste des anomalies (factures sans commande, modifications de RIB, remises hors grille) et un responsable les analyse. Il faut alors vérifier la **fiabilité du rapport** : paramètres, complétude, absence de modification possible."""),
        ],
        faq=[
            ('Combien de tests pour un contrôle automatique ?', 'En général un seul cas par variante de paramétrage, à condition que les contrôles généraux informatiques soient jugés efficaces.'),
            ('Un contrôle manuel est-il forcément moins bon ?', 'Non, mais il dépend de la rigueur de la personne et de la preuve conservée ; il se teste sur un échantillon plus large.'),
            ('Qu’est-ce qu’un contrôle semi-automatique ?', 'C’est un contrôle manuel qui s’appuie sur un état ou une alerte produits par le système, comme la revue d’une liste d’exceptions.'),
        ],
        retenir='Automatisez dès que possible, sécurisez les accès et les changements informatiques, et utilisez des états d’exception fiables pour cibler le jugement humain.',
        liens=['itgc-controles-generaux-informatiques', 'controle-preventif-detectif-correctif', 'taille-echantillon-test-controle'],
        page_produit=('Logiciel d’analyse de données pour l’audit', '/guides/logiciel-analyse-de-donnees-audit'),
    ),
    dict(
        slug='revue-des-habilitations-acces',
        theme='controle-interne',
        titre='Revue des habilitations : méthode et fréquence',
        h1='Revue des habilitations informatiques : méthode pas à pas',
        description='Organiser la revue périodique des droits d’accès : extraction, recertification par les responsables, comptes à privilèges, départs, séparation des tâches et preuves.',
        intro='Un ancien salarié dont le compte reste actif, un comptable qui peut aussi créer des fournisseurs : les droits d’accès mal tenus sont une cause classique de fraude et d’erreur. La revue périodique des habilitations est le contrôle qui les fait apparaître.',
        sections=[
            ('Les étapes de la revue', """1. **Extraire** la liste complète des comptes et de leurs profils, directement du système (avec date et paramètres de l’extraction).
2. **Rapprocher** avec la liste RH : départs, mutations, absences longues.
3. **Envoyer** à chaque responsable la liste de ses collaborateurs et de leurs droits.
4. **Recertifier** : le responsable confirme ou demande le retrait de chaque droit.
5. **Corriger** : l’informatique retire les droits signalés et le prouve.
6. **Archiver** les réponses et les preuves de retrait."""),
            ('Fréquence recommandée', """| Population | Fréquence usuelle |
| Comptes à privilèges (administrateurs) | Trimestrielle |
| Applications financières et sensibles | Semestrielle |
| Autres applications | Annuelle |
| Départs | Retrait le jour du départ, contrôlé mensuellement |"""),
            ('Les points d’attention', """- **Comptes génériques** ou partagés : à supprimer, sinon personne n’est responsable des actions.
- **Comptes de service** : propriétaire désigné, mot de passe protégé, pas de connexion interactive.
- **Conflits de séparation des tâches** : utilisez la [matrice](/guides/separation-des-taches-matrice) pour détecter un même utilisateur qui saisit et valide.
- **Recertification de complaisance** : un responsable qui valide 200 lignes en une minute n’a rien revu. Mesurez les taux de retrait."""),
            ('Les preuves attendues par l’auditeur', """L’extraction datée, les réponses de chaque responsable, la liste des retraits demandés et la preuve qu’ils ont été faits. Sans ces éléments, le contrôle est considéré comme non effectué, même si la revue a eu lieu oralement."""),
        ],
        faq=[
            ('À quelle fréquence revoir les habilitations ?', 'Au moins une fois par an pour toutes les applications, tous les trimestres pour les comptes administrateurs et tous les six mois pour les applications financières.'),
            ('Qui doit valider les habilitations ?', 'Le responsable hiérarchique ou le propriétaire de l’application, pas l’informatique seule qui ne connaît pas les besoins métier.'),
            ('Comment traiter les comptes partagés ?', 'Les supprimer autant que possible ; à défaut, désigner un responsable et tracer chaque utilisation.'),
        ],
        retenir='Extrayez les droits du système, faites-les recertifier par les responsables, retirez ce qui n’est plus justifié et conservez toutes les preuves.',
        liens=['itgc-controles-generaux-informatiques', 'separation-des-taches-matrice', 'checklist-audit-securite-informatique'],
        page_produit=('Logiciel de contrôle permanent de niveau 2', '/guides/logiciel-controle-permanent-niveau-2'),
    ),
    dict(
        slug='controle-des-ecritures-manuelles-comptables',
        theme='controle-interne',
        titre='Contrôler les écritures comptables manuelles',
        h1='Écritures comptables manuelles : risques et contrôles à mettre en place',
        description='Pourquoi les écritures manuelles sont risquées, quels contrôles appliquer (validation, justificatifs, revue des exceptions) et quels tests de données mener.',
        intro='La plupart des opérations arrivent en comptabilité de façon automatique. Les écritures saisies à la main — régularisations, provisions, reclassements — sont moins nombreuses mais concentrent le risque d’erreur et de manipulation des comptes.',
        sections=[
            ('Pourquoi elles sont risquées', """- elles échappent aux contrôles automatiques des modules achats, ventes ou paie ;
- elles portent souvent sur des montants élevés ou des estimations ;
- elles peuvent masquer une fraude (un détournement « rangé » en charge) ;
- elles sont fréquentes en période de clôture, quand la pression est forte."""),
            ('Les contrôles de base', """| Contrôle | Pratique |
| Justificatif obligatoire | Pièce jointe ou référence dans le libellé |
| Validation | Par une personne autre que le saisissant, au-delà d’un seuil |
| Journal dédié | Les écritures manuelles passent dans un journal identifiable |
| Revue mensuelle | Le responsable comptable revoit la liste des écritures manuelles |
| Droits restreints | Seules quelques personnes peuvent saisir dans les comptes sensibles |"""),
            ('Les tests de données utiles', """Le test des écritures (journal entry testing) consiste à extraire tout le grand livre et à rechercher :

- les écritures passées le week-end, la nuit ou après la clôture ;
- les montants ronds ou juste sous un seuil de validation ;
- les libellés vides ou vagues (« divers », « régul ») ;
- les écritures saisies par des utilisateurs inhabituels ;
- les combinaisons de comptes rares (trésorerie contre charge exceptionnelle).

Voir le guide dédié aux [tests sur le journal](/guides/data-analytics-tests-journal) et la [loi de Benford](/guides/benford-loi-detection-fraude)."""),
            ('Lien avec la clôture', """Les écritures d’inventaire (provisions, charges à payer, produits constatés d’avance) doivent être documentées dans un dossier de clôture, avec le calcul et sa revue. La [checklist de clôture](/guides/checklist-cloture-comptable) aide à n’en oublier aucune."""),
        ],
        faq=[
            ('Qu’est-ce qu’une écriture manuelle ?', 'Une écriture saisie directement en comptabilité par une personne, et non générée automatiquement par un module de gestion.'),
            ('Toutes les écritures manuelles doivent-elles être validées ?', 'Au minimum celles au-dessus d’un seuil défini et celles touchant des comptes sensibles ; toutes doivent avoir un justificatif.'),
            ('Comment repérer une écriture suspecte ?', 'Par des tests de données : horaires inhabituels, montants ronds, libellés vagues, utilisateurs ou combinaisons de comptes rares.'),
        ],
        retenir='Isolez les écritures manuelles, exigez un justificatif et une validation indépendante, et passez le grand livre au crible des tests de données.',
        liens=['checklist-cloture-comptable', 'data-analytics-tests-journal', 'controle-interne-information-financiere-icfr'],
        page_produit=('Logiciel d’analyse de données pour l’audit', '/guides/logiciel-analyse-de-donnees-audit'),
    ),
    dict(
        slug='controle-interne-pme',
        theme='controle-interne',
        titre='Contrôle interne dans une PME : l’essentiel',
        h1='Contrôle interne en PME : un dispositif simple et proportionné',
        description='Mettre en place un contrôle interne adapté à une PME : priorités, contrôles compensatoires quand la séparation des tâches est impossible, rôle du dirigeant.',
        intro='Une PME n’a ni service d’audit ni contrôleur permanent, et rarement assez de personnel pour séparer toutes les tâches. Elle peut pourtant se protéger efficacement avec quelques contrôles bien choisis, souvent portés par le dirigeant lui-même.',
        sections=[
            ('Commencer par les risques qui peuvent tuer l’entreprise', """Dans une PME, les pertes les plus graves viennent souvent :

- de la **trésorerie** (détournement, paiement frauduleux, fraude au président) ;
- des **créances clients** non recouvrées ;
- des **stocks** (vols, erreurs) ;
- de la dépendance à une personne clé ou à un client unique ;
- des obligations **fiscales et sociales** non tenues.

Une [cartographie des risques](/guides/cartographie-des-risques-methode) simple, d’une dizaine de lignes, suffit pour commencer."""),
            ('Quand on ne peut pas séparer les tâches', """Les contrôles compensatoires remplacent la séparation impossible :

| Situation | Contrôle compensatoire |
| Le comptable paie et enregistre | Le dirigeant signe seul les virements et reçoit les relevés directement |
| Une seule personne gère la caisse | Comptage surprise par le dirigeant |
| Le commercial accorde des remises | Revue mensuelle des remises par le dirigeant |
| Un seul gestionnaire de stock | Inventaire tournant fait par une autre personne |"""),
            ('Les dix contrôles qui comptent le plus', """1. Double signature ou validation bancaire au-delà d’un seuil.
2. [Rapprochement bancaire](/guides/rapprochement-bancaire-controle) mensuel revu par le dirigeant.
3. Création et modification des RIB fournisseurs vérifiées par rappel.
4. Suivi hebdomadaire des créances échues.
5. Inventaire physique au moins annuel.
6. Revue mensuelle de la paie (effectif, variations).
7. Accès bancaires en ligne nominatifs.
8. Sauvegarde externe des données.
9. Contrats et délégations écrits.
10. Revue mensuelle d’un tableau de bord simple."""),
            ('Le rôle du dirigeant', """Dans une PME, le dirigeant est le premier contrôleur. Quelques heures par mois consacrées à relire les relevés bancaires, les paies et les comptes clients valent mieux qu’une procédure de cent pages. Formalisez-les dans un calendrier pour qu’ils ne dépendent pas de la disponibilité du moment."""),
        ],
        faq=[
            ('Une PME a-t-elle besoin d’un contrôle interne ?', 'Oui : les fraudes et les erreurs y sont proportionnellement plus coûteuses, et quelques contrôles simples suffisent à réduire fortement le risque.'),
            ('Comment séparer les tâches avec peu de personnel ?', 'En mettant en place des contrôles compensatoires, souvent assurés par le dirigeant : signature des paiements, réception directe des relevés, comptages surprises.'),
            ('Par quoi commencer ?', 'Par la trésorerie et les paiements, puis les créances clients et les stocks, qui concentrent les pertes les plus fréquentes.'),
        ],
        retenir='En PME, concentrez-vous sur quelques risques vitaux, compensez l’absence de séparation des tâches par des contrôles du dirigeant et planifiez-les dans un calendrier.',
        liens=['separation-des-taches-matrice', 'rapprochement-bancaire-controle', 'controle-interne-tresorerie-paiements'],
        page_produit=('Remplacer Excel pour le contrôle interne', '/guides/remplacer-excel-controle-interne'),
    ),
    dict(
        slug='autoevaluation-risques-controles-rcsa',
        theme='controle-interne',
        titre='Autoévaluation des risques et des contrôles (RCSA)',
        h1='RCSA : mener une autoévaluation des risques et des contrôles',
        description='La démarche RCSA (Risk and Control Self-Assessment) : préparation, ateliers, cotation, challenge par la deuxième ligne, plans d’action et pièges à éviter.',
        intro='Les opérationnels connaissent mieux que quiconque les risques de leurs activités. L’autoévaluation des risques et des contrôles (RCSA) organise ce savoir : chaque équipe identifie ses risques, juge ses contrôles et propose des améliorations, sous le regard critique de la deuxième ligne.',
        sections=[
            ('Les étapes d’une campagne RCSA', """1. **Préparer** : périmètre, calendrier, échelles de cotation communes, liste de risques de départ.
2. **Animer** des ateliers par processus ou par entité, ou diffuser un [questionnaire](/guides/questionnaire-autoevaluation-controle-interne).
3. **Coter** chaque risque en brut, évaluer les contrôles, déduire le risque résiduel.
4. **Challenger** : la deuxième ligne compare avec les incidents, les KRI et les audits.
5. **Décider** des plans d’action et des risques acceptés.
6. **Restituer** à la direction et mettre à jour la cartographie."""),
            ('La grille d’évaluation des contrôles', """| Niveau | Description |
| Efficace | Contrôle documenté, appliqué, sans incident récent |
| À améliorer | Contrôle existant mais irrégulier ou mal documenté |
| Insuffisant | Contrôle absent ou fréquemment contourné |

Le niveau de maîtrise réduit la probabilité (ou l’impact) du risque brut pour donner le [risque résiduel](/guides/risque-inherent-risque-residuel)."""),
            ('Le challenge, étape indispensable', """Sans challenge, une autoévaluation tourne vite à l’autosatisfaction. La deuxième ligne confronte les cotations aux faits : un contrôle jugé « efficace » alors que trois incidents l’ont mis en défaut dans l’année doit être revu. Les écarts sont discutés, pas imposés."""),
            ('Les pièges à éviter', """- des campagnes trop longues, avec deux cents risques par entité ;
- des échelles interprétées différemment selon les équipes ;
- des résultats qui ne débouchent sur aucune action ;
- une campagne annuelle sans mise à jour entre deux exercices."""),
        ],
        faq=[
            ('Que veut dire RCSA ?', 'Risk and Control Self-Assessment : autoévaluation des risques et des contrôles par les opérationnels eux-mêmes.'),
            ('Qui anime une RCSA ?', 'La fonction risques ou contrôle permanent, qui fournit la méthode, anime les ateliers et challenge les résultats.'),
            ('À quelle fréquence la mener ?', 'Une campagne complète par an est courante, avec une mise à jour lors d’un incident majeur ou d’un changement d’organisation.'),
        ],
        retenir='Laissez les opérationnels coter leurs risques et leurs contrôles, mais confrontez systématiquement leurs réponses aux incidents, KRI et audits avant de décider des actions.',
        liens=['questionnaire-autoevaluation-controle-interne', 'risque-inherent-risque-residuel', 'echelle-probabilite-impact-cotation'],
        page_produit=('Logiciel d’autoévaluation du contrôle interne', '/guides/logiciel-autoevaluation-controle-interne'),
    ),
]
