"""Guides — lot 6 : logiciels et outils par besoin (10 articles, intention de conversion).
Ne décrire que des fonctions qui existent dans Egalyx (voir le centre d'aide egalyx/aide_contenu.py)."""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-gestion-des-incidents',
        theme='logiciels',
        titre='Logiciel de gestion des incidents : critères de choix',
        h1='Logiciel de gestion des incidents opérationnels : ce qu’il doit faire',
        description='Choisir un logiciel de gestion des incidents opérationnels : déclaration simple, escalade, pertes, analyse des causes, lien avec les risques et tableaux de bord.',
        intro='Tant que les incidents vivent dans des courriels et des fichiers Excel dispersés, personne ne voit les tendances, les pertes réelles ni les contrôles qui ont failli. Un logiciel de gestion des incidents centralise les déclarations, suit leur traitement et relie chaque incident aux risques de la cartographie.',
        sections=[
            ('Les fonctions indispensables', """| Fonction | Pourquoi elle compte |
| Déclaration en quelques minutes | Sans simplicité, les incidents ne sont pas déclarés |
| Montants brut, récupéré, net | Mesurer les pertes réelles |
| Catégories (par exemple Bâle) | Comparer avec la cartographie |
| Statuts, délais et escalade | Aucun incident oublié dans un tiroir |
| Lien avec le risque et le contrôle défaillant | Mettre à jour la cotation et corriger |
| Plans d’action | Éviter la récidive |
| Tableaux de bord et exports | Présenter les tendances au comité |

Les principes de collecte sont détaillés dans notre guide sur la [base d’incidents et de pertes](/guides/base-incidents-pertes-operationnelles)."""),
            ('L’escalade automatique, critère décisif', """Un incident grave qui reste ouvert sans réponse est un risque en soi. Le logiciel doit faire monter automatiquement l’incident au niveau supérieur quand le délai est dépassé, et prévenir par e-mail les bonnes personnes. Vérifiez que les délais sont paramétrables par niveau de gravité."""),
            ('Ce que fait Egalyx', """Dans Egalyx, un incident se déclare depuis un formulaire simple, avec sa gravité, ses montants et le risque concerné. Le module gère les statuts, les délais, l’escalade par niveaux et les alertes e-mail réglables. Les signalements reçus par le dispositif d’alerte peuvent être transformés en incidents. Des tableaux de bord analysent les incidents par catégorie, entité et période ; les exports Excel, CSV et PDF alimentent vos rapports. Chaque incident peut déclencher un [plan d’action](/guides/logiciel-gestion-plans-d-action) suivi jusqu’à sa clôture."""),
            ('Les questions à poser à un éditeur', """- Combien de temps faut-il pour déclarer un incident depuis un téléphone ?
- L’escalade est-elle automatique, et paramétrable par gravité ?
- Peut-on relier l’incident au risque et au contrôle défaillant ?
- Les montants sont-ils dans la devise de l’organisation (FCFA, euro) ?
- Les droits sont-ils cloisonnés par entité ou filiale ?
- Peut-on exporter toutes les données à tout moment ?

Pour comparer plusieurs outils, utilisez notre [modèle de cahier des charges](/guides/modele-cahier-des-charges-logiciel-grc)."""),
        ],
        faq=[
            ('Pourquoi utiliser un logiciel de gestion des incidents plutôt qu’Excel ?', 'Pour centraliser les déclarations, suivre les délais et l’escalade, relier chaque incident aux risques et aux contrôles, et produire des tableaux de bord fiables sans ressaisie.'),
            ('Un logiciel d’incidents doit-il gérer l’escalade ?', 'Oui : l’escalade automatique selon la gravité et les délais évite qu’un incident grave reste sans réponse.'),
            ('Egalyx gère-t-il les incidents et les signalements ?', 'Oui : déclaration, statuts, délais, escalade, alertes e-mail, tableaux de bord, et transformation des signalements en incidents.'),
        ],
        retenir='Choisissez un outil où déclarer prend deux minutes, où l’escalade est automatique et où chaque incident est relié à un risque, un contrôle et un plan d’action.',
        liens=['base-incidents-pertes-operationnelles', 'risque-operationnel-categories-bale', 'modele-registre-des-incidents'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-suivi-des-recommandations',
        theme='logiciels',
        titre='Logiciel de suivi des recommandations d’audit',
        h1='Logiciel de suivi des recommandations : un seul registre pour toutes les sources',
        description='Logiciel de suivi des recommandations d’audit : registre unique (audit, contrôle, commissaires aux comptes, régulateur), relances, preuves et reporting au comité.',
        intro='Recommandations de l’audit interne, du contrôle permanent, des commissaires aux comptes, du régulateur : elles arrivent de partout et finissent souvent dans des tableaux différents. Un logiciel de suivi des recommandations les réunit dans un registre unique, relance les responsables et prouve au comité que les actions avancent.',
        sections=[
            ('Pourquoi un registre unique', """Le comité d’audit veut une seule réponse à la question « où en sommes-nous ? ». Quand chaque source a son propre fichier, les doublons et les oublis se multiplient. Un registre unique permet de filtrer par source, par direction, par niveau et par ancienneté, et de suivre les mêmes statuts partout. Les bonnes pratiques sont décrites dans notre guide du [suivi des recommandations](/guides/suivi-des-recommandations-audit)."""),
            ('Les fonctions à exiger', """- un responsable, une échéance et un niveau pour chaque recommandation ;
- des statuts clairs, dont « réalisée, à vérifier » et « risque accepté » ;
- le dépôt de la preuve de mise en œuvre ;
- des relances automatiques avant et après l’échéance ;
- l’historique des reports de date, avec leur justification ;
- des indicateurs prêts à présenter : taux de clôture, retards par direction, ancienneté."""),
            ('Ce que fait Egalyx', """Egalyx tient un registre unique des recommandations issues de l’audit interne, du contrôle de niveau 2, des commissaires aux comptes et du régulateur. Chaque recommandation se décline en plan d’action avec responsable, échéance et sous-actions ; l’avancement se met à jour en continu et les retards remontent automatiquement. Le [rapport au comité](/guides/logiciel-rapport-comite-d-audit) reprend ces chiffres sans ressaisie."""),
            ('Les gains attendus', """| Avant (tableurs) | Avec un logiciel |
| Relances manuelles par courriel | Relances automatiques |
| Preuves dispersées | Preuve attachée à la recommandation |
| Tableau du comité refait à chaque séance | Indicateurs à jour en permanence |
| Doublons entre sources | Un registre, plusieurs filtres |"""),
        ],
        faq=[
            ('Qu’est-ce qu’un logiciel de suivi des recommandations ?', 'Un outil qui centralise les recommandations d’audit et de contrôle, attribue responsables et échéances, relance automatiquement et produit les indicateurs de suivi.'),
            ('Peut-on suivre les recommandations du régulateur et des commissaires aux comptes ?', 'Oui dans Egalyx : le registre unique accepte les recommandations de l’audit interne, du contrôle de niveau 2, des commissaires aux comptes et du régulateur.'),
            ('Comment prouver la mise en œuvre d’une recommandation ?', 'En joignant la preuve à la recommandation, puis en la faisant vérifier par l’audit avant clôture.'),
        ],
        retenir='Un registre unique, des responsables et des échéances, des preuves jointes et des relances automatiques : c’est ce qui fait avancer les recommandations.',
        liens=['suivi-des-recommandations-audit', 'rediger-un-constat-d-audit', 'logiciel-gestion-plans-d-action'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-plan-de-continuite-activite',
        theme='logiciels',
        titre='Logiciel de plan de continuité d’activité (PCA)',
        h1='Logiciel de plan de continuité d’activité : centraliser le PCA et ses exercices',
        description='Ce qu’un logiciel de PCA doit offrir : activités critiques, DMIA et PDMA, plans de reprise, annuaire de crise, exercices tracés et plans d’amélioration.',
        intro='Un plan de continuité d’activité rangé dans un classeur papier ou un document Word devient vite obsolète, et personne ne le retrouve le jour de la crise. Un logiciel de PCA tient le plan à jour, organise les exercices et garde la trace de ce qui a été testé et corrigé.',
        sections=[
            ('Les fonctions attendues', """- inventaire des activités critiques issu du [bilan d’impact (BIA)](/guides/plan-continuite-activite-bia) ;
- durées d’interruption et pertes de données admissibles par activité ;
- stratégies et procédures de reprise, responsables désignés ;
- annuaire de crise à jour ;
- planification et compte rendu des exercices ;
- actions correctives issues des exercices, suivies jusqu’à leur clôture."""),
            ('Les exercices, cœur du dispositif', """Un plan jamais testé n’offre aucune garantie. Le logiciel doit permettre de planifier les exercices (sur table, techniques, grandeur nature), d’en noter les résultats et d’ouvrir des actions d’amélioration. Ces preuves sont demandées par les auditeurs et, dans le secteur financier, par les superviseurs. Voir notre [checklist d’audit du PCA](/guides/checklist-audit-plan-continuite)."""),
            ('Ce que fait Egalyx', """Egalyx permet de créer des plans de continuité d’activité, de les rattacher aux risques de la cartographie et de tester chaque PCA par des exercices dont les résultats sont conservés. Les écarts constatés deviennent des plans d’action suivis comme les autres, avec responsables et échéances, et apparaissent dans les tableaux de bord."""),
            ('Bien démarrer', """1. Commencez par les cinq à dix activités les plus critiques.
2. Faites valider les durées d’interruption admissibles par la direction.
3. Rédigez des procédures de reprise courtes et actionnables.
4. Programmez un premier exercice sur table dans les trois mois.
5. Ajustez le plan après chaque exercice."""),
        ],
        faq=[
            ('À quoi sert un logiciel de PCA ?', 'À tenir à jour le plan de continuité, ses activités critiques et procédures de reprise, et à organiser et tracer les exercices et les actions d’amélioration.'),
            ('Egalyx gère-t-il les exercices de continuité ?', 'Oui : chaque PCA peut être testé par des exercices dont les résultats et les actions correctives sont suivis.'),
            ('Par où commencer un PCA ?', 'Par le bilan d’impact sur les activités les plus critiques, puis des procédures de reprise courtes et un premier exercice sur table.'),
        ],
        retenir='Un PCA vivant se tient dans un outil partagé, se teste régulièrement et transforme chaque écart d’exercice en action suivie.',
        liens=['plan-continuite-activite-bia', 'checklist-audit-plan-continuite', 'itgc-controles-generaux-informatiques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-kyc-lcb-ft',
        theme='logiciels',
        titre='Logiciel KYC et LCB-FT : fonctions à exiger',
        h1='Logiciel KYC et LCB-FT : connaître ses clients et prouver sa vigilance',
        description='Logiciel KYC et LCB-FT : fiche tiers, bénéficiaires effectifs, PPE, notation du risque, criblage des listes de sanctions, revues périodiques et traçabilité.',
        intro='La lutte contre le blanchiment exige de connaître chaque client, de noter son risque, de vérifier les listes de sanctions et de prouver tout cela au régulateur. Avec des milliers de clients, seul un outil permet de le faire de façon homogène et traçable.',
        sections=[
            ('Les fonctions à exiger', """| Fonction | Ce qu’elle permet |
| Fiche tiers complète | Identité, activité, pays, pièces |
| Bénéficiaires effectifs | Remonter aux personnes physiques |
| Indicateur PPE | Déclencher la vigilance renforcée |
| Notation du risque | Faible, moyen, élevé selon des règles écrites |
| Criblage des listes de sanctions | À l’entrée en relation et à chaque mise à jour |
| Revues périodiques | Mise à jour selon le niveau de risque |
| Journal | Prouver qui a vérifié quoi, et quand |

Les règles de notation sont expliquées dans notre guide sur l’[approche par les risques LCB-FT](/guides/approche-par-les-risques-lcb-ft)."""),
            ('Ce que fait Egalyx', """Egalyx enregistre les tiers (clients, fournisseurs, partenaires) et calcule leur niveau de vigilance LCB-FT. Chaque tiers peut être criblé contre les listes de sanctions importées par l’éditeur. Le profil réglementaire de l’organisation (Côte d’Ivoire / UEMOA ou France / UE) adapte les références : CENTIF ou Tracfin, textes applicables. Côté analyse, des tests LCB-FT (fractionnement d’espèces, comptes de transit, comptes dormants réactivés) repèrent les situations à examiner, et la formation e-learning sensibilise le personnel."""),
            ('Ce qu’un outil ne fait pas à votre place', """Le logiciel structure et trace, mais la décision reste humaine : lever un doute d’homonymie, juger une opération atypique, décider d’une [déclaration de soupçon](/guides/declaration-de-soupcon-blanchiment). Choisissez un outil qui facilite ces décisions et en garde la trace, plutôt qu’un outil qui promet de tout automatiser."""),
        ],
        faq=[
            ('Quelles fonctions doit avoir un logiciel KYC ?', 'Une fiche tiers complète, les bénéficiaires effectifs, l’indicateur PPE, une notation du risque, le criblage des listes de sanctions, des revues périodiques et un journal des vérifications.'),
            ('Egalyx crible-t-il les listes de sanctions ?', 'Oui : les tiers peuvent être criblés contre les listes de sanctions importées dans l’outil.'),
            ('Un logiciel KYC remplace-t-il le responsable conformité ?', 'Non : il structure et trace le travail, mais les décisions (levée de doute, déclaration de soupçon) restent humaines.'),
        ],
        retenir='Un bon outil KYC rend la vigilance homogène et traçable : fiche tiers, bénéficiaires, PPE, notation, criblage et revues — la décision restant au responsable conformité.',
        liens=['approche-par-les-risques-lcb-ft', 'beneficiaire-effectif-identification', 'outil-criblage-listes-sanctions'],
        page_produit=_DEMO,
    ),
    dict(
        slug='outil-criblage-listes-sanctions',
        theme='logiciels',
        titre='Outil de criblage des listes de sanctions : choisir',
        h1='Outil de criblage des listes de sanctions : comment le choisir',
        description='Choisir un outil de criblage des listes de sanctions : listes couvertes, mises à jour, correspondance sur les noms, homonymies et traçabilité des levées de doute.',
        intro='Le criblage des listes de sanctions ne souffre aucune approximation : une personne désignée qui passe entre les mailles expose l’organisation à de lourdes sanctions. L’outil de criblage doit être fiable sur les noms, à jour sur les listes et traçable sur les décisions.',
        sections=[
            ('Les critères techniques', """- **Listes couvertes** : Nations unies, listes régionales et nationales applicables, et autres listes selon votre activité.
- **Fréquence de mise à jour** : les listes changent souvent ; le délai d’intégration doit être court.
- **Correspondance approchée** : variantes d’orthographe, translittérations, inversions prénom-nom.
- **Éléments discriminants** : date de naissance, nationalité, pour réduire les faux positifs.
- **Recriblage** du portefeuille à chaque mise à jour des listes."""),
            ('La gestion des alertes', """L’essentiel du travail porte sur les **homonymies**. L’outil doit permettre de documenter chaque levée de doute (qui, quand, sur quels éléments) et de conserver l’historique. Un second regard sur un échantillon d’alertes levées est une bonne pratique de [contrôle permanent](/guides/controle-permanent-periodique-banque). Les règles sont détaillées dans notre guide sur le [gel des avoirs](/guides/gel-des-avoirs-listes-sanctions)."""),
            ('Ce que fait Egalyx', """Dans Egalyx, l’éditeur importe les listes de sanctions dans la plateforme et chaque tiers enregistré peut être criblé contre ces listes depuis sa fiche. Le résultat et la décision sont conservés avec le tiers, ce qui permet de démontrer la vigilance lors d’un contrôle. Le criblage s’intègre au dispositif [KYC et LCB-FT](/guides/logiciel-kyc-lcb-ft) de l’outil."""),
            ('Tester l’outil avant de l’adopter', """Demandez une démonstration avec vos propres cas : noms connus des listes écrits de plusieurs façons, homonymes courants dans votre pays, noms composés. Mesurez le nombre de faux positifs sur un échantillon de votre portefeuille : un outil qui génère trop d’alertes finit par ne plus être regardé."""),
        ],
        faq=[
            ('Quelles listes de sanctions faut-il cribler ?', 'Au minimum les listes des Nations unies et les listes nationales ou régionales applicables, complétées selon votre activité et vos correspondants.'),
            ('Comment réduire les faux positifs du criblage ?', 'En utilisant des éléments discriminants (date de naissance, nationalité) et des règles de correspondance bien calibrées, testées sur votre portefeuille.'),
            ('Egalyx permet-il de cribler les tiers ?', 'Oui : les listes sont importées dans la plateforme et chaque tiers peut être criblé depuis sa fiche, avec conservation du résultat.'),
        ],
        retenir='Un outil de criblage se juge sur les listes couvertes, leur fraîcheur, la qualité de la correspondance sur les noms et la traçabilité de chaque levée de doute.',
        liens=['gel-des-avoirs-listes-sanctions', 'logiciel-kyc-lcb-ft', 'beneficiaire-effectif-identification'],
        page_produit=_DEMO,
    ),
    dict(
        slug='plateforme-signalement-lanceur-alerte',
        theme='logiciels',
        titre='Plateforme de signalement (lanceurs d’alerte)',
        h1='Plateforme de signalement pour lanceurs d’alerte : les fonctions clés',
        description='Plateforme de signalement interne : dépôt simple, lien public, confidentialité, référent alerte, délais de traitement, transformation en incident et indicateurs.',
        intro='Un dispositif d’alerte n’est efficace que si les salariés — et souvent les tiers — peuvent signaler facilement, en confiance, et voir que leurs signalements sont traités. Une plateforme dédiée remplace avantageusement l’adresse e-mail générique que personne n’ose utiliser.',
        sections=[
            ('Les fonctions clés', """- dépôt d’un signalement en quelques minutes, avec pièces jointes ;
- **lien public** pour les personnes sans compte (fournisseurs, clients, anciens salariés) ;
- accès réservé au **référent alerte** et aux personnes habilitées ;
- suivi des délais : accusé de réception, analyse, retour à l’auteur ;
- possibilité de transformer un signalement en incident ou en enquête ;
- traçabilité de chaque consultation et décision.

Les règles d’organisation sont décrites dans notre guide sur le [dispositif d’alerte interne](/guides/dispositif-d-alerte-lanceur)."""),
            ('Ce que fait Egalyx', """Egalyx propose un dispositif d’alerte : chacun peut déposer un signalement, et un lien public permet de signaler sans compte si l’organisation l’a ouvert. Le référent alerte trie et traite les signalements dans un espace réservé, puis peut les transformer en incidents suivis dans le module dédié. Les échanges et décisions restent tracés."""),
            ('Faire connaître le dispositif', """La meilleure plateforme est inutile si personne ne la connaît : lien visible sur l’intranet, affichage dans les locaux, rappel lors des formations, mention dans le code de conduite. La [formation e-learning](/guides/formation-conformite-e-learning-entreprise) est un bon vecteur : un module sur l’éthique et l’alerte peut présenter le dispositif à tout le personnel."""),
            ('Les indicateurs à suivre', """| Indicateur | Ce qu’il dit |
| Nombre de signalements par an | La confiance dans le dispositif |
| Part de signalements recevables | La clarté du champ couvert |
| Délai d’accusé de réception | Le respect des engagements |
| Délai de traitement | La capacité d’enquête |
| Part des signalements suivis d’une action | L’utilité réelle |

Présentez-les au comité d’audit une fois par an, sans jamais révéler l’identité des personnes. Un nombre de signalements nul ou très faible mérite une enquête de perception auprès du personnel plutôt qu’une satisfaction."""),
        ],
        faq=[
            ('Pourquoi une plateforme de signalement plutôt qu’une adresse e-mail ?', 'Pour garantir la confidentialité, l’accès restreint, le suivi des délais et la traçabilité, et permettre le signalement par des personnes extérieures.'),
            ('Les tiers peuvent-ils signaler dans Egalyx ?', 'Oui, si l’organisation ouvre le lien public de signalement, qui ne demande pas de compte.'),
            ('Que devient un signalement fondé ?', 'Il est traité par le référent et peut être transformé en incident ou en enquête, avec actions correctives suivies.'),
        ],
        retenir='Dépôt simple, lien public, accès réservé au référent, délais suivis et traçabilité : ce sont les fonctions qui font qu’un dispositif d’alerte est réellement utilisé.',
        liens=['dispositif-d-alerte-lanceur', 'triangle-de-la-fraude-cressey', 'logiciel-gestion-des-incidents'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-controle-permanent-niveau-2',
        theme='logiciels',
        titre='Logiciel de contrôle permanent de niveau 2',
        h1='Logiciel de contrôle permanent (niveau 2) : planifier, tester, prouver',
        description='Logiciel de contrôle permanent de niveau 2 : référentiel de contrôles, planification, échantillons tracés, non-conformités, validation et lien avec la cartographie.',
        intro='Le contrôle permanent de deuxième niveau doit démontrer, preuves à l’appui, que les contrôles de premier niveau fonctionnent. Entre la planification, les échantillons, les résultats et les non-conformités, un tableur atteint vite ses limites. Un logiciel dédié structure tout le cycle.',
        sections=[
            ('Le cycle à couvrir', """1. **Référentiel** de contrôles rattachés aux risques et aux processus.
2. **Planification** : qui teste quoi, quand, sur quelle population.
3. **Échantillon** : tirage tracé, élément par élément.
4. **Exécution** : résultat et preuve pour chaque élément.
5. **Validation** du travail par un responsable.
6. **Non-conformités** et plans d’action jusqu’à la correction.

Les méthodes sont décrites dans nos guides sur le [test d’un contrôle clé](/guides/tester-efficacite-controle-cle) et la [taille d’échantillon](/guides/taille-echantillon-test-controle)."""),
            ('Ce que fait Egalyx', """Le module de contrôle interne de niveau 2 d’Egalyx permet d’exécuter, de soumettre et de faire valider des planifications de contrôle. L’échantillon est géré élément par élément, avec un tirage aléatoire tracé. Les non-conformités sont traitées et donnent lieu à des plans d’action. Le circuit relie les campagnes de contrôle de premier niveau, le niveau 2 et la cartographie : les dispositifs testés mettent à jour l’évaluation des risques. Les tests d’analyse de données peuvent alimenter automatiquement les éléments à examiner."""),
            ('Les bénéfices concrets', """| Enjeu | Apport d’un logiciel |
| Preuve face au régulateur | Chaque test, échantillon et validation est tracé |
| Couverture des risques | On voit quels risques ont des contrôles testés |
| Temps passé | Moins de consolidation manuelle |
| Pilotage | Avancement des plans et non-conformités en temps réel |"""),
            ('Bien démarrer', """1. Reprenez votre référentiel de contrôles existant et rattachez chaque contrôle à un risque.
2. Identifiez les contrôles clés et fixez leur fréquence de test.
3. Planifiez un premier trimestre de tests sur un périmètre limité (une direction, un processus).
4. Définissez qui valide et sous quel délai.
5. Faites le bilan au bout de trois mois, puis étendez.

Les [repères de taille d’échantillon](/guides/taille-echantillon-test-controle) aident à calibrer la charge de travail dès la planification."""),
        ],
        faq=[
            ('À quoi sert un logiciel de contrôle permanent ?', 'À planifier les tests de deuxième niveau, tracer les échantillons et résultats, faire valider le travail et suivre les non-conformités jusqu’à leur correction.'),
            ('Egalyx gère-t-il les échantillons de contrôle ?', 'Oui : l’échantillon est suivi élément par élément, avec un tirage aléatoire tracé.'),
            ('Le contrôle de niveau 2 est-il relié à la cartographie ?', 'Oui dans Egalyx : les dispositifs testés sont rattachés aux risques et alimentent leur évaluation.'),
        ],
        retenir='Référentiel, planification, échantillon tracé, validation et non-conformités : un logiciel de niveau 2 transforme les tests en preuves présentables au régulateur.',
        liens=['controle-permanent-periodique-banque', 'tester-efficacite-controle-cle', 'logiciel-analyse-de-donnees-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-cartographie-des-processus',
        theme='logiciels',
        titre='Logiciel de cartographie des processus et logigrammes',
        h1='Logiciel de cartographie des processus : logigrammes, risques et contrôles reliés',
        description='Logiciel de cartographie des processus : macro-processus, logigrammes en couloirs, validation et versions, risques et contrôles rattachés aux étapes.',
        intro='Décrire ses processus ne sert pas qu’à la qualité : c’est la base pour situer les risques et les contrôles là où ils se produisent. Un logiciel de cartographie des processus relie la vue d’ensemble, le détail de chaque processus en logigramme et le dispositif de maîtrise.',
        sections=[
            ('Trois niveaux à couvrir', """- **La cartographie** : les macro-processus de pilotage, de réalisation et de support, sur une page.
- **Les processus** : chaque processus avec son responsable, ses entrées et sorties.
- **Les logigrammes** : les étapes, qui fait quoi (couloirs), les décisions, les documents.

Les contrôles se rattachent ensuite aux étapes précises du logigramme, ce qui rend visibles les étapes à risque non contrôlées."""),
            ('Validation et versions', """Un logigramme non validé reste un brouillon. Le logiciel doit gérer un circuit de vérification et de validation, conserver les versions successives et indiquer la version en vigueur. C’est ce qui permet de s’en servir comme procédure de référence lors d’un audit."""),
            ('Ce que fait Egalyx', """Egalyx permet de construire la cartographie des processus, de dessiner chaque processus en logigramme avec couloirs, de le faire vérifier et valider, et d’en conserver les versions. Les contrôles se rattachent aux processus et à leurs étapes, et une vue transversale relie processus, risques et audits. Voir aussi notre guide sur la [fiche de contrôle](/guides/fiche-de-controle-modele)."""),
            ('Par où commencer', """1. Dressez la cartographie des macro-processus avec la direction.
2. Choisissez trois processus à fort enjeu (achats, crédit, paie).
3. Dessinez-les avec les opérationnels, pas seulement à partir des procédures.
4. Placez les risques et les contrôles sur les étapes.
5. Faites valider, puis étendez progressivement."""),
        ],
        faq=[
            ('Pourquoi relier processus, risques et contrôles ?', 'Pour voir à quelle étape un risque se produit, quel contrôle le couvre, et repérer les étapes à risque sans contrôle.'),
            ('Egalyx permet-il de dessiner des logigrammes ?', 'Oui : logigrammes en couloirs, avec vérification, validation et gestion des versions.'),
            ('Combien de processus décrire au départ ?', 'Commencez par trois processus à fort enjeu, puis étendez progressivement.'),
        ],
        retenir='Cartographie, processus et logigrammes validés, avec risques et contrôles placés sur les étapes : c’est ainsi qu’on voit où le dispositif a des trous.',
        liens=['fiche-de-controle-modele', 'separation-des-taches-matrice', 'modele-matrice-risques-controles'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-papiers-de-travail-audit',
        theme='logiciels',
        titre='Logiciel de papiers de travail d’audit (dossier électronique)',
        h1='Logiciel de papiers de travail d’audit : le dossier de mission électronique',
        description='Dossier de mission électronique : programme de travail, feuilles de travail, preuves, revue, constats, rapport provisoire et définitif, dossier figé.',
        intro='Classeurs, dossiers partagés et versions de rapport en pièce jointe : la gestion d’une mission d’audit sans outil fait perdre du temps et fragilise la preuve. Un logiciel de papiers de travail réunit le dossier de mission, de la lettre de mission au rapport définitif.',
        sections=[
            ('Ce que le dossier électronique doit contenir', """- la lettre de mission et le programme de travail ;
- les [feuilles de travail](/guides/feuille-de-travail-audit) avec leurs preuves ;
- la revue par le chef de mission ;
- les constats, rédigés selon une structure homogène ([méthode des 5 C](/guides/rediger-un-constat-d-audit)) ;
- le rapport provisoire, les réponses de l’audité, le rapport définitif ;
- les recommandations, transférées au suivi."""),
            ('Le dossier figé', """Après le rapport définitif, le dossier doit être **figé** : plus aucune modification possible, sauf traçée. C’est une exigence de qualité de l’audit et une protection en cas de contestation. Vérifiez que l’outil le permet."""),
            ('Ce que fait Egalyx', """Egalyx couvre la mission d’audit de bout en bout : univers d’audit et programme, lettre de mission, préparation de la mission (avec une aide de l’IA pour le programme de travail si l’organisation l’active), feuilles de travail, constatations et recommandations, rapport provisoire, réponses de l’audité et rapport définitif, puis dossier figé. Un questionnaire de satisfaction des audités et le suivi de la qualité de la fonction (Normes IIA 2024) complètent l’ensemble."""),
            ('Ce que vous y gagnez', """| Sans outil | Avec un dossier électronique |
| Versions multiples du rapport | Une version de référence, un circuit |
| Preuves dispersées | Preuves rattachées aux feuilles |
| Revue difficile à tracer | Revue et remarques conservées |
| Recommandations ressaisies | Transfert direct au suivi |"""),
        ],
        faq=[
            ('Qu’est-ce qu’un logiciel de papiers de travail d’audit ?', 'Un outil qui réunit le dossier de mission électronique : programme, feuilles de travail, preuves, revue, constats, rapports et recommandations.'),
            ('Pourquoi figer le dossier de mission ?', 'Pour garantir qu’il n’est plus modifié après le rapport définitif, ce qui protège la preuve et répond aux exigences de qualité.'),
            ('Egalyx gère-t-il le rapport provisoire et les réponses de l’audité ?', 'Oui : rapport provisoire, réponses de l’audité, rapport définitif, puis dossier figé.'),
        ],
        retenir='Un dossier de mission électronique relie programme, feuilles, preuves, constats et rapports, et se fige après le rapport définitif.',
        liens=['feuille-de-travail-audit', 'rediger-un-constat-d-audit', 'modele-rapport-d-audit-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-analyse-de-donnees-audit',
        theme='logiciels',
        titre='Logiciel d’analyse de données pour l’audit',
        h1='Logiciel d’analyse de données pour l’audit et le contrôle : tester 100 % des opérations',
        description='Logiciel d’analyse de données pour l’audit : tests prêts à l’emploi (achats, comptabilité, paie, LCB-FT), connexion aux systèmes, audit continu et constats.',
        intro='Les tests d’analyse de données permettent de passer de l’échantillon à l’examen de toutes les opérations. Encore faut-il pouvoir importer les données, lancer les tests sans programmer et transformer les anomalies en constats. C’est le rôle d’un logiciel d’analyse de données pour l’audit.',
        sections=[
            ('Les fonctions à exiger', """- import simple des fichiers (grand livre, fournisseurs, paiements, paie) et contrôle d’exhaustivité ;
- **tests prêts à l’emploi** : doublons, fractionnement, fournisseurs sans commande, écritures le week-end…
- seuils réglables dans la devise de l’organisation ;
- connexion directe aux systèmes pour éviter les exports manuels ;
- **programmation** des tests (audit continu) ;
- passage de l’anomalie au constat et au contrôle de niveau 2.

La liste des tests les plus utiles est dans notre guide [quinze tests d’analyse de données](/guides/analyse-de-donnees-audit-tests)."""),
            ('Ce que fait Egalyx', """Le module d’analyse de données d’Egalyx propose des dizaines de tests sur les achats et fournisseurs, la comptabilité, les ventes, la paie, les habilitations, le crédit et la LCB-FT. Les données s’importent ou se lisent directement depuis vos sources (bases de données, fichiers déposés, logiciels de gestion), et les analyses peuvent être programmées : seules les anomalies nouvelles remontent, ajoutées au contrôle de niveau 2 et, si besoin, à un KRI. Les seuils suivent le profil réglementaire (FCFA ou euro). Voir aussi [l’audit continu](/guides/audit-continu-surveillance-continue)."""),
            ('Commencer sans se noyer', """Choisissez trois tests liés à vos risques majeurs, sur une période courte. Analysez chaque anomalie avec les opérationnels avant d’élargir. L’objectif n’est pas de produire des milliers d’alertes, mais de trouver ce qui compte et de le corriger."""),
        ],
        faq=[
            ('Faut-il savoir programmer pour analyser les données d’audit ?', 'Non avec un logiciel qui propose des tests prêts à l’emploi et des seuils réglables.'),
            ('Quels tests propose Egalyx ?', 'Des tests sur les achats, la comptabilité, les ventes, la paie, les habilitations, le crédit et la LCB-FT, lancés sur les données importées ou lues depuis vos systèmes.'),
            ('Peut-on programmer les tests ?', 'Oui : les analyses programmées tournent régulièrement et ne font remonter que les anomalies nouvelles.'),
        ],
        retenir='Import contrôlé, tests prêts à l’emploi, connexion aux systèmes et programmation : un logiciel d’analyse de données fait passer l’audit de l’échantillon à l’exhaustivité.',
        liens=['analyse-de-donnees-audit-tests', 'audit-continu-surveillance-continue', 'logiciel-controle-permanent-niveau-2'],
        page_produit=_DEMO,
    ),
]
