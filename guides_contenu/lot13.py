"""Guides — lot 13 : audit interne, types de missions et fonction (8) ; gestion des risques, méthode (2)."""

ARTICLES = [
    dict(
        slug='audit-de-conformite-methode',
        theme='audit-interne',
        titre='Audit de conformité : méthode et programme',
        h1='Mener un audit de conformité : de la règle au test',
        description='Méthode de l’audit de conformité : inventaire des obligations, traduction en points de contrôle, tests, constats et articulation avec la fonction conformité.',
        intro='L’audit de conformité vérifie qu’une activité respecte les lois, règlements, normes et politiques qui s’y appliquent. Sa difficulté tient moins aux tests qu’à la première étape : savoir précisément quelles obligations s’appliquent.',
        sections=[
            ('Inventorier les obligations', """Partez du référentiel applicable : textes légaux et réglementaires, instructions du régulateur, normes sectorielles, politiques internes, engagements contractuels. La [veille réglementaire](/guides/veille-reglementaire-organiser) et la [cartographie des risques de non-conformité](/guides/cartographie-des-risques-de-non-conformite) donnent un point de départ fiable."""),
            ('Traduire chaque obligation en point de contrôle', """| Obligation | Point de contrôle | Test |
| Identifier le bénéficiaire effectif des clients personnes morales | Le dossier contient l’identification du bénéficiaire effectif | Revue de 30 dossiers ouverts dans l’année |
| Déclarer les opérations suspectes sans délai | Les alertes traitées donnent lieu à décision tracée | Revue des alertes et des délais |
| Conserver les documents cinq ans | Les archives sont complètes et accessibles | Demande de 15 dossiers anciens |"""),
            ('Conduire les tests', """Les tests combinent revue documentaire, entretiens, observation et, de plus en plus, [analyse de données](/guides/analyse-de-donnees-audit-tests) sur la population complète. Pour chaque écart, notez l’obligation précise, le fait constaté, la cause et le risque (sanction, réputation, perte)."""),
            ('Articulation avec la conformité', """La fonction conformité (deuxième ligne) surveille au quotidien ; l’audit de conformité évalue de façon indépendante si ce dispositif fonctionne, y compris la fonction conformité elle-même. Coordonnez les calendriers pour éviter de tester les mêmes dossiers deux fois."""),
        ],
        faq=[
            ('Qu’est-ce qu’un audit de conformité ?', 'Une mission qui vérifie le respect des lois, règlements, normes et politiques internes applicables à une activité.'),
            ('Qui réalise les audits de conformité ?', 'L’audit interne, parfois des auditeurs externes ou certificateurs ; la fonction conformité réalise plutôt des contrôles permanents.'),
            ('Comment choisir les obligations à tester ?', 'Selon le risque : gravité des sanctions, fréquence des opérations, historique d’écarts et priorités du régulateur.'),
        ],
        retenir='Inventoriez les obligations, traduisez chacune en point de contrôle testable et coordonnez-vous avec la fonction conformité.',
        liens=['cartographie-des-risques-de-non-conformite', 'veille-reglementaire-organiser', 'fonction-conformite-organiser'],
        page_produit=('Logiciel de gestion de la conformité', '/guides/logiciel-gestion-conformite'),
    ),
    dict(
        slug='audit-de-performance-efficacite',
        theme='audit-interne',
        titre='Audit de performance : efficacité et efficience',
        h1='Audit de performance : évaluer l’efficacité et l’efficience d’une activité',
        description='Mener un audit de performance (ou opérationnel) : critères d’efficacité, d’efficience et d’économie, indicateurs, benchmarks et recommandations à valeur ajoutée.',
        intro='Au-delà de la conformité, l’audit interne peut répondre à une autre question : l’activité atteint-elle ses objectifs au meilleur coût ? L’audit de performance — ou audit opérationnel — apporte une forte valeur ajoutée, à condition de définir des critères solides.',
        sections=[
            ('Les trois dimensions', """| Dimension | Question | Exemple |
| Efficacité | Les objectifs sont-ils atteints ? | Délai de traitement des réclamations |
| Efficience | Avec quelles ressources ? | Coût par dossier traité |
| Économie | Les ressources sont-elles acquises au meilleur prix ? | Prix d’achat comparé au marché |"""),
            ('Définir les critères', """Le point délicat de l’audit de performance est le **critère** : sans référence, pas de constat. Sources possibles : objectifs du budget, contrats de service, normes professionnelles, comparaison entre entités internes, données sectorielles publiques, bonnes pratiques documentées. Faites valider les critères par l’audité dès la [préparation](/guides/preparation-mission-audit-prise-de-connaissance)."""),
            ('Les techniques utiles', """- l’analyse des **délais** de bout en bout d’un processus ;
- la comparaison entre agences, filiales ou équipes ;
- l’[analyse de données](/guides/analyse-de-donnees-audit-tests) sur toute la population ;
- l’observation sur site et le suivi d’un dossier de bout en bout ;
- l’analyse des **coûts** et des doublons d’activité."""),
            ('Des recommandations chiffrées', """Les recommandations d’un audit de performance gagnent à être chiffrées : gain de temps, économie, réduction de stock. Restez prudent sur les estimations et montrez le calcul ; un gain surévalué discrédite tout le rapport."""),
        ],
        faq=[
            ('Quelle différence entre audit de conformité et audit de performance ?', 'Le premier vérifie le respect des règles ; le second évalue si l’activité atteint ses objectifs de manière efficace et économe.'),
            ('Un audit de performance peut-il porter sur un projet ?', 'Oui : coûts, délais, atteinte des objectifs et gouvernance d’un projet sont des sujets fréquents.'),
            ('Comment éviter les recommandations trop générales ?', 'En s’appuyant sur des critères mesurables et en chiffrant l’écart constaté et le gain attendu.'),
        ],
        retenir='Fixez des critères mesurables avec l’audité, mesurez l’écart par les données et proposez des recommandations chiffrées avec prudence.',
        liens=['preparation-mission-audit-prise-de-connaissance', 'analyse-de-donnees-audit-tests', 'kpi-audit-interne-indicateurs'],
        page_produit=('Logiciel d’analyse de données pour l’audit', '/guides/logiciel-analyse-de-donnees-audit'),
    ),
    dict(
        slug='audit-informatique-demarche',
        theme='audit-interne',
        titre='Audit informatique : démarche pour un auditeur généraliste',
        h1='Audit des systèmes d’information : la démarche pour un auditeur interne',
        description='Conduire un audit informatique quand on n’est pas spécialiste : gouvernance, accès, changements, exploitation, sauvegardes, sécurité et contrôles applicatifs.',
        intro='Les risques informatiques font partie des risques majeurs de presque toutes les organisations. Un auditeur généraliste peut couvrir une grande partie du sujet avec une démarche structurée, et faire appel à un spécialiste pour les tests techniques pointus.',
        sections=[
            ('Les domaines à couvrir', """| Domaine | Questions clés |
| Gouvernance | Existe-t-il un schéma directeur, un budget, un suivi des projets ? |
| Accès | Les droits sont-ils attribués, revus et retirés à temps ? |
| Changements | Les évolutions sont-elles testées, validées, tracées ? |
| Exploitation | Les traitements et sauvegardes sont-ils suivis ? |
| Sécurité | Correctifs, antivirus, sensibilisation, gestion des incidents ? |
| Continuité | Le plan de secours informatique est-il testé ? |
| Tiers | Les prestataires et l’hébergement sont-ils encadrés ? |"""),
            ('Commencer par les contrôles généraux', """Les [contrôles généraux informatiques](/guides/itgc-controles-generaux-informatiques) conditionnent la fiabilité de tout le reste. Un bon point de départ est la [revue des habilitations](/guides/revue-des-habilitations-acces) d’une application critique et la revue d’un échantillon de changements récents."""),
            ('Puis les contrôles applicatifs', """Sur une application financière, on vérifie les contrôles de saisie (champs obligatoires, plafonds), de traitement (calculs, interfaces) et de sortie (états, rapprochements). Le test consiste souvent à rejouer un cas réel ou à rapprocher des données entre deux systèmes."""),
            ('Savoir quand s’entourer', """Les tests d’intrusion, l’audit de configuration réseau ou l’analyse de code relèvent de spécialistes. Le [co-sourcing](/guides/co-sourcing-audit-interne) permet de les mobiliser ponctuellement, l’auditeur interne gardant la responsabilité de la mission et du rapport. La [checklist sécurité informatique](/guides/checklist-audit-securite-informatique) aide à cadrer le périmètre."""),
        ],
        faq=[
            ('Faut-il être informaticien pour auditer l’informatique ?', 'Non pour la gouvernance, les accès, les changements et la continuité ; oui pour les tests techniques pointus, confiés à un spécialiste.'),
            ('Par quoi commencer un audit informatique ?', 'Par les contrôles généraux sur une application critique : habilitations, gestion des changements, sauvegardes.'),
            ('Qu’est-ce qu’un contrôle applicatif ?', 'Un contrôle intégré à une application, qui vérifie la saisie, le traitement ou la sortie des données.'),
        ],
        retenir='Couvrez d’abord gouvernance, accès, changements, exploitation et continuité, puis les contrôles applicatifs, et faites appel à un spécialiste pour les tests techniques.',
        liens=['itgc-controles-generaux-informatiques', 'checklist-audit-securite-informatique', 'revue-des-habilitations-acces'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='audit-a-distance-methode',
        theme='audit-interne',
        titre='Auditer à distance : méthode et limites',
        h1='Audit à distance : comment auditer des sites éloignés sans s’y rendre',
        description='Mener un audit à distance : documents, visioconférence, analyse de données, visites vidéo, preuves, sécurité des échanges et limites à connaître.',
        intro='Filiales dans plusieurs pays, agences en province, budgets de déplacement limités : l’audit à distance est devenu une pratique courante. Il fonctionne bien pour certains sujets, à condition d’adapter les techniques de collecte de preuves.',
        sections=[
            ('Ce qui se fait bien à distance', """- la revue documentaire (procédures, contrats, procès-verbaux) ;
- les entretiens en visioconférence ;
- l’[analyse de données](/guides/analyse-de-donnees-audit-tests) extraites des systèmes centraux ;
- les tests sur pièces numérisées ;
- la [revue des habilitations](/guides/revue-des-habilitations-acces) et des paramétrages."""),
            ('Ce qui reste difficile', """| Sujet | Limite | Parade possible |
| Inventaire physique | Impossible de compter soi-même | Comptage filmé en direct, choix des articles par l’auditeur |
| Caisse | Risque de mise en scène | Comptage surprise par un tiers de confiance |
| Sécurité des locaux | Vision partielle | Visite vidéo guidée par l’auditeur |
| Authenticité des pièces | Copies modifiables | Extraction directe du système, confirmation auprès du tiers |"""),
            ('Sécuriser les échanges', """Utilisez un espace de dépôt sécurisé plutôt que la messagerie, nommez les fichiers selon une convention et tracez chaque demande et chaque réception dans le dossier. Un [outil de papiers de travail](/guides/logiciel-papiers-de-travail-audit) centralise demandes, preuves et revue."""),
            ('Combiner distance et terrain', """Une approche hybride est souvent la meilleure : préparation et tests sur données à distance, puis une visite courte et ciblée sur les points qui exigent une présence physique. Mentionnez dans le rapport les limites liées au mode d’intervention."""),
        ],
        faq=[
            ('Un audit à distance a-t-il la même valeur ?', 'Oui pour les sujets documentaires et les tests sur données ; pour les actifs physiques, il faut des techniques adaptées ou une visite.'),
            ('Comment vérifier une pièce envoyée par scan ?', 'En la rapprochant des données du système, en la demandant directement au tiers ou en vérifiant l’original lors d’une visite.'),
            ('Faut-il le mentionner dans le rapport ?', 'Oui : le mode d’intervention et ses éventuelles limites doivent être indiqués.'),
        ],
        retenir='Faites à distance ce qui repose sur des documents et des données, adaptez les techniques pour le physique, sécurisez les échanges et mentionnez les limites.',
        liens=['analyse-de-donnees-audit-tests', 'logiciel-papiers-de-travail-audit', 'controle-interne-groupe-filiales'],
        page_produit=('Logiciel de papiers de travail d’audit', '/guides/logiciel-papiers-de-travail-audit'),
    ),
    dict(
        slug='independance-objectivite-auditeur',
        theme='audit-interne',
        titre='Indépendance et objectivité de l’audit interne',
        h1='Indépendance et objectivité en audit interne : règles et situations pratiques',
        description='Garantir l’indépendance de l’audit interne et l’objectivité des auditeurs : rattachement, accès au conseil, conflits d’intérêts, missions de conseil.',
        intro='Un rapport d’audit n’a de valeur que si son auteur est libre de dire ce qu’il voit. L’indépendance de la fonction et l’objectivité de chaque auditeur sont au cœur des normes de l’IIA, et le comité d’audit doit y veiller.',
        sections=[
            ('Indépendance de la fonction', """Elle repose sur l’organisation :

- un rattachement **fonctionnel au conseil** (ou au comité d’audit) et administratif à la direction générale ;
- un accès direct et sans restriction au comité d’audit ;
- la nomination et la révocation du responsable de l’audit soumises au conseil ;
- un plan et un budget approuvés par le conseil ;
- aucune responsabilité opérationnelle confiée à l’audit."""),
            ('Objectivité de l’auditeur', """| Situation | Risque | Mesure |
| Auditer un service où l’on a travaillé récemment | Autoévaluation | Délai d’au moins un an avant d’auditer ce périmètre |
| Lien familial ou financier avec l’audité | Conflit d’intérêts | Déclaration et retrait de la mission |
| Avoir conçu le contrôle audité | Autorévision | Confier le test à un autre auditeur |
| Relation longue avec l’audité | Familiarité | Rotation des chefs de mission |"""),
            ('Missions de conseil', """L’audit interne peut conseiller (sur un projet, une procédure) sans perdre son indépendance s’il ne prend pas la décision et ne met pas en œuvre. Documentez la nature de la mission et tenez compte de ce conseil lors d’un audit ultérieur du même sujet."""),
            ('Rendre compte des atteintes', """Toute atteinte à l’indépendance (périmètre restreint, accès refusé, pression sur un rapport) doit être signalée au comité d’audit. La [charte d’audit](/guides/charte-audit-interne-modele) prévoit cette obligation, et les [normes de 2024](/guides/normes-mondiales-audit-interne-2024) la renforcent."""),
        ],
        faq=[
            ('À qui doit être rattaché l’audit interne ?', 'Fonctionnellement au conseil ou à son comité d’audit, administrativement à la direction générale.'),
            ('Un auditeur peut-il auditer son ancien service ?', 'Il est recommandé d’attendre au moins un an pour éviter de juger son propre travail.'),
            ('L’audit interne peut-il faire du conseil ?', 'Oui, à condition de ne pas prendre de décision de gestion ni mettre en œuvre les solutions.'),
        ],
        retenir='Rattachez fonctionnellement l’audit au conseil, gérez les conflits d’intérêts de chaque auditeur et signalez toute atteinte au comité d’audit.',
        liens=['charte-audit-interne-modele', 'normes-mondiales-audit-interne-2024', 'comite-d-audit-role-missions'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='programme-assurance-qualite-audit-interne',
        theme='audit-interne',
        titre='Programme d’assurance et d’amélioration de la qualité',
        h1='Programme d’assurance et d’amélioration de la qualité de l’audit interne',
        description='Mettre en place le programme qualité de l’audit interne : supervision des missions, autoévaluations, questionnaires de satisfaction, indicateurs et évaluation externe.',
        intro='Les normes de l’IIA imposent à toute fonction d’audit interne un programme d’assurance et d’amélioration de la qualité. Il ne s’agit pas d’un audit de plus, mais d’un ensemble de pratiques qui garantissent que chaque mission respecte la méthode et que la fonction progresse.',
        sections=[
            ('Les évaluations internes', """| Pratique | Fréquence |
| Supervision de chaque mission par le chef de mission ou le directeur | Continue |
| Revue de qualité des dossiers clos (relecture croisée) | Annuelle, sur échantillon |
| Questionnaire de satisfaction des audités | À chaque rapport définitif |
| Autoévaluation de conformité aux normes | Annuelle ou bisannuelle |
| Indicateurs de la fonction | Trimestrielle |"""),
            ('L’évaluation externe', """Elle a lieu au moins tous les cinq ans, par un évaluateur qualifié et indépendant. Elle peut prendre la forme d’une évaluation complète ou d’une autoévaluation validée par un tiers. Voir le guide sur l’[évaluation externe](/guides/evaluation-externe-qualite-audit-interne)."""),
            ('Les indicateurs utiles', """- taux de réalisation du plan ;
- délai entre fin de terrain et rapport définitif ;
- taux de recommandations acceptées et mises en œuvre ;
- satisfaction des audités ;
- heures de formation par auditeur.

Ils sont détaillés dans notre guide des [indicateurs de l’audit interne](/guides/kpi-audit-interne-indicateurs)."""),
            ('Rendre compte au conseil', """Le responsable de l’audit présente chaque année au comité d’audit les résultats du programme qualité, les écarts aux normes et les actions d’amélioration. Seule une fonction dont la conformité est établie peut déclarer travailler « conformément aux normes »."""),
        ],
        faq=[
            ('Le programme qualité est-il obligatoire ?', 'Oui pour une fonction qui se réfère aux normes de l’IIA ; il comprend des évaluations internes et une évaluation externe au moins tous les cinq ans.'),
            ('Qui réalise les évaluations internes ?', 'La fonction elle-même : supervision des missions, relecture croisée des dossiers, autoévaluations.'),
            ('Que faire des résultats ?', 'Un plan d’amélioration suivi et présenté au comité d’audit.'),
        ],
        retenir='Combinez supervision, revues de dossiers, retours des audités, indicateurs et évaluation externe quinquennale, et rendez compte chaque année au comité d’audit.',
        liens=['evaluation-externe-qualite-audit-interne', 'kpi-audit-interne-indicateurs', 'normes-mondiales-audit-interne-2024'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='competences-auditeur-interne-referentiel',
        theme='audit-interne',
        titre='Compétences de l’auditeur interne : référentiel et formation',
        h1='Les compétences d’un auditeur interne : référentiel, évaluation et formation',
        description='Les compétences attendues d’un auditeur interne par niveau : techniques d’audit, connaissance métier, informatique, communication ; certifications et plan de formation.',
        intro='La qualité d’une fonction d’audit repose sur ses auditeurs. Un référentiel de compétences clair permet de recruter, d’évaluer et de former, et de démontrer au comité d’audit que l’équipe a les moyens de couvrir les risques de l’organisation.',
        sections=[
            ('Quatre familles de compétences', """| Famille | Exemples |
| Techniques d’audit | Analyse des risques, échantillonnage, documentation, rédaction |
| Connaissance des métiers | Finance, achats, RH, opérations, réglementation sectorielle |
| Informatique et données | Contrôles informatiques, analyse de données, outils |
| Comportementales | Écoute, communication, scepticisme, éthique, gestion de conflit |"""),
            ('Les attentes par niveau', """- **Auditeur junior** : exécute les tests du programme, documente proprement, rédige des projets de constats.
- **Auditeur confirmé** : conduit des parties de mission, mène les entretiens, propose des recommandations.
- **Chef de mission** : prépare, supervise, présente les résultats, gère la relation avec l’audité.
- **Directeur de l’audit** : stratégie, plan, relation avec le comité, qualité."""),
            ('Certifications reconnues', """Le CIA (Certified Internal Auditor) de l’IIA est la référence internationale ; le CISA couvre l’audit des systèmes d’information ; des certifications en fraude ou en conformité complètent selon les besoins. Elles ne remplacent pas l’expérience mais structurent les connaissances."""),
            ('Le plan de formation', """Comparez chaque année les compétences de l’équipe aux risques de l’[univers d’audit](/guides/univers-d-audit-construire) : un manque (cybersécurité, LCB-FT, données) se comble par la formation, le recrutement ou le [co-sourcing](/guides/co-sourcing-audit-interne). Fixez un objectif d’heures de formation par auditeur et suivez-le."""),
        ],
        faq=[
            ('Quelles qualités pour être auditeur interne ?', 'Rigueur, curiosité, scepticisme professionnel, capacité d’écoute et de rédaction, intégrité.'),
            ('Le CIA est-il obligatoire ?', 'Non, mais c’est la certification de référence de la profession et un gage de maîtrise des normes.'),
            ('Comment combler un manque de compétence ponctuel ?', 'Par le co-sourcing avec un spécialiste, en gardant la responsabilité de la mission au sein de l’audit interne.'),
        ],
        retenir='Formalisez un référentiel par famille et par niveau, comparez-le chaque année aux risques à couvrir et comblez les écarts par formation, recrutement ou co-sourcing.',
        liens=['co-sourcing-audit-interne', 'univers-d-audit-construire', 'budget-fonction-audit-interne'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='co-sourcing-audit-interne',
        theme='audit-interne',
        titre='Co-sourcing et externalisation de l’audit interne',
        h1='Co-sourcing ou externalisation de l’audit interne : quand et comment',
        description='Recourir à un prestataire pour l’audit interne : co-sourcing ponctuel ou externalisation complète, avantages, risques, choix du prestataire et responsabilités.',
        intro='Une petite fonction d’audit ne peut pas tout savoir faire, et certaines organisations n’ont pas de fonction d’audit du tout. Le co-sourcing (renfort ponctuel) et l’externalisation (prestataire chargé de la fonction) répondent à ces situations, avec des règles à respecter.',
        sections=[
            ('Deux modèles', """| Modèle | Principe | Usage typique |
| Co-sourcing | Un prestataire renforce l’équipe interne sur une mission ou une expertise | Cybersécurité, actuariat, pays éloigné, pic de charge |
| Externalisation | Le prestataire réalise l’ensemble des missions | PME, organisation sans fonction d’audit |"""),
            ('Ce qui ne se délègue pas', """Même externalisée, la fonction reste sous la responsabilité de l’organisation : un **responsable interne** (souvent un membre de la direction ou le président du comité d’audit) valide le plan, reçoit les rapports et suit les recommandations. Le prestataire applique la [charte d’audit](/guides/charte-audit-interne-modele) de l’organisation."""),
            ('Bien choisir le prestataire', """- compétences sur le secteur et les sujets visés ;
- indépendance : pas de mission de commissariat aux comptes ou de conseil incompatible ;
- méthode conforme aux [normes de l’IIA](/guides/normes-mondiales-audit-interne-2024) ;
- propriété des papiers de travail et confidentialité prévues au contrat ;
- transfert de compétences vers l’équipe interne."""),
            ('Piloter la prestation', """Fixez dans le contrat les livrables, le calendrier, les indicateurs de qualité et l’accès aux dossiers. En co-sourcing, l’auditeur interne co-dirige la mission : il connaît l’organisation, le prestataire apporte l’expertise. Les papiers de travail rejoignent l’[outil de l’audit interne](/guides/logiciel-papiers-de-travail-audit)."""),
        ],
        faq=[
            ('Quelle différence entre co-sourcing et externalisation ?', 'Le co-sourcing renforce une équipe interne existante ; l’externalisation confie à un prestataire l’ensemble des missions d’audit.'),
            ('Le commissaire aux comptes peut-il faire l’audit interne ?', 'C’est déconseillé, et souvent interdit, car cela compromet son indépendance d’auditeur légal.'),
            ('À qui appartiennent les papiers de travail ?', 'Le contrat doit le préciser ; il est recommandé qu’ils restent accessibles à l’organisation.'),
        ],
        retenir='Utilisez le co-sourcing pour l’expertise ponctuelle et l’externalisation faute d’équipe, mais gardez en interne la responsabilité, le plan et le suivi des recommandations.',
        liens=['competences-auditeur-interne-referentiel', 'independance-objectivite-auditeur', 'budget-fonction-audit-interne'],
        page_produit=('Logiciel de papiers de travail d’audit', '/guides/logiciel-papiers-de-travail-audit'),
    ),
    dict(
        slug='cartographie-des-risques-methode',
        theme='gestion-des-risques',
        titre='Cartographie des risques : méthode en 7 étapes',
        h1='Cartographie des risques : la méthode complète en 7 étapes',
        description='Réaliser une cartographie des risques : périmètre, identification, cotation brute, évaluation des contrôles, risque net, matrice, plans d’action et mise à jour.',
        intro='La cartographie des risques est l’outil central de la gestion des risques : elle recense les risques, les hiérarchise et oriente les actions, les contrôles et le plan d’audit. Voici une méthode en sept étapes, applicable aussi bien à une PME qu’à un groupe.',
        sections=[
            ('Les sept étapes', """1. **Cadrer** : périmètre (entité, processus), objectifs, échelles de cotation et appétence.
2. **Identifier** les risques par processus, en ateliers avec les opérationnels, à partir d’une [bibliothèque](/guides/registre-des-risques-modele), des incidents et des audits.
3. **Décrire** chaque risque : causes, conséquences, propriétaire.
4. **Coter le risque brut** : probabilité × impact sur une [échelle commune](/guides/echelle-probabilite-impact-cotation).
5. **Évaluer les contrôles** existants et en déduire le [risque résiduel](/guides/risque-inherent-risque-residuel).
6. **Représenter** les risques sur une [matrice de criticité](/guides/matrice-de-criticite-heatmap) et les comparer à l’appétence.
7. **Traiter** : plans d’action pour les risques hors appétence, KRI pour les risques majeurs, puis mise à jour périodique."""),
            ('Bien formuler un risque', """Un risque se formule comme un **événement** incertain, avec une cause et une conséquence : « Paiement d’un fournisseur fictif, du fait d’une création de fiche fournisseur non contrôlée, entraînant une perte financière ». Évitez les formulations vagues (« risque achats ») ou les constats (« absence de procédure »)."""),
            ('Les écueils classiques', """| Écueil | Conséquence |
| Trop de risques (plusieurs centaines) | Cartographie illisible, jamais mise à jour |
| Échelles interprétées différemment | Comparaisons impossibles entre entités |
| Cotation sans référence aux incidents | Risques sous-estimés |
| Pas de propriétaire | Pas d’action |
| Exercice annuel figé | Cartographie dépassée en quelques mois |"""),
            ('Faire vivre la cartographie', """Reliez chaque risque majeur à ses contrôles, ses [indicateurs](/guides/indicateurs-cles-de-risque-kri), ses incidents et ses plans d’action. Mettez à jour les cotations après chaque incident significatif et revoyez l’ensemble au moins une fois par an. Notre [modèle de cartographie](/guides/modele-cartographie-des-risques-excel) permet de démarrer."""),
        ],
        faq=[
            ('Qu’est-ce qu’une cartographie des risques ?', 'Un recensement hiérarchisé des risques d’une organisation, coté en probabilité et impact, avant et après prise en compte des contrôles.'),
            ('Combien de risques dans une cartographie ?', 'Souvent 30 à 80 pour une entité ; au-delà, la cartographie devient difficile à piloter.'),
            ('À quelle fréquence la mettre à jour ?', 'Au moins une fois par an, et après tout incident significatif ou changement majeur.'),
        ],
        retenir='Cadrez, identifiez par processus, cotez en brut puis en net, comparez à l’appétence, traitez les risques hors appétence et faites vivre la cartographie avec les incidents et KRI.',
        liens=['echelle-probabilite-impact-cotation', 'risque-inherent-risque-residuel', 'matrice-de-criticite-heatmap'],
        page_produit=('Logiciel de cartographie des risques', '/guides/logiciel-cartographie-des-risques'),
    ),
    dict(
        slug='iso-31000-management-du-risque',
        theme='gestion-des-risques',
        titre='ISO 31000 : principes et processus de management du risque',
        h1='ISO 31000 : comprendre la norme de management du risque',
        description='La norme ISO 31000 expliquée : principes, cadre organisationnel, processus de management du risque, différences avec le COSO ERM et mise en œuvre pratique.',
        intro='ISO 31000 est la norme internationale de référence pour le management du risque. Elle ne se certifie pas : elle propose des lignes directrices applicables à toute organisation, quelle que soit sa taille ou son secteur. Sa dernière version date de 2018.',
        sections=[
            ('Trois piliers', """| Pilier | Contenu |
| Principes | Le management du risque crée et préserve de la valeur ; il est intégré, structuré, adapté, inclusif, dynamique, fondé sur la meilleure information disponible, attentif aux facteurs humains, en amélioration continue |
| Cadre organisationnel | Leadership et engagement, intégration, conception, mise en œuvre, évaluation, amélioration |
| Processus | Communication et consultation, contexte, appréciation, traitement, surveillance, enregistrement et rapport |"""),
            ('Le processus pas à pas', """1. **Établir le contexte** : objectifs, parties prenantes, critères de risque.
2. **Apprécier les risques** : identifier, analyser (probabilité, conséquences), évaluer par rapport aux critères.
3. **Traiter** : éviter, réduire, partager (assurance, sous-traitance) ou accepter.
4. **Surveiller et revoir** les risques et l’efficacité des traitements.
5. **Communiquer et consulter** tout au long du processus.
6. **Enregistrer et rendre compte**."""),
            ('ISO 31000 ou COSO ERM ?', """Les deux référentiels sont compatibles. ISO 31000 est plus court, générique et orienté processus ; le [COSO ERM 2017](/guides/coso-erm-2017) insiste sur le lien avec la stratégie et la performance. Beaucoup d’organisations s’inspirent d’ISO 31000 pour la méthode et du COSO pour la gouvernance."""),
            ('Mise en œuvre pratique', """Commencez par une politique de gestion des risques ([modèle](/guides/modele-politique-gestion-des-risques)), des échelles communes et une [cartographie](/guides/cartographie-des-risques-methode) sur les processus majeurs. ISO 31000 insiste sur l’intégration : les risques doivent être discutés dans les comités existants, pas dans un exercice séparé."""),
        ],
        faq=[
            ('ISO 31000 est-elle certifiable ?', 'Non : c’est une norme de lignes directrices, pas d’exigences ; on peut s’y conformer mais pas être certifié.'),
            ('Quelle est la version en vigueur d’ISO 31000 ?', 'La version de 2018, qui a simplifié et recentré la version de 2009.'),
            ('Quelles options de traitement prévoit ISO 31000 ?', 'Éviter le risque, le réduire (probabilité ou conséquences), le partager ou l’accepter de manière éclairée.'),
        ],
        retenir='ISO 31000 propose des principes, un cadre et un processus intégrés au fonctionnement de l’organisation ; elle se combine très bien avec le COSO ERM.',
        liens=['coso-erm-2017', 'cartographie-des-risques-methode', 'modele-politique-gestion-des-risques'],
        page_produit=('Logiciel de gestion des risques', '/guides/logiciel-gestion-des-risques'),
    ),
]
