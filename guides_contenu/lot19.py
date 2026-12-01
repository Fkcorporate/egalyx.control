"""Guides — lot 19 : logiciels (10 articles).

Ne décrire que des fonctions qui existent dans Egalyx (voir le centre d'aide egalyx/aide_contenu.py).
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-gestion-des-risques',
        theme='logiciels',
        titre='Logiciel de gestion des risques : critères de choix',
        h1='Logiciel de gestion des risques (ERM) : ce qu’il doit faire',
        description='Choisir un logiciel de gestion des risques : registre, cotation brute et nette, appétence, contrôles, KRI, incidents, plans d’action, tableaux de bord et cloisonnement.',
        intro='Une cartographie des risques dans un tableur fonctionne la première année. Ensuite, les versions se multiplient, les liens avec les contrôles et les incidents se perdent et la consolidation devient un casse-tête. Un logiciel de gestion des risques fait vivre le dispositif dans la durée.',
        sections=[
            ('Les fonctions indispensables', """| Fonction | Pourquoi elle compte |
| Registre des risques par entité et processus | Une seule source de vérité |
| Échelles paramétrables et cotation brute / nette | Cohérence entre entités |
| Appétence et seuils | Repérer les risques hors limites |
| Lien risques – contrôles – incidents – actions | Une vision complète de la maîtrise |
| KRI avec seuils et alertes | Suivre l’évolution entre deux cartographies |
| Matrice et tableaux de bord | Présenter au comité |
| Historique des cotations | Montrer les tendances |
| Droits cloisonnés par entité | Confidentialité entre filiales |"""),
            ('Ce que fait Egalyx', """Egalyx tient le registre des risques avec une bibliothèque de risques types pour démarrer, une évaluation en trois temps (risque brut, contrôles, risque net) et une [matrice 5×5](/guides/matrice-de-criticite-heatmap) qui compare chaque risque à l’appétence. Chaque risque se relie à ses contrôles, ses incidents, ses [KRI](/guides/logiciel-gestion-kri) et ses plans d’action. Les tableaux de bord et le rapport pour le comité se produisent sans ressaisie, et les données sont cloisonnées par client et par entité."""),
            ('Les questions à poser à un éditeur', """- Les échelles et l’appétence sont-elles paramétrables sans développement ?
- Peut-on importer une cartographie existante depuis Excel ?
- Le lien avec les incidents met-il à jour la réflexion sur la cotation ?
- Quels tableaux de bord pour le conseil sont fournis ?
- Le logiciel est-il disponible en SaaS et sur site ([comparatif](/guides/logiciel-grc-on-premise-ou-saas)) ?"""),
            ('Bien démarrer', """Commencez par les échelles et une [méthode de cartographie](/guides/cartographie-des-risques-methode) claire, sur un périmètre pilote, puis étendez. Le logiciel structure la démarche, mais la qualité des ateliers avec les opérationnels reste déterminante."""),
        ],
        faq=[
            ('Pourquoi un logiciel plutôt qu’Excel pour gérer les risques ?', 'Pour une source unique, des liens entre risques, contrôles, incidents et actions, un historique et des tableaux de bord sans ressaisie.'),
            ('Un logiciel de gestion des risques convient-il à une PME ?', 'Oui s’il est simple à paramétrer et propose une bibliothèque de risques pour démarrer vite.'),
            ('Egalyx gère-t-il l’appétence au risque ?', 'Oui : chaque risque net est comparé à l’appétence définie, et la matrice 5×5 fait ressortir les risques hors limites.'),
        ],
        retenir='Choisissez un outil qui relie risques, contrôles, incidents, KRI et actions, avec des échelles paramétrables, un historique et des tableaux de bord prêts pour le comité.',
        liens=['cartographie-des-risques-methode', 'logiciel-cartographie-des-risques', 'logiciel-gestion-kri'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-cartographie-des-risques',
        theme='logiciels',
        titre='Logiciel de cartographie des risques : comparer les outils',
        h1='Logiciel de cartographie des risques : les critères qui comptent',
        description='Choisir un logiciel de cartographie des risques : bibliothèque, ateliers, cotation, matrice de criticité, consolidation multi-entités, exports et mise à jour.',
        intro='La cartographie des risques est souvent le premier besoin qui pousse une organisation à s’outiller. Le bon logiciel accélère les ateliers, garantit des cotations cohérentes et produit une matrice lisible pour la direction.',
        sections=[
            ('Les critères de choix', """| Critère | Ce qu’il faut vérifier |
| Bibliothèque de risques | Risques types par processus pour démarrer |
| Cotation guidée | Échelles décrites, justification obligatoire |
| Brut, contrôles, net | Les trois temps de l’évaluation |
| Matrice de criticité | Lisible, avec zones d’appétence |
| Multi-entités | Consolidation groupe et cloisonnement |
| Exports | Excel, PDF pour le comité |
| Historique | Comparaison d’une année sur l’autre |"""),
            ('Ce que fait Egalyx', """Egalyx propose une bibliothèque de risques types que l’on adapte à son organisation, une évaluation en trois phases (brut, contrôles, net) sur des échelles communes et une matrice 5×5 qui situe chaque risque par rapport à l’appétence. La cartographie s’appuie sur la carte des processus et les logigrammes de l’organisation, et s’exporte pour le comité. Les risques se relient ensuite aux contrôles, incidents et plans d’action."""),
            ('Du fichier Excel au logiciel', """La plupart des organisations ont déjà une cartographie dans un tableur. Vérifiez que l’import est possible et profitez-en pour nettoyer : formulation des risques, doublons, échelles. Notre [modèle Excel](/guides/modele-cartographie-des-risques-excel) aide à structurer les données avant import."""),
            ('Questions à poser', """- Combien de temps pour une première cartographie sur un processus ?
- Les opérationnels peuvent-ils contribuer directement ?
- La matrice est-elle personnalisable (4×4, 5×5, seuils) ?
- Les cotations passées sont-elles conservées ?"""),
        ],
        faq=[
            ('Qu’est-ce qu’un logiciel de cartographie des risques ?', 'Un outil qui recense, cote et représente les risques d’une organisation, et suit leur évolution dans le temps.'),
            ('Peut-on importer une cartographie Excel ?', 'C’est un critère important à vérifier ; un nettoyage préalable des données est recommandé.'),
            ('Egalyx propose-t-il une bibliothèque de risques ?', 'Oui, une bibliothèque de risques types permet de démarrer rapidement puis d’adapter.'),
        ],
        retenir='Privilégiez une bibliothèque de risques, une cotation guidée en trois temps, une matrice lisible avec l’appétence, la consolidation multi-entités et un historique.',
        liens=['cartographie-des-risques-methode', 'modele-cartographie-des-risques-excel', 'logiciel-gestion-des-risques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-audit-interne',
        theme='logiciels',
        titre='Logiciel d’audit interne : fonctions et critères de choix',
        h1='Logiciel d’audit interne : ce qu’il doit couvrir, du plan au suivi',
        description='Choisir un logiciel d’audit interne : univers d’audit, plan, missions, papiers de travail, constats, rapport, recommandations, qualité et données.',
        intro='Une fonction d’audit interne qui travaille avec des dossiers partagés et des tableurs perd du temps à chaque étape : préparation, documentation, revue, rapport, suivi. Un logiciel d’audit couvre le cycle complet et facilite le respect des normes.',
        sections=[
            ('Le cycle à couvrir', """| Étape | Fonction attendue |
| Stratégie | Univers d’audit, charte, plan fondé sur les risques |
| Préparation | Lettre de mission, programme de travail |
| Terrain | Papiers de travail, preuves, revue |
| Constats | Fiche de constat, cause, risque, recommandation |
| Rapport | Rapport provisoire, réponses, rapport définitif |
| Suivi | Recommandations, relances, preuves de clôture |
| Qualité | Questionnaire de satisfaction, évaluation de conformité aux normes |"""),
            ('Ce que fait Egalyx', """Egalyx couvre l’univers d’audit, la charte, le programme d’audit et les missions, avec constats, rapport provisoire puis définitif signé et questionnaire de satisfaction des audités. Les recommandations rejoignent un registre commun avec appréciation et suivi. Le module propose une évaluation de la qualité au regard des 15 principes des [normes 2024](/guides/normes-mondiales-audit-interne-2024), une bibliothèque de tests d’analyse de données, l’audit continu par connecteurs et une aide à la rédaction par l’intelligence artificielle."""),
            ('Les questions à poser à un éditeur', """- Le logiciel est-il aligné sur les normes de l’IIA de 2024 ?
- Les rapports peuvent-ils reprendre la charte graphique et l’en-tête qualité de l’organisation ?
- Le suivi des recommandations inclut-il celles des auditeurs externes et du régulateur ?
- Peut-on analyser des données sans outil externe ?
- Les dossiers sont-ils cloisonnés et tracés ?"""),
            ('Pour aller plus loin', """Voir nos guides sur les [papiers de travail](/guides/logiciel-papiers-de-travail-audit), l’[analyse de données](/guides/logiciel-analyse-de-donnees-audit) et le [suivi des recommandations](/guides/logiciel-suivi-des-recommandations)."""),
        ],
        faq=[
            ('Que doit faire un logiciel d’audit interne ?', 'Couvrir l’univers d’audit, le plan, les missions, la documentation, les constats, le rapport, le suivi des recommandations et la qualité.'),
            ('Un logiciel d’audit aide-t-il à respecter les normes de l’IIA ?', 'Oui s’il structure la démarche et propose une évaluation de conformité aux principes des normes.'),
            ('Egalyx gère-t-il le rapport d’audit ?', 'Oui : rapport provisoire, réponses des audités, rapport définitif signé et exports.'),
        ],
        retenir='Choisissez un logiciel qui couvre tout le cycle, du plan au suivi des recommandations, aligné sur les normes de 2024 et intégrant l’analyse de données.',
        liens=['logiciel-papiers-de-travail-audit', 'logiciel-suivi-des-recommandations', 'normes-mondiales-audit-interne-2024'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-conformite',
        theme='logiciels',
        titre='Logiciel de gestion de la conformité : critères de choix',
        h1='Logiciel de conformité : veille, LCB-FT, tiers, alertes et formation',
        description='Choisir un logiciel de gestion de la conformité : veille réglementaire, risques de non-conformité, KYC et tiers, criblage, dispositif d’alerte, formation et reporting.',
        intro='La fonction conformité jongle avec des sujets variés : nouvelles réglementations, vigilance sur les clients et les tiers, alertes éthiques, formation, rapports au régulateur. Un logiciel de conformité réunit ces briques et garde la trace de ce qui a été fait.',
        sections=[
            ('Les briques attendues', """| Brique | Usage |
| Veille réglementaire | Recenser les textes, analyser l’impact, suivre les actions |
| Cartographie des risques de non-conformité | Prioriser |
| Tiers et LCB-FT | Évaluation, niveau de vigilance, PPE |
| Criblage des sanctions | Contrôle des noms sur les listes |
| Dispositif d’alerte | Recueil confidentiel et traitement |
| Formation | Modules et suivi de complétion |
| Reporting | Tableaux de bord et rapports |"""),
            ('Ce que fait Egalyx', """Egalyx réunit la [veille réglementaire](/guides/logiciel-veille-reglementaire) avec suivi des actions, la gestion des tiers LCB-FT avec niveau de vigilance, le criblage des listes de sanctions, l’évaluation des fournisseurs, un dispositif de signalement confidentiel et des formations conformité en ligne. Le profil réglementaire (UEMOA ou France) oriente les contenus proposés. Les non-conformités et actions rejoignent le registre commun des plans d’action et les tableaux de bord."""),
            ('Questions à poser', """- Le logiciel tient-il compte de votre cadre réglementaire (UEMOA, CIMA, France) ?
- Le dispositif d’alerte garantit-il la confidentialité de l’auteur ?
- Le criblage est-il traçable (date, liste, résultat, décision) ?
- Les formations produisent-elles des attestations ?"""),
            ('Avant de choisir', """Clarifiez l’organisation de la [fonction conformité](/guides/fonction-conformite-organiser) et vos priorités. Un cahier des charges structuré ([modèle](/guides/modele-cahier-des-charges-logiciel-grc)) facilite la comparaison."""),
        ],
        faq=[
            ('Que doit couvrir un logiciel de conformité ?', 'La veille réglementaire, les risques de non-conformité, la vigilance sur les tiers, le criblage, le dispositif d’alerte, la formation et le reporting.'),
            ('Egalyx propose-t-il un dispositif d’alerte ?', 'Oui, un dispositif de signalement confidentiel dont les signalements peuvent être traités et transformés en incidents.'),
            ('Le logiciel s’adapte-t-il à l’UEMOA ?', 'Egalyx propose un profil réglementaire UEMOA ou France qui oriente les contenus.'),
        ],
        retenir='Cherchez un outil qui réunit veille, risques de non-conformité, tiers, criblage, alerte et formation, adapté à votre cadre réglementaire et traçable.',
        liens=['fonction-conformite-organiser', 'logiciel-veille-reglementaire', 'logiciel-kyc-lcb-ft'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-comparatif-criteres',
        theme='logiciels',
        titre='Comparer les logiciels GRC : la grille de critères',
        h1='Comparer des logiciels GRC : une grille de critères pour bien choisir',
        description='Grille de comparaison des logiciels GRC : fonctions, simplicité, paramétrage, intégration, hébergement, sécurité, adaptation locale et coût.',
        intro='Les logiciels de gouvernance, risques et conformité se ressemblent sur les plaquettes. Les différences apparaissent dans l’usage : facilité de prise en main, capacité à suivre votre méthode, adaptation à votre réglementation, coût total. Voici une grille pour comparer objectivement.',
        sections=[
            ('La grille de comparaison', """| Critère | Poids indicatif | Questions |
| Couverture fonctionnelle | 25 % | Risques, contrôle, audit, conformité, incidents, PCA ? |
| Simplicité d’usage | 20 % | Un opérationnel peut-il déclarer un incident seul ? |
| Paramétrage | 15 % | Échelles, référentiels, workflows sans développement ? |
| Intégration | 10 % | API, import, connecteurs, authentification unique ? |
| Sécurité et hébergement | 10 % | SaaS ou sur site, double authentification, cloisonnement ? |
| Adaptation locale | 10 % | Langue, devise, réglementation, paiement local ? |
| Coût total | 10 % | Licences, mise en œuvre, formation, évolution |

Adaptez les poids à vos priorités."""),
            ('Tester plutôt que lire', """Demandez une démonstration sur **vos** cas : un de vos risques, un de vos contrôles, un de vos rapports. Mieux encore, une période d’essai avec quelques utilisateurs. Les promesses se vérifient en quelques heures d’utilisation réelle."""),
            ('Ce que fait Egalyx', """Egalyx couvre la gestion des risques, le contrôle interne et ses campagnes, l’audit interne, la conformité, les incidents, la continuité d’activité et la qualité, avec des tableaux de bord stratégiques. Côté plateforme : API et webhooks, authentification unique, double authentification, exports, cloisonnement des données, profil réglementaire UEMOA ou France, paiement par Mobile Money, en SaaS ou sur site."""),
            ('Les pièges', """- choisir sur la richesse fonctionnelle et sous-estimer la simplicité ;
- oublier le coût de mise en œuvre et de formation ;
- négliger la réversibilité (export complet des données) ;
- ne pas impliquer les futurs utilisateurs dans le choix.

Notre [cahier des charges](/guides/modele-cahier-des-charges-logiciel-grc) et le guide [SaaS ou sur site](/guides/logiciel-grc-on-premise-ou-saas) complètent cette grille."""),
        ],
        faq=[
            ('Quels sont les critères pour choisir un logiciel GRC ?', 'Couverture fonctionnelle, simplicité, paramétrage, intégration, sécurité, adaptation locale et coût total.'),
            ('Faut-il une démonstration personnalisée ?', 'Oui : tester l’outil sur vos propres cas est le meilleur moyen de comparer.'),
            ('Egalyx est-il disponible sur site ?', 'Oui, Egalyx est proposé en SaaS et en installation sur site.'),
        ],
        retenir='Pondérez vos critères, testez chaque outil sur vos propres cas, regardez le coût total et la réversibilité, et impliquez les futurs utilisateurs.',
        liens=['modele-cahier-des-charges-logiciel-grc', 'logiciel-grc-on-premise-ou-saas', 'deployer-logiciel-grc-etapes'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-kri',
        theme='logiciels',
        titre='Logiciel de suivi des KRI : ce qu’il doit faire',
        h1='Logiciel de suivi des indicateurs clés de risque (KRI)',
        description='Choisir un outil de suivi des KRI : définition, lien avec les risques, seuils, saisie périodique, alertes, historique, graphiques et reporting au comité.',
        intro='Les indicateurs clés de risque ne servent que s’ils sont saisis à temps, comparés à leurs seuils et regardés par les bonnes personnes. Dans un tableur, ces trois conditions sont rarement réunies longtemps.',
        sections=[
            ('Les fonctions attendues', """| Fonction | Intérêt |
| Fiche KRI (définition, source, propriétaire, fréquence) | Un indicateur compris de tous |
| Lien avec le risque | Lire le KRI dans le contexte de la cartographie |
| Seuils d’alerte et limite | Repérer les dérives |
| Rappels de saisie | Des valeurs à jour |
| Alertes en cas de dépassement | Réaction rapide |
| Historique et graphiques | Voir les tendances |
| Vue de synthèse pour le comité | Présenter en une page |"""),
            ('Ce que fait Egalyx', """Dans Egalyx, les KRI et KPI sont rattachés aux risques, avec des seuils d’alerte. L’espace de chaque utilisateur rappelle les KRI à saisir, et les indicateurs en alerte remontent dans les tableaux de bord et le rapport du comité. L’historique permet de suivre la tendance de chaque indicateur. Voir notre guide sur la [définition des KRI](/guides/indicateurs-cles-de-risque-kri)."""),
            ('Questions à poser', """- Les seuils sont-ils paramétrables par indicateur ?
- Les propriétaires reçoivent-ils un rappel de saisie ?
- Peut-on joindre un commentaire en cas de dépassement ?
- La synthèse des KRI en alerte est-elle disponible pour le comité ?"""),
            ('Bien démarrer', """Commencez par 10 à 20 KRI sur les risques majeurs, avec des seuils provisoires que vous ajusterez après quelques mois de mesure."""),
        ],
        faq=[
            ('Pourquoi un logiciel pour les KRI ?', 'Pour garantir la saisie à temps, la comparaison automatique aux seuils, les alertes et l’historique.'),
            ('Egalyx gère-t-il les KRI ?', 'Oui : KRI et KPI rattachés aux risques, seuils, rappels de saisie et remontée des alertes dans les tableaux de bord.'),
            ('Combien de KRI suivre au départ ?', 'Dix à vingt indicateurs sur les risques majeurs suffisent pour démarrer.'),
        ],
        retenir='Un bon outil de KRI rattache chaque indicateur à un risque, rappelle la saisie, compare aux seuils, alerte et conserve l’historique pour le comité.',
        liens=['indicateurs-cles-de-risque-kri', 'logiciel-gestion-des-risques', 'tableau-de-bord-risques-comite'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-controle-interne',
        theme='logiciels',
        titre='Logiciel de contrôle interne : critères de choix',
        h1='Logiciel de contrôle interne : documenter, tester et suivre les contrôles',
        description='Choisir un logiciel de contrôle interne : processus et logigrammes, matrice risques-contrôles, campagnes, preuves, non-conformités et actions.',
        intro='Le contrôle interne produit beaucoup de documents : procédures, logigrammes, matrices, fiches de test, preuves. Un logiciel de contrôle interne les relie entre eux et transforme les campagnes de contrôle en un processus suivi et traçable.',
        sections=[
            ('Les fonctions attendues', """| Fonction | Intérêt |
| Carte des processus et logigrammes | Documenter le fonctionnement |
| Matrice risques-contrôles | Relier chaque contrôle au risque couvert |
| Campagnes de contrôle | Planifier, affecter, relancer |
| Preuves jointes | Démontrer l’exécution |
| Non-conformités | Tracer les anomalies |
| Plans d’action | Corriger et suivre jusqu’à la clôture |
| Tableau de bord | Taux de réalisation et d’anomalies |"""),
            ('Ce que fait Egalyx', """Egalyx permet de dessiner la carte des processus et les logigrammes, de relier les contrôles aux risques de la cartographie et d’organiser des campagnes de contrôle de deuxième niveau avec non-conformités. Les anomalies alimentent le registre commun des plans d’action et des recommandations. Les tableaux de bord suivent l’avancement des campagnes ; une autoévaluation des contrôles par les opérationnels est aussi possible."""),
            ('Questions à poser', """- Peut-on reprendre la matrice risques-contrôles existante ?
- Les campagnes sont-elles planifiables et relancées automatiquement ?
- Les preuves sont-elles stockées avec le contrôle ?
- Les anomalies génèrent-elles un plan d’action suivi ?"""),
            ('Pour aller plus loin', """Voir nos guides sur la [digitalisation du contrôle interne](/guides/digitaliser-controle-interne-etapes), le [contrôle permanent de niveau 2](/guides/logiciel-controle-permanent-niveau-2) et l’[autoévaluation](/guides/logiciel-autoevaluation-controle-interne)."""),
        ],
        faq=[
            ('Que fait un logiciel de contrôle interne ?', 'Il documente processus et contrôles, organise les campagnes de test, conserve les preuves et suit les anomalies jusqu’à leur correction.'),
            ('Egalyx gère-t-il les logigrammes ?', 'Oui : carte des processus et logigrammes, reliés aux risques et aux contrôles.'),
            ('Peut-on suivre les non-conformités ?', 'Oui : les campagnes de contrôle produisent des non-conformités suivies dans le registre des plans d’action.'),
        ],
        retenir='Cherchez un outil qui relie processus, risques et contrôles, organise des campagnes traçables avec preuves et transforme chaque anomalie en plan d’action suivi.',
        liens=['digitaliser-controle-interne-etapes', 'logiciel-controle-permanent-niveau-2', 'modele-matrice-risques-controles'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-fraude',
        theme='logiciels',
        titre='Logiciel de gestion du risque de fraude : ce qu’il doit couvrir',
        h1='Outiller la lutte contre la fraude : prévention, détection, traitement',
        description='Outiller la gestion du risque de fraude : cartographie des risques de fraude, dispositif d’alerte, analyse de données, incidents, enquêtes et plans d’action.',
        intro='Il n’existe pas un logiciel unique contre la fraude, mais un ensemble de fonctions qui couvrent la prévention, la détection et le traitement. L’important est qu’elles soient reliées, pour que chaque fraude détectée améliore les contrôles.',
        sections=[
            ('Les trois volets', """| Volet | Fonction outillée |
| Prévention | Cartographie des risques de fraude, contrôles, formation |
| Détection | Dispositif d’alerte, analyse de données, KRI |
| Traitement | Gestion des incidents, enquête, plans d’action |"""),
            ('Ce que fait Egalyx', """Egalyx couvre ces trois volets : risques de fraude dans la cartographie, reliés à leurs contrôles ; [dispositif de signalement](/guides/plateforme-signalement-lanceur-alerte) confidentiel ; bibliothèque de tests d’analyse de données (doublons, fractionnements, écritures inhabituelles…) et audit continu ; gestion des incidents avec escalade ; plans d’action suivis jusqu’à la clôture. Un signalement peut être transformé en incident, puis donner lieu à une enquête et à des actions."""),
            ('La détection par les données', """Les tests les plus efficaces portent sur les fournisseurs, les paiements, les notes de frais et les écritures comptables : voir les [tests sur le journal](/guides/data-analytics-tests-journal) et la [loi de Benford](/guides/benford-loi-detection-fraude)."""),
            ('Questions à poser', """- Le dispositif d’alerte protège-t-il l’identité du lanceur d’alerte ?
- Les tests sur données sont-ils prêts à l’emploi ?
- Une alerte peut-elle devenir un incident sans ressaisie ?
- Les accès aux dossiers d’enquête sont-ils restreints et tracés ?"""),
        ],
        faq=[
            ('Existe-t-il un logiciel antifraude unique ?', 'Rarement : la lutte contre la fraude combine cartographie, alerte, analyse de données, incidents et plans d’action.'),
            ('Egalyx détecte-t-il la fraude ?', 'Il fournit des tests d’analyse de données et un audit continu qui signalent des anomalies à examiner, ainsi qu’un dispositif d’alerte.'),
            ('Comment relier détection et correction ?', 'En transformant chaque alerte confirmée en incident, puis en plan d’action sur le contrôle défaillant.'),
        ],
        retenir='Outillez la prévention, la détection et le traitement de la fraude dans un même environnement, pour que chaque cas détecté renforce les contrôles.',
        liens=['enquete-interne-fraude-conduire', 'triangle-de-la-fraude-cressey', 'plateforme-signalement-lanceur-alerte'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-tableau-de-bord-grc',
        theme='logiciels',
        titre='Tableaux de bord GRC : ce qu’un logiciel doit fournir',
        h1='Tableaux de bord GRC : piloter risques, contrôles, audit et conformité',
        description='Les tableaux de bord qu’un logiciel GRC doit fournir : vue stratégique, risques, incidents, contrôles, recommandations, conformité, rapport au comité et exports.',
        intro='Le reporting est souvent la tâche la plus chronophage des fonctions risques, conformité et audit : extractions, copier-coller, mises en forme. Un logiciel GRC doit produire des tableaux de bord à jour, directement à partir des données saisies.',
        sections=[
            ('Les vues attendues', """| Tableau de bord | Destinataire |
| Vue stratégique consolidée | Direction générale, conseil |
| Risques majeurs et hors appétence | Comité des risques |
| Incidents et pertes | Direction des risques |
| Avancement des campagnes de contrôle | Contrôle interne |
| Recommandations en retard | Comité d’audit |
| Veille et conformité | Responsable conformité |
| Espace personnel (mes actions, mes KRI) | Chaque utilisateur |"""),
            ('Ce que fait Egalyx', """Egalyx propose un tableau de bord stratégique consolidé, des tableaux de bord par module (risques, incidents, contrôle, audit, conformité, continuité) et un rapport pour le comité. Chaque utilisateur dispose d’un espace qui rassemble ses tâches : KRI à saisir, incidents à traiter, actions à réaliser. Les données s’exportent en Excel, CSV ou PDF et sont accessibles par API."""),
            ('Bien concevoir ses tableaux de bord', """- partir des décisions à prendre, pas des données disponibles ;
- limiter chaque vue à quelques indicateurs ;
- afficher les tendances et les seuils ;
- garder la possibilité de descendre au détail.

Voir aussi le [tableau de bord des risques](/guides/tableau-de-bord-risques-comite) et le [reporting au conseil](/guides/reporting-conseil-administration-risques)."""),
            ('Questions à poser', """- Les tableaux de bord sont-ils calculés en temps réel ?
- Peut-on filtrer par entité, période, processus ?
- Le rapport du comité est-il exportable sans retraitement ?
- Les droits limitent-ils chacun à son périmètre ?"""),
        ],
        faq=[
            ('Quels tableaux de bord un logiciel GRC doit-il fournir ?', 'Une vue stratégique, des vues par domaine (risques, incidents, contrôle, audit, conformité) et un espace personnel par utilisateur.'),
            ('Egalyx produit-il un rapport pour le comité ?', 'Oui, un rapport pour le comité est généré à partir des données, exportable en PDF.'),
            ('Peut-on exploiter les données dans un autre outil ?', 'Oui, par exports Excel, CSV ou PDF et par l’API.'),
        ],
        retenir='Exigez des tableaux de bord calculés à partir des données saisies, une vue stratégique, des vues par domaine, un espace personnel et des exports sans retraitement.',
        liens=['tableau-de-bord-risques-comite', 'reporting-conseil-administration-risques', 'logiciel-rapport-comite-d-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='deployer-logiciel-grc-etapes',
        theme='logiciels',
        titre='Déployer un logiciel GRC : les étapes d’un projet réussi',
        h1='Déployer un logiciel GRC : la méthode en 7 étapes',
        description='Réussir le déploiement d’un logiciel GRC : cadrage, référentiels, paramétrage, reprise des données, pilote, formation, généralisation et indicateurs d’adoption.',
        intro='Un logiciel GRC bien choisi peut échouer s’il est mal déployé : référentiels non nettoyés, utilisateurs non formés, reprise de données bâclée. La méthode compte autant que l’outil.',
        sections=[
            ('Les sept étapes', """1. **Cadrer** : objectifs, périmètre (modules, entités), sponsor, équipe projet, calendrier.
2. **Préparer les référentiels** : échelles, taxonomie des risques, processus, organisation.
3. **Paramétrer** : structure, utilisateurs et droits, workflows, alertes.
4. **Reprendre les données** : cartographie, contrôles, recommandations ouvertes, après nettoyage.
5. **Piloter** sur un périmètre restreint et ajuster.
6. **Former** par profil : administrateurs, contributeurs, lecteurs.
7. **Généraliser** et mesurer l’adoption."""),
            ('Les facteurs de succès', """| Facteur | Pourquoi |
| Sponsor de la direction | Arbitrages et légitimité |
| Référentiels propres avant reprise | Ne pas importer le désordre |
| Périmètre pilote réaliste | Résultats visibles rapidement |
| Formation courte et pratique | Adoption par les opérationnels |
| Abandon des anciens fichiers | Éviter la double saisie |"""),
            ('Avec Egalyx', """La structure de l’organisation, les utilisateurs et les droits se configurent dans l’administration ; la bibliothèque de risques, les modèles et le profil réglementaire accélèrent le démarrage. Le centre d’aide intégré accompagne les utilisateurs, et l’authentification unique simplifie l’accès. Egalyx se déploie en SaaS ou sur site selon votre politique d’hébergement."""),
            ('Mesurer l’adoption', """Nombre d’utilisateurs actifs, incidents déclarés dans l’outil, campagnes réalisées à temps, recommandations suivies, rapports produits directement depuis le logiciel. Un indicateur décisif : les anciens tableurs ont-ils disparu ?"""),
        ],
        faq=[
            ('Combien de temps pour déployer un logiciel GRC ?', 'Un premier module peut être opérationnel en quelques semaines ; un déploiement complet multi-entités prend souvent plusieurs mois.'),
            ('Faut-il reprendre toutes les données existantes ?', 'Non : reprenez les données utiles et à jour, après nettoyage ; l’historique ancien peut rester archivé.'),
            ('Quel est le principal facteur d’échec ?', 'Le maintien en parallèle des anciens fichiers, qui crée une double saisie et décourage les utilisateurs.'),
        ],
        retenir='Cadrez, nettoyez les référentiels, paramétrez, reprenez les données utiles, testez sur un pilote, formez par profil et abandonnez les anciens fichiers.',
        liens=['logiciel-grc-comparatif-criteres', 'digitaliser-controle-interne-etapes', 'gouvernance-grc-integree'],
        page_produit=_DEMO,
    ),
]
