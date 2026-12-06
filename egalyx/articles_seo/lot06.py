"""Lot 6 — réglementation française et européenne."""

ARTICLES = [
dict(
    slug='sapin-2-cartographie-risques-corruption',
    titre="Sapin II : réussir la cartographie des risques de corruption",
    description="Loi Sapin II : qui est concerné, ce qu'attend l'AFA de la cartographie des risques de corruption, et une méthode en six étapes.",
    h1="Loi Sapin II : réussir la cartographie des risques de corruption",
    chapo="La cartographie des risques est la première des huit mesures du programme anticorruption imposé par l'article 17 de la loi Sapin II. C'est aussi celle que l'Agence française anticorruption examine en premier lors de ses contrôles.",
    categorie='conformite', cible='france',
    mots="cartographie risques corruption Sapin II, article 17 loi Sapin II, AFA cartographie, programme anticorruption entreprise",
    corps="""
## Qui est concerné

L'article 17 de la loi n° 2016-1691 du 9 décembre 2016, dite Sapin II, s'applique aux sociétés employant au moins 500 salariés (ou appartenant à un groupe dont la société mère a son siège en France et dont l'effectif atteint ce seuil) et dont le chiffre d'affaires ou le chiffre d'affaires consolidé dépasse 100 millions d'euros. Leurs dirigeants doivent mettre en œuvre huit mesures :

1. un code de conduite ;
2. un dispositif d'alerte interne ;
3. une cartographie des risques ;
4. des procédures d'évaluation des clients, fournisseurs et intermédiaires ;
5. des procédures de contrôles comptables ;
6. un dispositif de formation ;
7. un régime disciplinaire ;
8. un dispositif de contrôle et d'évaluation interne des mesures.

Les entreprises sous le seuil ne sont pas tenues par l'article 17, mais leurs grands clients leur demandent souvent des garanties équivalentes.

## Ce qu'attend l'AFA

Les recommandations de l'Agence française anticorruption, révisées en janvier 2021, décrivent une cartographie qui identifie, analyse, évalue et hiérarchise les risques d'exposition à la corruption et au trafic d'influence, en fonction des secteurs d'activité et des zones géographiques. Elle doit être formalisée, documentée, régulièrement mise à jour et servir de base aux autres mesures du programme.

## Une méthode en six étapes

### 1. Définir les rôles

Un pilote (souvent la conformité), l'appui des propriétaires de processus, la validation par l'instance dirigeante.

### 2. Décrire les processus

Ventes, achats, ressources humaines, mécénat, fusions-acquisitions, relations avec les agents publics, intermédiaires : chaque processus est décrit avec ses acteurs et ses interactions externes.

### 3. Identifier les scénarios de risque

Pour chaque processus, les situations concrètes où un acte de corruption ou de trafic d'influence pourrait survenir, en tenant compte des pays d'implantation et des secteurs.

### 4. Évaluer les risques bruts

Probabilité et gravité, selon des échelles écrites et partagées.

### 5. Évaluer les mesures de maîtrise et le risque net

Pour chaque scénario, les mesures existantes, leur efficacité, et le risque résiduel.

### 6. Établir le plan d'action

Mesures nouvelles ou renforcées, responsables, échéances, puis suivi.

## Les faiblesses fréquemment relevées

| Faiblesse | Conséquence |
|---|---|
| cartographie générique, non spécifique à l'entreprise | jugée insuffisante |
| absence d'implication des opérationnels | risques réels non identifiés |
| aucun lien avec les autres mesures | programme incohérent |
| pas de mise à jour | cartographie obsolète |
| méthode non documentée | impossible à démontrer |

## Tenir la cartographie vivante

La cartographie n'est pas un livrable annuel : elle évolue avec les incidents, les alertes, les résultats des contrôles comptables et des audits. Reliée aux contrôles et aux plans d'action dans un même outil, elle devient le centre du programme anticorruption, et sa mise à jour se fait au fil de l'eau.
""",
    faq=[
        ("Une PME de 200 salariés doit-elle faire une cartographie Sapin II ?", "Elle n'est pas soumise à l'article 17, mais une cartographie proportionnée est utile pour répondre aux exigences de ses clients et pour se protéger du risque pénal, qui concerne toutes les entreprises."),
        ("À quelle fréquence mettre à jour la cartographie ?", "Au moins une fois par an, et à chaque changement significatif : nouveau pays, nouvelle activité, acquisition, incident."),
    ],
    modules=['cartographie', 'controle_interne', 'alerte', 'elearning', 'lcbft', 'plans'],
    liens=['afa-controle-ce-que-verifie-agence-francaise-anticorruption', 'cartographie-risques-corruption-afrique', 'dispositif-alerte-interne-entreprise-50-salaries', 'iso-37001-systeme-management-anticorruption'],
),
dict(
    slug='afa-controle-ce-que-verifie-agence-francaise-anticorruption',
    titre="Contrôle de l'AFA : ce que vérifie l'Agence anticorruption",
    description="Déroulement d'un contrôle de l'Agence française anticorruption, pièces demandées, points examinés sur les huit mesures Sapin II et préparation conseillée.",
    h1="Contrôle de l'Agence française anticorruption : déroulement et points examinés",
    chapo="L'Agence française anticorruption (AFA) contrôle la qualité et l'efficacité des programmes anticorruption des entreprises soumises à l'article 17 de la loi Sapin II. Mieux vaut savoir à quoi s'attendre.",
    categorie='conformite', cible='france',
    mots="contrôle AFA, Agence française anticorruption contrôle, préparer contrôle AFA, Sapin II contrôle entreprise",
    corps="""
## Le cadre

La loi Sapin II a créé l'AFA, chargée notamment de contrôler, de sa propre initiative, la qualité et l'efficacité des procédures mises en œuvre par les entreprises assujetties à l'article 17. À l'issue du contrôle, l'AFA peut adresser des recommandations ou, en cas de manquement, saisir sa commission des sanctions.

## Le déroulement type

1. **Avis de contrôle** adressé à la société.
2. **Questionnaire** et demande de pièces : organisation, cartographie des risques, code de conduite, procédures, preuves de mise en œuvre.
3. **Contrôle sur pièces** par les agents de l'AFA.
4. **Contrôle sur place** : entretiens avec les dirigeants, la conformité, les responsables de processus, parfois des collaborateurs exposés ; tests sur des dossiers.
5. **Rapport** transmis à la société, qui peut présenter ses observations.

## Ce que l'AFA examine

| Mesure | Points d'attention |
|---|---|
| engagement de l'instance dirigeante | implication réelle, moyens alloués à la conformité |
| cartographie | méthode documentée, spécificité, mise à jour, lien avec les autres mesures |
| code de conduite | intégré au règlement intérieur, illustré, diffusé |
| alerte interne | accessibilité, confidentialité, traitement effectif |
| évaluation des tiers | couverture des tiers à risque, documentation, suivi |
| contrôles comptables | contrôles ciblés sur les risques de corruption, preuves |
| formation | publics exposés couverts, traçabilité |
| régime disciplinaire | sanctions prévues et appliquées |
| contrôle et évaluation interne | contrôles de 1er, 2e et 3e niveaux sur le programme |

## Les preuves font la différence

L'AFA ne se contente pas de procédures : elle vérifie qu'elles sont appliquées. Pour chaque mesure, il faut pouvoir montrer des traces datées : comptes rendus d'ateliers de cartographie, attestations de formation, fiches d'évaluation des tiers, résultats des contrôles comptables, registre des alertes, rapports d'audit.

## Se préparer sans attendre l'avis de contrôle

1. Réaliser une autoévaluation mesure par mesure, à partir des recommandations de l'AFA.
2. Rassembler les preuves dans un espace unique et structuré.
3. Corriger les faiblesses prioritaires, avec un plan d'action daté.
4. Faire auditer le programme par l'audit interne.
5. Préparer les dirigeants et les responsables de processus aux entretiens.

## Le troisième niveau : l'audit du programme

L'AFA attend un dispositif de contrôle et d'évaluation interne : contrôles de premier niveau dans les opérations, de deuxième niveau par la conformité, et audit du programme par l'audit interne. Une mission d'audit annuelle sur une ou deux mesures, avec suivi des recommandations, est un signal fort de maturité.
""",
    faq=[
        ("Combien de temps dure un contrôle de l'AFA ?", "Plusieurs mois en général, entre l'avis de contrôle, l'analyse des pièces, les entretiens sur place et le rapport."),
        ("Que se passe-t-il si des manquements sont relevés ?", "L'AFA peut émettre des recommandations ou saisir sa commission des sanctions, qui peut prononcer des injonctions et des sanctions pécuniaires."),
    ],
    modules=['cartographie', 'controle_interne', 'audit', 'alerte', 'elearning', 'lcbft', 'recommandations'],
    liens=['sapin-2-cartographie-risques-corruption', 'dispositif-alerte-interne-entreprise-50-salaries', 'controle-premier-deuxieme-niveau', 'formation-conformite-e-learning-obligatoire'],
),
dict(
    slug='loi-waserman-lanceurs-alerte-entreprise',
    titre="Loi Waserman : ce qui change pour les lanceurs d'alerte",
    description="Loi n° 2022-401 et décret du 3 octobre 2022 : définition du lanceur d'alerte, canaux, délais, protection. Les obligations des entreprises.",
    h1="Loi Waserman : ce qu'elle change pour les lanceurs d'alerte et les entreprises",
    chapo="La loi n° 2022-401 du 21 mars 2022, dite loi Waserman, a transposé la directive européenne sur la protection des lanceurs d'alerte et refondu le dispositif issu de la loi Sapin II. Son décret d'application du 3 octobre 2022 fixe des délais précis.",
    categorie='conformite', cible='france',
    mots="loi Waserman, lanceur d'alerte entreprise, décret 3 octobre 2022 alerte, protection lanceurs d'alerte France",
    corps="""
## Les apports principaux

### Une définition élargie

Le lanceur d'alerte est une personne physique qui signale ou divulgue, sans contrepartie financière directe et de bonne foi, des informations sur un crime, un délit, une menace ou un préjudice pour l'intérêt général, ou une violation du droit. La condition de « désintéressement » de la loi Sapin II a été remplacée par l'absence de contrepartie financière directe.

### Le libre choix du canal

Le lanceur d'alerte peut désormais choisir entre le signalement interne et le signalement externe auprès d'une autorité compétente (dont le Défenseur des droits), sans obligation de passer d'abord par le canal interne.

### Une protection étendue

La protection couvre aussi les facilitateurs (personnes ou associations qui aident le lanceur d'alerte) et les proches. Les mesures de représailles sont interdites et sanctionnées.

## Les obligations des entreprises

Les entités d'au moins 50 salariés doivent établir une procédure interne de recueil et de traitement des signalements, après consultation des instances de dialogue social. Le décret n° 2022-1284 du 3 octobre 2022 en précise le contenu, notamment :

- un accusé de réception écrit dans un délai de sept jours ouvrés ;
- un retour d'information à l'auteur sur les mesures envisagées ou prises, dans un délai raisonnable n'excédant pas trois mois à compter de l'accusé de réception ;
- la garantie de l'intégrité et de la confidentialité des informations ;
- la diffusion de la procédure par tout moyen assurant une publicité suffisante.

## Organiser le traitement

| Étape | Bonne pratique |
|---|---|
| réception | canal écrit accessible, éventuellement anonyme |
| accusé de réception | dans les sept jours ouvrés, sans révéler d'informations |
| recevabilité | analyse par une personne ou un service impartial |
| enquête | moyens adaptés, confidentialité, droits de la personne visée |
| retour d'information | dans les trois mois |
| clôture | décision motivée, mesures prises |
| conservation | durée limitée, accès restreint |

## Les points de vigilance

- **confidentialité** : l'identité de l'auteur, des personnes visées et des tiers ne doit être divulguée qu'avec consentement ou dans les cas prévus par la loi ;
- **impartialité** : les personnes chargées du traitement ne doivent pas être en conflit d'intérêts ;
- **traçabilité** : chaque étape datée, pour démontrer le respect des délais ;
- **données personnelles** : le traitement des signalements doit respecter le RGPD.

## Un outil adapté

Un canal de signalement en ligne avec accusé de réception, suivi des délais, accès restreint aux personnes habilitées et registre confidentiel permet de respecter ces exigences et de les démontrer, sans exposer l'auteur.
""",
    faq=[
        ("Les signalements anonymes doivent-ils être traités ?", "Ils peuvent être recueillis et traités ; la procédure interne doit préciser les modalités de traitement des signalements anonymes."),
        ("Une PME de 40 salariés doit-elle avoir une procédure ?", "L'obligation vise les entités d'au moins 50 salariés ; en dessous, la mise en place reste possible et recommandée."),
    ],
    modules=['alerte', 'conformite', 'rgpd', 'elearning'],
    liens=['dispositif-alerte-interne-entreprise-50-salaries', 'sapin-2-cartographie-risques-corruption', 'conformite-rgpd-logiciel'],
),
dict(
    slug='dispositif-alerte-interne-entreprise-50-salaries',
    titre="Dispositif d'alerte interne dès 50 salariés : mode d'emploi",
    description="Entreprises de 50 salariés et plus : mettre en place la procédure de signalement, choisir le canal, tenir les délais, protéger les lanceurs.",
    h1="Dispositif d'alerte interne dès 50 salariés : le mode d'emploi",
    chapo="Depuis la loi Sapin II, renforcée par la loi Waserman de 2022, toute entité d'au moins 50 salariés doit disposer d'une procédure interne de recueil et de traitement des signalements. Voici comment la mettre en place sans en faire une usine à gaz.",
    categorie='conformite', cible='france',
    mots="dispositif d'alerte interne 50 salariés, procédure signalement entreprise, canal alerte obligatoire, mettre en place dispositif lanceur d'alerte",
    corps="""
## Qui est concerné

Les entreprises et organismes publics et privés employant au moins 50 salariés ou agents, ainsi que certaines collectivités et administrations. L'obligation porte sur l'établissement d'une procédure interne, définie après consultation des instances de dialogue social.

## Les étapes de mise en place

### 1. Rédiger la procédure

Elle précise : le canal de signalement, les personnes chargées du traitement, les étapes et délais, les garanties de confidentialité, les droits des personnes, la conservation des données et l'information sur les canaux externes.

### 2. Consulter les représentants du personnel

La procédure est établie après consultation des instances de dialogue social, conformément aux règles du droit du travail.

### 3. Choisir le canal

Plateforme en ligne, adresse électronique dédiée, courrier, ligne téléphonique : l'essentiel est que le canal permette des signalements écrits, garantisse la confidentialité et trace les échanges. Une plateforme en ligne facilite le respect des délais et les échanges avec un auteur anonyme.

### 4. Désigner les référents

Une personne ou un service disposant de la compétence, de l'autorité et des moyens nécessaires, sans conflit d'intérêts. Prévoyez un suppléant.

### 5. Diffuser

Affichage, intranet, règlement intérieur, site web, livret d'accueil : la procédure doit être accessible aux salariés, mais aussi selon les cas aux anciens salariés, candidats, prestataires.

### 6. Former les référents

Recevabilité, enquête interne, confidentialité, protection contre les représailles, respect des délais.

## Les délais à respecter

| Étape | Délai |
|---|---|
| accusé de réception écrit | sept jours ouvrés |
| retour d'information sur les mesures envisagées ou prises | trois mois maximum après l'accusé de réception |

## Les erreurs les plus fréquentes

- une simple adresse électronique consultée par plusieurs personnes ;
- des référents en conflit d'intérêts avec les sujets signalés ;
- aucun suivi des délais ;
- un registre des signalements accessible trop largement ;
- une procédure rédigée mais jamais diffusée.

## Mesurer le fonctionnement

Nombre de signalements reçus, délai d'accusé de réception, délai de traitement, proportion de signalements recevables, suites données : ces indicateurs, présentés sans élément identifiant au comité d'audit ou à la direction, montrent que le dispositif vit.

## Articuler avec le programme anticorruption

Pour les entreprises soumises à l'article 17 de la loi Sapin II, le dispositif d'alerte est aussi l'une des huit mesures du programme anticorruption. Un dispositif unique peut répondre aux deux obligations.
""",
    faq=[
        ("Peut-on externaliser le recueil des signalements ?", "Oui, le recueil peut être confié à un prestataire, à condition que les garanties de confidentialité et d'impartialité soient respectées ; le traitement reste de la responsabilité de l'entité."),
        ("Le dispositif d'alerte d'Egalyx garantit-il la confidentialité ?", "Les signalements y sont visibles uniquement des personnes habilitées, avec accusé de réception et suivi des délais de traitement."),
    ],
    modules=['alerte', 'conformite', 'rgpd', 'pilotage'],
    liens=['loi-waserman-lanceurs-alerte-entreprise', 'sapin-2-cartographie-risques-corruption', 'logiciel-grc-pme-eti-france'],
),
dict(
    slug='nis2-france-loi-resilience-entreprises',
    titre="NIS2 en France : où en est la loi Résilience ?",
    description="NIS2 et loi Résilience : état de la transposition en France fin 2026, entités concernées et mesures cyber à préparer dès maintenant.",
    h1="NIS2 en France : où en est la loi Résilience et comment s'y préparer",
    chapo="La directive (UE) 2022/2555, dite NIS2, devait être transposée avant le 17 octobre 2024. La France a pris du retard : le projet de loi Résilience a été adopté en première lecture par l'Assemblée nationale le 17 novembre 2026. Les entreprises concernées ont tout intérêt à se préparer sans attendre.",
    categorie='cybersecurite', cible='france',
    mots="NIS2 France, loi résilience cybersécurité, transposition NIS2, entités essentielles importantes NIS2",
    corps="""
## L'état de la transposition (décembre 2026)

Le projet de loi relatif à la résilience des infrastructures critiques et au renforcement de la cybersécurité transpose trois textes européens : la directive NIS2 sur la cybersécurité, la directive sur la résilience des entités critiques (REC) et le volet de transposition lié au règlement DORA pour le secteur financier. Déposé en octobre 2024, il a été examiné par le Sénat puis par une commission spéciale de l'Assemblée nationale. En juillet 2026, la Commission européenne a saisi la Cour de justice de l'Union européenne contre la France pour défaut de transposition. Le texte a été adopté en première lecture par l'Assemblée nationale le 17 novembre 2026 ; à la date de rédaction de cet article, la procédure parlementaire n'est pas achevée et des décrets d'application seront nécessaires.

## Qui sera concerné

NIS2 élargit fortement le champ par rapport à la directive de 2016 : des milliers d'entités en France, réparties en entités essentielles et entités importantes, dans de nombreux secteurs (énergie, transports, santé, eau, numérique, administrations, gestion des déchets, fabrication de certains produits, services postaux, agroalimentaire…), selon leur taille et leur activité. Des collectivités territoriales sont aussi concernées.

## Ce que la directive exige

### Des mesures de gestion des risques

L'article 21 de la directive impose des mesures techniques, opérationnelles et organisationnelles proportionnées : politiques d'analyse des risques, gestion des incidents, continuité d'activité, sécurité de la chaîne d'approvisionnement, sécurité des systèmes, évaluation de l'efficacité des mesures, hygiène informatique et formation, cryptographie, contrôle d'accès, authentification multifacteur.

### La responsabilité des dirigeants

Les organes de direction approuvent les mesures, supervisent leur mise en œuvre et suivent une formation.

### La notification des incidents

Les incidents importants doivent être notifiés à l'autorité (l'ANSSI en France) selon un calendrier précis : alerte précoce, notification, rapport final.

## Se préparer dès maintenant

| Chantier | Livrable |
|---|---|
| déterminer si l'on est concerné | analyse du secteur, de la taille, de l'activité |
| analyse des risques cyber | risques cotés, intégrés à la cartographie générale |
| mesures de sécurité | plan de mise en conformité par mesure de l'article 21 |
| gestion des incidents | procédure de détection, qualification, notification |
| continuité | plans de continuité et de reprise testés |
| fournisseurs | évaluation de la sécurité des prestataires critiques |
| gouvernance | validation et suivi par la direction, formation des dirigeants |

## Relier cyber et gestion des risques de l'entreprise

NIS2 demande une approche par les risques. Les risques cyber doivent figurer dans la cartographie générale, avec leurs dispositifs de maîtrise, leurs incidents et leurs plans d'action, et remonter à la direction comme les autres risques majeurs.
""",
    faq=[
        ("La loi Résilience est-elle déjà applicable ?", "Pas à la date de rédaction (décembre 2026) : le texte a été adopté en première lecture par l'Assemblée nationale mais la procédure n'est pas terminée, et des décrets d'application sont attendus."),
        ("Une PME peut-elle être concernée ?", "Oui, si elle relève d'un secteur visé et dépasse les seuils de taille, ou si elle est désignée en raison de son rôle ; les PME fournisseurs d'entités concernées seront aussi sollicitées par leurs clients."),
    ],
    modules=['cartographie', 'incidents', 'pca', 'controle_interne', 'plans', 'elearning'],
    liens=['cartographie-risques-cyber', 'dora-gestion-risques-tic-secteur-financier', 'plan-continuite-activite-pca', 'iso-27001-gestion-risques-securite-information'],
),
dict(
    slug='dora-gestion-risques-tic-secteur-financier',
    titre="DORA : gestion des risques TIC dans le secteur financier",
    description="Règlement DORA applicable depuis le 17 janvier 2025 : cadre de gestion des risques TIC, incidents, tests, prestataires. Les attentes et les preuves à réunir.",
    h1="Règlement DORA : organiser la gestion des risques informatiques dans le secteur financier",
    chapo="Le règlement (UE) 2022/2554 sur la résilience opérationnelle numérique du secteur financier, dit DORA, s'applique depuis le 17 janvier 2025. Banques, assurances, sociétés de gestion, établissements de paiement et leurs prestataires informatiques critiques sont concernés.",
    categorie='cybersecurite', cible='france',
    mots="DORA règlement 2022/2554, résilience opérationnelle numérique, gestion risques TIC banque assurance, registre prestataires TIC DORA",
    corps="""
## Un règlement d'application directe

Contrairement à une directive, un règlement européen s'applique directement dans tous les États membres. DORA harmonise les exigences de résilience numérique de la plupart des entités financières de l'Union. En France, l'ACPR et l'AMF en supervisent l'application.

## Les cinq piliers

| Pilier | Exigences principales |
|---|---|
| gestion des risques liés aux TIC | cadre documenté, approuvé par l'organe de direction, revu régulièrement |
| incidents liés aux TIC | classification, déclaration des incidents majeurs aux autorités |
| tests de résilience | programme de tests ; tests de pénétration fondés sur la menace pour certaines entités |
| risque lié aux prestataires TIC | registre d'informations sur les contrats, clauses obligatoires, stratégie de sortie |
| partage d'informations | échanges volontaires sur les menaces |

## Le cadre de gestion des risques TIC

Il couvre l'identification des fonctions et des actifs, la protection et la prévention, la détection des anomalies, la réponse et le rétablissement, l'apprentissage après incident et la communication. L'organe de direction en porte la responsabilité finale et doit se former.

## Les incidents

DORA impose de classer les incidents liés aux TIC selon des critères harmonisés et de déclarer les incidents majeurs à l'autorité compétente, avec une notification initiale, des rapports intermédiaires et un rapport final. Une base d'incidents bien tenue est indispensable pour appliquer la classification de manière cohérente.

## Les prestataires TIC

Les entités financières tiennent un registre des accords contractuels avec leurs prestataires de services TIC et évaluent les risques de concentration. Les contrats doivent comporter des clauses minimales (niveaux de service, localisation des données, droits d'audit, stratégie de sortie).

## Les preuves à réunir

- politique et cadre de gestion des risques TIC approuvés ;
- cartographie des actifs et des fonctions critiques ;
- registre des incidents et rapports transmis ;
- programme de tests et résultats ;
- registre des prestataires et évaluations des risques ;
- procès-verbaux de l'organe de direction ;
- plans de continuité et de reprise testés.

## Articuler DORA avec la gestion des risques opérationnels

Le risque TIC est une composante du risque opérationnel. Le gérer à part, dans un outil séparé, crée des doublons et des incohérences. Les incidents TIC, les risques TIC et les plans d'action ont leur place dans le dispositif global, avec des vues spécifiques pour répondre aux exigences de DORA.
""",
    faq=[
        ("DORA s'applique-t-il aux petites entités financières ?", "Oui, avec un principe de proportionnalité et un cadre simplifié pour certaines entités ; vérifiez la catégorie de votre établissement."),
        ("Les prestataires informatiques sont-ils directement soumis à DORA ?", "Les prestataires désignés comme critiques font l'objet d'une surveillance européenne ; les autres sont concernés à travers les exigences contractuelles imposées par leurs clients financiers."),
    ],
    modules=['cartographie', 'incidents', 'pca', 'controle_interne', 'kri', 'pilotage'],
    liens=['nis2-france-loi-resilience-entreprises', 'cartographie-risques-cyber', 'base-incidents-collecte-pertes', 'evaluation-risques-fournisseurs-tiers'],
),
dict(
    slug='csrd-omnibus-2026-entreprises-concernees',
    titre="CSRD après l'Omnibus 2026 : qui reste concerné ?",
    description="Directive Omnibus de février 2026 : nouveaux seuils CSRD (1 000 salariés, 450 M€), calendrier de transposition et entreprises exclues.",
    h1="CSRD après la directive Omnibus I de 2026 : qui reste concerné et que faire",
    chapo="La directive (UE) 2026/470, dite Omnibus I, publiée au Journal officiel de l'Union le 26 février 2026, a fortement réduit le champ de la CSRD. Environ 80 % des entreprises initialement visées en sortent. Mais les attentes des clients, des banques et des investisseurs demeurent.",
    categorie='gouvernance-rse', cible='france',
    mots="CSRD Omnibus 2026, seuils CSRD 1000 salariés, directive 2026/470, reporting durabilité entreprises concernées",
    corps="""
## Les nouveaux seuils

Après le vote du Parlement européen du 16 décembre 2025 et l'adoption par le Conseil le 24 février 2026, la directive Omnibus I limite la CSRD aux entreprises qui dépassent cumulativement :

- **1 000 salariés** en moyenne sur l'exercice ;
- **450 millions d'euros** de chiffre d'affaires net.

Les PME cotées sont exclues. Des règles spécifiques s'appliquent aux entreprises de pays tiers. Les États membres doivent transposer ces modifications au plus tard le 19 mars 2027.

## Le devoir de vigilance européen aussi réduit

La même directive restreint la directive sur le devoir de vigilance (CS3D) aux entreprises de plus de 5 000 salariés réalisant plus de 1,5 milliard d'euros de chiffre d'affaires mondial, avec une transposition attendue au plus tard le 26 juillet 2028.

## Ce que cela change

| Situation | Conséquence |
|---|---|
| entreprise au-dessus des nouveaux seuils | reporting de durabilité maintenu, sur la base de normes ESRS révisées et simplifiées |
| entreprise sortie du champ | plus d'obligation légale de reporting CSRD |
| PME fournisseur d'une grande entreprise | protégée par un plafond sur les informations que le client peut exiger au titre de la chaîne de valeur |

## Pourquoi ne pas tout arrêter

Les entreprises sorties du champ restent sollicitées :

- par leurs **banques**, qui évaluent les risques climatiques et environnementaux de leurs clients ;
- par leurs **grands clients**, qui doivent documenter leur chaîne de valeur ;
- par les **investisseurs** et les **appels d'offres** publics ou privés ;
- par leurs **salariés** et candidats.

Une démarche volontaire et proportionnée reste un atout commercial.

## Intégrer les risques de durabilité dans la gestion des risques

Quel que soit le statut au regard de la CSRD, les risques climatiques, environnementaux, sociaux et de gouvernance ont leur place dans la cartographie des risques de l'entreprise : risques physiques (inondations, chaleur), risques de transition (réglementation, coût du carbone), risques sociaux (santé et sécurité, conditions de travail chez les fournisseurs), risques de gouvernance (éthique, corruption).

## Une démarche réaliste

1. Vérifier sa situation au regard des nouveaux seuils et de la transposition française.
2. Identifier les demandes réelles des clients et des banques.
3. Intégrer les risques ESG à la cartographie existante.
4. Suivre quelques indicateurs clés, fiables et vérifiables.
5. Documenter les politiques et les actions.
""",
    faq=[
        ("Les entreprises qui avaient commencé leur reporting doivent-elles continuer ?", "Celles qui sortent du champ n'y sont plus obligées une fois la transposition faite, mais les travaux réalisés restent utiles pour répondre aux clients et aux banques."),
        ("Quand les nouveaux seuils s'appliquent-ils en France ?", "Après transposition dans le droit français, que les États membres doivent assurer au plus tard le 19 mars 2027."),
    ],
    modules=['cartographie', 'kri', 'plans', 'pilotage'],
    liens=['cartographie-risques-climat-esg', 'devoir-de-vigilance-cartographie-risques', 'esg-criteres-extra-financiers'],
),
dict(
    slug='devoir-de-vigilance-cartographie-risques',
    titre="Devoir de vigilance : construire la cartographie des risques",
    description="Loi de 2017 et directive européenne révisée : qui est concerné et comment construire la cartographie des risques du devoir de vigilance.",
    h1="Devoir de vigilance : construire la cartographie des risques d'atteintes graves",
    chapo="La loi française n° 2017-399 du 27 mars 2017 impose aux plus grandes sociétés un plan de vigilance dont la cartographie des risques est le premier élément. La directive européenne CS3D, révisée en 2026, en reprend la logique pour les très grands groupes.",
    categorie='gouvernance-rse', cible='france',
    mots="devoir de vigilance cartographie, plan de vigilance loi 2017, CS3D cartographie risques, droits humains chaîne d'approvisionnement",
    corps="""
## Qui est concerné en France

La loi n° 2017-399 relative au devoir de vigilance des sociétés mères et des entreprises donneuses d'ordre s'applique aux sociétés qui emploient, à la clôture de deux exercices consécutifs, au moins 5 000 salariés en leur sein et dans leurs filiales françaises, ou au moins 10 000 salariés en incluant leurs filiales à l'étranger. Elles doivent établir, publier et mettre en œuvre un plan de vigilance.

Au niveau européen, la directive sur le devoir de vigilance (CS3D), modifiée par la directive Omnibus I de 2026, vise désormais les entreprises de plus de 5 000 salariés et 1,5 milliard d'euros de chiffre d'affaires mondial, avec une transposition attendue au plus tard en juillet 2028.

## Le contenu du plan de vigilance

Le plan comporte des mesures de vigilance raisonnable propres à identifier les risques et à prévenir les atteintes graves aux droits humains et aux libertés fondamentales, à la santé et à la sécurité des personnes et à l'environnement, résultant des activités de la société, de ses filiales et de ses sous-traitants et fournisseurs avec lesquels elle entretient une relation commerciale établie :

1. une cartographie des risques ;
2. des procédures d'évaluation régulière des filiales, sous-traitants et fournisseurs ;
3. des actions adaptées d'atténuation et de prévention ;
4. un mécanisme d'alerte et de recueil des signalements ;
5. un dispositif de suivi des mesures et d'évaluation de leur efficacité.

## Construire la cartographie

### Changer de regard

La cartographie de vigilance évalue les risques pour les personnes et l'environnement (les « atteintes »), pas seulement les risques pour l'entreprise. Un même événement peut être faible pour l'entreprise et grave pour les personnes concernées.

### Les axes d'analyse

| Axe | Questions |
|---|---|
| activités propres | sites, procédés, effectifs, conditions de travail |
| filiales | pays, secteurs, taille |
| fournisseurs et sous-traitants | catégories d'achat, pays d'origine, rang |
| thèmes | travail forcé, travail des enfants, santé-sécurité, liberté syndicale, pollution, biodiversité, climat, droits des communautés |

### La hiérarchisation

Gravité (ampleur, étendue, caractère irrémédiable) et probabilité, avec une attention particulière aux atteintes les plus graves.

## Les difficultés concrètes

- la visibilité limitée au-delà des fournisseurs de premier rang ;
- la multiplicité des fournisseurs ;
- l'articulation avec les cartographies existantes (achats responsables, anticorruption, sécurité) ;
- le suivi de l'efficacité des mesures dans le temps.

## L'apport d'un outil de gestion des risques

Cartographie, évaluations des fournisseurs, plans d'action, signalements et indicateurs de suivi dans un même dispositif permettent de démontrer la mise en œuvre effective du plan, qui est ce que les juges examinent en cas de contentieux.
""",
    faq=[
        ("Une entreprise de 1 000 salariés est-elle concernée par la loi française ?", "Non, sauf si elle dépasse les seuils de 5 000 salariés (avec filiales françaises) ou 10 000 salariés (avec filiales étrangères). Elle peut toutefois être sollicitée par ses clients soumis au devoir de vigilance."),
        ("La cartographie de vigilance peut-elle être intégrée à la cartographie générale ?", "Oui, à condition de conserver l'évaluation spécifique des atteintes aux personnes et à l'environnement."),
    ],
    modules=['cartographie', 'lcbft', 'alerte', 'plans', 'kri'],
    liens=['csrd-omnibus-2026-entreprises-concernees', 'evaluation-risques-fournisseurs-tiers', 'cartographie-risques-climat-esg'],
),
dict(
    slug='controle-interne-comptable-financier-secteur-public',
    titre="Contrôle interne comptable et financier dans le public",
    description="Administrations, établissements publics, collectivités : organiser le contrôle interne budgétaire et comptable et préparer la certification.",
    h1="Contrôle interne comptable et financier dans le secteur public : la méthode",
    chapo="Dans le secteur public français, le contrôle interne budgétaire et comptable vise la qualité des comptes et la soutenabilité budgétaire. Il est prévu par le décret relatif à la gestion budgétaire et comptable publique et devient indispensable dans la perspective de la certification des comptes.",
    categorie='controle-interne', cible='france',
    mots="contrôle interne comptable secteur public, contrôle interne budgétaire GBCP, CICF collectivités, certification des comptes publics",
    corps="""
## Le cadre

Le décret n° 2012-1246 du 7 novembre 2012 relatif à la gestion budgétaire et comptable publique (GBCP) prévoit que chaque organisme met en place un dispositif de contrôle interne budgétaire et de contrôle interne comptable. Le contrôle interne comptable a pour objet la maîtrise des risques afférents à la poursuite des objectifs de qualité des comptes ; le contrôle interne budgétaire, la qualité de la comptabilité budgétaire et la soutenabilité de la programmation et de son exécution. Les collectivités territoriales développent de leur côté le contrôle interne comptable et financier, notamment dans la perspective de la fiabilisation et de la certification des comptes.

## Les trois piliers

### Une organisation

Qui fait quoi : ordonnateur, comptable, services gestionnaires, avec des responsabilités, des délégations et une séparation des tâches clairement documentées.

### Une documentation

Procédures, modes opératoires, organigrammes fonctionnels nominatifs, pour chaque processus (dépense, recette, paie, immobilisations, subventions).

### Une traçabilité

Toute opération doit pouvoir être retracée de son origine à sa comptabilisation, avec les contrôles réalisés.

## La cartographie des risques comptables et budgétaires

| Processus | Risques typiques |
|---|---|
| commande publique et dépense | service fait non vérifié, doublons de paiement, rattachement à l'exercice |
| recettes | titres non émis, non-recouvrement, prescription |
| paie | erreurs de calcul, agents sans service fait, rappels mal calculés |
| immobilisations | biens non inventoriés, amortissements erronés |
| subventions versées | conditions non vérifiées, absence de justification d'emploi |
| clôture | charges et produits non rattachés, provisions non constituées |

## Le plan d'action

À partir de la cartographie, l'organisme définit les contrôles à mettre en place ou à renforcer, avec responsables et échéances, puis évalue périodiquement leur efficacité. Le dispositif est piloté par une instance (comité de contrôle interne ou d'audit) qui suit les risques majeurs et l'avancement du plan.

## L'articulation avec l'audit interne

L'audit interne évalue l'efficacité du contrôle interne budgétaire et comptable. Dans les ministères, la mission ministérielle d'audit interne s'inscrit dans la politique d'audit interne de l'État ; dans les établissements et collectivités, des fonctions d'audit se développent.

## Les écueils

- une cartographie théorique sans lien avec les anomalies réelles ;
- des contrôles documentés sur le papier mais non tracés ;
- un pilotage ponctuel, à l'approche d'une revue externe.

## Ce qu'apporte un outil

Cartographie, référentiel de contrôles, résultats des contrôles, anomalies et plan d'action dans un même outil : l'organisme pilote son dispositif en continu et présente un état fiable lors des revues des commissaires aux comptes, de la Cour des comptes ou des chambres régionales.
""",
    faq=[
        ("Le contrôle interne comptable est-il réservé au comptable public ?", "Non : il concerne toute la chaîne, des services gestionnaires à l'ordonnateur et au comptable."),
        ("Par quel processus commencer ?", "Par ceux qui pèsent le plus dans les comptes ou présentent le plus d'anomalies : dépense, paie, recettes, immobilisations."),
    ],
    modules=['controle_interne', 'cartographie', 'processus', 'analyse', 'audit', 'plans'],
    liens=['cour-des-comptes-preparer-controle', 'separation-des-taches-matrice', 'controle-interne-collectivites-france'],
),
dict(
    slug='arrete-3-novembre-2014-controle-interne-banques',
    titre="Arrêté du 3 novembre 2014 : contrôle interne bancaire",
    description="Banques et prestataires de services de paiement : les principes de l'arrêté du 3 novembre 2014 sur le contrôle interne et comment les outiller.",
    h1="Arrêté du 3 novembre 2014 : les principes du contrôle interne bancaire et leur mise en œuvre",
    chapo="En France, l'arrêté du 3 novembre 2014 relatif au contrôle interne des entreprises du secteur de la banque, des services de paiement et des services d'investissement soumises au contrôle de l'ACPR est le texte de référence. Il structure le dispositif de contrôle des établissements.",
    categorie='controle-interne', cible='france',
    mots="arrêté 3 novembre 2014 contrôle interne, contrôle interne banque ACPR, contrôle permanent contrôle périodique banque France, risque opérationnel arrêté 2014",
    corps="""
## Le champ d'application

L'arrêté s'applique aux établissements de crédit, sociétés de financement, entreprises d'investissement, établissements de paiement et de monnaie électronique, et autres entités soumises au contrôle de l'Autorité de contrôle prudentiel et de résolution (ACPR), avec des aménagements selon la taille et la nature des activités.

## Les composantes du dispositif

### Le système de contrôle des opérations et des procédures internes

Avec deux composantes distinctes : le **contrôle permanent**, exercé par des agents dédiés et par les opérationnels, et le **contrôle périodique**, exercé par des agents distincts sous forme d'enquêtes (audit interne, inspection).

### L'organisation comptable et du traitement de l'information

Piste d'audit, exhaustivité, qualité et fiabilité de l'information comptable et financière.

### Les systèmes de mesure des risques et des résultats

Crédit, marché, taux, liquidité, règlement, risque opérationnel, non-conformité, et risques liés à l'externalisation.

### Les systèmes de surveillance et de maîtrise des risques

Limites, procédures d'alerte, gestion des incidents significatifs.

### La documentation et l'information

Information régulière de l'organe de surveillance et des dirigeants effectifs, rapports annuels transmis à l'ACPR.

## Les fonctions clés

| Fonction | Rôle |
|---|---|
| gestion des risques | vision globale et transversale des risques |
| conformité | prévention du risque de non-conformité |
| contrôle périodique | évaluation de l'ensemble du dispositif |
| contrôle permanent | vérification continue des opérations |

## Les exigences sur les incidents

Les incidents significatifs, au regard de critères fixés par l'établissement, doivent être portés à la connaissance des dirigeants effectifs et de l'organe de surveillance. Cela suppose une collecte homogène et une qualification rigoureuse des incidents.

## L'externalisation

Les prestations de services essentielles externalisées restent sous la responsabilité de l'établissement, qui doit en maîtriser les risques par des contrats adaptés, des contrôles et des plans de continuité. Ce volet rejoint les exigences du règlement DORA pour les prestataires informatiques.

## Outiller le dispositif

Un outil unique pour la cartographie des risques, le référentiel de contrôles, les résultats du contrôle permanent, la base d'incidents, les missions du contrôle périodique et le suivi des recommandations permet de produire les rapports réglementaires et l'information de l'organe de surveillance sans consolidation manuelle, avec une piste d'audit complète.
""",
    faq=[
        ("L'arrêté s'applique-t-il aux petites sociétés de financement ?", "Oui, avec un principe de proportionnalité ; certaines dispositions sont allégées selon la taille et la nature des activités."),
        ("Comment définir un incident significatif ?", "Chaque établissement fixe ses propres critères (seuils financiers, impact sur la clientèle, réputation), validés par ses instances, et les applique de manière cohérente."),
    ],
    modules=['controle_interne', 'cartographie', 'incidents', 'audit', 'recommandations', 'kri', 'pilotage'],
    liens=['dora-gestion-risques-tic-secteur-financier', 'base-incidents-collecte-pertes', 'controle-premier-deuxieme-niveau', 'circulaire-03-2017-cb-c-controle-interne-banques-umoa'],
),
]
