"""Guides — lot 2 : audit interne (10 articles)."""

ARTICLES = [
    dict(
        slug='charte-audit-interne-modele',
        theme='audit-interne',
        titre='Charte d’audit interne : contenu et modèle de plan',
        h1='Charte d’audit interne : ce qu’elle doit contenir',
        description='Le contenu d’une charte d’audit interne : mission, indépendance, rattachement, accès, responsabilités, normes, et qui doit l’approuver.',
        intro='La charte d’audit interne est le document fondateur de la fonction : elle dit pourquoi l’audit existe, à qui il rend compte, ce qu’il peut voir et ce qu’il ne fait pas. Sans charte approuvée, l’auditeur dépend du bon vouloir de chacun pour obtenir l’information.',
        sections=[
            ('Pourquoi une charte', """Les Normes mondiales d’audit interne de l’IIA, entrées en vigueur en janvier 2025, demandent que le mandat et la charte de l’audit interne soient formalisés et approuvés par l’organe de gouvernance. La charte protège l’indépendance de l’auditeur et évite les malentendus avec les directions auditées."""),
            ('Le plan type', """1. **Mission et objectifs** : ce que l’audit interne apporte (assurance, conseil) et sur quel périmètre.
2. **Normes de référence** : les Normes mondiales d’audit interne, le code d’éthique.
3. **Indépendance et objectivité** : rattachement hiérarchique au directeur général, rattachement fonctionnel au [comité d’audit](/guides/comite-d-audit-role-missions).
4. **Droits d’accès** : accès libre et sans restriction aux documents, systèmes, personnes et biens nécessaires.
5. **Responsabilités** : du responsable de l’audit, des auditeurs, des directions auditées.
6. **Planification et rapport** : [plan annuel fondé sur les risques](/guides/plan-audit-fonde-sur-les-risques), rapports, suivi des recommandations.
7. **Qualité** : programme d’assurance qualité, [évaluation externe](/guides/evaluation-externe-qualite-audit-interne).
8. **Missions de conseil** : conditions dans lesquelles l’audit peut en mener.
9. **Approbation et révision** : qui approuve, à quelle fréquence on la révise."""),
            ('Les clauses à soigner', """- **L’accès sans restriction** : sans elle, une direction peut refuser une pièce. Écrivez-la clairement.
- **Les limites** : l’auditeur ne prend pas de décision opérationnelle et ne met pas en œuvre les contrôles qu’il audite.
- **L’escalade** : que fait l’audit si une recommandation importante n’est pas mise en œuvre ? Le dire évite les blocages."""),
            ('Approbation et révision', """La charte est approuvée par l’organe de gouvernance (conseil d’administration ou comité d’audit), après avis de la direction générale. Revue au moins tous les deux à trois ans, ou à chaque changement important d’organisation. Diffusez-la aux directions : elle fixe les règles du jeu avant la première mission."""),
        ],
        faq=[
            ('Qui approuve la charte d’audit interne ?', 'L’organe de gouvernance, en général le conseil d’administration ou son comité d’audit, après avis de la direction générale.'),
            ('Que doit garantir la charte ?', 'L’indépendance de la fonction, son rattachement, l’accès sans restriction à l’information, ses responsabilités et les normes appliquées.'),
            ('À quelle fréquence réviser la charte ?', 'Régulièrement, tous les deux à trois ans, et à chaque changement important d’organisation ou de normes.'),
        ],
        retenir='La charte fixe le mandat, l’indépendance et les droits d’accès de l’audit interne ; faites-la approuver par le comité d’audit et diffusez-la avant les premières missions.',
        liens=['plan-audit-fonde-sur-les-risques', 'comite-d-audit-role-missions', 'evaluation-externe-qualite-audit-interne'],
        page_produit=('La fonction d’audit dans Egalyx', '/logiciel-audit-interne-ia'),
    ),
    dict(
        slug='plan-audit-fonde-sur-les-risques',
        theme='audit-interne',
        titre='Plan d’audit fondé sur les risques : méthode',
        h1='Construire un plan d’audit annuel fondé sur les risques',
        description='Méthode pour bâtir un plan d’audit fondé sur les risques : univers d’audit, notation, cycle, capacité, validation par le comité d’audit.',
        intro='Un plan d’audit qui reconduit chaque année les mêmes missions passe à côté des vrais risques. Le plan fondé sur les risques part de la cartographie de l’organisation pour décider où l’audit apporte le plus de valeur, avec les ressources disponibles.',
        sections=[
            ('Étape 1 : l’univers d’audit', """Listez toutes les **entités auditables** : processus, filiales, agences, systèmes, projets. Chaque entité doit avoir un responsable identifié. L’univers d’audit est le point de départ ; il se met à jour chaque année."""),
            ('Étape 2 : noter chaque entité', """Pour chaque entité, combinez plusieurs critères, par exemple notés de 1 à 5 :

| Critère | Ce qu’il mesure |
| Risque inhérent | Issu de la cartographie des risques |
| Enjeu financier | Volumes, montants traités |
| Changements récents | Nouveau système, réorganisation, nouvelle activité |
| Qualité du contrôle | Résultats des tests, incidents récents |
| Date du dernier audit | Plus c’est ancien, plus la note monte |
| Attentes réglementaires | Missions obligatoires ou demandées |

La note globale classe les entités ; les plus risquées sont auditées en priorité."""),
            ('Étape 3 : cycle et capacité', """Définissez une fréquence selon la note : chaque année pour les entités à risque élevé, tous les deux ou trois ans pour les moyennes, au-delà pour les faibles. Puis confrontez au **nombre de jours-auditeurs** disponibles, en gardant une réserve (souvent 10 à 20 %) pour les demandes imprévues et les enquêtes."""),
            ('Étape 4 : validation et suivi', """Le plan est présenté à la direction générale puis approuvé par le [comité d’audit](/guides/comite-d-audit-role-missions). Il doit rester **souple** : un nouveau risque majeur justifie de modifier le plan en cours d’année, en le justifiant au comité. Suivez le taux de réalisation et expliquez chaque écart."""),
            ('Les erreurs à éviter', """- Remplir le plan avec des missions faciles plutôt qu’avec les sujets risqués.
- Oublier les sujets transverses : informatique, [fraude](/guides/triangle-de-la-fraude-cressey), conformité.
- Ne pas laisser de marge pour l’imprévu.
- Ne pas expliquer au comité ce qui **n’est pas** couvert, et pourquoi."""),
        ],
        faq=[
            ('Qu’est-ce que l’univers d’audit ?', 'La liste de toutes les entités auditables de l’organisation : processus, filiales, agences, systèmes et projets, chacun avec un responsable.'),
            ('Quels critères pour noter les risques dans un plan d’audit ?', 'Le risque inhérent, l’enjeu financier, les changements récents, la qualité du contrôle, l’ancienneté du dernier audit et les attentes réglementaires.'),
            ('Qui valide le plan d’audit ?', 'Le comité d’audit, après présentation à la direction générale.'),
        ],
        retenir='Partez de l’univers d’audit et de la cartographie, notez chaque entité, ajustez à la capacité réelle avec une réserve, et faites valider le plan par le comité d’audit.',
        liens=['charte-audit-interne-modele', 'lettre-de-mission-audit-interne', 'registre-des-risques-modele'],
        page_produit=('Programme d’audit dans Egalyx', '/logiciel-audit-interne-ia'),
    ),
    dict(
        slug='lettre-de-mission-audit-interne',
        theme='audit-interne',
        titre='Lettre de mission d’audit interne : les rubriques',
        h1='Lettre de mission d’audit interne : rubriques et bonnes pratiques',
        description='Rubriques d’une lettre de mission d’audit interne : objectifs, périmètre, calendrier, équipe, interlocuteurs et documents attendus.',
        intro='La lettre de mission ouvre officiellement une mission d’audit. Elle annonce à la direction auditée ce qui va être examiné, quand, par qui et ce qu’on attend d’elle. Bien rédigée, elle évite la plupart des tensions qui apparaissent en cours de mission.',
        sections=[
            ('À quoi sert la lettre de mission', """Elle formalise le mandat donné par la direction générale (ou le comité) pour une mission précise. Elle informe l’audité, fixe le périmètre et ouvre les accès prévus par la [charte d’audit](/guides/charte-audit-interne-modele). Elle est signée par le responsable de l’audit ou le directeur général et adressée au responsable de l’entité auditée."""),
            ('Les rubriques', """1. **Objet et origine** : pourquoi cette mission (plan annuel, demande de la direction, incident).
2. **Objectifs** : ce que l’audit doit évaluer (efficacité des contrôles, conformité, fiabilité de l’information).
3. **Périmètre** : processus, sites, période couverte ; et ce qui est **exclu**.
4. **Calendrier** : réunion d’ouverture, travail sur le terrain, restitution, rapport.
5. **Équipe** : chef de mission, auditeurs, experts éventuels.
6. **Interlocuteurs** : la personne référente côté audité.
7. **Documents et accès demandés** : liste préalable (procédures, organigramme, extractions).
8. **Déroulement** : restitution, procédure contradictoire, rapport, [suivi des recommandations](/guides/suivi-des-recommandations-audit)."""),
            ('Les bonnes pratiques', """- Envoyez-la **deux à trois semaines** avant le début : l’audité peut préparer les documents.
- Restez précis sur le périmètre : « le processus achats » est vague, « les achats hors stocks de la direction technique du 1er janvier au 30 septembre » ne l’est pas.
- Joignez la liste des documents attendus et les extractions de données : l’[analyse de données](/guides/analyse-de-donnees-audit-tests) commence avant le terrain.
- Annoncez la réunion d’ouverture : c’est là que l’on règle les questions pratiques."""),
            ('Après la lettre : la réunion d’ouverture', """Elle présente l’équipe, les objectifs, le calendrier et les règles de fonctionnement. C’est aussi le moment de recueillir les préoccupations de l’audité : il connaît souvent ses points faibles et peut orienter utilement les travaux."""),
        ],
        faq=[
            ('Qui signe la lettre de mission d’audit ?', 'Le responsable de l’audit interne ou le directeur général, selon l’organisation, à l’attention du responsable de l’entité auditée.'),
            ('Combien de temps avant la mission envoyer la lettre ?', 'En général deux à trois semaines avant le début des travaux, pour laisser à l’audité le temps de préparer les documents.'),
            ('Faut-il préciser ce qui est exclu du périmètre ?', 'Oui : préciser les exclusions évite les malentendus sur ce que le rapport couvre.'),
        ],
        retenir='Une lettre de mission précise sur les objectifs, le périmètre, le calendrier et les documents attendus, envoyée à l’avance, fait gagner du temps à tout le monde.',
        liens=['charte-audit-interne-modele', 'plan-audit-fonde-sur-les-risques', 'entretien-audit-techniques'],
        page_produit=('Lettres de mission dans Egalyx', '/logiciel-audit-interne-ia'),
    ),
    dict(
        slug='feuille-de-travail-audit',
        theme='audit-interne',
        titre='Feuille de travail d’audit : structure et exemples',
        h1='La feuille de travail d’audit : structure, preuves et revue',
        description='Comment structurer une feuille de travail d’audit : objectif, source, travaux, résultats, conclusion, références croisées et revue par le chef de mission.',
        intro='La feuille de travail, ou papier de travail, est la mémoire de l’audit. Elle prouve ce qui a été fait, sur quelles données, et comment l’auditeur est arrivé à sa conclusion. Un rapport n’est solide que si chaque constat renvoie à une feuille de travail claire.',
        sections=[
            ('Le principe : un tiers doit pouvoir refaire le travail', """La règle d’or : un auditeur expérimenté qui n’a pas participé à la mission doit comprendre, à la seule lecture de la feuille, ce qui a été testé, comment, et pourquoi la conclusion est celle-ci."""),
            ('La structure type', """| Rubrique | Contenu |
| En-tête | Mission, référence, auteur, date, réviseur |
| Objectif | Ce que le test doit établir |
| Source et population | D’où viennent les données, combien d’éléments, quelle période |
| Travaux réalisés | Les étapes, la méthode d’échantillonnage |
| Résultats | Élément par élément, avec les exceptions |
| Conclusion | Ce que l’auditeur en déduit |
| Références croisées | Vers les preuves, les autres feuilles, le constat |"""),
            ('Les preuves', """Les preuves doivent être **suffisantes, fiables et pertinentes**. Préférez une preuve obtenue directement (extraction faite par l’auditeur, observation, réexécution) à une simple déclaration. Conservez les copies ou les références exactes des documents examinés."""),
            ('Les références croisées', """Chaque constat du rapport renvoie à une ou plusieurs feuilles ; chaque feuille renvoie aux preuves. Ce maillage permet au chef de mission de vérifier rapidement que tout ce qui est écrit dans le rapport est étayé. Voir aussi [la rédaction du constat](/guides/rediger-un-constat-d-audit)."""),
            ('La revue par le chef de mission', """Chaque feuille est revue et signée par un auditeur plus expérimenté. La revue vérifie que l’objectif est atteint, que les travaux suffisent, que la conclusion découle des résultats. Les remarques de revue et leurs réponses sont conservées. C’est un élément central du programme qualité vérifié lors de l’[évaluation externe](/guides/evaluation-externe-qualite-audit-interne)."""),
        ],
        faq=[
            ('Qu’est-ce qu’une feuille de travail en audit ?', 'C’est le document qui décrit un test : son objectif, les données utilisées, les travaux réalisés, les résultats et la conclusion, avec les références aux preuves.'),
            ('Combien de temps conserver les papiers de travail ?', 'Selon la politique de l’organisation et les obligations légales ; plusieurs années en général, pour permettre le suivi et les contrôles qualité.'),
            ('Qui revoit les feuilles de travail ?', 'Le chef de mission ou un auditeur plus expérimenté, qui signe la revue et conserve ses remarques.'),
        ],
        retenir='Une feuille de travail doit permettre à un tiers de refaire le raisonnement : source, méthode, résultats, conclusion, preuves et revue.',
        liens=['rediger-un-constat-d-audit', 'tester-efficacite-controle-cle', 'echantillonnage-statistique-audit'],
        page_produit=('Feuilles de travail dans Egalyx', '/logiciel-audit-interne-ia'),
    ),
    dict(
        slug='rediger-un-constat-d-audit',
        theme='audit-interne',
        titre='Rédiger un constat d’audit : la méthode des 5 C',
        h1='Rédiger un constat d’audit convaincant : la méthode des « 5 C »',
        description='Structurer un constat d’audit : condition, critère, cause, conséquence, recommandation (5 C), avec un exemple rédigé et les erreurs à éviter.',
        intro='Un constat d’audit doit convaincre la direction d’agir. Pour cela, il doit dire ce qui a été vu, ce qui aurait dû être, pourquoi l’écart existe, ce qu’il risque de coûter et ce qu’il faut faire. C’est la structure dite des « 5 C ».',
        sections=[
            ('Les cinq éléments', """1. **Condition (constat)** : ce que l’auditeur a observé, factuellement, avec chiffres.
2. **Critère** : la règle, la procédure ou la bonne pratique de référence.
3. **Cause** : la raison de l’écart (procédure absente, outil inadapté, formation, charge).
4. **Conséquence** : le risque ou l’impact, chiffré si possible.
5. **Correction (recommandation)** : l’action proposée, qui traite la cause."""),
            ('Un exemple rédigé', """> Exemple : Sur 40 paiements fournisseurs testés au deuxième trimestre, 6 (15 %) ont été émis sans bon de réception (condition). La procédure achats impose un rapprochement commande, réception et facture avant tout paiement (critère). Le logiciel n’oblige pas à saisir la réception et la comptabilité fournisseurs n’a pas accès au module de stock (cause). L’organisation s’expose à payer des biens non livrés ; les 6 paiements représentent 18,4 millions (conséquence). Rendre la réception obligatoire dans le logiciel avant toute mise en paiement, et donner un accès en lecture au module de stock à la comptabilité (recommandation)."""),
            ('Les erreurs fréquentes', """- Rester vague : « certains contrôles ne sont pas toujours faits ». Donnez le nombre et la proportion.
- Confondre cause et condition : « le contrôle n’est pas fait » n’est pas une cause.
- Une recommandation qui ne traite pas la cause : « respecter la procédure » ne change rien si la procédure est inapplicable.
- Des adjectifs à la place des faits : « graves », « inacceptables ». Laissez les chiffres parler."""),
            ('Hiérarchiser et faire valider', """Notez chaque constat (par exemple élevé, moyen, faible) selon l’impact et la probabilité, à la manière du [classement des déficiences](/guides/deficience-controle-interne-classement). Avant le rapport final, soumettez les constats à l’audité (procédure contradictoire) : il valide les faits et propose son plan d’action, responsable et date à l’appui, que vous suivrez ensuite ([suivi des recommandations](/guides/suivi-des-recommandations-audit))."""),
        ],
        faq=[
            ('Que signifient les 5 C d’un constat d’audit ?', 'Condition, critère, cause, conséquence et correction (recommandation) : ce qui est observé, ce qui aurait dû être, pourquoi, l’impact, et l’action proposée.'),
            ('Pourquoi identifier la cause ?', 'Parce qu’une recommandation qui ne traite pas la cause ne fera pas disparaître le problème.'),
            ('Faut-il chiffrer la conséquence ?', 'Autant que possible : un impact chiffré convainc davantage et aide à hiérarchiser les constats.'),
        ],
        retenir='Condition, critère, cause, conséquence, correction : un constat chiffré dont la recommandation traite la cause a toutes les chances d’être mis en œuvre.',
        liens=['feuille-de-travail-audit', 'suivi-des-recommandations-audit', 'deficience-controle-interne-classement'],
        page_produit=('Constats et rapports dans Egalyx', '/logiciel-audit-interne-ia'),
    ),
    dict(
        slug='suivi-des-recommandations-audit',
        theme='audit-interne',
        titre='Suivi des recommandations d’audit : organisation',
        h1='Organiser le suivi des recommandations d’audit jusqu’à leur clôture',
        description='Organiser le suivi des recommandations d’audit : plan d’action, preuves de mise en œuvre, relances, retards, indicateurs et reporting au comité.',
        intro='Une recommandation non mise en œuvre est un risque connu et accepté par défaut. Le suivi des recommandations transforme le rapport d’audit en améliorations réelles. Il repose sur des engagements précis, des preuves et un reporting régulier.',
        sections=[
            ('Partir d’engagements précis', """Pour chaque recommandation, l’audité s’engage sur : l’action concrète, le **responsable** (une personne), la **date** de mise en œuvre et la preuve qui démontrera que c’est fait. Sans ces quatre éléments, le suivi devient une discussion sans fin."""),
            ('Les statuts utiles', """| Statut | Signification |
| À faire | Action non commencée |
| En cours | Démarrée, dans les délais |
| En retard | Date dépassée sans clôture |
| Réalisée, à vérifier | L’audité déclare avoir fini |
| Clôturée | L’audit a vérifié la preuve |
| Risque accepté | La direction renonce, par écrit, et assume le risque |

Le statut « réalisée » déclaré par l’audité ne suffit pas : c’est la **vérification de la preuve** qui clôture."""),
            ('Vérifier la mise en œuvre', """Selon l’importance de la recommandation : examen de la preuve fournie (procédure diffusée, paramétrage modifié), ou nouveau test du contrôle sur quelques occurrences. Pour les recommandations majeures, un test d’efficacité complet est recommandé ([tester un contrôle](/guides/tester-efficacite-controle-cle))."""),
            ('Relances et escalade', """Automatisez les relances avant et après l’échéance. Un report de date se demande et se justifie ; il n’est pas accordé tacitement. Au-delà d’un délai (par exemple trois mois de retard sur une recommandation élevée), l’escalade vers la direction générale puis le [comité d’audit](/guides/comite-d-audit-role-missions) doit être prévue par la [charte](/guides/charte-audit-interne-modele)."""),
            ('Les indicateurs à présenter', """- taux de recommandations clôturées dans les délais ;
- nombre de recommandations en retard, par niveau et par direction ;
- ancienneté moyenne des recommandations ouvertes ;
- liste des risques acceptés par la direction.

Ces indicateurs trouvent naturellement leur place dans le [tableau de bord présenté au comité](/guides/tableau-de-bord-risques-comite)."""),
        ],
        faq=[
            ('Qui clôture une recommandation d’audit ?', 'L’audit interne, après avoir vérifié la preuve de mise en œuvre ; la déclaration de l’audité ne suffit pas.'),
            ('Que faire si la direction refuse une recommandation ?', 'Formaliser l’acceptation du risque par écrit et en informer le comité d’audit si le risque est important.'),
            ('Quels indicateurs suivre ?', 'Le taux de clôture dans les délais, le nombre et l’ancienneté des retards par direction, et les risques acceptés.'),
        ],
        retenir='Un responsable, une date, une preuve : la recommandation n’est clôturée que lorsque l’audit a vérifié la preuve, et les retards remontent au comité.',
        liens=['rediger-un-constat-d-audit', 'comite-d-audit-role-missions', 'tableau-de-bord-risques-comite'],
        page_produit=('Plans d’action dans Egalyx', '/plan-action-correctif-logiciel'),
    ),
    dict(
        slug='comite-d-audit-role-missions',
        theme='audit-interne',
        titre='Comité d’audit : rôle, missions et ordre du jour',
        h1='Le comité d’audit : rôle, composition et ordre du jour type',
        description='Rôle et missions du comité d’audit, composition, relation avec l’audit interne et les commissaires aux comptes, ordre du jour type d’une séance.',
        intro='Le comité d’audit est l’émanation du conseil d’administration chargée de surveiller l’information financière, le contrôle interne, la gestion des risques et l’audit. Il garantit l’indépendance de l’audit interne et lui donne du poids. Voici ce qu’on attend de lui et comment préparer ses séances.',
        sections=[
            ('Ses missions', """- suivre le processus d’élaboration de l’information financière ;
- surveiller l’efficacité du contrôle interne et de la gestion des risques ;
- approuver la [charte](/guides/charte-audit-interne-modele) et le [plan d’audit](/guides/plan-audit-fonde-sur-les-risques), suivre leur réalisation ;
- examiner les principaux constats et le [suivi des recommandations](/guides/suivi-des-recommandations-audit) ;
- suivre la mission des commissaires aux comptes et leur indépendance ;
- recevoir directement le responsable de l’audit interne, y compris hors présence de la direction."""),
            ('Composition', """Il est composé d’administrateurs, de préférence **indépendants**, dont au moins un avec une compétence financière ou comptable. Dans les banques et établissements financiers, la réglementation prudentielle impose souvent un comité d’audit et en précise la composition ; vérifiez les textes de votre régulateur."""),
            ('Un ordre du jour type', """| Point | Contenu |
| Information financière | Comptes, principales estimations, avis des commissaires aux comptes |
| Contrôle interne et risques | Évolution de la cartographie, incidents majeurs, déficiences significatives |
| Audit interne | Avancement du plan, missions terminées, recommandations en retard |
| Conformité | Sujets réglementaires, contrôles des autorités |
| Huis clos | Échange avec l’audit interne et les commissaires sans la direction |"""),
            ('Préparer un dossier utile', """Le comité dispose de peu de temps. Le dossier doit aller à l’essentiel : une synthèse d’une page, les sujets qui demandent une décision, des [indicateurs lisibles](/guides/tableau-de-bord-risques-comite). Les détails sont en annexe. Envoyez-le une semaine avant la séance, pas la veille."""),
        ],
        faq=[
            ('Quel est le rôle du comité d’audit ?', 'Surveiller l’information financière, le contrôle interne, la gestion des risques et l’audit interne et externe, pour le compte du conseil d’administration.'),
            ('Pourquoi l’audit interne rapporte-t-il au comité d’audit ?', 'Pour garantir son indépendance vis-à-vis de la direction qu’il audite : c’est le rattachement fonctionnel prévu par les normes.'),
            ('Qu’est-ce que le huis clos du comité d’audit ?', 'Un temps d’échange entre le comité, l’audit interne et les commissaires aux comptes hors présence de la direction.'),
        ],
        retenir='Le comité d’audit garantit l’indépendance de l’audit interne et surveille le contrôle interne : donnez-lui des dossiers courts, des décisions claires et un huis clos à chaque séance.',
        liens=['charte-audit-interne-modele', 'tableau-de-bord-risques-comite', 'rapport-annuel-controle-interne'],
        page_produit=('Rapport au comité dans Egalyx', '/gouvernance-entreprise-logiciel'),
    ),
    dict(
        slug='evaluation-externe-qualite-audit-interne',
        theme='audit-interne',
        titre='Évaluation externe de la qualité de l’audit interne',
        h1='Évaluation externe de la qualité de l’audit interne : se préparer',
        description='Ce qu’est l’évaluation externe de la qualité de l’audit interne, sa fréquence, son déroulement et comment s’y préparer avec une auto-évaluation.',
        intro='Les normes de l’audit interne demandent qu’une évaluation externe de la qualité soit réalisée au moins tous les cinq ans par un évaluateur indépendant et qualifié. Bien préparée, elle valorise la fonction ; improvisée, elle met en évidence des lacunes faciles à éviter.',
        sections=[
            ('Ce que prévoient les normes', """Les Normes mondiales d’audit interne (IIA, 2024) imposent un programme d’assurance et d’amélioration de la qualité comprenant des **évaluations internes** (suivi continu et auto-évaluations périodiques) et une **évaluation externe au moins tous les cinq ans**. Les résultats sont communiqués à la direction et au [comité d’audit](/guides/comite-d-audit-role-missions)."""),
            ('Deux formes possibles', """- **Évaluation externe complète** : menée entièrement par une équipe externe indépendante.
- **Auto-évaluation avec validation indépendante** : la fonction réalise son auto-évaluation, puis un évaluateur externe la valide.

La seconde est plus économique et adaptée aux petites équipes ; la première apporte un regard plus approfondi."""),
            ('Ce que l’évaluateur examine', """| Domaine | Exemples de points vérifiés |
| Mandat et gouvernance | Charte approuvée, rattachement, indépendance |
| Planification | Plan fondé sur les risques, validation par le comité |
| Exécution des missions | Feuilles de travail, preuves, revue, rapports |
| Suivi | Suivi des recommandations, reporting |
| Ressources | Compétences, formation, outils |
| Qualité | Programme qualité, indicateurs, enquêtes de satisfaction |"""),
            ('Se préparer en six mois', """1. Faites une auto-évaluation honnête sur la base des normes.
2. Mettez à jour la [charte](/guides/charte-audit-interne-modele) et la méthodologie.
3. Vérifiez quelques dossiers de mission : [feuilles de travail](/guides/feuille-de-travail-audit) revues, constats étayés.
4. Préparez les indicateurs : réalisation du plan, délais, satisfaction des audités.
5. Corrigez ce qui peut l’être rapidement ; pour le reste, préparez un plan d’amélioration crédible."""),
        ],
        faq=[
            ('À quelle fréquence faire une évaluation externe de l’audit interne ?', 'Au moins une fois tous les cinq ans selon les normes de l’IIA.'),
            ('Qui peut réaliser l’évaluation externe ?', 'Un évaluateur ou une équipe qualifiés et indépendants de l’organisation, sans conflit d’intérêts.'),
            ('Peut-on combiner auto-évaluation et évaluation externe ?', 'Oui : l’auto-évaluation avec validation indépendante est une forme reconnue d’évaluation externe.'),
        ],
        retenir='Une évaluation externe tous les cinq ans au minimum : préparez-la par une auto-évaluation, des dossiers de mission propres et un plan d’amélioration.',
        liens=['charte-audit-interne-modele', 'feuille-de-travail-audit', 'comite-d-audit-role-missions'],
        page_produit=('Méthodologie d’audit dans Egalyx', '/logiciel-audit-interne-ia'),
    ),
    dict(
        slug='echantillonnage-statistique-audit',
        theme='audit-interne',
        titre='Échantillonnage statistique en audit : l’essentiel',
        h1='Échantillonnage statistique en audit : comprendre et appliquer',
        description='Échantillonnage statistique et non statistique, niveau de confiance, taux d’erreur tolérable, échantillonnage par unité monétaire et extrapolation.',
        intro='Tester toutes les opérations est rarement possible. L’échantillonnage permet de conclure sur une population à partir d’une partie, et l’échantillonnage statistique permet en plus de mesurer le risque de se tromper. Voici les notions utiles sans formule compliquée.',
        sections=[
            ('Statistique ou non statistique', """- **Non statistique** (ou par jugement) : l’auditeur choisit la taille et les éléments selon son expérience. Simple, mais la conclusion ne peut pas être chiffrée.
- **Statistique** : la taille découle d’un calcul, la sélection est aléatoire, et l’on peut énoncer une conclusion avec un niveau de confiance (par exemple : « avec 95 % de confiance, le taux d’erreur est inférieur à 5 % »)."""),
            ('Les paramètres qui fixent la taille', """| Paramètre | Effet sur la taille |
| Niveau de confiance souhaité (90 %, 95 %) | Plus il est élevé, plus l’échantillon grandit |
| Taux d’erreur tolérable | Plus il est bas, plus l’échantillon grandit |
| Taux d’erreur attendu | Plus il est élevé, plus l’échantillon grandit |
| Taille de la population | Influence faible au-delà de quelques milliers d’éléments |

Point souvent mal compris : pour une grande population, la taille de l’échantillon dépend **très peu** du nombre total d’éléments."""),
            ('Tests de contrôle et tests de détail', """- Pour un **test de contrôle**, on estime un taux d’exception (combien de fois le contrôle n’a pas fonctionné). Voir aussi les [repères de taille](/guides/taille-echantillon-test-controle).
- Pour un **test de détail** sur des montants, l’**échantillonnage par unité monétaire** est très utilisé : chaque unité de monnaie a la même chance d’être tirée, donc les gros montants sont plus souvent sélectionnés. Il permet d’extrapoler une erreur en montant."""),
            ('Extrapoler et conclure', """Quand on trouve des erreurs, on les projette sur la population (erreur projetée) et on compare au seuil tolérable. Si l’erreur projetée approche ou dépasse ce seuil, la conclusion est défavorable, ou il faut étendre les travaux. Documentez tous les paramètres dans la [feuille de travail](/guides/feuille-de-travail-audit)."""),
            ('Et l’analyse de toute la population ?', """Avec les outils actuels, on peut souvent tester **100 % des opérations** sur des critères simples (doublons, montants au-dessus d’un seuil, dates incohérentes). L’[analyse de données](/guides/analyse-de-donnees-audit-tests) ne remplace pas l’échantillonnage pour les vérifications qui demandent de regarder une pièce, mais elle permet de cibler l’échantillon sur les cas anormaux."""),
        ],
        faq=[
            ('Quelle différence entre échantillonnage statistique et par jugement ?', 'Le statistique fixe la taille par calcul et tire au hasard, ce qui permet de chiffrer le risque de conclusion erronée ; le jugement repose sur l’expérience de l’auditeur.'),
            ('La taille de la population change-t-elle beaucoup la taille de l’échantillon ?', 'Peu, dès que la population dépasse quelques milliers d’éléments ; ce sont surtout le niveau de confiance et les taux d’erreur qui comptent.'),
            ('Qu’est-ce que l’échantillonnage par unité monétaire ?', 'Une méthode où chaque unité de monnaie a la même probabilité d’être tirée, ce qui favorise les montants élevés et permet d’extrapoler une erreur en valeur.'),
        ],
        retenir='La taille d’un échantillon statistique dépend du niveau de confiance et des taux d’erreur, presque pas de la taille de la population ; documentez paramètres et extrapolation.',
        liens=['taille-echantillon-test-controle', 'analyse-de-donnees-audit-tests', 'feuille-de-travail-audit'],
        page_produit=('Échantillonnage dans Egalyx', '/audit-interne-automatise'),
    ),
    dict(
        slug='entretien-audit-techniques',
        theme='audit-interne',
        titre='Entretien d’audit : techniques et questions utiles',
        h1='Réussir un entretien d’audit : préparation, questions et posture',
        description='Préparer et conduire un entretien d’audit : objectifs, questions ouvertes, reformulation, prise de notes, posture et compte rendu.',
        intro='L’entretien est souvent le premier contact entre l’auditeur et le terrain. Bien conduit, il permet de comprendre le processus, de repérer les zones de risque et d’obtenir la coopération de l’audité. Mal conduit, il ressemble à un interrogatoire et ferme les portes.',
        sections=[
            ('Préparer', """- Relisez les procédures, l’organigramme, les audits précédents et les incidents connus.
- Fixez l’objectif de l’entretien : comprendre un processus, confirmer un point, recueillir une explication.
- Préparez une trame de questions, sans vous y enfermer.
- Annoncez la durée et le sujet à l’avance."""),
            ('Les bonnes questions', """Privilégiez les **questions ouvertes** pour comprendre, puis les questions fermées pour confirmer :

- « Pouvez-vous me décrire ce qui se passe quand une facture arrive ? »
- « Que faites-vous quand le montant ne correspond pas à la commande ? »
- « Qui vous remplace pendant vos congés ? »
- « Qu’est-ce qui vous fait perdre le plus de temps ? »
- « Si vous vouliez contourner ce contrôle, comment feriez-vous ? » — question délicate, à poser avec tact, mais très instructive.

Demandez des **exemples concrets** : « Pouvez-vous me montrer le dernier dossier traité ? » transforme une déclaration en preuve."""),
            ('La posture', """- Écouter plus que parler ; laisser des silences.
- Reformuler pour vérifier la compréhension.
- Rester neutre : pas de jugement, pas de promesse sur les conclusions.
- Être transparent sur le rôle de l’audit et la suite donnée aux informations.

> Astuce : terminez toujours par « Y a-t-il un point que je n’ai pas abordé et qui vous semble important ? » ; c’est souvent là que sortent les vrais sujets."""),
            ('Après l’entretien', """Rédigez le compte rendu le jour même, en distinguant les **faits déclarés** des **faits vérifiés**. Une déclaration doit être corroborée par un document ou un test avant de devenir un constat. Classez le compte rendu dans les [papiers de travail](/guides/feuille-de-travail-audit)."""),
        ],
        faq=[
            ('Comment commencer un entretien d’audit ?', 'En rappelant l’objectif, la durée et le rôle de l’audit, puis par des questions ouvertes sur le fonctionnement du processus.'),
            ('Une déclaration en entretien suffit-elle comme preuve ?', 'Non. Elle doit être corroborée par un document, une observation ou un test avant de fonder un constat.'),
            ('Faut-il enregistrer un entretien ?', 'Ce n’est pas l’usage ; une prise de notes et un compte rendu rédigé rapidement suffisent, en informant l’audité.'),
        ],
        retenir='Préparez, posez des questions ouvertes, demandez des exemples concrets, restez neutre, et ne transformez une déclaration en constat qu’après l’avoir vérifiée.',
        liens=['lettre-de-mission-audit-interne', 'feuille-de-travail-audit', 'rediger-un-constat-d-audit'],
        page_produit=('Missions d’audit dans Egalyx', '/logiciel-audit-interne-ia'),
    ),
]
