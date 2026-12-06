"""Lot 13 — conformité, cyber, ESG, organisation des fonctions."""

ARTICLES = [
dict(
    slug='cartographie-risques-cyber',
    titre="Cartographie des risques cyber : méthode pour non-spécialistes",
    description="Actifs critiques, menaces, scénarios, mesures : une cartographie des risques cyber lisible par la direction, sans être expert en sécurité.",
    h1="Cartographie des risques cyber : une méthode accessible aux non-spécialistes",
    chapo="Les risques cyber figurent désormais parmi les premiers risques des entreprises, quelle que soit leur taille. Les cartographier ne demande pas d'être expert : il s'agit de relier les menaces aux activités et aux données qui comptent.",
    categorie='cybersecurite', cible='tous',
    mots="cartographie des risques cyber, risques cybersécurité entreprise, analyse de risques cyber, scénarios cyber",
    corps="""
## Étape 1 : identifier ce qui compte

Partez des activités et des données, pas de la technique :

- quelles activités s'arrêtent si l'informatique s'arrête ?
- quelles données seraient graves à perdre ou à voir divulguées (clients, salariés, finances, savoir-faire) ?
- quels systèmes les portent (messagerie, comptabilité, logiciel métier, site web, mobile money) ?

## Étape 2 : lister les scénarios

| Scénario | Exemple |
|---|---|
| rançongiciel | chiffrement des serveurs, activité arrêtée |
| fraude au président ou au faux fournisseur | virement frauduleux après un courriel usurpé |
| vol de données | fuite de la base clients |
| compromission de messagerie | accès d'un attaquant aux échanges |
| indisponibilité d'un prestataire | panne de l'hébergeur ou de l'éditeur |
| erreur interne | suppression de données, mauvaise configuration |
| site web défiguré | atteinte à la réputation |

## Étape 3 : évaluer

Pour chaque scénario : probabilité (au regard des menaces et des protections existantes) et impact (financier, activité, clients, réglementaire, réputation), sur les mêmes échelles que les autres risques de l'entreprise. C'est ce qui permet à la direction de comparer le risque cyber aux autres.

## Étape 4 : recenser les mesures

Les mesures de base, qui couvrent une grande partie des scénarios :

- sauvegardes déconnectées et restaurations testées ;
- double authentification sur la messagerie et les accès sensibles ;
- mises à jour de sécurité ;
- antivirus et protection des postes ;
- gestion des droits et revue des accès ;
- procédure de contre-appel pour les paiements ;
- sensibilisation du personnel ;
- plan de réponse aux incidents.

## Étape 5 : prioriser et suivre

Les scénarios dont le risque net reste élevé donnent lieu à un plan d'action, avec responsables et échéances, et à des indicateurs (correctifs en retard, sauvegardes réussies, taux de clics lors des exercices d'hameçonnage).

## Les cadres de référence

ISO 27001 et 27005, les guides de l'ANSSI en France, les dispositions sur la cybercriminalité en Côte d'Ivoire (loi 2013-451) et, pour certains secteurs européens, NIS2 et DORA fournissent des repères. La cartographie cyber s'intègre ensuite à la cartographie globale.
""",
    faq=[
        ("Faut-il une cartographie cyber distincte ?", "Une analyse détaillée peut être menée à part, mais les risques cyber majeurs doivent remonter dans la cartographie globale de l'entreprise."),
        ("Une PME est-elle une cible ?", "Oui : les attaques automatisées et les fraudes au faux fournisseur touchent toutes les tailles d'entreprises."),
    ],
    modules=['cartographie', 'plans', 'kri', 'pca', 'elearning'],
    liens=['iso-27001-gestion-risques-securite-information', 'controles-generaux-informatiques-itgc', 'nis2-france-loi-resilience-entreprises', 'plan-continuite-activite-pca'],
),
dict(
    slug='cartographie-risques-climat-esg',
    titre="Cartographie des risques climat et ESG : par où commencer",
    description="Risques physiques et de transition, risques sociaux et de gouvernance : intégrer les enjeux ESG et climat à la cartographie des risques de l'entreprise.",
    h1="Risques climat et ESG : les intégrer à la cartographie des risques",
    chapo="Inondations, chaleur, évolutions réglementaires, attentes des bailleurs et des clients : les risques environnementaux, sociaux et de gouvernance deviennent des risques financiers. Les intégrer à la cartographie existante est la démarche la plus efficace.",
    categorie='gouvernance-rse', cible='tous',
    mots="cartographie risques ESG, risques climatiques entreprise, risques RSE, risques physiques et de transition",
    corps="""
## Les familles de risques

### Environnement et climat

| Type | Exemples |
|---|---|
| risques physiques aigus | inondations, tempêtes, incendies |
| risques physiques chroniques | chaleur, sécheresse, montée des eaux, baisse des rendements agricoles |
| risques de transition | réglementation, taxe carbone, évolution de la demande, technologies |

### Social

Santé et sécurité au travail, droits humains dans la chaîne d'approvisionnement (travail des enfants, conditions de travail), relations avec les communautés, diversité.

### Gouvernance

Corruption, éthique des affaires, protection des données, fiscalité responsable, composition et fonctionnement du conseil.

## La double perspective

Les cadres récents distinguent :

- **l'impact des enjeux ESG sur l'entreprise** (risques financiers) ;
- **l'impact de l'entreprise sur l'environnement et la société**.

C'est l'approche de double matérialité de la CSRD en Europe. Les entreprises africaines exportatrices ou financées par des bailleurs internationaux y sont de plus en plus confrontées via leurs clients et partenaires.

## La méthode

1. Identifier les enjeux ESG pertinents pour le secteur et les sites.
2. Les traduire en risques, avec causes et conséquences.
3. Les évaluer avec les échelles de la cartographie existante, en ajoutant si besoin un horizon de temps plus long.
4. Désigner des propriétaires et des mesures.
5. Suivre des indicateurs (consommations, incidents, audits fournisseurs).

## L'exemple de l'agro-industrie

Pour une entreprise du cacao ou de l'hévéa, les risques ESG les plus matériels sont souvent : variabilité climatique et rendements, traçabilité et déforestation (règlement européen sur la déforestation), travail des enfants dans la chaîne d'approvisionnement, relations avec les coopératives.

## Les exigences externes

- CSRD et directive Omnibus en Europe (seuils relevés en 2026) ;
- devoir de vigilance en France ;
- normes de performance des bailleurs de fonds pour les projets financés ;
- exigences des clients internationaux.

## Éviter le silo

Une cartographie ESG séparée, tenue par la direction RSE, finit souvent déconnectée des décisions. Intégrer les risques ESG à la cartographie générale, avec les mêmes échelles et le même suivi, les fait entrer dans le pilotage de la direction.
""",
    faq=[
        ("Une PME est-elle concernée par les risques ESG ?", "Oui, par ses propres risques (climat, social) et par les exigences de ses clients et financeurs, même si elle n'est pas soumise à la CSRD."),
        ("Faut-il un horizon de temps spécifique ?", "Les risques climatiques se jouent souvent à moyen et long terme ; il est utile d'indiquer l'horizon dans l'évaluation."),
    ],
    modules=['cartographie', 'kri', 'plans', 'pilotage'],
    liens=['csrd-omnibus-2026-entreprises-concernees', 'devoir-de-vigilance-cartographie-risques', 'gestion-risques-agro-industrie-cacao'],
),
dict(
    slug='veille-reglementaire-organiser',
    titre="Veille réglementaire : l'organiser et la tracer efficacement",
    description="Sources, périmètre, analyse d'impact, mise en conformité, traçabilité : organiser une veille réglementaire utile en Afrique et en France.",
    h1="Veille réglementaire : l'organiser, l'analyser et la tracer",
    chapo="Nul n'est censé ignorer la loi, mais les textes se multiplient. Une veille réglementaire organisée évite de découvrir une obligation lors d'un contrôle. Elle repose moins sur la collecte que sur l'analyse et le suivi.",
    categorie='conformite', cible='tous',
    mots="veille réglementaire, organiser veille juridique, veille conformité, suivi des obligations réglementaires",
    corps="""
## Définir le périmètre

Toutes les réglementations ne concernent pas l'organisation. Commencez par lister les domaines applicables : droit des sociétés, fiscalité, social, sectoriel (bancaire, assurances, santé, télécoms, mines), protection des données, LBC/FT, anticorruption, environnement, marchés publics.

## Les sources

| Zone | Sources |
|---|---|
| Côte d'Ivoire | Journal officiel, sites des ministères, ARTCI, CENTIF |
| UEMOA, UMOA | BCEAO, Commission bancaire, Commission de l'UEMOA |
| CEMAC | BEAC, COBAC |
| OHADA | Journal officiel de l'OHADA |
| CIMA | textes de la conférence et de la commission régionale |
| France et UE | Légifrance, Journal officiel de l'UE, autorités (ACPR, AMF, CNIL, AFA) |

Les associations professionnelles, cabinets et conseils complètent ces sources.

## Le processus

1. **Collecter** les nouveaux textes et projets.
2. **Qualifier** : l'organisation est-elle concernée ? quelles activités ?
3. **Analyser l'impact** : nouvelles obligations, échéances, sanctions.
4. **Décider** : plan de mise en conformité, responsables, échéances.
5. **Mettre en œuvre** et vérifier.
6. **Tracer** l'ensemble.

## Le registre des obligations

Le résultat de la veille alimente un registre des obligations : texte, article, obligation, entité concernée, responsable, contrôle associé, statut de conformité. C'est la base du plan de contrôle de conformité.

## Les erreurs fréquentes

- une veille réduite à une revue de presse diffusée à tous et lue par personne ;
- des textes identifiés mais jamais analysés ;
- des obligations nouvelles sans responsable ;
- l'absence de trace des analyses (impossible de prouver la diligence).

## Qui fait la veille

Dans une grande organisation : conformité et direction juridique, avec des correspondants métiers. Dans une PME : le dirigeant ou le responsable administratif, appuyé par l'expert-comptable et les conseils.

## Outiller

Un module de conformité où chaque texte est rattaché aux obligations, aux risques, aux contrôles et aux plans d'action rend la veille exploitable. L'assistant IA peut aider à résumer un texte ; l'analyse d'impact et la décision restent humaines.
""",
    faq=[
        ("La veille réglementaire est-elle obligatoire ?", "Elle n'est pas toujours exigée en tant que telle, mais elle est indispensable pour respecter ses obligations ; dans les secteurs régulés, la fonction conformité doit l'assurer."),
        ("Faut-il suivre les projets de textes ?", "Oui, pour les textes importants : anticiper permet de préparer la mise en conformité."),
    ],
    modules=['conformite', 'plans', 'ia', 'controle_interne'],
    liens=['plan-de-controle-conformite', 'logiciel-conformite-reglementaire-choisir', 'responsable-conformite-missions'],
),
dict(
    slug='plan-de-controle-conformite',
    titre="Plan de contrôle de conformité : le construire et l'exécuter",
    description="Des obligations aux contrôles : construire un plan de contrôle de conformité fondé sur les risques, l'exécuter, documenter les résultats et rendre compte.",
    h1="Plan de contrôle de conformité : le construire à partir des obligations et des risques",
    chapo="Identifier les obligations ne suffit pas : il faut vérifier qu'elles sont respectées. Le plan de contrôle de conformité organise ces vérifications, au deuxième niveau, de façon proportionnée aux risques.",
    categorie='conformite', cible='tous',
    mots="plan de contrôle conformité, contrôle de conformité, contrôle permanent conformité, programme de conformité",
    corps="""
## Du registre des obligations au plan

Le registre des obligations liste ce que l'organisation doit respecter. Le plan de contrôle sélectionne, pour la période, les contrôles à réaliser :

| Obligation | Risque de non-conformité | Contrôle | Fréquence | Responsable |
|---|---|---|---|---|
| identification des clients (KYC) | élevé | revue de 30 dossiers ouverts dans le trimestre | trimestrielle | conformité |
| criblage des tiers | élevé | vérification du traitement des alertes | mensuelle | conformité |
| formation obligatoire | moyen | taux de réalisation par service | semestrielle | RH, conformité |
| déclarations à l'autorité | élevé | respect des délais | à chaque échéance | conformité |
| protection des données | moyen | revue des traitements nouveaux | annuelle | référent données |

## La priorisation par les risques

Toutes les obligations ne sont pas contrôlées avec la même intensité : la fréquence et la profondeur dépendent du risque (gravité des sanctions, probabilité de manquement, historique d'incidents, constats des superviseurs).

## L'exécution

Pour chaque contrôle :

- périmètre et échantillon ;
- méthode ;
- résultats et anomalies ;
- conclusion ;
- plan d'action en cas d'anomalie ;
- preuves conservées.

## Le reporting

- taux de réalisation du plan ;
- résultats par domaine ;
- anomalies significatives et plans d'action ;
- obligations nouvelles intégrées.

Le reporting est présenté à la direction générale et, selon l'organisation, au comité d'audit ou des risques. Dans les établissements financiers, il alimente le rapport annuel sur la conformité et le contrôle interne attendu par le superviseur.

## L'articulation avec les autres fonctions

- le contrôle interne (premier et deuxième niveau) vérifie l'application des procédures ;
- la conformité vérifie le respect des obligations réglementaires ;
- l'audit interne évalue périodiquement l'efficacité de l'ensemble.

Un référentiel commun évite que plusieurs fonctions contrôlent la même chose pendant que d'autres sujets restent sans contrôle.

## Outiller

Un module où obligations, risques, contrôles, résultats et plans d'action sont reliés permet de produire le reporting en quelques minutes et de démontrer au superviseur que le dispositif fonctionne.
""",
    faq=[
        ("Qui exécute le plan de contrôle de conformité ?", "La fonction conformité, éventuellement avec des contrôleurs permanents ou des correspondants dans les métiers."),
        ("Faut-il un plan annuel ?", "Un plan annuel, révisable en cours d'année selon les événements, est la pratique la plus courante."),
    ],
    modules=['conformite', 'controle_interne', 'plans', 'lcbft', 'pilotage'],
    liens=['veille-reglementaire-organiser', 'controle-premier-deuxieme-niveau', 'responsable-conformite-missions', 'rapport-annuel-controle-interne-banque-umoa'],
),
dict(
    slug='formation-conformite-e-learning-obligatoire',
    titre="Formations obligatoires de conformité : réussir en e-learning",
    description="LBC/FT, anticorruption, données, cybersécurité, éthique : organiser les formations obligatoires en e-learning, avec preuve de suivi.",
    h1="Formations obligatoires de conformité : les organiser en e-learning et le prouver",
    chapo="Lutte contre le blanchiment, anticorruption, protection des données, cybersécurité : les réglementations exigent de former le personnel. Encore faut-il pouvoir prouver qui a été formé, quand, et avec quel résultat.",
    categorie='conformite', cible='tous',
    mots="formation conformité obligatoire, e-learning conformité, formation LBC/FT, formation anticorruption, preuve de formation",
    corps="""
## Les formations souvent exigées

| Domaine | Public | Fondement |
|---|---|---|
| LBC/FT | personnel en contact avec la clientèle, conformité | lois LBC/FT (ordonnance 2023-875 en Côte d'Ivoire, code monétaire et financier en France) |
| anticorruption | personnes les plus exposées | loi Sapin II (France), programmes de conformité |
| protection des données | personnes traitant des données personnelles | RGPD, loi 2013-450 en Côte d'Ivoire |
| cybersécurité | tout le personnel | bonnes pratiques, DORA et NIS2 pour les entités concernées |
| éthique et code de conduite | tout le personnel | politiques internes |
| santé et sécurité | selon les postes | droit du travail |

## Pourquoi l'e-learning

- former un grand nombre de personnes, sur plusieurs sites, à moindre coût ;
- garantir un contenu homogène ;
- suivre la progression et les résultats ;
- conserver la preuve de formation, demandée par les superviseurs et les auditeurs.

## Concevoir un module efficace

- court (15 à 30 minutes) ;
- adapté au métier : des cas concrets du quotidien, pas seulement des textes ;
- un quiz final avec un seuil de réussite ;
- une attestation générée automatiquement ;
- une mise à jour à chaque évolution réglementaire.

## Organiser la campagne

1. Définir les publics cibles par formation.
2. Affecter les modules et fixer une échéance.
3. Relancer automatiquement les retardataires.
4. Escalader aux managers en cas de retard persistant.
5. Suivre les taux de réalisation et de réussite par service.
6. Renouveler périodiquement (annuellement pour les sujets les plus sensibles).

## Les indicateurs à présenter

- taux de réalisation par formation et par entité ;
- taux de réussite au quiz ;
- nouveaux arrivants formés dans le délai ;
- questions les plus souvent échouées (qui révèlent des incompréhensions à traiter).

## Relier formation et risques

La formation est une mesure de maîtrise des risques. Dans Egalyx, le module e-learning permet de créer des formations et des quiz, de les affecter et de suivre les résultats ; ces formations peuvent être rattachées aux risques qu'elles contribuent à réduire.
""",
    faq=[
        ("L'e-learning suffit-il pour les formations obligatoires ?", "Pour la sensibilisation générale, souvent ; pour les personnes les plus exposées, il est utile de compléter par des sessions en présentiel."),
        ("Combien de temps conserver les preuves de formation ?", "Selon les exigences sectorielles et la politique interne ; plusieurs années sont courantes."),
    ],
    modules=['elearning', 'conformite', 'lcbft', 'pilotage'],
    liens=['culture-du-risque-sensibilisation', 'logiciel-e-learning-conformite', 'lbc-ft-cote-divoire-ordonnance-2023-875', 'programme-conformite-anticorruption-afrique'],
),
dict(
    slug='culture-du-risque-sensibilisation',
    titre="Culture du risque : comment la développer dans l'organisation",
    description="Exemplarité, communication, formation, déclaration des incidents, incitations : les leviers pour développer une culture du risque et de contrôle durable.",
    h1="Culture du risque : les leviers pour la développer durablement",
    chapo="Les procédures et les contrôles ne suffisent pas si les collaborateurs ne voient pas les risques, n'osent pas signaler les problèmes ou contournent les règles. La culture du risque est ce qui fait fonctionner le dispositif au quotidien.",
    categorie='gestion-des-risques', cible='tous',
    mots="culture du risque, développer la culture du risque, sensibilisation aux risques, culture de contrôle",
    corps="""
## À quoi reconnaît-on une bonne culture du risque

- les collaborateurs connaissent les principaux risques de leur activité ;
- ils signalent les incidents et les erreurs sans crainte ;
- les règles sont respectées, y compris sous pression ;
- les dirigeants donnent l'exemple ;
- les problèmes remontent vite à la direction.

## Les leviers

### L'exemplarité des dirigeants

Le ton est donné au sommet. Un dirigeant qui contourne une procédure « parce que c'est urgent » envoie un message plus fort que n'importe quelle formation.

### La communication

- expliquer le pourquoi des contrôles, pas seulement le comment ;
- partager les incidents (anonymisés) et les enseignements ;
- valoriser les équipes qui ont détecté un problème.

### La formation

Des formations courtes, concrètes, adaptées aux métiers, renouvelées régulièrement ; des quiz pour vérifier la compréhension.

### La déclaration sans sanction de l'erreur

Distinguer clairement l'erreur de bonne foi, qui doit être déclarée sans crainte, de la faute délibérée. Sans cette distinction, les incidents ne remontent pas.

### L'intégration aux objectifs

Inclure des critères de maîtrise des risques dans les objectifs et l'évaluation des managers : respect des contrôles, recommandations mises en œuvre, incidents déclarés.

### Le dispositif d'alerte

Un canal de signalement sûr et confidentiel, connu de tous, avec un traitement sérieux des signalements.

## Mesurer la culture du risque

- enquêtes auprès des collaborateurs ;
- nombre d'incidents déclarés (une hausse peut traduire une meilleure culture de déclaration) ;
- taux de réalisation des formations ;
- recommandations d'audit mises en œuvre dans les délais ;
- contrôles exécutés à temps.

## Les signaux d'alerte

- aucun incident déclaré pendant des mois ;
- des recommandations d'audit répétées d'une mission à l'autre ;
- des dérogations systématiques ;
- des fonctions de contrôle marginalisées.

## Le rôle des outils

Un outil accessible à tous, où chacun voit ses risques, ses contrôles, ses formations et ses actions, rend la gestion des risques concrète au quotidien. La culture se construit aussi par la simplicité : un dispositif trop lourd pousse au contournement.
""",
    faq=[
        ("La culture du risque peut-elle s'auditer ?", "Oui : l'audit interne peut l'évaluer par des enquêtes, des entretiens et l'analyse d'indicateurs comportementaux."),
        ("Combien de temps pour changer une culture ?", "C'est un travail de plusieurs années, fondé sur la constance des messages et des comportements des dirigeants."),
    ],
    modules=['elearning', 'incidents', 'alerte', 'cartographie', 'pilotage'],
    liens=['formation-conformite-e-learning-obligatoire', 'base-incidents-collecte-pertes', 'dispositif-alerte-interne-entreprise-50-salaries'],
),
dict(
    slug='ia-generative-audit-interne-usages-limites',
    titre="IA générative en audit interne : usages utiles et limites",
    description="Rédaction, synthèse, programmes de travail, analyse documentaire : ce que l'IA générative apporte à l'audit interne, ses limites et les règles d'usage à fixer.",
    h1="IA générative en audit interne : usages utiles, limites et règles d'usage",
    chapo="L'IA générative peut faire gagner un temps important aux auditeurs, à condition de l'utiliser pour ce qu'elle fait bien et de garder la maîtrise du jugement professionnel. Voici un point concret, sans enthousiasme excessif ni rejet de principe.",
    categorie='audit-interne', cible='tous',
    mots="IA générative audit interne, intelligence artificielle audit, ChatGPT audit interne, usages IA auditeurs",
    corps="""
## Les usages qui fonctionnent bien

| Usage | Exemple |
|---|---|
| premier jet de rédaction | constat structuré à partir des notes de l'auditeur |
| synthèse | résumé d'une procédure ou d'un texte réglementaire |
| préparation | liste de risques et de tests pour un processus |
| reformulation | rendre un rapport plus clair et plus concis |
| questionnaires | proposer des questions d'entretien |
| analyse documentaire | repérer les clauses sensibles dans un contrat |

## Les limites

- **les erreurs factuelles** : l'IA peut produire des affirmations fausses avec assurance, y compris des références de textes inexistantes ;
- **le contexte** : elle ne connaît pas l'organisation, ses procédures et son historique, sauf si on les lui fournit ;
- **le jugement** : apprécier la gravité d'un constat, la sincérité d'un interlocuteur ou l'opportunité d'une recommandation reste humain ;
- **la confidentialité** : soumettre des données sensibles à un service grand public peut constituer une fuite.

## Les règles d'usage à fixer

1. Définir les outils autorisés et les données qui peuvent leur être soumises.
2. Toujours vérifier les faits, les chiffres et les références.
3. L'auditeur reste responsable de tout ce qu'il signe.
4. Documenter l'usage de l'IA lorsqu'elle a contribué de façon significative à un livrable.
5. Former les auditeurs aux bons usages et aux risques.

## Les normes professionnelles

Les Normes mondiales d'audit interne demandent à l'auditeur de faire preuve de compétence et de diligence professionnelle, y compris dans l'usage des technologies. L'IA est un outil ; la responsabilité professionnelle ne se délègue pas.

## L'IA comme sujet d'audit

L'audit interne doit aussi auditer l'usage de l'IA dans l'organisation : gouvernance, données utilisées, risques de biais, confidentialité, conformité (notamment au règlement européen sur l'IA pour les organisations concernées).

## Dans Egalyx

L'assistant IA d'Egalyx aide à rédiger et à structurer (constats, recommandations, contenus) dans le contexte des données de l'organisation ; l'utilisateur relit, corrige et valide. Son activation est décidée par client.
""",
    faq=[
        ("L'IA peut-elle remplacer un auditeur ?", "Non : elle accélère certaines tâches, mais le jugement, la relation avec les audités et la responsabilité restent humains."),
        ("Peut-on utiliser un outil d'IA grand public pour des données d'audit ?", "Avec prudence : il faut vérifier les conditions d'utilisation des données et éviter d'y soumettre des informations confidentielles."),
    ],
    modules=['ia', 'audit', 'analyse'],
    liens=['logiciel-audit-interne-ia', 'rediger-constat-audit-critere-cause-consequence', 'normes-iia-2024-afrique-francophone'],
),
dict(
    slug='preuves-audit-gestion-documentaire',
    titre="Preuves d'audit : collecte, classement et conservation",
    description="Demandes de pièces, nommage, versions, confidentialité, durée de conservation : organiser la gestion documentaire des preuves d'audit et de contrôle.",
    h1="Preuves d'audit et de contrôle : les collecter, les classer et les conserver",
    chapo="Un constat sans preuve est une opinion. Une preuve introuvable au moment d'une contestation ou d'une évaluation externe ne vaut guère mieux. La gestion documentaire des preuves est un sujet peu glamour, mais décisif.",
    categorie='audit-interne', cible='tous',
    mots="preuves d'audit, gestion documentaire audit, conservation des preuves, pièces justificatives audit",
    corps="""
## Les qualités d'une preuve

- **suffisante** : assez d'éléments pour soutenir la conclusion ;
- **fiable** : obtenue de source indépendante ou directement du système ;
- **pertinente** : en lien avec l'objectif du test ;
- **utile** : elle aide l'organisation à atteindre ses objectifs.

La fiabilité décroît généralement de la preuve obtenue directement par l'auditeur (observation, extraction système) à la preuve fournie par l'audité, puis à la simple déclaration orale.

## La demande de pièces

- une liste structurée, numérotée, envoyée en début de mission ;
- un suivi de ce qui a été reçu, en retard, ou refusé ;
- une échéance claire ;
- un canal unique de dépôt.

## Le classement

| Règle | Exemple |
|---|---|
| un dossier par mission | 2026-ACH-FIL2 |
| un rattachement à la feuille de travail | FT-ACH-04 / pièce 3 |
| un nommage explicite | releve-banque-sgci-juin.pdf |
| une version figée | pièces en lecture seule après la revue |

## La confidentialité

Les preuves contiennent souvent des données personnelles ou sensibles (paie, dossiers clients, signalements). L'accès doit être limité à l'équipe de mission et au superviseur, et les données personnelles traitées conformément à la réglementation applicable.

## La conservation

La durée de conservation est fixée dans la politique de la fonction d'audit, en tenant compte des besoins (évaluations externes, contentieux) et des règles légales. Au terme, les pièces sont détruites de façon sécurisée.

## Les preuves des contrôles permanents

Les mêmes principes s'appliquent aux contrôles de premier et deuxième niveau : chaque exécution de contrôle doit laisser une trace (fiche signée, extraction, capture). C'est ce que l'audit, les commissaires aux comptes et les superviseurs vérifieront.

## L'apport d'un outil

Le dépôt des pièces directement dans la mission ou l'exécution de contrôle concernée, avec horodatage, auteur et droits d'accès, remplace les échanges de courriels et les répertoires partagés. Rien ne se perd, et l'évaluateur externe retrouve tout en quelques clics.
""",
    faq=[
        ("Une déclaration orale est-elle une preuve ?", "C'est une preuve faible ; elle doit être corroborée par des éléments documentaires ou des observations."),
        ("Faut-il conserver les données extraites des systèmes ?", "Oui, avec la trace de l'extraction (source, date, contrôle d'exhaustivité), le temps prévu par la politique de conservation."),
    ],
    modules=['audit', 'controle_interne', 'rgpd'],
    liens=['feuille-de-travail-audit-documenter', 'programme-assurance-qualite-audit-interne', 'rediger-constat-audit-critere-cause-consequence'],
),
dict(
    slug='externaliser-audit-interne-cosourcing',
    titre="Externaliser l'audit interne ou le co-sourcer : comment choisir",
    description="Audit interne intégré, externalisé ou co-sourcé : avantages, limites, coûts, conditions de réussite et rôle d'un outil commun entre équipe interne et cabinet.",
    h1="Audit interne intégré, externalisé ou co-sourcé : comment choisir",
    chapo="Toutes les organisations n'ont pas la taille ou les moyens de constituer une équipe d'audit interne complète. L'externalisation et le co-sourcing sont des options pertinentes, à condition d'en connaître les conditions de réussite.",
    categorie='audit-interne', cible='tous',
    mots="externaliser audit interne, co-sourcing audit interne, audit interne externalisé, cabinet audit interne",
    corps="""
## Les trois modèles

| Modèle | Principe | Adapté à |
|---|---|---|
| intégré | équipe salariée | organisations de taille importante, secteurs régulés |
| externalisé | un cabinet réalise toutes les missions | PME, ETI, petites institutions |
| co-sourcé | équipe interne renforcée par un cabinet | besoins d'expertise ponctuelle (informatique, actuariat, fraude) |

## Les avantages de l'externalisation

- accès à des compétences variées ;
- coût variable ;
- regard extérieur ;
- démarrage rapide.

## Les limites

- connaissance plus faible de l'organisation ;
- continuité dépendante du cabinet ;
- risque de missions standardisées ;
- propriété de la méthode et de la documentation.

## Les conditions de réussite

1. **Un responsable interne** de la fonction, même à temps partiel, qui reste le garant vis-à-vis du comité d'audit (la responsabilité ne s'externalise pas).
2. **Une charte et un plan** approuvés par l'organe de gouvernance.
3. **Un cahier des charges** précis : méthode, livrables, normes appliquées, confidentialité.
4. **La propriété de la documentation** : programmes, feuilles de travail et rapports appartiennent à l'organisation.
5. **Un suivi des recommandations** assuré en interne, dans la durée.

## Le rôle d'un outil commun

Lorsque l'équipe interne et le cabinet travaillent dans le même outil (missions, feuilles de travail, recommandations), l'organisation conserve son historique d'une année sur l'autre, même en changeant de prestataire, et le suivi des recommandations ne dépend plus du cabinet.

## Pour les cabinets

Pour un cabinet qui réalise de l'audit interne externalisé pour plusieurs clients, un outil multi-clients, avec une séparation stricte des données de chaque client, permet d'industrialiser la méthode et de livrer des rapports homogènes.

## Les normes

Les Normes mondiales d'audit interne s'appliquent quel que soit le modèle : le prestataire doit les respecter, et l'organisation doit s'assurer que c'est le cas.
""",
    faq=[
        ("Une PME peut-elle externaliser totalement son audit interne ?", "Oui ; elle doit toutefois désigner un responsable interne qui pilote la relation et rend compte au conseil."),
        ("Le commissaire aux comptes peut-il réaliser l'audit interne ?", "Les règles d'indépendance l'interdisent ou l'encadrent strictement ; il faut vérifier les règles applicables."),
    ],
    modules=['audit', 'recommandations', 'multi', 'pilotage'],
    liens=['logiciel-audit-cabinet-conseil-consultants', 'creer-fonction-audit-interne', 'audit-interne-equipe-reduite', 'charte-audit-interne-modele'],
),
dict(
    slug='creer-fonction-audit-interne',
    titre="Créer une fonction d'audit interne : feuille de route",
    description="Charte, rattachement, profils, méthodologie, premier plan, outils, indicateurs : la feuille de route pour créer une fonction d'audit interne en 6 à 12 mois.",
    h1="Créer une fonction d'audit interne : une feuille de route en six étapes",
    chapo="Exigence du conseil, d'un bailleur, d'un régulateur ou volonté de la direction : de nombreuses organisations créent leur fonction d'audit interne. Une démarche structurée évite les erreurs de départ qui pèsent ensuite longtemps.",
    categorie='audit-interne', cible='tous',
    mots="créer fonction audit interne, mettre en place audit interne, démarrer audit interne, organisation audit interne",
    corps="""
## Étape 1 : poser le cadre

- rédiger la charte d'audit interne et la faire approuver par le conseil ou le comité d'audit ;
- fixer le rattachement : fonctionnel au comité d'audit, administratif à la direction générale ;
- définir les droits d'accès et le périmètre.

## Étape 2 : recruter le responsable

Le responsable de l'audit interne est le premier recrutement. Il doit avoir l'expérience, la crédibilité et la force de caractère pour exercer une fonction indépendante. Une certification professionnelle (CIA, par exemple) est un atout.

## Étape 3 : dimensionner l'équipe

La taille dépend de l'univers d'audit, du niveau de risque, du secteur et des autres sources d'assurance. Une équipe réduite peut être complétée par du co-sourcing pour les expertises pointues.

## Étape 4 : construire la méthodologie

- manuel d'audit : déroulement des missions, modèles de documents (lettre de mission, programme, feuille de travail, rapport) ;
- échelle de notation des missions ;
- processus de suivi des recommandations ;
- programme d'assurance et d'amélioration de la qualité.

## Étape 5 : établir le premier plan

- construire l'univers d'audit ;
- s'appuyer sur la cartographie des risques, ou en réaliser une première version si elle n'existe pas ;
- prévoir un premier plan réaliste, incluant des missions qui apportent rapidement de la valeur ;
- le faire approuver par le comité d'audit.

## Étape 6 : outiller et mesurer

- un outil pour gérer les missions, la documentation et les recommandations dès le départ, afin d'éviter l'accumulation de tableurs ;
- des indicateurs de performance : réalisation du plan, délais de rapport, mise en œuvre des recommandations, satisfaction des audités.

## Les erreurs de départ fréquentes

- confier à l'audit des tâches opérationnelles (contrôle a priori des paiements, par exemple), incompatibles avec son indépendance ;
- un premier plan trop ambitieux ;
- négliger la communication auprès des managers ;
- l'absence de suivi des recommandations.

## Le calendrier

Six à douze mois sont un ordre de grandeur courant entre la décision et la réalisation des premières missions dans un cadre structuré. La crédibilité de la fonction se construit ensuite mission après mission.
""",
    faq=[
        ("Qui doit approuver la création de la fonction ?", "Le conseil d'administration ou le comité d'audit, qui approuve la charte et le rattachement."),
        ("Faut-il une cartographie des risques avant de créer l'audit ?", "Elle est très utile pour le plan ; à défaut, l'audit peut réaliser une évaluation des risques pour son propre plan."),
    ],
    modules=['audit', 'cartographie', 'recommandations', 'pilotage'],
    liens=['charte-audit-interne-modele', 'univers-audit-construire', 'plan-audit-fonde-sur-les-risques', 'audit-interne-equipe-reduite'],
),
]
