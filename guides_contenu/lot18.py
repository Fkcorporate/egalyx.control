"""Guides — lot 18 : pilotage, reporting et données (10 articles)."""

_RAP = ('Logiciel de rapport au comité d’audit', '/guides/logiciel-rapport-comite-d-audit')
_DATA = ('Logiciel d’analyse de données pour l’audit', '/guides/logiciel-analyse-de-donnees-audit')

ARTICLES = [
    dict(
        slug='kpi-audit-interne-indicateurs',
        theme='pilotage',
        titre='Indicateurs de performance de l’audit interne (KPI)',
        h1='Les KPI de l’audit interne : mesurer la performance de la fonction',
        description='Les KPI de l’audit interne : réalisation du plan, délais des rapports, recommandations, satisfaction, couverture des risques et formation.',
        intro='Le comité d’audit attend de l’audit interne qu’il rende compte de son propre travail. Quelques indicateurs bien choisis montrent si le plan est tenu, si les rapports arrivent à temps et, surtout, si les recommandations changent les choses.',
        sections=[
            ('Les indicateurs essentiels', """| Indicateur | Calcul | Cible indicative |
| Taux de réalisation du plan | Missions achevées / missions prévues | ≥ 90 % |
| Délai d’émission du rapport | Jours entre fin de terrain et rapport définitif | ≤ 30 jours |
| Taux d’acceptation des recommandations | Recommandations acceptées / émises | ≥ 90 % |
| Taux de mise en œuvre à échéance | Recommandations mises en œuvre à la date prévue | ≥ 80 % |
| Satisfaction des audités | Note moyenne du questionnaire | ≥ 4 / 5 |
| Couverture des risques majeurs | Risques élevés audités sur le cycle / total | 100 % sur 3 ans |
| Formation | Heures par auditeur et par an | ≥ 40 h |

Les cibles sont à fixer avec le comité selon le contexte."""),
            ('Indicateurs d’efficacité ou d’activité ?', """Les indicateurs d’activité (nombre de missions, jours d’audit) montrent l’effort ; les indicateurs d’**effet** (recommandations mises en œuvre, incidents évités, couverture des risques) montrent la valeur. Présentez les deux, en mettant l’accent sur les seconds."""),
            ('Collecter sans effort', """Les données doivent sortir de l’outil de suivi des missions et des [recommandations](/guides/suivi-des-recommandations-audit), pas d’un tableau tenu à la main. Le [questionnaire de satisfaction](/guides/programme-assurance-qualite-audit-interne) est envoyé automatiquement à la diffusion du rapport définitif."""),
            ('Présenter au comité', """Un tableau d’une page par trimestre : réalisation du plan, missions en cours, principaux constats, état des recommandations par ancienneté, indicateurs de qualité. Les écarts significatifs sont expliqués. Voir aussi le [rapport au conseil sur les risques](/guides/reporting-conseil-administration-risques)."""),
        ],
        faq=[
            ('Quels sont les principaux KPI de l’audit interne ?', 'Réalisation du plan, délai des rapports, acceptation et mise en œuvre des recommandations, satisfaction des audités et couverture des risques.'),
            ('Qui fixe les cibles des indicateurs ?', 'Le responsable de l’audit, en accord avec le comité d’audit.'),
            ('Quel indicateur montre le mieux la valeur de l’audit ?', 'Le taux de mise en œuvre des recommandations, surtout pour les risques élevés.'),
        ],
        retenir='Suivez quelques indicateurs d’activité et d’effet, tirez-les automatiquement de vos outils et présentez-les chaque trimestre au comité avec des cibles convenues.',
        liens=['programme-assurance-qualite-audit-interne', 'suivi-des-recommandations-audit', 'comite-d-audit-role-missions'],
        page_produit=_RAP,
    ),
    dict(
        slug='reporting-conseil-administration-risques',
        theme='pilotage',
        titre='Rendre compte des risques au conseil d’administration',
        h1='Reporting des risques au conseil d’administration : quoi présenter et comment',
        description='Construire le reporting des risques au conseil : risques majeurs, évolution, appétence, KRI, incidents, plans d’action, format synthétique et fréquence.',
        intro='Les administrateurs disposent de peu de temps et doivent pourtant superviser les risques. Un bon reporting leur permet, en quelques pages, de savoir quels risques comptent, s’ils évoluent et si la direction agit.',
        sections=[
            ('Le contenu', """| Rubrique | Ce que l’on montre |
| Risques majeurs | Top 10 avec cotation nette et tendance |
| Appétence | Risques hors appétence et décisions demandées |
| KRI | Indicateurs en orange ou rouge et explications |
| Incidents | Incidents significatifs de la période et leçons tirées |
| Plans d’action | Actions en retard sur les risques majeurs |
| Risques émergents | Sujets à surveiller |
| Audit et conformité | Principaux constats, état des recommandations |"""),
            ('Le format', """- une **page de synthèse** avec les messages clés et les décisions attendues ;
- des visuels simples : [matrice](/guides/matrice-de-criticite-heatmap), flèches de tendance, feux tricolores ;
- les détails en annexe ;
- des formulations claires, sans jargon ni acronymes non expliqués."""),
            ('La fréquence', """Le comité d’audit ou des risques reçoit un reporting trimestriel ; le conseil plénier une synthèse au moins annuelle, et immédiatement en cas d’incident majeur. La revue annuelle de la cartographie et de l’[appétence au risque](/guides/appetence-au-risque-definition) donne lieu à une délibération."""),
            ('Les erreurs à éviter', """Un document de cinquante pages que personne ne lit, des cotations qui ne bougent jamais, l’absence de décision demandée, des tableaux produits à la main avec des erreurs. Un [tableau de bord des risques](/guides/tableau-de-bord-risques-comite) alimenté automatiquement réduit ces écueils."""),
        ],
        faq=[
            ('Que doit contenir le reporting des risques au conseil ?', 'Les risques majeurs et leur tendance, les dépassements d’appétence, les KRI en alerte, les incidents significatifs et l’avancement des plans d’action.'),
            ('À quelle fréquence informer le conseil ?', 'Au moins une fois par an en séance plénière, trimestriellement au comité spécialisé, et sans délai en cas d’incident majeur.'),
            ('Quelle longueur pour le reporting ?', 'Une page de synthèse et quelques pages de détail, le reste en annexe.'),
        ],
        retenir='Présentez au conseil une synthèse d’une page, les risques majeurs avec leur tendance, les dépassements d’appétence et les décisions attendues, détails en annexe.',
        liens=['tableau-de-bord-risques-comite', 'appetence-au-risque-definition', 'kpi-audit-interne-indicateurs'],
        page_produit=_RAP,
    ),
    dict(
        slug='tableau-de-bord-conformite',
        theme='pilotage',
        titre='Tableau de bord de la conformité : indicateurs clés',
        h1='Construire le tableau de bord de la fonction conformité',
        description='Les indicateurs d’un tableau de bord conformité : KYC, alertes LCB-FT, déclarations, criblage, formation, alertes éthiques, réglementations, contrôles et incidents.',
        intro='La fonction conformité doit rendre compte régulièrement à la direction, au conseil et parfois au régulateur. Un tableau de bord structuré permet de montrer l’état du dispositif en un coup d’œil et de repérer les dérives.',
        sections=[
            ('Les indicateurs par domaine', """| Domaine | Indicateurs |
| KYC | Dossiers incomplets, mises à jour en retard, clients à risque élevé |
| Surveillance LCB-FT | Alertes générées, traitées, en stock depuis plus de 30 jours |
| Déclarations | Nombre de déclarations de soupçon, délai moyen |
| Sanctions | Correspondances au criblage, faux positifs, cas confirmés |
| Formation | Taux de complétion par population |
| Éthique | Alertes reçues, délai de traitement, suites données |
| Réglementation | Nouveaux textes, projets de mise en conformité en retard |
| Contrôles | Contrôles réalisés / prévus, anomalies détectées |"""),
            ('Choisir des seuils', """Comme pour les [KRI](/guides/indicateurs-cles-de-risque-kri), associez des seuils d’alerte : par exemple, plus de 5 % de dossiers KYC incomplets ou des alertes de plus de 30 jours en stock déclenchent une action et une explication."""),
            ('Alimenter automatiquement', """Les données proviennent des outils de [KYC](/guides/logiciel-kyc-lcb-ft), de [criblage](/guides/outil-criblage-listes-sanctions), de [formation](/guides/formation-conformite-e-learning-entreprise) et du dispositif d’alerte. Un tableau consolidé automatiquement évite les ressaisies et les incohérences entre rapports."""),
            ('Destinataires et fréquence', """- **mensuel** pour la direction et le responsable conformité ;
- **trimestriel** pour le comité des risques ou d’audit ;
- **annuel** dans le rapport de conformité et, le cas échéant, le rapport au régulateur."""),
        ],
        faq=[
            ('Quels indicateurs pour la conformité LCB-FT ?', 'Dossiers KYC incomplets ou en retard, alertes en stock, délai de traitement, déclarations de soupçon et taux de formation.'),
            ('Qui reçoit le tableau de bord conformité ?', 'La direction générale chaque mois, le comité des risques ou d’audit chaque trimestre.'),
            ('Comment éviter les erreurs de reporting ?', 'En alimentant le tableau automatiquement depuis les outils sources plutôt que par ressaisie.'),
        ],
        retenir='Couvrez KYC, alertes, déclarations, sanctions, formation, éthique et contrôles avec des seuils d’alerte, et alimentez le tableau automatiquement depuis les outils.',
        liens=['fonction-conformite-organiser', 'indicateurs-cles-de-risque-kri', 'surveillance-des-transactions-scenarios'],
        page_produit=('Logiciel de gestion de la conformité', '/guides/logiciel-gestion-conformite'),
    ),
    dict(
        slug='tableau-de-bord-plans-d-action',
        theme='pilotage',
        titre='Piloter les plans d’action : le tableau de bord',
        h1='Tableau de bord des plans d’action : suivre jusqu’à la clôture',
        description='Piloter les plans d’action issus des audits, risques, incidents et contrôles : indicateurs, ancienneté, retards, relances, preuves de clôture et escalade.',
        intro='Audits, cartographie des risques, incidents, inspections, contrôles : chaque dispositif produit des actions correctives. Sans pilotage centralisé, elles s’accumulent, se dupliquent et finissent oubliées. Le tableau de bord des plans d’action est l’outil qui transforme les constats en améliorations.',
        sections=[
            ('Centraliser toutes les sources', """Un registre unique regroupe les actions quelle que soit leur origine (audit interne, auditeur externe, régulateur, incident, contrôle permanent, qualité). Chaque action a un **responsable**, une **échéance**, une **priorité** et un lien vers le constat ou le risque qui l’a motivée. Voir le [modèle de plan d’action](/guides/modele-plan-d-action-correctif)."""),
            ('Les indicateurs', """| Indicateur | Lecture |
| Actions ouvertes par priorité | Volume à traiter |
| Actions en retard | Respect des engagements |
| Ancienneté moyenne des actions ouvertes | Capacité à clôturer |
| Taux de clôture à échéance | Fiabilité des engagements |
| Reports d’échéance | Glissements répétés à surveiller |
| Actions par direction | Répartition de la charge |"""),
            ('Relances et escalade', """Une relance automatique avant échéance, un rappel en cas de retard, puis une escalade au supérieur et au comité concerné au-delà d’un délai fixé. Les reports d’échéance sont autorisés une fois, avec justification ; au-delà, la décision remonte."""),
            ('Clôturer sur preuve', """Une action n’est close qu’avec une **preuve** (procédure diffusée, contrôle exécuté, paramétrage modifié) vérifiée par la fonction qui a émis le constat. Pour les constats d’audit à risque élevé, l’audit teste l’efficacité avant clôture, selon la logique du [suivi des recommandations](/guides/suivi-des-recommandations-audit)."""),
        ],
        faq=[
            ('Pourquoi centraliser les plans d’action ?', 'Pour éviter les doublons, voir la charge réelle de chaque direction et assurer un suivi homogène jusqu’à la clôture.'),
            ('Qui clôture une action ?', 'Le responsable déclare l’action réalisée, la fonction qui a émis le constat vérifie la preuve et clôture.'),
            ('Que faire des reports d’échéance répétés ?', 'Les limiter à un report justifié et faire remonter les suivants au comité concerné.'),
        ],
        retenir='Centralisez toutes les actions dans un registre unique, suivez retards et ancienneté, relancez et escaladez automatiquement, et ne clôturez que sur preuve vérifiée.',
        liens=['modele-plan-d-action-correctif', 'suivi-des-recommandations-audit', 'modele-tableau-suivi-recommandations'],
        page_produit=('Logiciel de gestion des plans d’action', '/guides/logiciel-gestion-plans-d-action'),
    ),
    dict(
        slug='budget-fonction-audit-interne',
        theme='pilotage',
        titre='Budget et dimensionnement de la fonction audit interne',
        h1='Dimensionner et budgéter la fonction d’audit interne',
        description='Calculer les ressources nécessaires à l’audit interne : jours disponibles, besoin du plan, effectifs, co-sourcing, outils, formation et présentation du budget au comité.',
        intro='Combien d’auditeurs faut-il ? La question revient à chaque création ou évolution de fonction. Il n’existe pas de ratio universel, mais une méthode simple : partir des risques à couvrir et des jours réellement disponibles.',
        sections=[
            ('Les jours disponibles par auditeur', """| Poste | Jours (exemple) |
| Jours calendaires ouvrés | 230 |
| Congés et jours fériés locaux | −30 |
| Formation | −8 |
| Tâches administratives, réunions | −20 |
| Suivi des recommandations, qualité | −15 |
| **Jours disponibles pour les missions** | **≈ 157** |

Adaptez au contexte local ; l’important est d’être réaliste."""),
            ('Le besoin du plan', """À partir de l’[univers d’audit](/guides/univers-d-audit-construire), estimez le nombre de jours pour couvrir les risques élevés chaque année ou tous les deux ans, les autres sur un cycle plus long, plus une réserve pour les missions non prévues (10 à 20 %). La comparaison avec les jours disponibles donne l’effectif nécessaire, à présenter au comité avec le [plan fondé sur les risques](/guides/plan-audit-fonde-sur-les-risques)."""),
            ('Les postes du budget', """- salaires et charges ;
- déplacements (sites, filiales) ;
- formation et certifications ([référentiel de compétences](/guides/competences-auditeur-interne-referentiel)) ;
- [co-sourcing](/guides/co-sourcing-audit-interne) pour les expertises ;
- logiciels (papiers de travail, analyse de données) ;
- évaluation externe de la qualité tous les cinq ans."""),
            ('Défendre le budget', """Présentez au comité d’audit l’écart entre risques à couvrir et ressources, et ce qui ne sera pas audité faute de moyens. C’est au comité, informé, d’accepter ce risque ou d’accorder des moyens supplémentaires. Le budget de l’audit est approuvé par le conseil, gage d’[indépendance](/guides/independance-objectivite-auditeur)."""),
        ],
        faq=[
            ('Combien de jours de mission par auditeur et par an ?', 'Souvent entre 140 et 170 jours une fois déduits congés, formation et tâches internes.'),
            ('Existe-t-il un ratio auditeurs / salariés ?', 'Des ratios circulent, mais la méthode fiable part des risques à couvrir et des jours disponibles.'),
            ('Qui approuve le budget de l’audit interne ?', 'Le conseil ou son comité d’audit, ce qui protège l’indépendance de la fonction.'),
        ],
        retenir='Calculez les jours réellement disponibles, estimez le besoin à partir de l’univers d’audit, montrez au comité ce qui reste non couvert et faites approuver le budget par le conseil.',
        liens=['plan-audit-fonde-sur-les-risques', 'co-sourcing-audit-interne', 'competences-auditeur-interne-referentiel'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='gouvernance-grc-integree',
        theme='pilotage',
        titre='GRC intégrée : relier gouvernance, risques et conformité',
        h1='GRC intégrée : faire travailler ensemble risques, contrôle, conformité et audit',
        description='Construire une approche GRC intégrée : référentiels communs, taxonomie des risques, contrôles partagés, plans d’action uniques, reporting consolidé et outil commun.',
        intro='Dans beaucoup d’organisations, la gestion des risques, le contrôle interne, la conformité et l’audit travaillent chacun avec leurs fichiers, leurs échelles et leurs plans d’action. Résultat : des doublons, des opérationnels sollicités plusieurs fois et une direction qui ne voit pas l’ensemble. La GRC intégrée vise à corriger cela.',
        sections=[
            ('Les briques communes', """| Brique | Exemple |
| Carte des processus | Une seule [cartographie des processus](/guides/logiciel-cartographie-des-processus) pour tous |
| Taxonomie des risques | Mêmes catégories et mêmes [échelles](/guides/echelle-probabilite-impact-cotation) |
| Bibliothèque de contrôles | Un contrôle décrit une fois, testé par plusieurs |
| Registre des incidents | Une base unique |
| Plans d’action | Un [registre unique](/guides/tableau-de-bord-plans-d-action) quelle que soit l’origine |
| Reporting | Vue consolidée pour la direction et le conseil |"""),
            ('Les bénéfices', """- moins de sollicitations des opérationnels ;
- une vision complète des risques et de leur couverture ([cartographie des assurances](/guides/cartographie-des-assurances-assurance-map)) ;
- des constats et actions qui ne se contredisent pas ;
- un reporting cohérent au conseil."""),
            ('Respecter les rôles', """Intégrer ne signifie pas fusionner. Le [modèle des trois lignes](/guides/trois-lignes-de-maitrise-modele-iia) reste la référence : les opérationnels gèrent leurs risques, les fonctions de deuxième ligne encadrent et surveillent, l’audit interne évalue de façon indépendante. L’audit peut s’appuyer sur le travail des autres, sans perdre son jugement propre."""),
            ('Avancer par étapes', """1. Adopter des échelles et une taxonomie communes.
2. Partager la carte des processus et la cartographie des risques.
3. Centraliser incidents et plans d’action.
4. Construire la bibliothèque de contrôles commune.
5. Consolider le reporting, idéalement dans un outil partagé.

Notre guide sur le [déploiement d’un logiciel GRC](/guides/deployer-logiciel-grc-etapes) détaille la démarche outillée."""),
        ],
        faq=[
            ('Que signifie GRC ?', 'Gouvernance, risques et conformité : l’ensemble des dispositifs qui permettent de piloter les risques et le respect des règles.'),
            ('La GRC intégrée supprime-t-elle les trois lignes ?', 'Non : elle partage les référentiels et les outils, mais chaque fonction garde son rôle et l’audit son indépendance.'),
            ('Par où commencer une démarche GRC intégrée ?', 'Par des échelles de cotation et une taxonomie des risques communes à toutes les fonctions.'),
        ],
        retenir='Partagez processus, taxonomie, échelles, incidents et plans d’action entre les fonctions, consolidez le reporting et conservez les rôles des trois lignes.',
        liens=['trois-lignes-de-maitrise-modele-iia', 'cartographie-des-assurances-assurance-map', 'deployer-logiciel-grc-etapes'],
        page_produit=('Comparer les logiciels GRC', '/guides/logiciel-grc-comparatif-criteres'),
    ),
    dict(
        slug='digitaliser-controle-interne-etapes',
        theme='pilotage',
        titre='Digitaliser le contrôle interne en 6 étapes',
        h1='Digitaliser le contrôle interne : une démarche en six étapes',
        description='Passer d’un contrôle interne sur papier et tableurs à un dispositif numérique : diagnostic, référentiel, outil, automatisation, accompagnement.',
        intro='Fiches de contrôle papier, tableurs envoyés par courriel, relances manuelles : beaucoup de dispositifs de contrôle interne fonctionnent encore ainsi. La digitalisation fait gagner du temps, fiabilise les preuves et permet de piloter en temps réel, à condition de ne pas commencer par l’outil.',
        sections=[
            ('Les six étapes', """1. **Diagnostiquer** : contrôles existants, supports, temps passé, problèmes rencontrés.
2. **Nettoyer le référentiel** : supprimer les contrôles inutiles ou redondants, identifier les [contrôles clés](/guides/controle-cle-identifier) avant de les numériser.
3. **Prioriser** : commencer par un processus à fort enjeu et bien maîtrisé.
4. **Choisir l’outil** : selon les besoins réels ([critères de choix](/guides/logiciel-grc-comparatif-criteres)) et le mode d’hébergement.
5. **Automatiser** ce qui peut l’être : contrôles sur données, relances, collecte des preuves.
6. **Accompagner** : former, désigner des relais, mesurer l’usage."""),
            ('Ce que la digitalisation apporte', """| Avant | Après |
| Fiches papier ou tableurs dispersés | Campagnes de contrôle planifiées et tracées |
| Preuves dans les messageries | Preuves jointes au contrôle |
| Relances manuelles | Relances et escalades automatiques |
| Consolidation laborieuse | Tableau de bord en temps réel |
| Tests sur échantillon | Tests sur données complètes quand c’est possible |"""),
            ('Les pièges', """Numériser un mauvais référentiel ne fait qu’automatiser la confusion. Autre piège : un projet piloté par la seule informatique, sans les opérationnels. Voir aussi les raisons de [remplacer Excel](/guides/remplacer-excel-controle-interne) et la [démarche de déploiement](/guides/deployer-logiciel-grc-etapes)."""),
            ('Mesurer le résultat', """Taux de contrôles réalisés à temps, délai de remontée des anomalies, temps de consolidation du reporting, nombre de contrôles automatisés. Comparez avant et après sur le processus pilote pour convaincre et étendre."""),
        ],
        faq=[
            ('Par où commencer la digitalisation du contrôle interne ?', 'Par un diagnostic et le nettoyage du référentiel de contrôles, avant de choisir un outil.'),
            ('Tous les contrôles peuvent-ils être automatisés ?', 'Non : les contrôles sur données et les relances s’automatisent bien ; les contrôles de jugement restent manuels mais peuvent être tracés.'),
            ('Combien de temps dure un projet de digitalisation ?', 'Un premier processus peut être opérationnel en quelques semaines ; l’extension à toute l’organisation prend souvent plusieurs mois.'),
        ],
        retenir='Diagnostiquez, nettoyez le référentiel, commencez par un processus pilote, automatisez ce qui s’y prête et accompagnez les utilisateurs avant d’étendre.',
        liens=['remplacer-excel-controle-interne', 'controle-automatique-vs-manuel', 'deployer-logiciel-grc-etapes'],
        page_produit=('Logiciel de contrôle interne', '/guides/logiciel-controle-interne'),
    ),
    dict(
        slug='intelligence-artificielle-audit-interne',
        theme='pilotage',
        titre='Intelligence artificielle et audit interne',
        h1='L’intelligence artificielle dans l’audit interne : usages, limites et risques',
        description='L’IA en audit interne : préparation, analyse de documents et de données, rédaction ; limites, confidentialité, vérification et audit de l’IA.',
        intro='Les outils d’intelligence artificielle générative transforment le travail de l’auditeur : ils résument des documents, proposent des programmes de travail, aident à rédiger. Ils ne remplacent pas le jugement professionnel, et leur usage doit être encadré.',
        sections=[
            ('Les usages utiles', """| Étape | Usage de l’IA |
| Préparation | Synthèse de la documentation, liste des risques types d’un processus |
| Programme de travail | Proposition de tests à adapter |
| Terrain | Lecture de contrats, extraction d’informations, analyse de grands volumes |
| Analyse de données | Aide à l’écriture de requêtes, détection d’anomalies |
| Rédaction | Reformulation des constats, synthèse du rapport |"""),
            ('Les limites', """- l’IA peut produire des informations **fausses mais plausibles** : tout ce qui est utilisé doit être vérifié par l’auditeur ;
- elle ne connaît pas le contexte de l’organisation ;
- elle ne porte pas de jugement professionnel ni de responsabilité ;
- les références réglementaires qu’elle cite doivent être contrôlées dans les textes."""),
            ('Confidentialité', """Ne soumettez pas de données confidentielles ou personnelles à un outil public dont les conditions ne garantissent pas leur protection. Privilégiez des outils validés par l’organisation, intégrés à l’environnement d’audit, et documentez dans le dossier ce qui a été produit avec l’aide de l’IA."""),
            ('Auditer l’IA de l’entreprise', """L’IA est aussi un nouveau sujet d’audit : inventaire des usages, gouvernance, qualité des données, biais, sécurité, conformité aux réglementations émergentes. Intégrez-la à l’[univers d’audit](/guides/univers-d-audit-construire) et aux [risques émergents](/guides/risques-emergents-identifier)."""),
        ],
        faq=[
            ('L’IA peut-elle remplacer l’auditeur interne ?', 'Non : elle accélère certaines tâches, mais le jugement, la vérification et la responsabilité restent humains.'),
            ('Peut-on utiliser l’IA pour rédiger un rapport d’audit ?', 'Pour aider à formuler et synthétiser, oui ; les constats et conclusions doivent être vérifiés et assumés par l’auditeur.'),
            ('Faut-il auditer l’usage de l’IA dans l’entreprise ?', 'Oui : gouvernance, données, sécurité, biais et conformité en font un sujet d’audit à part entière.'),
        ],
        retenir='Utilisez l’IA pour préparer, analyser et rédiger plus vite, vérifiez tout ce qu’elle produit, protégez les données confidentielles et inscrivez l’IA de l’entreprise dans l’univers d’audit.',
        liens=['analyse-de-donnees-audit-tests', 'audit-continu-surveillance-continue', 'univers-d-audit-construire'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='benford-loi-detection-fraude',
        theme='pilotage',
        titre='Loi de Benford : détecter des anomalies dans les données',
        h1='La loi de Benford appliquée à l’audit et à la détection de fraude',
        description='Comprendre et appliquer la loi de Benford : distribution des premiers chiffres, données adaptées, interprétation des écarts, limites et exemples en audit.',
        intro='Dans de nombreux ensembles de données naturelles, le chiffre 1 apparaît en premier position bien plus souvent que le 9. Cette régularité, connue sous le nom de loi de Benford, permet aux auditeurs de repérer des montants anormaux — saisis à la main, inventés ou manipulés.',
        sections=[
            ('La distribution attendue', """| Premier chiffre | Fréquence attendue |
| 1 | 30,1 % |
| 2 | 17,6 % |
| 3 | 12,5 % |
| 4 | 9,7 % |
| 5 | 7,9 % |
| 6 | 6,7 % |
| 7 | 5,8 % |
| 8 | 5,1 % |
| 9 | 4,6 % |

Ces fréquences correspondent à log₁₀(1 + 1/d) pour le chiffre d."""),
            ('Quand l’appliquer', """La loi s’applique à des données **nombreuses** (au moins quelques centaines de valeurs), couvrant plusieurs ordres de grandeur, issues de processus naturels : factures fournisseurs, écritures comptables, notes de frais, ventes. Elle ne s’applique pas aux numéros attribués (factures, téléphones), aux prix fixés ou aux montants plafonnés."""),
            ('Interpréter les écarts', """Un excès de 4 ou de 9 peut révéler des montants juste sous un seuil d’autorisation (par exemple 4 900 pour un plafond de 5 000) ; un excès de certains doublets de chiffres signale des montants inventés. L’écart n’est **pas une preuve** : il désigne une population à examiner. Analysez les transactions concernées, par saisisseur, fournisseur ou période."""),
            ('Dans la pratique de l’audit', """Le test de Benford s’intègre à une batterie de tests sur données ([tests sur le journal](/guides/data-analytics-tests-journal), doublons, fractionnements). Il est particulièrement utile en début de mission pour orienter l’échantillon et dans l’[audit continu](/guides/audit-continu-surveillance-continue)."""),
        ],
        faq=[
            ('Qu’est-ce que la loi de Benford ?', 'Une régularité selon laquelle, dans beaucoup de données naturelles, le premier chiffre est 1 dans environ 30 % des cas et 9 dans moins de 5 %.'),
            ('La loi de Benford prouve-t-elle une fraude ?', 'Non : un écart signale des données à examiner, pas une fraude avérée.'),
            ('Sur quelles données l’appliquer ?', 'Sur des montants nombreux et naturels, couvrant plusieurs ordres de grandeur, comme les factures ou les écritures comptables.'),
        ],
        retenir='Appliquez Benford à des montants nombreux et naturels, interprétez les écarts comme des pistes d’investigation et combinez-le avec les autres tests sur données.',
        liens=['data-analytics-tests-journal', 'analyse-de-donnees-audit-tests', 'triangle-de-la-fraude-cressey'],
        page_produit=_DATA,
    ),
    dict(
        slug='data-analytics-tests-journal',
        theme='pilotage',
        titre='Tests sur le journal comptable : les analyses essentielles',
        h1='Analyser le journal des écritures : les tests essentiels pour l’auditeur',
        description='Les tests d’analyse de données sur le journal comptable : complétude, écritures manuelles, week-ends, montants ronds, utilisateurs, comptes inhabituels, après clôture.',
        intro='Le journal des écritures comptables contient toute l’histoire financière de l’entreprise. L’analyser dans son intégralité permet de repérer les écritures inhabituelles qui peuvent masquer une erreur ou une manipulation, bien mieux qu’un échantillon au hasard.',
        sections=[
            ('Vérifier d’abord la complétude', """Avant tout test, rapprochez le journal extrait de la balance (totaux débit et crédit, soldes par compte). Un écart signifie que l’extraction est incomplète ; les tests seraient alors faussés."""),
            ('Les tests essentiels', """| Test | Ce qu’il révèle |
| Écritures manuelles sur comptes sensibles | Contournement des traitements automatiques |
| Écritures le week-end ou les jours fériés | Saisies inhabituelles |
| Écritures après la date de clôture sur la période close | Ajustements de dernière minute |
| Montants ronds ou répétitifs | Estimations ou montants inventés |
| Utilisateurs inhabituels | Saisie par des personnes non habilitées ou des comptes génériques |
| Combinaisons de comptes rares | Écritures sans logique économique |
| Libellés vides ou vagues | Manque de justification |
| Écritures juste sous les seuils | Contournement des validations |"""),
            ('Exploiter les résultats', """Chaque test produit une liste d’écritures. Croisez les tests (une écriture manuelle, le week-end, d’un montant rond, sur un compte rare cumule les signaux), puis examinez les justificatifs des écritures les plus atypiques. Le [contrôle des écritures manuelles](/guides/controle-des-ecritures-manuelles-comptables) et la [loi de Benford](/guides/benford-loi-detection-fraude) complètent l’analyse."""),
            ('Rendre l’analyse récurrente', """Scriptés une première fois, ces tests peuvent être rejoués chaque mois ou chaque trimestre ; c’est le principe de l’[audit continu](/guides/audit-continu-surveillance-continue). Documentez les paramètres (période, seuils, comptes) pour que les résultats soient reproductibles."""),
        ],
        faq=[
            ('Pourquoi analyser tout le journal plutôt qu’un échantillon ?', 'Parce que les écritures atypiques sont rares : seule une analyse exhaustive permet de les repérer de façon fiable.'),
            ('Quels outils pour analyser un journal comptable ?', 'Un logiciel d’analyse de données d’audit, ou des outils comme les tableurs pour de petits volumes, à condition de documenter les étapes.'),
            ('Quelle est la première étape ?', 'Vérifier la complétude de l’extraction en la rapprochant de la balance.'),
        ],
        retenir='Vérifiez la complétude, appliquez une batterie de tests sur l’ensemble du journal, croisez les signaux, examinez les écritures les plus atypiques et rejouez les tests périodiquement.',
        liens=['controle-des-ecritures-manuelles-comptables', 'benford-loi-detection-fraude', 'analyse-de-donnees-audit-tests'],
        page_produit=_DATA,
    ),
]
