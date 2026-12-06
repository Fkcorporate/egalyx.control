"""Lot 15 — secteurs en Afrique (1/3)."""

ARTICLES = [
dict(
    slug='gestion-risques-banques-afrique-ouest',
    titre="Gestion des risques bancaires en Afrique de l'Ouest (UMOA)",
    description="Gouvernance, contrôle interne, crédit, risques opérationnels, conformité : le dispositif de gestion des risques attendu des banques de l'UMOA.",
    h1="Gestion des risques des banques en Afrique de l'Ouest : le dispositif attendu",
    chapo="Depuis les circulaires de la Commission bancaire de 2017, les banques de l'UMOA doivent disposer d'un dispositif complet de gouvernance, de contrôle interne, de gestion des risques et de conformité. Les attentes sont élevées, et les contrôles sur place le vérifient.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques banque UMOA, risques bancaires Afrique de l'Ouest, dispositif de gestion des risques banque, Commission bancaire UMOA",
    corps="""
## Le cadre réglementaire

Les circulaires de la Commission bancaire de l'UMOA du 27 septembre 2017 structurent le dispositif :

| Circulaire | Objet |
|---|---|
| 01-2017/CB/C | gouvernance des établissements de crédit |
| 02-2017/CB/C | conditions d'exercice des fonctions d'administrateur et de dirigeant |
| 03-2017/CB/C | contrôle interne |
| 04-2017/CB/C | gestion des risques |
| 05-2017/CB/C | gestion du risque de non-conformité |

Elles s'appliquent aux établissements de crédit et aux compagnies financières de l'Union.

## Les risques à couvrir

- crédit et concentration ;
- marché, taux, liquidité ;
- opérationnels (fraude, erreurs, systèmes, continuité) ;
- non-conformité (LBC/FT, protection de la clientèle) ;
- stratégiques et de réputation.

## Les attentes clés

1. **Une gouvernance** qui fixe l'appétence au risque et surveille son respect, avec des comités spécialisés.
2. **Une fonction de gestion des risques** indépendante, dotée de moyens.
3. **Une cartographie des risques** couvrant toutes les activités, mise à jour régulièrement.
4. **Un contrôle permanent** organisé, avec des contrôles de premier et de deuxième niveau.
5. **Un audit interne** indépendant, rattaché au conseil.
6. **Une fonction conformité** avec un dispositif LBC/FT.
7. **Un reporting** régulier aux organes et au superviseur, dont le rapport annuel sur le contrôle interne.

## Le risque opérationnel en pratique

- collecte des incidents et des pertes ;
- cartographie par processus (crédit, opérations, moyens de paiement, monétique, systèmes) ;
- indicateurs clés de risque ;
- plan de continuité d'activité testé ;
- sécurité des systèmes d'information.

## Les difficultés fréquentes

- des dispositifs construits sur tableurs, impossibles à consolider ;
- des recommandations du superviseur suivies à part ;
- un rapport annuel qui mobilise les équipes pendant des semaines ;
- des filiales de groupe avec des pratiques hétérogènes.

## Un outil unique pour les trois lignes

Lorsque cartographie, incidents, KRI, contrôle permanent, audit interne, conformité et recommandations sont reliés dans un même outil, la banque produit ses reportings à partir de données à jour et démontre au superviseur que le dispositif fonctionne. Egalyx accompagne des organisations en Côte d'Ivoire, avec un représentant à Abidjan.
""",
    faq=[
        ("Les circulaires de 2017 s'appliquent-elles aux SFD ?", "Elles visent les établissements de crédit et les compagnies financières ; les SFD relèvent de leur propre cadre réglementaire."),
        ("Le rapport annuel sur le contrôle interne est-il obligatoire ?", "Oui, les établissements de crédit de l'UMOA transmettent un rapport annuel sur le contrôle interne et la gestion des risques."),
    ],
    modules=['cartographie', 'incidents', 'kri', 'controle_interne', 'audit', 'conformite', 'lcbft'],
    liens=['circulaire-04-2017-cb-c-gestion-risques-umoa', 'rapport-annuel-controle-interne-banque-umoa', 'logiciel-controle-interne-banque-umoa', 'logiciel-audit-interne-banque'],
),
dict(
    slug='controle-interne-microfinance-sfd-umoa',
    titre="Contrôle interne des SFD dans l'UMOA : les points clés",
    description="Gouvernance, crédit, caisses, agences, systèmes, LBC/FT : les points clés du contrôle interne des systèmes financiers décentralisés de l'UMOA.",
    h1="Contrôle interne des systèmes financiers décentralisés (SFD) dans l'UMOA",
    chapo="Les systèmes financiers décentralisés gèrent l'épargne de millions de membres, souvent dans des agences éloignées et avec beaucoup d'espèces. Le contrôle interne y est un enjeu de survie autant que de conformité.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne SFD, microfinance UMOA contrôle interne, systèmes financiers décentralisés, risques microfinance",
    corps="""
## Le cadre

Les SFD de l'UMOA relèvent de la loi portant réglementation des SFD, transposée dans chaque État, de ses textes d'application et de la supervision de la BCEAO, de la Commission bancaire pour les plus importants, et des ministères des finances. Ils sont aussi soumis aux obligations LBC/FT nationales.

## Les risques spécifiques

| Domaine | Risques |
|---|---|
| gouvernance | élus peu formés, conflits d'intérêts, crédits aux dirigeants |
| crédit | octroi sans analyse, prêts fictifs, concentration, impayés masqués par des rééchelonnements |
| caisses | détournements, écarts, encaisse excessive |
| agences | contrôle à distance difficile, procédures appliquées de façon hétérogène |
| systèmes | logiciel mal paramétré, droits excessifs, sauvegardes |
| conformité | identification des membres, opérations suspectes |

## Les contrôles clés

### Crédit

- dossier complet et analyse de capacité de remboursement ;
- validation par le comité de crédit selon les délégations ;
- visite de contrôle des prêts sur le terrain, par échantillon ;
- suivi des impayés par ancienneté, sans rééchelonnement abusif.

### Caisses

- plafonds d'encaisse et transferts sécurisés ;
- arrêtés de caisse quotidiens ;
- inventaires inopinés ;
- rapprochement des soldes des comptes des membres (confirmation de soldes par échantillon).

### Agences

- programme de contrôle permanent homogène ;
- visites régulières du contrôle et de l'audit ;
- indicateurs par agence (impayés, écarts de caisse, dossiers incomplets).

## Les indicateurs de suivi

- portefeuille à risque à 30 jours ;
- taux de crédits rééchelonnés ;
- écarts de caisse ;
- dossiers membres incomplets ;
- recommandations d'audit en retard par agence.

## Piloter un réseau d'agences

Un outil où chaque agence exécute les mêmes contrôles, déclare ses incidents et suit ses actions, avec une consolidation au siège, permet de repérer rapidement l'agence qui décroche et d'y envoyer l'audit en priorité.
""",
    faq=[
        ("Un SFD doit-il avoir un audit interne ?", "Les textes prévoient des organes de contrôle ; pour les SFD importants, une fonction d'audit interne est attendue."),
        ("Comment contrôler des agences éloignées ?", "Par un programme de contrôle permanent homogène, des indicateurs par agence et des visites ciblées sur les agences à risque."),
    ],
    modules=['controle_interne', 'incidents', 'kri', 'audit', 'lcbft', 'multi'],
    liens=['logiciel-grc-microfinance-sfd', 'kyc-connaissance-client-microfinance', 'controle-caisse-tresorerie', 'gestion-risques-banques-afrique-ouest'],
),
dict(
    slug='gestion-risques-assurance-afrique',
    titre="Gestion des risques des compagnies d'assurance en zone CIMA",
    description="Souscription, provisions techniques, sinistres, réassurance, placements, conformité : les risques des assureurs de la zone CIMA et le dispositif attendu.",
    h1="Gestion des risques des compagnies d'assurance en zone CIMA",
    chapo="Les compagnies d'assurance de la zone CIMA font face à un renforcement des exigences en matière de contrôle interne et de gestion des risques, avec la réécriture de l'article 331-15 du Code des assurances. Voici les risques à couvrir et la manière de s'organiser.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques assurance CIMA, risques compagnie d'assurance Afrique, contrôle interne assurance, Code CIMA",
    corps="""
## Le cadre

Le Code des assurances CIMA impose aux sociétés d'assurance un dispositif de contrôle interne. L'article 331-15 a été réécrit par le règlement n°009/CIMA/PCMA/CE/SG/2024 du 17 décembre 2024, et l'article 331-16 prévoit un rapport annuel du conseil d'administration sur le contrôle interne, transmis au ministre en charge des assurances.

## Les risques principaux

| Domaine | Risques |
|---|---|
| souscription | tarification insuffisante, sélection des risques, cumuls |
| provisionnement | provisions techniques sous-évaluées |
| sinistres | fraude à l'assurance, retards de règlement, évaluations complaisantes |
| réassurance | couverture inadaptée, défaillance d'un réassureur |
| placements | concentration, liquidité, non-respect des règles de représentation |
| distribution | intermédiaires non conformes, primes encaissées non reversées |
| opérationnels | systèmes, fraude interne, continuité |
| conformité | LBC/FT, protection des assurés, délais réglementaires |

## Les contrôles clés

- validation des tarifs et suivi de la sinistralité par produit ;
- revue périodique des provisions techniques ;
- contrôle des dossiers de sinistres importants et analyse des sinistres suspects ;
- rapprochement des primes encaissées par les intermédiaires ;
- suivi des placements au regard des règles de couverture des engagements ;
- revue des habilitations du système de gestion.

## Le dispositif attendu

1. Une cartographie des risques couvrant les activités techniques et non techniques.
2. Un référentiel de contrôle interne avec contrôles clés et preuves.
3. Une fonction d'audit interne indépendante.
4. Un suivi des recommandations de la CRCA et des commissaires aux comptes.
5. Un rapport annuel du conseil sur le contrôle interne.

## La préparation du rapport annuel

Le rapport annuel est d'autant plus simple à produire que le dispositif est documenté au fil de l'année : cartographie à jour, contrôles exécutés et tracés, missions d'audit, recommandations suivies. Un outil qui relie ces éléments permet d'en extraire les informations nécessaires sans reconstitution.
""",
    faq=[
        ("Quand l'article 331-15 réécrit s'applique-t-il ?", "Il résulte du règlement n°009/CIMA/PCMA/CE/SG/2024 du 17 décembre 2024 ; les modalités et délais d'application sont à vérifier dans le texte et auprès de la CRCA."),
        ("Les courtiers sont-ils concernés ?", "Les intermédiaires ont leurs propres obligations ; les assureurs doivent en outre contrôler leurs réseaux de distribution."),
    ],
    modules=['cartographie', 'controle_interne', 'audit', 'recommandations', 'lcbft'],
    liens=['cima-article-331-15-controle-interne-assurances', 'rapport-annuel-controle-interne-assurance-cima', 'logiciel-grc-assurance-cima'],
),
dict(
    slug='gestion-risques-secteur-minier-afrique',
    titre="Gestion des risques dans le secteur minier en Afrique",
    description="Sécurité, environnement, communautés, code minier, corruption, prix : cartographier et piloter les risques d'une société minière en Afrique.",
    h1="Gestion des risques dans le secteur minier en Afrique",
    chapo="Les sociétés minières cumulent des risques majeurs : sécurité des personnes, environnement, relations avec les communautés, conformité aux codes miniers, volatilité des prix. Une gestion des risques structurée est attendue par les États, les financeurs et les acheteurs.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques secteur minier, risques miniers Afrique, cartographie risques société minière, contrôle interne mines",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| sécurité et santé | accidents, explosifs, effondrements, exposition aux poussières |
| environnement | pollution des eaux, gestion des résidus, réhabilitation des sites |
| communautés | réinstallation, accès à l'eau, emploi local, conflits |
| conformité | code minier, conventions, obligations fiscales et douanières, contenu local |
| corruption | permis, inspections, douanes, sous-traitance |
| opérations | production, maintenance, approvisionnement en énergie |
| logistique | transport, ports, sécurité des convois |
| marché | volatilité des cours, change |
| sécurité | vols, orpaillage illégal, insécurité régionale |

## Les spécificités du contrôle interne

- **stocks et production** : rapprochement entre extraction, traitement et ventes ; contrôle des teneurs et des pesées ;
- **achats** : volumes importants de carburant, pièces, explosifs ; risques de surfacturation et de vol ;
- **sous-traitance** : forage, transport, gardiennage ; évaluation et contrôle des sous-traitants ;
- **paiements aux autorités** : traçabilité et transparence (les pays adhérents à l'ITIE publient ces flux).

## Les obligations de transparence

L'Initiative pour la transparence dans les industries extractives (ITIE), à laquelle adhèrent de nombreux pays africains, demande la publication des paiements des entreprises aux États. Les entreprises doivent pouvoir produire des données fiables et rapprochées.

## Les indicateurs clés

- taux de fréquence et de gravité des accidents ;
- incidents environnementaux ;
- plaintes des communautés et délai de traitement ;
- écarts de rapprochement de production ;
- obligations réglementaires en retard ;
- consommation de carburant par tonne produite.

## Les sociétés minières publiques

Pour les sociétés d'État du secteur minier, s'ajoutent les exigences de gouvernance des entreprises publiques : conseil d'administration, tutelle, contrôle de l'État, Cour des comptes. Le dispositif de gestion des risques sert aussi à rendre compte.

## Organiser le pilotage

Sites dispersés, nombreux sous-traitants, obligations multiples : un outil multi-sites, qui relie cartographie, incidents, contrôles, conformité et plans d'action, donne à la direction une vision consolidée et à chaque site ses responsabilités.
""",
    faq=[
        ("Les risques communautaires relèvent-ils de la gestion des risques ?", "Oui : ils peuvent arrêter une exploitation et doivent figurer dans la cartographie, avec des indicateurs de suivi."),
        ("Les sous-traitants doivent-ils être évalués ?", "Oui, en particulier pour la sécurité, l'intégrité et la conformité sociale et environnementale."),
    ],
    modules=['cartographie', 'incidents', 'kri', 'conformite', 'controle_interne', 'multi'],
    liens=['cartographie-risques-corruption-afrique', 'evaluation-risques-fournisseurs-tiers', 'cartographie-risques-climat-esg', 'controle-interne-societes-etat'],
),
dict(
    slug='gestion-risques-btp-afrique',
    titre="Gestion des risques dans le BTP en Afrique : chantiers, contrats",
    description="Marchés, avenants, sous-traitance, sécurité, matériaux, retards de paiement : cartographier et maîtriser les risques d'une entreprise de BTP.",
    h1="Gestion des risques d'une entreprise de BTP en Afrique",
    chapo="Pour une entreprise de BTP, un chantier mal maîtrisé peut effacer la marge de toute une année. Les risques sont connus ; leur suivi rigoureux, chantier par chantier, fait la différence.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques BTP, risques chantier Afrique, entreprise de construction risques, contrôle interne BTP",
    corps="""
## Les risques par phase

| Phase | Risques |
|---|---|
| appel d'offres | sous-estimation du prix, conditions mal analysées, irrégularités |
| contrat | pénalités, garanties, révision des prix absente |
| exécution | retards, défauts de qualité, accidents, vols de matériaux |
| sous-traitance | défaillance, travail non déclaré, qualité |
| facturation | situations de travaux contestées, retards de paiement |
| fin de chantier | réserves, garanties, litiges |

## Les risques financiers

- retards de paiement des maîtres d'ouvrage, en particulier publics ;
- hausse des prix des matériaux (ciment, fer, carburant) sans clause de révision ;
- besoin en fonds de roulement élevé ;
- cautions bancaires mobilisées.

## Les contrôles clés

- revue de rentabilité prévisionnelle avant remise d'offre, validée par la direction ;
- suivi mensuel du budget par chantier : avancement physique, dépenses, marge à terminaison ;
- gestion des stocks de chantier : entrées, sorties, inventaires ;
- contrôle des pointages et de la paie de chantier ;
- suivi des situations de travaux, des avenants et des réclamations ;
- évaluation des sous-traitants.

## La sécurité

Les accidents sur les chantiers ont des conséquences humaines, juridiques et réputationnelles. Plan de prévention, équipements de protection, formation, déclaration et analyse des incidents sont des éléments du dispositif.

## Les indicateurs par chantier

- écart entre avancement physique et avancement financier ;
- marge à terminaison par rapport au budget ;
- retard sur le planning ;
- créances échues sur le maître d'ouvrage ;
- incidents de sécurité.

## Les marchés publics

Les entreprises qui travaillent pour l'État et les collectivités doivent maîtriser les règles des marchés publics (en Côte d'Ivoire, code des marchés publics issu de l'ordonnance 2019-679) et les risques de corruption associés. Un programme de conformité anticorruption est de plus en plus exigé par les bailleurs.

## Piloter plusieurs chantiers

Un outil où chaque chantier a ses risques, ses indicateurs, ses incidents et ses actions, avec une vue consolidée pour la direction, permet de repérer les chantiers en dérive avant la clôture des comptes.
""",
    faq=[
        ("Quel est le principal risque d'une entreprise de BTP ?", "Souvent la sous-estimation du prix en phase d'offre et les retards de paiement, qui pèsent sur la trésorerie."),
        ("Faut-il une cartographie des risques par chantier ?", "Pour les chantiers importants, un registre des risques propre au chantier est une bonne pratique."),
    ],
    modules=['cartographie', 'kri', 'incidents', 'plans', 'multi'],
    liens=['risques-projets-grands-chantiers', 'marches-publics-risques-fraude-controles', 'risque-credit-clients-impayes'],
),
dict(
    slug='gestion-risques-telecoms-mobile-money',
    titre="Télécoms et mobile money : cartographier les risques",
    description="Fraude, LBC/FT, continuité, distributeurs, données : les risques des opérateurs télécoms et de mobile money en Afrique et leurs contrôles.",
    h1="Opérateurs télécoms et mobile money : cartographier et maîtriser les risques",
    chapo="Les opérateurs télécoms et les émetteurs de monnaie électronique gèrent des volumes considérables de transactions, souvent via des réseaux de distributeurs. Les risques de fraude, de blanchiment et d'indisponibilité y sont centraux.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques mobile money, risques télécoms Afrique, gestion des risques monnaie électronique, fraude mobile money",
    corps="""
## Le cadre

Les émetteurs de monnaie électronique de l'UMOA sont encadrés par la réglementation de la BCEAO et soumis aux obligations LBC/FT. Les opérateurs télécoms relèvent des autorités de régulation sectorielles. Les deux sont concernés par la protection des données personnelles et la cybercriminalité.

## Les familles de risques

| Famille | Exemples |
|---|---|
| fraude externe | usurpation de compte, échange de carte SIM, ingénierie sociale |
| fraude interne | complicité d'agents, manipulation de comptes |
| distributeurs | fractionnement, opérations pour compte de tiers, non-identification |
| LBC/FT | comptes multiples, transferts atypiques, financement du terrorisme |
| continuité | panne de plateforme, coupure réseau |
| données | fuite de données d'abonnés, traitements non déclarés |
| réglementaire | non-respect des plafonds, des règles d'identification |
| réputation | indisponibilité, fraude médiatisée |

## Les contrôles clés

- identification des clients selon les plafonds réglementaires ;
- surveillance automatisée des transactions et traitement des alertes ;
- contrôle des distributeurs : agrément, formation, visites, indicateurs ;
- procédure sécurisée de remplacement des cartes SIM ;
- séparation des tâches et revue des accès aux plateformes ;
- plan de continuité et tests de bascule ;
- rapprochement quotidien entre la monnaie émise et les fonds cantonnés.

## Les indicateurs

- taux de transactions frauduleuses ;
- alertes LBC/FT non traitées dans les délais ;
- disponibilité de la plateforme ;
- distributeurs en anomalie ;
- réclamations clients et délai de traitement.

## Le réseau de distribution

Les distributeurs et sous-distributeurs sont le premier point de contact et la première source de risque. Leur évaluation, leur formation et leur contrôle doivent être organisés comme un dispositif à part entière, avec des indicateurs par distributeur.

## Relier les dispositifs

Fraude, LBC/FT, continuité et données relèvent souvent de directions différentes. Une cartographie commune, des incidents centralisés et des plans d'action suivis dans un même outil évitent les angles morts entre ces équipes.
""",
    faq=[
        ("Les distributeurs de mobile money sont-ils soumis à la LBC/FT ?", "L'émetteur reste responsable du respect des obligations sur son réseau, y compris via ses distributeurs."),
        ("Quel est le principal risque du mobile money ?", "La fraude, interne comme externe, et le risque de blanchiment, du fait des volumes et de la dispersion du réseau."),
    ],
    modules=['cartographie', 'lcbft', 'incidents', 'kri', 'pca', 'rgpd'],
    liens=['approche-par-les-risques-lbc-ft', 'lbc-ft-cote-divoire-ordonnance-2023-875', 'gestion-risques-fintech-afrique', 'plan-continuite-activite-pca'],
),
dict(
    slug='gestion-risques-energie-electricite-afrique',
    titre="Gestion des risques dans l'énergie et l'électricité en Afrique",
    description="Production, réseaux, pertes techniques et non techniques, fraude, sécurité, financement : cartographier les risques des entreprises d'énergie.",
    h1="Gestion des risques des entreprises du secteur de l'énergie en Afrique",
    chapo="Producteurs, transporteurs, distributeurs d'électricité, entreprises pétrolières et gazières : le secteur de l'énergie concentre des enjeux de sécurité, de continuité, de pertes et de gouvernance qui justifient un dispositif de gestion des risques robuste.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques énergie Afrique, risques secteur électricité, pertes non techniques, contrôle interne énergie",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| production | pannes, indisponibilité du combustible, sécheresse pour l'hydroélectricité |
| réseau | incidents, vétusté, vols de câbles |
| pertes | pertes techniques, fraude, branchements illicites, erreurs de facturation |
| commercial | impayés, y compris de l'administration |
| sécurité | accidents électriques, incendies |
| environnement | pollution, émissions, gestion des déchets |
| contrats | contrats d'achat d'électricité, partenariats public-privé |
| financement | change, endettement, tarifs régulés |
| gouvernance | relations avec la tutelle et le régulateur |

## Les pertes non techniques

Les pertes non techniques (fraude, compteurs défaillants, erreurs de facturation, branchements illicites) sont un enjeu financier majeur pour les distributeurs. Leur réduction repose sur :

- l'analyse des données de consommation pour repérer les anomalies ;
- les campagnes de contrôle ciblées ;
- le contrôle des agents de relève et de facturation ;
- les compteurs à prépaiement et communicants ;
- la sanction et la régularisation.

## Les contrôles clés

- maintenance préventive planifiée et suivie ;
- contrôle des achats de combustible et des stocks ;
- rapprochement énergie produite, achetée, distribuée et facturée ;
- séparation des tâches dans la facturation et le recouvrement ;
- suivi des créances par catégorie de clients.

## Les indicateurs

- taux de pertes techniques et non techniques ;
- temps moyen de coupure ;
- taux de recouvrement ;
- accidents du travail ;
- avancement des investissements.

## Les entreprises publiques du secteur

Beaucoup d'entreprises d'électricité sont publiques ou sous concession. Leur gestion des risques sert aussi la redevabilité vis-à-vis de l'État, du régulateur et des bailleurs, qui financent souvent les investissements.

## Organiser le dispositif

Directions régionales, centrales, réseaux, clientèle : un outil multi-entités, où chaque direction gère ses risques, ses incidents et ses indicateurs, avec une consolidation pour la direction générale et le conseil, facilite le pilotage de ces organisations complexes.
""",
    faq=[
        ("Comment réduire les pertes non techniques ?", "Par l'analyse des données de consommation, des contrôles ciblés, la modernisation des compteurs et le contrôle des agents."),
        ("Les risques climatiques concernent-ils l'énergie ?", "Oui : sécheresses pour l'hydroélectricité, chaleur pour les réseaux, et risques de transition liés aux politiques énergétiques."),
    ],
    modules=['cartographie', 'kri', 'incidents', 'analyse', 'multi', 'pilotage'],
    liens=['controle-interne-societes-etat', 'detection-fraude-analyse-donnees', 'cartographie-risques-climat-esg'],
),
dict(
    slug='gestion-risques-cliniques-hopitaux-afrique',
    titre="Cliniques et hôpitaux en Afrique : gérer les risques",
    description="Sécurité des patients, médicaments, facturation, caisse, équipements, données de santé : cartographier les risques d'une clinique ou d'un hôpital.",
    h1="Cliniques et hôpitaux en Afrique : cartographier et maîtriser les risques",
    chapo="Un établissement de santé gère à la fois des risques médicaux, financiers et organisationnels. Sécurité des patients, médicaments, encaissements et données de santé demandent un dispositif adapté, même dans une structure de taille moyenne.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques clinique, risques hôpital Afrique, contrôle interne établissement de santé, sécurité des patients",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| sécurité des patients | erreurs médicamenteuses, infections associées aux soins, erreurs d'identification |
| médicaments | ruptures, péremption, vols, contrefaçons |
| équipements | pannes, maintenance insuffisante, absence de groupe électrogène |
| finances | encaissements non enregistrés, gratuité non autorisée, impayés des assureurs |
| ressources humaines | pénurie de spécialistes, gardes, dépendance à quelques praticiens |
| données | confidentialité des dossiers médicaux |
| conformité | autorisations, normes sanitaires, déchets médicaux |
| réputation | événement indésirable grave médiatisé |

## Les contrôles clés

### Patients et soins

- protocoles d'identification des patients ;
- déclaration et analyse des événements indésirables ;
- hygiène et prévention des infections ;
- traçabilité de l'administration des médicaments.

### Pharmacie et stocks

- inventaires réguliers et contrôle des écarts ;
- gestion des péremptions ;
- achats auprès de fournisseurs agréés ;
- accès restreint aux produits sensibles.

### Finances

- séparation entre la facturation et l'encaissement ;
- arrêtés de caisse et rapprochements quotidiens ;
- validation des remises et des gratuités ;
- suivi des créances sur les assureurs et les mutuelles.

## Les indicateurs

- événements indésirables déclarés et analysés ;
- ruptures de médicaments essentiels ;
- écarts de caisse ;
- délai de recouvrement des créances assureurs ;
- disponibilité des équipements critiques.

## La culture de la déclaration

Comme dans tous les secteurs, la gestion des risques en santé repose sur la déclaration des événements indésirables sans recherche de coupable. Les retours d'expérience partagés entre équipes sont un puissant levier d'amélioration.

## Un outil adapté

Déclaration des événements indésirables, cartographie, contrôles de caisse et de pharmacie, plans d'action : un outil unique, simple d'utilisation pour les soignants, permet à la direction d'avoir une vision d'ensemble.
""",
    faq=[
        ("Les données médicales sont-elles protégées ?", "Oui, ce sont des données sensibles soumises aux lois de protection des données (loi 2013-450 en Côte d'Ivoire, RGPD en France) et au secret médical."),
        ("Comment encourager la déclaration des événements indésirables ?", "En garantissant une approche non punitive de l'erreur et en faisant un retour aux équipes sur les actions prises."),
    ],
    modules=['cartographie', 'incidents', 'controle_interne', 'plans', 'rgpd'],
    liens=['controle-interne-hopital', 'base-incidents-collecte-pertes', 'controle-caisse-tresorerie'],
),
dict(
    slug='controle-interne-ong-associations',
    titre="Contrôle interne des ONG et associations : guide pratique",
    description="Gouvernance, utilisation des fonds, achats, paie, terrain, rapports aux bailleurs, fraude : les points clés du contrôle interne d'une ONG ou d'une association.",
    h1="Contrôle interne des ONG et associations : guide pratique",
    chapo="Les ONG gèrent des fonds confiés par des bailleurs et des donateurs, souvent sur des terrains difficiles. Le contrôle interne y est une condition de confiance et, de plus en plus, de financement.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne ONG, risques ONG, audit ONG, gestion des fonds bailleurs, association contrôle interne",
    corps="""
## Les risques spécifiques

| Domaine | Risques |
|---|---|
| gouvernance | conseil peu actif, dirigeant fondateur omnipotent, conflits d'intérêts |
| fonds | dépenses inéligibles, imputation erronée entre projets, détournement |
| achats | absence de mise en concurrence, fournisseurs liés |
| terrain | contrôle à distance, espèces, insécurité, partenaires locaux |
| paie | personnel fictif, per diem indus |
| rapports | rapports financiers inexacts ou en retard |
| intégrité | exploitation et abus, fraude, financement du terrorisme via les partenaires |

## Les contrôles clés

- budget par projet et par bailleur, avec suivi des dépenses et des taux de consommation ;
- codification analytique rigoureuse pour imputer chaque dépense au bon projet ;
- procédures d'achat conformes aux règles des bailleurs (seuils, mise en concurrence) ;
- évaluation et contrôle des partenaires de mise en œuvre ;
- gestion stricte des espèces sur le terrain ;
- rapprochement des listes de bénéficiaires ;
- dispositif de signalement et politique de protection.

## Les exigences des bailleurs

Chaque bailleur a ses règles d'éligibilité, de passation des marchés et de rapportage. L'ONG doit les connaître, les appliquer et être capable de le démontrer lors des audits de projet. Une non-conformité peut entraîner le remboursement de dépenses déclarées inéligibles.

## Les partenaires locaux

Lorsque l'ONG finance des partenaires, elle doit évaluer leur capacité de gestion avant de leur confier des fonds, adapter le niveau de contrôle au risque, et vérifier l'utilisation des fonds par des visites et des revues de pièces.

## Les indicateurs

- taux de dépenses inéligibles relevées en audit ;
- rapports aux bailleurs remis en retard ;
- recommandations d'audit en retard ;
- partenaires à risque élevé ;
- signalements reçus.

## Un dispositif partagé

Une ONG qui gère plusieurs projets et bureaux gagne à suivre dans un même outil ses risques, ses contrôles, ses audits de projets et ses recommandations, avec une vue par projet et par bailleur.
""",
    faq=[
        ("Une petite association a-t-elle besoin d'un contrôle interne ?", "Oui, à son échelle : double signature, séparation des tâches minimale, suivi budgétaire et justification des dépenses."),
        ("Qu'est-ce qu'une dépense inéligible ?", "Une dépense qui ne respecte pas les règles du bailleur (nature, période, procédure, justification) et peut devoir être remboursée."),
    ],
    modules=['controle_interne', 'audit', 'recommandations', 'alerte', 'multi'],
    liens=['projets-finances-bailleurs-controle-interne', 'evaluation-risques-fournisseurs-tiers', 'dispositif-alerte-interne-entreprise-50-salaries'],
),
dict(
    slug='projets-finances-bailleurs-controle-interne',
    titre="Projets financés par les bailleurs : contrôle interne et audits",
    description="Unité de gestion, manuel de procédures, passation, décaissements, audits : maîtriser les risques d'un projet financé par un bailleur.",
    h1="Projets financés par les bailleurs : contrôle interne, passation et audits",
    chapo="Les projets financés par la Banque mondiale, la Banque africaine de développement, l'AFD ou l'Union européenne sont soumis à des exigences strictes de gestion fiduciaire. Une unité de gestion de projet bien organisée évite les retards de décaissement et les dépenses inéligibles.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne projet bailleur, unité de gestion de projet, gestion fiduciaire projet, audit de projet Banque mondiale",
    corps="""
## Les exigences fiduciaires

Les bailleurs demandent généralement :

- un manuel de procédures administratives, financières et comptables propre au projet ;
- un système comptable et un suivi budgétaire par composante et par catégorie de dépenses ;
- le respect de leurs règles de passation des marchés ;
- des rapports financiers intermédiaires et annuels ;
- un audit externe annuel des comptes du projet ;
- dans certains cas, un auditeur interne.

## Les risques principaux

| Domaine | Risques |
|---|---|
| passation | procédures non conformes, fractionnement, collusion |
| décaissements | pièces insuffisantes, dépenses inéligibles, retards |
| exécution | contrats non suivis, réceptions complaisantes |
| comptabilité | imputations erronées, rapprochements absents |
| actifs | véhicules et équipements non inventoriés |
| sauvegardes | non-respect des exigences environnementales et sociales |
| gouvernance | interventions extérieures dans les choix |

## Les contrôles clés

- plan de passation des marchés approuvé et suivi ;
- vérification de la conformité de chaque dossier de passation ;
- contrôle des pièces justificatives avant paiement ;
- rapprochements bancaires mensuels des comptes désignés ;
- inventaire annuel des biens du projet ;
- suivi des recommandations des missions de supervision et des audits.

## Les audits de projet

L'audit annuel donne une opinion sur les états financiers du projet et formule des recommandations dans une lettre de contrôle interne. Le suivi rigoureux de ces recommandations, d'une année sur l'autre, est examiné par le bailleur.

## Les indicateurs

- taux de décaissement par rapport au plan ;
- dépenses inéligibles relevées ;
- délais de passation des marchés ;
- recommandations en retard ;
- rapports remis dans les délais.

## Outiller l'unité de gestion

Un outil où le plan de passation, les risques, les contrôles, les audits et les recommandations sont suivis ensemble aide l'unité de gestion à démontrer la qualité de sa gestion fiduciaire lors des missions de supervision.
""",
    faq=[
        ("Qui réalise l'audit d'un projet financé par un bailleur ?", "Un auditeur externe indépendant, recruté selon les règles du bailleur ; dans certains pays, l'institution supérieure de contrôle intervient."),
        ("Qu'est-ce qu'un plan de passation des marchés ?", "Le document qui liste les marchés prévus, leur méthode de passation et leur calendrier, approuvé par le bailleur."),
    ],
    modules=['controle_interne', 'audit', 'recommandations', 'plans', 'budget'],
    liens=['controle-interne-ong-associations', 'marches-publics-risques-fraude-controles', 'manuel-procedures-entreprise', 'suivi-recommandations-taux-mise-en-oeuvre'],
),
]
