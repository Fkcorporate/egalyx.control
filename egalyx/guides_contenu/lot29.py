"""Guides — lot 29 : logiciels de gestion des risques, variantes de recherche (10 articles).

Ne décrire que des fonctions qui existent dans Egalyx (centre d'aide, catégories « risques », « maitrise », « pilotage »).
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-gestion-risque-operationnel',
        theme='logiciels',
        titre='Logiciel de gestion du risque opérationnel',
        h1='Logiciel de gestion du risque opérationnel : cartographie, incidents, KRI, contrôles',
        description='Logiciel de gestion du risque opérationnel : cartographie par processus, base d’incidents et pertes, KRI, dispositifs de maîtrise, plans d’action, reporting.',
        intro='La gestion du risque opérationnel repose sur quatre piliers qui doivent se parler : la cartographie, la collecte des incidents, les indicateurs de risque et les contrôles. C’est précisément ce qu’un logiciel apporte par rapport à des fichiers séparés.',
        sections=[
            ('Les quatre piliers reliés', """| Pilier | Rôle | Lien |
| Cartographie | Exposition anticipée | Cotée par processus |
| Incidents | Exposition réalisée | Rattachés aux risques et dispositifs |
| KRI | Exposition en évolution | Seuils et alertes |
| Contrôles | Maîtrise | Efficacité ajustée par les incidents |"""),
            ('Avec Egalyx', """- **Cartographie** par processus avec évaluation en trois phases.
- **Incidents** : déclaration, statuts, délais, **escalade** automatique, alertes par e-mail réglables ; tableaux de bord et analyse ; export et archives ; signalements triés et transformés en incidents.
- **KRI** avec seuils, mesures en retard signalées, sources automatiques.
- **Dispositifs de maîtrise** dont l’efficacité baisse quand un incident leur est rattaché.
- **Plans d’action** et **rapport au comité**."""),
            ('Le cycle vertueux', """Un incident survient → il est rattaché au risque et au dispositif → l’efficacité du dispositif baisse → le score net remonte → un plan d’action est lancé → le KRI suit l’amélioration. Sans outil, ce cycle reste théorique."""),
            ('Aller plus loin', """Voir [risque opérationnel et catégories bâloises](/guides/risque-operationnel-categories-bale), [base d’incidents](/guides/base-incidents-pertes-operationnelles) et [cartographie des risques opérationnels](/guides/logiciel-cartographie-risques-operationnels)."""),
        ],
        faq=[
            ('Pourquoi relier incidents et contrôles ?', 'Pour que la survenance d’un incident fasse baisser l’efficacité du contrôle défaillant et remonter le risque net.'),
            ('Les incidents sont-ils escaladés automatiquement ?', 'Oui, selon les délais et la gravité, avec des alertes par e-mail réglables.'),
            ('Peut-on suivre les pertes ?', 'Les incidents enregistrent leurs impacts, analysés dans les tableaux de bord.'),
        ],
        retenir='Un logiciel de risque opérationnel relie cartographie, incidents, KRI et contrôles pour que chaque incident fasse évoluer la cotation et déclenche une action.',
        liens=['risque-operationnel-categories-bale', 'base-incidents-pertes-operationnelles', 'logiciel-gestion-des-incidents'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-dispositifs-de-maitrise-dmr',
        theme='logiciels',
        titre='Logiciel de gestion des dispositifs de maîtrise des risques (DMR)',
        h1='Dispositifs de maîtrise des risques (DMR) : les gérer dans un logiciel',
        description='Gérer les dispositifs de maîtrise des risques dans un logiciel : type, fréquence, responsable, efficacité, couverture, calcul du risque net, comparaison, archives.',
        intro='Le risque net n’a de sens que si les dispositifs de maîtrise sont décrits et évalués sérieusement. Un logiciel relie chaque dispositif à ses risques, calcule son effet sur le score net et le fait évoluer avec les tests et les incidents.',
        sections=[
            ('La fiche d’un dispositif', """| Rubrique | Exemple |
| Type | Préventif, détectif, correctif, de pilotage |
| Mode | Manuel ou automatique |
| Fréquence | Quotidien, mensuel… |
| Responsable | Chef comptable |
| Preuve attendue | Journal de validation |
| Efficacité | 1 à 5 |
| Couverture | 1 à 5 |"""),
            ('Avec Egalyx', """Depuis la fiche du risque : **Dispositifs de maîtrise** → **Ajouter**. L’efficacité et la couverture déterminent le **niveau de maîtrise**, qui réduit la probabilité (par défaut 0 %, 10 %, 25 %, 40 %, 60 % selon les niveaux 1 à 5) et donne le **score net**. Un incident rattaché fait baisser l’efficacité selon sa gravité. Les dispositifs se **comparent** entre eux, s’**archivent**, et la cartographie suggère d’en créer pour les risques modérés ou plus qui n’en ont pas."""),
            ('Exemple de calcul', """Impact 4, probabilité 5 : brut 20 (critique). Maîtrise de niveau 4 : réduction de 40 %, probabilité ajustée 3, net 12 (élevé). Le calcul est transparent et paramétrable."""),
            ('Aller plus loin', """Voir [matrice risques-contrôles](/guides/logiciel-matrice-risques-controles) et [risque inhérent et résiduel](/guides/risque-inherent-risque-residuel)."""),
        ],
        faq=[
            ('Comment le dispositif influe-t-il sur le risque net ?', 'Son efficacité et sa couverture donnent un niveau de maîtrise qui réduit la probabilité, d’où le score net.'),
            ('Les taux de réduction sont-ils modifiables ?', 'Oui, ils font partie du paramétrage de la cotation.'),
            ('Que se passe-t-il quand un incident survient ?', 'L’efficacité du dispositif rattaché baisse automatiquement selon la gravité.'),
        ],
        retenir='Décrivez chaque dispositif (type, fréquence, responsable, preuve), évaluez efficacité et couverture, et laissez le logiciel calculer le net et l’ajuster aux incidents.',
        liens=['logiciel-matrice-risques-controles', 'risque-inherent-risque-residuel', 'controle-preventif-detectif-correctif'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-erm-gestion-risques-entreprise',
        theme='logiciels',
        titre='Logiciel ERM : gestion des risques de l’entreprise',
        h1='Logiciel ERM (Enterprise Risk Management) : piloter tous les risques de l’entreprise',
        description='Logiciel ERM : vision globale des risques stratégiques, opérationnels, financiers et de conformité, appétence, tableau de bord de direction, reporting au conseil.',
        intro='L’ERM — Enterprise Risk Management — vise une vision globale des risques de l’entreprise, du stratégique à l’opérationnel, au service des décisions de la direction. Un logiciel ERM doit donc parler à la fois aux opérationnels qui évaluent et au conseil qui arbitre.',
        sections=[
            ('Ce qu’un logiciel ERM doit couvrir', """- toutes les **catégories** de risques (stratégiques, opérationnels, financiers, conformité, informatiques…) ;
- l’**appétence** et les limites ;
- une **vue de portefeuille** consolidée ;
- les **tendances** dans le temps ;
- le **reporting** au conseil."""),
            ('Avec Egalyx', """- **30 catégories** de risques, dont stratégique, financier, conformité, informatique, cybersécurité.
- **Appétence** paramétrée et risques **hors appétence** signalés.
- **Tableau de bord stratégique** : évolution des risques sur 12 mois, comparaison à 90 jours, risques hors appétence, priorités, filtres par pays, pôle, direction.
- **Comparaison des matrices** entre périodes.
- **Rapport au comité** généré : synthèse, risques majeurs et hors appétence, incidents, KRI, audits, plans d’action, décisions attendues."""),
            ('ERM et référentiels', """| Référentiel | Apport |
| COSO ERM 2017 | Lien stratégie et performance |
| ISO 31000 | Processus et principes |

Voir [COSO ERM](/guides/logiciel-gestion-des-risques-coso) et [ISO 31000](/guides/logiciel-gestion-des-risques-iso-31000)."""),
            ('Aller plus loin', """Voir [reporting au conseil](/guides/reporting-conseil-administration-risques) et [risque stratégique](/guides/risque-strategique-identifier)."""),
        ],
        faq=[
            ('Quelle différence entre ERM et gestion des risques opérationnels ?', 'L’ERM couvre toutes les catégories de risques, y compris stratégiques, avec une vue de portefeuille pour la direction.'),
            ('Le logiciel gère-t-il l’appétence au risque ?', 'Oui, les risques nets sont comparés à l’appétence et les dépassements signalés.'),
            ('Peut-on voir l’évolution des risques ?', 'Oui, sur 12 mois dans le tableau de bord stratégique et par comparaison de matrices.'),
        ],
        retenir='Un logiciel ERM couvre toutes les catégories de risques, applique l’appétence, montre les tendances et produit le reporting de la direction et du conseil.',
        liens=['coso-erm-2017', 'reporting-conseil-administration-risques', 'logiciel-gestion-des-risques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-des-risques-iso-31000',
        theme='logiciels',
        titre='Logiciel de gestion des risques conforme à ISO 31000',
        h1='Appliquer ISO 31000 avec un logiciel de gestion des risques',
        description='Logiciel pour appliquer ISO 31000 : contexte, critères, appréciation, traitement, surveillance, communication, enregistrement ; correspondance avec les fonctions.',
        intro='ISO 31000 décrit un processus de management du risque : établir le contexte, apprécier, traiter, surveiller, communiquer, enregistrer. Un logiciel ne « certifie » pas — la norme n’est pas certifiable — mais il rend ce processus concret et traçable.',
        sections=[
            ('Correspondance processus / logiciel', """| Étape ISO 31000 | Fonction logicielle |
| Contexte et critères | Structure, échelles, seuils, appétence |
| Identification | Registre, bibliothèque de risques |
| Analyse et évaluation | Évaluation en trois phases, matrice |
| Traitement | Dispositifs de maîtrise, plans d’action |
| Surveillance et revue | KRI, incidents, campagnes, comparaison |
| Communication | Notifications, tableaux de bord |
| Enregistrement et rapport | Historique, rapport au comité |"""),
            ('Avec Egalyx', """Les **échelles** (impact, probabilité, maîtrise) et les **seuils** se paramètrent ; l’**appétence** définit les critères d’acceptation. L’identification s’appuie sur la **bibliothèque de risques** et l’import Excel ; l’évaluation passe par la **campagne** en trois phases ; le traitement par les **dispositifs** et **plans d’action** ; la surveillance par les **KRI** et **incidents** ; la communication par le **tableau de bord** et le **rapport au comité**."""),
            ('Les options de traitement', """Éviter, réduire, partager, accepter : chaque décision se documente sur la fiche du risque, avec les plans d’action correspondants et leur responsable."""),
            ('Aller plus loin', """Voir [ISO 31000](/guides/iso-31000-management-du-risque) et le [modèle de politique de gestion des risques](/guides/modele-politique-gestion-des-risques)."""),
        ],
        faq=[
            ('ISO 31000 est-elle certifiable ?', 'Non, c’est une norme de lignes directrices ; un logiciel aide à l’appliquer, pas à se faire certifier.'),
            ('Le logiciel impose-t-il une méthode ?', 'Il propose une démarche et des échelles paramétrables, adaptables à votre politique.'),
            ('Comment documenter le traitement ?', 'Par les dispositifs de maîtrise et plans d’action rattachés à chaque risque.'),
        ],
        retenir='Chaque étape d’ISO 31000 trouve sa fonction dans un logiciel : critères paramétrés, évaluation, traitement, surveillance par KRI et incidents, et rapport.',
        liens=['iso-31000-management-du-risque', 'modele-politique-gestion-des-risques', 'logiciel-erm-gestion-risques-entreprise'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-des-risques-coso',
        theme='logiciels',
        titre='Logiciel de gestion des risques et COSO',
        h1='Appliquer le COSO (ERM 2017 et contrôle interne 2013) avec un logiciel',
        description='Logiciel pour appliquer COSO ERM 2017 et COSO 2013 : gouvernance, appétence, évaluation, réponses, revue, information ; contrôle interne et autoévaluation.',
        intro='Le COSO propose deux référentiels complémentaires : le COSO ERM 2017 pour la gestion des risques d’entreprise et le COSO 2013 pour le contrôle interne. Un logiciel GRC permet de les appliquer ensemble, sur les mêmes données.',
        sections=[
            ('COSO ERM 2017 dans l’outil', """| Composante | Fonction |
| Gouvernance et culture | Structure, rôles, formation |
| Stratégie et objectifs | Appétence, risques stratégiques |
| Performance | Évaluation, priorisation, réponses |
| Revue et révision | Campagnes, comparaison dans le temps |
| Information et reporting | Tableaux de bord, rapport au comité |"""),
            ('COSO 2013 dans l’outil', """Les 17 principes du contrôle interne s’évaluent par des **questionnaires d’autoévaluation** ; les activités de contrôle sont les **dispositifs de maîtrise** et le **contrôle de niveau 2** ; le pilotage passe par les **campagnes**, l’**audit** et le suivi des **non-conformités**."""),
            ('Avec Egalyx', """Les deux référentiels partagent les mêmes risques, contrôles, incidents et plans d’action : pas de double saisie entre gestion des risques et contrôle interne. Le **rapport au comité** présente ensemble risques majeurs, incidents, KRI, audits et actions."""),
            ('Aller plus loin', """Voir [COSO ERM 2017](/guides/coso-erm-2017), [COSO 2013](/guides/coso-2013-17-principes) et [autoévaluation du contrôle interne](/guides/logiciel-autoevaluation-controle-interne)."""),
        ],
        faq=[
            ('Faut-il choisir entre COSO ERM et COSO 2013 ?', 'Non, ils sont complémentaires : l’un pour les risques d’entreprise, l’autre pour le contrôle interne.'),
            ('Comment évaluer les 17 principes ?', 'Par un questionnaire d’autoévaluation diffusé aux responsables, analysé dans l’outil.'),
            ('Le logiciel impose-t-il le COSO ?', 'Non, il est compatible avec COSO et ISO 31000, selon votre politique.'),
        ],
        retenir='Appliquez COSO ERM et COSO 2013 sur les mêmes données — risques, contrôles, incidents, actions — pour éviter la double saisie et présenter une vue unique au comité.',
        liens=['coso-erm-2017', 'coso-2013-17-principes', 'logiciel-autoevaluation-controle-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-appetence-au-risque',
        theme='logiciels',
        titre='Logiciel pour piloter l’appétence au risque',
        h1='Appétence au risque : la rendre opérationnelle avec un logiciel',
        description='Piloter l’appétence au risque dans un logiciel : seuils, risques hors appétence, KRI et limites, alertes, tableau de bord et décisions du comité.',
        intro='Beaucoup de conseils adoptent une déclaration d’appétence au risque, puis plus rien ne se passe. Pour qu’elle serve, il faut la traduire en seuils mesurables et voir immédiatement quels risques la dépassent.',
        sections=[
            ('De la déclaration aux seuils', """| Déclaration | Traduction mesurable |
| « Aucune tolérance pour la non-conformité délibérée » | Tout risque de conformité net élevé est hors appétence |
| « Appétence modérée pour le risque de crédit » | KRI : créances douteuses < X % |
| « Faible appétence pour les interruptions » | KRI : indisponibilité < 24 h |"""),
            ('Avec Egalyx', """L’**appétence** se paramètre avec les seuils de cotation ; les risques dont le **net** dépasse l’appétence apparaissent comme **hors appétence** dans la cartographie, la matrice et le **tableau de bord stratégique**. Les **KRI** avec seuils d’alerte traduisent les limites chiffrées. Le **rapport au comité** liste les risques hors appétence et les décisions attendues."""),
            ('Le circuit de décision', """1. Le risque dépasse l’appétence.
2. Le propriétaire propose un plan d’action ou une acceptation motivée.
3. Le comité décide.
4. La décision est tracée, le plan suivi."""),
            ('Aller plus loin', """Voir [appétence au risque](/guides/appetence-au-risque-definition) et [indicateurs clés de risque](/guides/indicateurs-cles-de-risque-kri)."""),
        ],
        faq=[
            ('Comment rendre l’appétence mesurable ?', 'En la traduisant en seuils de cotation et en limites de KRI.'),
            ('Où voir les risques hors appétence ?', 'Dans la cartographie, la matrice, le tableau de bord stratégique et le rapport au comité.'),
            ('Qui décide pour un risque hors appétence ?', 'Le comité compétent, sur proposition du propriétaire du risque.'),
        ],
        retenir='Traduisez l’appétence en seuils et limites de KRI, faites signaler automatiquement les risques hors appétence et faites trancher le comité sur chacun.',
        liens=['appetence-au-risque-definition', 'indicateurs-cles-de-risque-kri', 'logiciel-comite-des-risques-reporting'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-comite-des-risques-reporting',
        theme='logiciels',
        titre='Logiciel de reporting pour le comité des risques',
        h1='Préparer le comité des risques en quelques minutes avec un logiciel',
        description='Logiciel de reporting au comité des risques : synthèse rédigée, risques majeurs et hors appétence, incidents, KRI, audits, plans d’action, décisions attendues, PDF.',
        intro='Préparer le dossier du comité des risques prend souvent plusieurs jours : extractions, tableaux, graphiques, synthèse. Quand les données sont dans le logiciel, le rapport peut être généré pour la période choisie, et le temps gagné sert à l’analyse.',
        sections=[
            ('Le contenu attendu', """- synthèse de la période ;
- risques majeurs et leur tendance ;
- risques hors appétence ;
- incidents significatifs ;
- KRI en alerte ;
- audits et recommandations ;
- plans d’action en retard ;
- décisions attendues."""),
            ('Avec Egalyx', """Menu **Rapport au comité** : choisissez la période, relisez la synthèse et les décisions proposées, puis imprimez ou enregistrez en PDF A4. Le contenu du rapport se règle (rubriques) et la présentation reprend les couleurs de l’organisation. Le **tableau de bord stratégique** et la **comparaison des matrices** complètent le dossier."""),
            ('Bien présenter', """| Bonne pratique | Pourquoi |
| Une page de synthèse | Le temps des administrateurs est compté |
| Tendances plutôt qu’instantanés | Montrer ce qui change |
| Décisions explicites | Le comité est là pour trancher |
| Détail en annexe | Disponible sans alourdir |"""),
            ('Aller plus loin', """Voir [reporting au conseil](/guides/reporting-conseil-administration-risques), [tableau de bord des risques](/guides/tableau-de-bord-risques-comite) et [rapport au comité d’audit](/guides/logiciel-rapport-comite-d-audit)."""),
        ],
        faq=[
            ('Le rapport est-il généré automatiquement ?', 'Oui, pour la période choisie, à partir des données de l’outil ; il se relit avant diffusion.'),
            ('Peut-on choisir les rubriques ?', 'Oui, le contenu du rapport au comité se règle.'),
            ('Dans quel format ?', 'En PDF A4, aux couleurs de l’organisation.'),
        ],
        retenir='Générez le rapport du comité depuis les données, concentrez-vous sur la synthèse, les tendances et les décisions, et gardez le détail en annexe.',
        liens=['reporting-conseil-administration-risques', 'tableau-de-bord-risques-comite', 'logiciel-rapport-comite-d-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-reevaluation-des-risques',
        theme='logiciels',
        titre='Réévaluer les risques après un audit ou un incident',
        h1='Réévaluation des risques : faire remonter les constats d’audit dans la cartographie',
        description='Réévaluer un risque après un audit ou un incident dans un logiciel : demande motivée, validation par un tiers, nouvelle évaluation, historique.',
        intro='Un audit révèle qu’un risque coté « moyen » est en réalité mal maîtrisé ; un incident grave survient sur un risque jugé faible. Si ces informations ne remontent pas dans la cartographie, elle perd sa crédibilité. La réévaluation doit être simple, motivée et validée.',
        sections=[
            ('Les déclencheurs', """| Déclencheur | Exemple |
| Constat d’audit | Contrôle clé inefficace |
| Incident significatif | Perte supérieure à l’impact estimé |
| KRI en alerte durable | Exposition qui augmente |
| Changement d’activité | Nouveau produit, nouveau pays |"""),
            ('Avec Egalyx', """Dans la mission d’audit, sur le risque ou la constatation : **Demander une réévaluation** avec impact et probabilité proposés et une justification. La demande attend une décision dans **Risques → Demandes de réévaluation** ; elle est validée ou rejetée par une personne habilitée, **jamais par son auteur**. **Valider** crée la nouvelle évaluation du risque ; **Rejeter** demande un commentaire. Un incident rattaché à un dispositif fait aussi baisser automatiquement son efficacité."""),
            ('Pourquoi une validation par un tiers', """L’auditeur propose, le gestionnaire des risques décide : cela respecte les rôles des lignes de maîtrise et évite qu’une cotation soit modifiée sans contradictoire. Voir [trois lignes](/guides/trois-lignes-de-maitrise-modele-iia)."""),
            ('Aller plus loin', """Voir [campagne d’évaluation](/guides/logiciel-campagne-evaluation-des-risques) et [cartographie des risques](/guides/cartographie-des-risques-methode)."""),
        ],
        faq=[
            ('Qui peut demander une réévaluation ?', 'L’auditeur depuis sa mission, sur un risque ou une constatation.'),
            ('Qui la valide ?', 'Une personne habilitée sur les risques, jamais l’auteur de la demande.'),
            ('Que devient l’ancienne évaluation ?', 'Elle reste dans l’historique ; la validation crée une nouvelle évaluation.'),
        ],
        retenir='Faites remonter constats d’audit et incidents dans la cartographie par des demandes de réévaluation motivées, validées par un tiers et historisées.',
        liens=['logiciel-campagne-evaluation-des-risques', 'cartographie-des-risques-methode', 'trois-lignes-de-maitrise-modele-iia'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-risques-cybersecurite',
        theme='logiciels',
        titre='Gérer les risques informatiques et cyber dans un logiciel GRC',
        h1='Risques informatiques et cybersécurité : les intégrer à la gestion des risques',
        description='Intégrer les risques informatiques et cyber dans un logiciel GRC : catégories, contrôles, KRI, incidents, habilitations, continuité, audit informatique.',
        intro='Les risques informatiques et cyber figurent désormais en tête de nombreuses cartographies. Ils ne doivent pas rester dans un outil technique isolé : la direction a besoin de les voir à côté des autres risques, avec leurs contrôles et leurs incidents.',
        sections=[
            ('Les risques à cartographier', """| Risque | Exemples de contrôles |
| Intrusion, rançongiciel | Correctifs, sauvegardes hors ligne, sensibilisation |
| Fuite de données | Habilitations, chiffrement, revue des accès |
| Indisponibilité | Plan de secours, tests |
| Fraude via le système | Séparation des tâches, journaux |
| Prestataires | Clauses, évaluation |"""),
            ('Avec Egalyx', """- **Catégories** Informatique et Cybersécurité parmi les 30 catégories de risques.
- **Dispositifs de maîtrise** et **campagnes de contrôle** sur les contrôles informatiques.
- **Tests habilitations** : comptes de partants, génériques, droits incompatibles, programmables en audit continu.
- **KRI** : postes sans correctif, comptes de partants actifs, tests de sauvegarde.
- **Incidents** et **plan de continuité**.
- **Audit interne** des systèmes d’information."""),
            ('Le bon niveau de détail', """La cartographie GRC reste au niveau des risques et contrôles clés ; le détail technique (vulnérabilités, configurations) reste dans les outils de la DSI, avec des KRI qui en remontent la synthèse."""),
            ('Aller plus loin', """Voir [audit informatique](/guides/audit-informatique-demarche), [contrôles généraux informatiques](/guides/itgc-controles-generaux-informatiques) et [checklist sécurité](/guides/checklist-audit-securite-informatique)."""),
        ],
        faq=[
            ('Faut-il un outil séparé pour les risques cyber ?', 'Les outils techniques restent utiles à la DSI ; la synthèse des risques et contrôles doit figurer dans la cartographie GRC.'),
            ('Quels KRI cyber suivre ?', 'Postes sans correctif critique, comptes de partants actifs, tests de sauvegarde réussis, incidents de sécurité.'),
            ('Les habilitations peuvent-elles être contrôlées automatiquement ?', 'Oui, par des tests programmés dans l’audit continu.'),
        ],
        retenir='Placez les risques cyber dans la cartographie générale avec leurs contrôles clés, KRI et incidents ; laissez le détail technique aux outils de la DSI.',
        liens=['audit-informatique-demarche', 'itgc-controles-generaux-informatiques', 'logiciel-audit-habilitations-acces'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-des-tiers-lcb-ft',
        theme='logiciels',
        titre='Logiciel de gestion des tiers et de vigilance LCB-FT',
        h1='Gérer les tiers et leur niveau de vigilance LCB-FT dans un logiciel',
        description='Logiciel de gestion des tiers : identification, pays, PPE, bénéficiaires effectifs, score de risque, niveau de vigilance, criblage des sanctions, revue périodique.',
        intro='Clients, fournisseurs, partenaires, intermédiaires : chaque tiers présente un risque de blanchiment, de corruption ou de sanctions. Un logiciel calcule un niveau de vigilance cohérent pour tous et garde la trace des vérifications.',
        sections=[
            ('Les informations à collecter', """| Information | Pourquoi |
| Type de tiers | Client, fournisseur, partenaire |
| Pays de résidence et nationalité | Risque géographique |
| PPE | Vigilance renforcée |
| Secteur | Risque d’activité |
| Canal (à distance ou non) | Risque d’usurpation |
| Montant de la relation | Exposition |
| Bénéficiaires effectifs | Transparence |"""),
            ('Avec Egalyx', """Menu **Tiers et LCB-FT** → **Nouveau tiers** : identité, pays, PPE, secteur, canal, montant, bénéficiaires effectifs. Le **score LCB-FT (0 à 100)** et le **niveau de vigilance** sont calculés immédiatement. Le **criblage** contre les listes de sanctions trace la date, la liste et le résultat. L’analyse de données comprend aussi des tests LCB-FT (KYC, dépôts fractionnés, PPE, pays à risque)."""),
            ('La revue périodique', """Revoyez les tiers à vigilance renforcée au moins chaque année, et tout tiers dont la situation change (actionnaire, pays, alerte). Voir [niveaux de vigilance](/guides/mesures-de-vigilance-simplifiee-renforcee)."""),
            ('Aller plus loin', """Voir [KYC](/guides/kyc-connaissance-client-procedure), [logiciel KYC et LCB-FT](/guides/logiciel-kyc-lcb-ft) et [criblage](/guides/outil-criblage-listes-sanctions)."""),
        ],
        faq=[
            ('Comment est calculé le niveau de vigilance ?', 'À partir du pays, du statut PPE, du secteur, du canal, du montant et des bénéficiaires effectifs, en un score de 0 à 100.'),
            ('Le criblage est-il tracé ?', 'Oui : date, liste, résultat et décision.'),
            ('Les fournisseurs sont-ils concernés ?', 'Oui, tous les types de tiers peuvent être enregistrés et évalués.'),
        ],
        retenir='Collectez les mêmes informations pour chaque tiers, laissez le logiciel calculer score et vigilance, criblez et revoyez périodiquement les tiers à risque.',
        liens=['logiciel-kyc-lcb-ft', 'mesures-de-vigilance-simplifiee-renforcee', 'outil-criblage-listes-sanctions'],
        page_produit=_DEMO,
    ),
]
