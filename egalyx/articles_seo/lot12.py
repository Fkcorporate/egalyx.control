"""Lot 12 — KRI, gouvernance des risques, familles de risques."""

ARTICLES = [
dict(
    slug='kri-exemples-par-processus',
    titre="KRI : 40 exemples d'indicateurs de risque par processus",
    description="Achats, trésorerie, RH, informatique, ventes, conformité : quarante exemples d'indicateurs clés de risque (KRI) classés par processus, avec leur logique.",
    h1="Indicateurs clés de risque : quarante exemples classés par processus",
    chapo="Le plus difficile, avec les KRI, est souvent de trouver les bons. Voici quarante exemples éprouvés, classés par processus, à adapter à votre activité et à relier à vos risques majeurs.",
    categorie='kri', cible='tous',
    mots="exemples KRI, indicateurs clés de risque exemples, liste KRI, key risk indicators exemples",
    corps="""
## Rappel : ce qu'est un bon KRI

Un KRI mesure l'exposition à un risque ou signale sa dégradation, idéalement avant que le risque ne se matérialise. Il est relié à un risque de la cartographie, mesurable régulièrement, et assorti de seuils.

## Achats

1. part des achats sans mise en concurrence ;
2. nombre de fournisseurs créés dans le mois ;
3. modifications de coordonnées bancaires fournisseurs ;
4. factures sans commande préalable ;
5. concentration sur le premier fournisseur.

## Trésorerie

6. rapprochements bancaires en retard ;
7. montant des suspens de plus de 90 jours ;
8. écarts constatés aux inventaires de caisse ;
9. paiements urgents hors procédure ;
10. jours de trésorerie disponible.

## Ventes et clients

11. créances échues de plus de 90 jours ;
12. taux d'avoirs sur chiffre d'affaires ;
13. réclamations clients ;
14. concentration sur le premier client ;
15. dépassements de limites de crédit.

## Ressources humaines

16. taux de rotation sur les postes clés ;
17. postes clés sans successeur identifié ;
18. heures supplémentaires par service ;
19. absentéisme ;
20. formations obligatoires non réalisées.

## Systèmes d'information

21. comptes utilisateurs orphelins ;
22. correctifs de sécurité critiques non appliqués ;
23. incidents de sécurité ;
24. taux de réussite des sauvegardes ;
25. disponibilité des applications critiques.

## Conformité

26. dossiers clients incomplets (KYC) ;
27. alertes de criblage non traitées dans les délais ;
28. signalements reçus par le dispositif d'alerte ;
29. obligations réglementaires en retard ;
30. recommandations du superviseur en retard.

## Opérations et production

31. taux de non-conformité produit ;
32. arrêts de production non planifiés ;
33. ruptures de stock ;
34. accidents du travail ;
35. délais de livraison dépassés.

## Gouvernance et pilotage

36. recommandations d'audit en retard ;
37. contrôles clés non exécutés ;
38. incidents significatifs dans le trimestre ;
39. risques hors appétence ;
40. plans d'action en retard.

## Choisir parmi ces exemples

Ne prenez pas les quarante. Partez de vos dix risques majeurs et retenez un ou deux KRI par risque, en vérifiant que la donnée est disponible et fiable. Un tableau de quinze à vingt KRI bien suivis vaut mieux qu'une liste de cent indicateurs que personne ne lit.
""",
    faq=[
        ("Combien de KRI suivre ?", "Quinze à vingt KRI au niveau de la direction générale est un ordre de grandeur courant ; davantage au niveau opérationnel."),
        ("Un KRI peut-il servir pour plusieurs risques ?", "Oui, mais il faut alors préciser sa contribution à chacun dans l'analyse."),
    ],
    modules=['kri', 'cartographie', 'pilotage', 'alerte'],
    liens=['seuils-kri-alerte', 'indicateurs-risques-kri', 'logiciel-kri-tableau-de-bord-risques', 'appetence-au-risque-definir'],
),
dict(
    slug='seuils-kri-alerte',
    titre="Seuils des KRI : comment fixer les niveaux d'alerte",
    description="Seuils vert, orange, rouge : fixer les seuils des indicateurs de risque (historique, appétence, réglementation) et organiser l'escalade.",
    h1="Seuils des KRI : fixer les niveaux d'alerte et organiser l'escalade",
    chapo="Un indicateur sans seuil est une statistique. C'est le seuil qui transforme un KRI en outil de pilotage : il dit quand s'inquiéter, et qui doit agir.",
    categorie='kri', cible='tous',
    mots="seuils KRI, seuil d'alerte indicateur, limites de risque, escalade KRI, feux tricolores indicateurs",
    corps="""
## Les trois zones

| Zone | Signification | Action |
|---|---|---|
| verte | dans l'appétence | suivi normal |
| orange | zone de vigilance | analyse, plan d'action si la tendance persiste |
| rouge | hors tolérance | escalade, plan d'action obligatoire |

## Les méthodes pour fixer les seuils

### À partir de l'historique

Observer la valeur de l'indicateur sur douze à vingt-quatre mois : la zone verte correspond au fonctionnement normal, l'orange à des écarts inhabituels, le rouge aux valeurs observées lors d'incidents.

### À partir de l'appétence au risque

Si la direction a fixé une tolérance (par exemple, pas plus de 2 % de créances de plus de 90 jours), le seuil rouge en découle, et le seuil orange est fixé en dessous pour laisser le temps de réagir.

### À partir d'exigences externes

Ratios réglementaires, engagements contractuels, normes : le seuil interne est fixé avec une marge par rapport à l'exigence externe.

### À partir du jugement d'expert

Pour un nouvel indicateur sans historique, on fixe des seuils provisoires, revus après quelques mois.

## L'escalade

Définissez pour chaque zone qui est informé et dans quel délai :

- orange : propriétaire du risque, fonction risques ;
- rouge : direction concernée, direction générale ; comité des risques pour les KRI majeurs.

L'escalade doit déboucher sur une décision : plan d'action, acceptation temporaire motivée, révision de l'appétence.

## Les erreurs fréquentes

- des seuils fixés pour que tout soit vert ;
- des seuils jamais revus ;
- une alerte rouge qui dure des mois sans plan d'action ;
- des seuils incohérents avec l'appétence affichée.

## La tendance compte autant que le niveau

Un indicateur vert qui se dégrade trois mois de suite mérite attention. Affichez la tendance à côté de la couleur, et prévoyez une règle (par exemple : trois dégradations successives déclenchent une analyse).

## Automatiser les alertes

Lorsque les KRI sont saisis ou importés dans un outil, le franchissement d'un seuil peut déclencher une notification au propriétaire et apparaître dans le tableau de bord. Le comité voit les indicateurs en zone rouge et les plans d'action associés, sans attendre le reporting trimestriel.
""",
    faq=[
        ("Faut-il des seuils identiques pour toutes les entités ?", "Pas nécessairement : les seuils peuvent être adaptés à la taille et à l'activité de chaque entité, dans un cadre commun."),
        ("À quelle fréquence revoir les seuils ?", "Une revue annuelle, en même temps que l'appétence au risque, est une bonne pratique."),
    ],
    modules=['kri', 'alerte', 'pilotage', 'plans'],
    liens=['kri-exemples-par-processus', 'appetence-au-risque-definir', 'logiciel-kri-tableau-de-bord-risques'],
),
dict(
    slug='comite-des-risques-role',
    titre="Comité des risques : rôle, composition et ordre du jour",
    description="Comité des risques du conseil ou comité de direction des risques : missions, composition, fréquence, ordre du jour type et informations à lui présenter.",
    h1="Comité des risques : rôle, composition et ordre du jour type",
    chapo="Le comité des risques est l'instance où la direction et le conseil examinent le profil de risque de l'organisation et décident. Bien organisé, il est un vrai lieu de pilotage ; mal préparé, il devient une chambre d'enregistrement.",
    categorie='gestion-des-risques', cible='tous',
    mots="comité des risques, rôle comité des risques, ordre du jour comité des risques, gouvernance des risques",
    corps="""
## Deux niveaux à distinguer

- **Le comité des risques du conseil** (émanation du conseil d'administration) : il conseille le conseil sur la stratégie et l'appétence au risque, et surveille leur mise en œuvre. Dans les banques, il est souvent exigé par la réglementation.
- **Le comité des risques de direction** : il réunit la direction générale et les responsables concernés pour piloter les risques au quotidien.

Dans les organisations plus petites, un seul comité, ou le comité d'audit, couvre ces sujets.

## Les missions

- examiner la cartographie des risques et son évolution ;
- proposer ou valider l'appétence au risque et les limites ;
- suivre les KRI et les dépassements ;
- examiner les incidents significatifs ;
- suivre les plans d'action sur les risques majeurs ;
- examiner les risques émergents ;
- rendre compte au conseil.

## La composition

Pour un comité du conseil : administrateurs, dont des indépendants, avec des compétences en risques et dans l'activité. Le directeur des risques y présente ses travaux et peut être entendu sans la direction générale.

## L'ordre du jour type

1. Suivi des décisions de la séance précédente.
2. Profil de risque : risques majeurs, évolution, risques hors appétence.
3. KRI : indicateurs en alerte et plans d'action.
4. Incidents significatifs de la période.
5. Point sur un risque particulier (revue approfondie).
6. Risques émergents.
7. Décisions à prendre.

## La revue approfondie

Consacrer chaque séance à un risque particulier (cybersécurité, crédit, conformité, continuité), présenté par son propriétaire, est une bonne pratique : le comité comprend mieux les risques et responsabilise les propriétaires.

## Les procès-verbaux

Les procès-verbaux doivent faire apparaître les questions posées, les décisions et les demandes de suivi. Ils sont examinés par les superviseurs et les auditeurs.

## Préparer sans s'épuiser

La préparation d'un comité absorbe souvent une semaine de la fonction risques. Avec une cartographie, des KRI, des incidents et des plans d'action tenus dans le même outil, le dossier du comité se produit à partir des données à jour, et le temps gagné se consacre à l'analyse.
""",
    faq=[
        ("Comité d'audit et comité des risques peuvent-ils être fusionnés ?", "Oui dans de nombreuses organisations ; certaines réglementations, notamment bancaires, peuvent exiger deux comités distincts selon la taille."),
        ("À quelle fréquence réunir le comité des risques ?", "Au moins trimestriellement est une pratique courante."),
    ],
    modules=['pilotage', 'cartographie', 'kri', 'incidents', 'plans'],
    liens=['gouvernance-conseil-administration-risques', 'appetence-au-risque-definir', 'tableau-de-bord-comite-audit-indicateurs', 'seuils-kri-alerte'],
),
dict(
    slug='gouvernance-conseil-administration-risques',
    titre="Conseil d'administration et risques : rôle et bonnes pratiques",
    description="Responsabilités du conseil en matière de risques et de contrôle interne, informations à recevoir, questions à poser, et rôle des comités spécialisés.",
    h1="Le conseil d'administration face aux risques : rôle et bonnes pratiques",
    chapo="Le conseil d'administration n'a pas à gérer les risques, mais il doit s'assurer qu'ils sont gérés. Pour cela, il a besoin d'une information claire et de poser les bonnes questions.",
    categorie='gouvernance-rse', cible='tous',
    mots="conseil d'administration gestion des risques, rôle du conseil contrôle interne, gouvernance des risques, administrateurs risques",
    corps="""
## Les responsabilités du conseil

- approuver la stratégie et l'appétence au risque ;
- s'assurer que la direction a mis en place un dispositif de gestion des risques et de contrôle interne adapté ;
- surveiller les risques majeurs et leur évolution ;
- garantir l'indépendance et les moyens des fonctions de contrôle (audit interne, risques, conformité) ;
- rendre compte aux actionnaires.

Dans les sociétés anonymes de l'espace OHADA, le comité d'audit prévu par l'Acte uniforme révisé assiste le conseil sur ces sujets ; en France, le code de commerce confie au comité d'audit le suivi de l'efficacité des systèmes de contrôle interne et de gestion des risques.

## Les informations à recevoir

- la cartographie des risques majeurs, au moins annuellement ;
- les indicateurs de risque clés et les dépassements de l'appétence ;
- les incidents significatifs ;
- le plan et les résultats de l'audit interne ;
- l'état des recommandations ;
- les rapports des superviseurs et des commissaires aux comptes.

## Les questions qu'un administrateur devrait poser

1. Quels sont nos cinq risques majeurs, et comment ont-ils évolué ?
2. Quels risques sont hors de notre appétence, et que faisons-nous ?
3. Quels incidents significatifs sont survenus, et qu'en avons-nous appris ?
4. Les fonctions de contrôle ont-elles les moyens et l'indépendance nécessaires ?
5. Quelles recommandations majeures sont en retard, et pourquoi ?
6. Quels risques émergents nous préoccupent ?

## Les bonnes pratiques

- au moins une séance par an consacrée aux risques et à la stratégie ;
- des administrateurs indépendants compétents en risques et en audit ;
- des entretiens réguliers du comité d'audit avec le responsable de l'audit interne, hors présence de la direction ;
- la formation des administrateurs aux risques de l'activité ;
- une évaluation périodique du fonctionnement du conseil.

## Dans les entreprises publiques

Pour les sociétés d'État et établissements publics, le conseil exerce ces responsabilités aux côtés de la tutelle. La qualité de l'information transmise au conseil et à la tutelle est un enjeu de bonne gouvernance.

## Une information fiable et synthétique

Un tableau de bord stable, issu directement du dispositif de gestion des risques, est le meilleur moyen de donner au conseil une vision fidèle, séance après séance.
""",
    faq=[
        ("Le conseil est-il responsable du contrôle interne ?", "La direction met en œuvre le contrôle interne ; le conseil en surveille l'efficacité."),
        ("Les administrateurs doivent-ils être formés aux risques ?", "C'est une bonne pratique, et une exigence de compétence collective dans certains secteurs régulés."),
    ],
    modules=['pilotage', 'cartographie', 'audit', 'recommandations'],
    liens=['comite-des-risques-role', 'ohada-comite-audit-societe-anonyme', 'comite-audit-france-missions-code-commerce', 'gouvernance-entreprises-publiques-afrique'],
),
dict(
    slug='risques-strategiques-pilotage',
    titre="Risques stratégiques : les identifier et les piloter",
    description="Concurrence, réglementation, technologie, dépendances, exécution : identifier les risques stratégiques, les relier aux objectifs et les suivre.",
    h1="Risques stratégiques : les identifier, les relier aux objectifs et les piloter",
    chapo="Les risques qui menacent le plus une organisation sont souvent stratégiques : un marché qui se retourne, une réglementation qui change, un projet clé qui échoue. Ils sont pourtant souvent absents des cartographies, centrées sur les processus.",
    categorie='gestion-des-risques', cible='tous',
    mots="risques stratégiques, identifier risques stratégiques, ERM stratégie, plan stratégique risques",
    corps="""
## Qu'est-ce qu'un risque stratégique

Un événement ou une évolution qui peut empêcher l'organisation d'atteindre ses objectifs stratégiques ou remettre en cause son modèle. Les familles les plus courantes :

| Famille | Exemples |
|---|---|
| marché | baisse de la demande, arrivée d'un concurrent, guerre des prix |
| réglementaire et politique | nouvelle réglementation, changement fiscal, instabilité |
| technologique | rupture technologique, retard de transformation numérique |
| dépendances | client, fournisseur, bailleur ou financement unique |
| exécution | échec d'un projet majeur, d'une acquisition, d'une implantation |
| ressources | perte de dirigeants clés, difficulté à recruter |
| réputation | perte de confiance des clients ou des autorités |

## Partir des objectifs

La méthode la plus efficace part du plan stratégique : pour chaque objectif, quels événements pourraient l'empêcher ? Cela garantit que les risques identifiés sont ceux qui comptent pour la direction.

## Les outils d'identification

- entretiens avec les membres de la direction et du conseil ;
- analyse de l'environnement (PESTEL) ;
- analyse des forces, faiblesses, opportunités et menaces ;
- scénarios : que se passe-t-il si le premier client part ? si le financement est retardé de six mois ?

## L'évaluation

Les échelles d'impact habituelles (financier, opérationnel) s'adaptent : l'impact se mesure en écart par rapport aux objectifs stratégiques (chiffre d'affaires, part de marché, calendrier du plan). La probabilité est souvent remplacée par une appréciation de la plausibilité sur l'horizon du plan.

## Le suivi

- un propriétaire au niveau de la direction générale ;
- des indicateurs avancés (part du premier client, carnet de commandes, avancement du projet clé) ;
- une revue au comité des risques ou au conseil au moins annuelle, lors de la revue de la stratégie ;
- des plans de réponse : diversification, scénarios alternatifs, couverture.

## Relier stratégie et cartographie

L'intérêt d'un outil de gestion des risques est de faire cohabiter les risques stratégiques et opérationnels dans une même cartographie, avec des liens : un risque opérationnel (défaillance du système de facturation) peut alimenter un risque stratégique (perte de clients). Le tableau de bord stratégique de la direction en découle.
""",
    faq=[
        ("Qui doit identifier les risques stratégiques ?", "La direction générale et le conseil, avec l'appui de la fonction risques."),
        ("Les opportunités ont-elles leur place dans la cartographie ?", "Certains référentiels, comme l'ISO 31000 et le COSO ERM, intègrent l'idée que le risque a des effets positifs et négatifs ; on peut les suivre à part."),
    ],
    modules=['cartographie', 'pilotage', 'kri', 'plans'],
    liens=['appetence-au-risque-definir', 'gouvernance-conseil-administration-risques', 'risques-projets-grands-chantiers', 'comite-des-risques-role'],
),
dict(
    slug='risques-projets-grands-chantiers',
    titre="Risques projets : maîtriser les grands projets et chantiers",
    description="Registre des risques, revues aux jalons, indicateurs de dérive, contrôle des avenants : maîtriser les risques des grands projets.",
    h1="Risques des grands projets et chantiers : une méthode de maîtrise",
    chapo="Dépassements de coûts, retards, défauts de qualité, litiges : les grands projets concentrent des risques importants. Une gestion des risques intégrée au pilotage du projet permet de les anticiper.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques projets, gestion des risques projet, risques chantier, grands projets d'investissement, registre des risques projet",
    corps="""
## Les risques typiques

| Phase | Risques |
|---|---|
| préparation | études insuffisantes, estimation sous-évaluée, foncier non sécurisé |
| passation | procédure contestée, offre anormalement basse, entreprise sans capacité |
| exécution | retards, défauts de qualité, avenants multiples, sécurité du chantier |
| financement | décaissements retardés, change, hausse des prix des matériaux |
| réception | réserves non levées, garanties non mises en œuvre |
| environnement et social | réinstallation, nuisances, conflits avec les riverains |

## Le registre des risques projet

Un registre propre au projet, tenu par le chef de projet et revu à chaque comité de pilotage :

- risque, cause, conséquence ;
- probabilité et impact (coût, délai, qualité) ;
- propriétaire ;
- mesures de réduction et réserve pour aléas ;
- statut.

## Les revues aux jalons

À chaque jalon (fin des études, attribution, mi-parcours, réception), une revue formelle examine les risques, l'avancement physique et financier, et décide de la poursuite ou des ajustements.

## Les indicateurs de dérive

- écart entre avancement physique et avancement financier ;
- consommation de la réserve pour aléas ;
- nombre et montant cumulé des avenants ;
- retard sur le chemin critique ;
- réserves de qualité non levées.

## Le contrôle des avenants

Les avenants sont un point de vigilance majeur : ils peuvent masquer une sous-estimation initiale ou des arrangements. Chaque avenant doit être justifié, chiffré par une personne indépendante, et validé au bon niveau. Un cumul d'avenants important est un signal à examiner par le contrôle et l'audit.

## Le suivi à distance

Pour les maîtres d'ouvrage qui suivent des chantiers éloignés (infrastructures routières, bâtiments en région, projets pour la diaspora), les preuves d'avancement (photos géolocalisées et datées, procès-verbaux, rapports de mission) sont des éléments clés de maîtrise.

## Relier projet et cartographie de l'organisation

Les risques majeurs de chaque projet remontent dans la cartographie de l'organisation, ce qui permet à la direction de voir l'exposition globale de son portefeuille de projets et à l'audit interne de prioriser ses missions.
""",
    faq=[
        ("Faut-il un registre des risques pour chaque projet ?", "Pour les projets significatifs, oui ; il fait partie des bonnes pratiques de gestion de projet."),
        ("Qui suit les risques d'un projet ?", "Le chef de projet, avec une revue par le comité de pilotage et, pour les projets majeurs, par la fonction risques."),
    ],
    modules=['cartographie', 'plans', 'kri', 'pilotage', 'audit'],
    liens=['risques-strategiques-pilotage', 'marches-publics-risques-fraude-controles', 'gestion-risques-btp-afrique'],
),
dict(
    slug='risque-credit-clients-impayes',
    titre="Risque client et impayés : prévenir et piloter le recouvrement",
    description="Limites de crédit, analyse de solvabilité, relances, provisions, indicateurs de créances échues : maîtriser le risque de crédit client dans une entreprise.",
    h1="Risque client et impayés : prévention, recouvrement et pilotage",
    chapo="Pour beaucoup d'entreprises, notamment les PME, les impayés sont le risque qui menace le plus directement la trésorerie. Leur maîtrise repose sur des règles simples, appliquées avec constance.",
    categorie='gestion-des-risques', cible='tous',
    mots="risque client, gestion des impayés, risque de crédit client, recouvrement créances, limite de crédit client",
    corps="""
## Avant la vente

- analyse du client : existence légale, solidité financière, historique de paiement ;
- fixation d'une limite de crédit (encours maximal) et de conditions de paiement ;
- garanties pour les clients risqués : acompte, caution, lettre de crédit ;
- validation des dérogations par une personne habilitée.

## Pendant la relation

- blocage automatique des commandes au-delà de la limite ;
- facturation rapide et exacte (une facture contestée est une facture payée en retard) ;
- suivi des échéances ;
- revue périodique des limites.

## Le recouvrement

| Étape | Délai indicatif | Action |
|---|---|---|
| préventif | avant l'échéance | rappel |
| relance 1 | quelques jours après l'échéance | courriel, appel |
| relance 2 | 15 à 30 jours | lettre, appel du responsable |
| mise en demeure | 30 à 60 jours | courrier formel, suspension des livraisons |
| contentieux | au-delà | procédure de recouvrement |

Les délais sont fixés par chaque entreprise selon ses usages et les règles applicables.

## Les indicateurs

- délai moyen de paiement des clients ;
- créances échues par tranche d'ancienneté (0–30, 31–90, plus de 90 jours) ;
- part des dix premiers clients dans l'encours ;
- taux de dépassement des limites ;
- pertes sur créances.

## Les points de contrôle interne

- séparation entre la vente, la facturation et l'encaissement ;
- contrôle des avoirs (qui les émet, pourquoi, validation) ;
- rapprochement des encaissements et des factures ;
- revue des créances anciennes et des provisions avec le directeur financier.

## Le secteur public comme client

Les retards de paiement de l'État et des entreprises publiques pèsent sur de nombreuses entreprises en Afrique. Le suivi spécifique de ces créances (délais, procédures de liquidation et d'ordonnancement, relances) est un enjeu de trésorerie à part entière.

## Le piloter comme un risque

Le risque client a sa place dans la cartographie des risques, avec ses KRI et ses seuils : la dégradation des créances échues déclenche une alerte et un plan d'action, au lieu d'être découverte à la clôture.
""",
    faq=[
        ("Comment fixer une limite de crédit client ?", "À partir de l'analyse financière du client, de son historique de paiement et du volume d'affaires attendu, avec une révision périodique."),
        ("Faut-il provisionner les créances douteuses ?", "Oui, selon les règles comptables applicables (SYSCOHADA, plan comptable français), lorsque le recouvrement devient incertain."),
    ],
    modules=['cartographie', 'kri', 'controle_interne', 'plans'],
    liens=['kri-exemples-par-processus', 'seuils-kri-alerte', 'controle-caisse-tresorerie'],
),
dict(
    slug='risque-juridique-contentieux',
    titre="Risque juridique et contentieux : cartographier et suivre",
    description="Contrats, contentieux, droit social, réglementation : cartographier le risque juridique, suivre les litiges et prévenir les contentieux.",
    h1="Risque juridique et contentieux : le cartographier et le suivre",
    chapo="Contentieux avec un client, litige social, clause contractuelle défavorable, non-respect d'une réglementation : le risque juridique a des conséquences financières et de réputation importantes. Il gagne à être géré comme les autres risques.",
    categorie='gestion-des-risques', cible='tous',
    mots="risque juridique, cartographie risque juridique, gestion des contentieux, suivi des litiges, management du risque juridique",
    corps="""
## Les familles de risque juridique

| Famille | Exemples |
|---|---|
| contractuel | clauses de responsabilité illimitée, pénalités, absence de contrat écrit |
| contentieux | litiges clients, fournisseurs, salariés, administrations |
| réglementaire | non-respect d'une obligation sectorielle, de protection des données, fiscale |
| social | licenciements, accidents du travail, harcèlement |
| propriété intellectuelle | contrefaçon, marques non protégées |
| sociétaire | décisions non conformes aux statuts, pouvoirs non valides |

## Cartographier

Comme pour les autres risques : identifier, évaluer (probabilité, impact financier et de réputation), désigner un propriétaire, définir les mesures. La direction juridique, ou le conseil externe pour les PME, apporte l'expertise ; la fonction risques apporte la méthode.

## Suivre les contentieux

Un registre des contentieux en cours :

- parties, objet, juridiction ;
- montant en jeu ;
- appréciation du risque et provision ;
- avocat en charge, prochaines échéances ;
- coûts engagés.

Ce registre alimente l'évaluation des provisions avec les commissaires aux comptes et l'information de la direction.

## Prévenir

- contrats types validés et règles de délégation pour les signer ;
- revue juridique des contrats au-delà d'un seuil ou comportant des clauses sensibles ;
- veille réglementaire organisée ;
- formation des opérationnels (commerciaux, acheteurs, managers) ;
- analyse des causes des contentieux pour corriger les pratiques.

## Les indicateurs

- nombre et montant des contentieux en cours ;
- nouveaux contentieux par trimestre et par cause ;
- contrats signés sans revue juridique au-delà du seuil ;
- obligations réglementaires en retard.

## Dans l'espace OHADA

L'harmonisation du droit des affaires par les Actes uniformes facilite l'approche régionale, mais les règles nationales (droit du travail, fiscalité, réglementations sectorielles) restent nombreuses. Pour un groupe présent dans plusieurs pays, la cartographie juridique doit tenir compte de ces spécificités.

## Un registre relié aux risques

Relier chaque contentieux à un risque de la cartographie, et chaque cause récurrente à un plan d'action, transforme le suivi juridique en levier de prévention.
""",
    faq=[
        ("Le risque juridique relève-t-il de la conformité ?", "Les deux se recoupent : la conformité porte sur le respect des obligations ; le risque juridique inclut aussi les contrats et les contentieux."),
        ("Comment évaluer un contentieux ?", "Avec l'avocat en charge : probabilité d'issue défavorable et montant probable, qui servent aussi au calcul des provisions."),
    ],
    modules=['cartographie', 'conformite', 'plans', 'incidents'],
    liens=['veille-reglementaire-organiser', 'logiciel-conformite-reglementaire-choisir', 'delegations-pouvoirs-signatures'],
),
dict(
    slug='risque-rh-personnes-cles',
    titre="Risque RH : personnes clés, succession et compétences",
    description="Dépendance à des personnes clés, départs, compétences rares, climat social : identifier et réduire les risques liés aux ressources humaines.",
    h1="Risques RH : dépendance aux personnes clés, succession et compétences",
    chapo="Dans de nombreuses organisations, notamment les PME et les entreprises familiales, quelques personnes détiennent un savoir-faire, des relations ou des accès essentiels. Leur départ ou leur indisponibilité est un risque majeur, rarement cartographié.",
    categorie='gestion-des-risques', cible='tous',
    mots="risque RH, personnes clés, plan de succession, risque ressources humaines, dépendance homme clé",
    corps="""
## Les risques RH principaux

| Risque | Exemples |
|---|---|
| personne clé | départ, maladie ou décès du dirigeant, d'un expert, d'un commercial principal |
| compétences | difficulté à recruter, compétences obsolètes |
| rotation | départs fréquents sur des postes stratégiques |
| climat social | conflit, grève, désengagement |
| conformité sociale | non-respect du droit du travail, accidents |
| intégrité | fraude interne, conflits d'intérêts |

## Identifier les personnes clés

Pour chaque poste, quatre questions :

1. Cette personne détient-elle un savoir non documenté ?
2. Des relations clients, fournisseurs ou institutionnelles reposent-elles sur elle ?
3. Détient-elle des accès ou des pouvoirs uniques (signature, administration informatique) ?
4. Combien de temps faudrait-il pour la remplacer ?

## Réduire la dépendance

- documenter les savoirs (procédures, modes opératoires) ;
- organiser la suppléance et la polyvalence ;
- partager les relations clés (binômes, présentation des successeurs) ;
- répartir les accès et les pouvoirs ;
- prévoir des plans de succession pour les postes de direction ;
- fidéliser (rémunération, perspectives, reconnaissance).

## Le plan de succession

Pour chaque poste clé : un ou deux successeurs potentiels, leur niveau de préparation (prêt maintenant, dans un an, dans trois ans), et les actions de développement. Le plan est revu par la direction générale, et par le conseil pour les postes de direction.

## Le cas de l'entreprise familiale

Dans l'entreprise familiale, la succession du fondateur est souvent le premier risque stratégique. Elle mérite d'être préparée bien à l'avance, avec une gouvernance claire (conseil, règles familiales) et une professionnalisation progressive.

## Les indicateurs

- postes clés sans successeur identifié ;
- taux de rotation sur les postes clés ;
- ancienneté moyenne dans les fonctions critiques ;
- formations obligatoires réalisées ;
- résultats des enquêtes de climat social.

## Intégrer à la cartographie

Les risques RH ont leur place dans la cartographie, reliés aux processus qu'ils menacent : la dépendance à un seul administrateur informatique est un risque pour la continuité, pas seulement pour les RH.
""",
    faq=[
        ("Une PME doit-elle avoir un plan de succession ?", "Au moins pour le dirigeant et les deux ou trois postes les plus critiques, oui."),
        ("Comment documenter un savoir-faire ?", "Par des procédures, des modes opératoires, du tutorat et des formations internes, enregistrées si possible."),
    ],
    modules=['cartographie', 'kri', 'pca', 'elearning'],
    liens=['controle-interne-groupe-familial-afrique', 'plan-continuite-activite-pca', 'kri-exemples-par-processus'],
),
dict(
    slug='risque-reputation-reseaux-sociaux',
    titre="Risque de réputation : anticiper et gérer à l'ère des réseaux",
    description="Sources du risque de réputation, veille, préparation, réponse en cas de crise sur les réseaux sociaux : intégrer la réputation à la gestion des risques.",
    h1="Risque de réputation : l'anticiper et le gérer à l'ère des réseaux sociaux",
    chapo="Une vidéo partagée, un client mécontent, une fuite de données : la réputation d'une organisation peut se dégrader en quelques heures. Le risque de réputation est souvent la conséquence d'autres risques mal maîtrisés.",
    categorie='gestion-des-risques', cible='tous',
    mots="risque de réputation, e-réputation, crise réseaux sociaux, gestion risque réputationnel",
    corps="""
## Un risque conséquence

Le risque de réputation naît presque toujours d'un autre risque qui se matérialise :

| Événement source | Effet réputationnel |
|---|---|
| fuite de données clients | perte de confiance |
| fraude ou corruption révélée | atteinte à l'intégrité |
| accident, atteinte à l'environnement | indignation publique |
| mauvais traitement d'un client | viralité sur les réseaux |
| comportement d'un dirigeant | crise de gouvernance |
| défaillance d'un fournisseur | association à ses pratiques |

C'est pourquoi la cartographie doit intégrer l'impact sur la réputation dans l'échelle d'impact de chaque risque, en plus des impacts financiers.

## La veille

- surveillance des mentions de l'organisation sur les réseaux sociaux et dans la presse ;
- suivi des réclamations et des avis clients ;
- remontée des signaux faibles par les équipes en contact avec le public.

## La préparation

- identification des scénarios les plus probables ;
- messages de premier niveau préparés (prise en compte, enquête en cours) ;
- porte-parole désigné et formé ;
- circuit de validation rapide des prises de parole ;
- règles d'usage des réseaux sociaux pour les collaborateurs.

## La réponse

1. **Réagir vite** : un premier message dans les heures qui suivent, même sans tous les éléments.
2. **Être factuel** : ne pas nier, ne pas spéculer.
3. **Montrer l'action** : mesures prises, enquête, contact avec les personnes concernées.
4. **Rester cohérent** : un seul message, porté par tous.
5. **Suivre** : informer de l'avancement et des mesures correctives.

## Après la crise

Analyser les causes de l'événement source, corriger les failles, et vérifier que les actions annoncées publiquement sont effectivement réalisées. Une promesse non tenue relance la crise.

## Les indicateurs

- volume et tonalité des mentions ;
- réclamations clients et délai de traitement ;
- incidents ayant eu une dimension médiatique.

Relier ces indicateurs aux risques sources dans l'outil de gestion des risques permet de suivre la réputation comme une dimension de chaque risque, et non comme un risque isolé.
""",
    faq=[
        ("Le risque de réputation doit-il figurer dans la cartographie ?", "Oui, soit comme risque à part entière, soit comme dimension d'impact de chaque risque ; souvent les deux."),
        ("Faut-il répondre à toutes les critiques en ligne ?", "Non, mais il faut les suivre et répondre aux situations qui révèlent un vrai problème ou prennent de l'ampleur."),
    ],
    modules=['cartographie', 'incidents', 'pca', 'kri'],
    liens=['gestion-de-crise-cellule', 'cartographie-risques-cyber', 'risques-strategiques-pilotage'],
),
]
