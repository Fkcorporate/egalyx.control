"""Lot 16 — secteurs en Afrique (2/3)."""

ARTICLES = [
dict(
    slug='gestion-risques-ports-logistique',
    titre="Ports, transport et logistique : cartographier les risques",
    description="Sûreté, douane, vols, retards, sécurité, sous-traitance : les risques des ports, transitaires et logisticiens en Afrique et leur maîtrise.",
    h1="Ports, transport et logistique : cartographier et maîtriser les risques",
    chapo="Ports, transitaires, transporteurs routiers et entrepôts sont au cœur des échanges. Leurs risques (vols, fraudes douanières, accidents, retards, corruption) se répercutent sur toute la chaîne. Une approche structurée réduit les pertes et rassure clients et autorités.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques logistique Afrique, gestion des risques port, risques transitaire, risques transport routier, chaîne logistique risques",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| sûreté | vols de marchandises, intrusions, contrebande |
| douane | fausses déclarations, minoration de valeur, sanctions |
| corruption | sollicitations lors des contrôles, des enlèvements, des passages |
| opérations | retards, avaries, erreurs de livraison, saturation |
| sécurité | accidents de manutention et de circulation |
| conformité | réglementations portuaires, environnementales, sanctions internationales |
| sous-traitance | transporteurs défaillants, chauffeurs non qualifiés |
| financiers | débours non refacturés, impayés clients, change |

## Les contrôles clés

- contrôle des accès et vidéosurveillance des zones de stockage ;
- inventaires réguliers et rapprochement des mouvements ;
- double validation des déclarations en douane ;
- suivi des débours engagés pour le compte des clients et de leur refacturation ;
- sélection et évaluation des transporteurs sous-traitants ;
- géolocalisation des véhicules et suivi des temps de parcours ;
- formation à la sécurité et contrôle des permis.

## La conformité aux sanctions

Les opérateurs logistiques manipulent des marchandises et des flux internationaux : le criblage des clients, des destinataires et des navires contre les listes de sanctions devient une exigence des partenaires internationaux et des banques.

## Les indicateurs

- incidents de sûreté et pertes associées ;
- redressements douaniers ;
- taux de livraisons en retard ;
- accidents du travail ;
- débours non refacturés ;
- sous-traitants en anomalie.

## Les ports publics

Les autorités portuaires publiques combinent ces risques opérationnels avec les exigences de gouvernance des entreprises publiques : conseil, tutelle, Cour des comptes, marchés publics. La cartographie des risques sert aussi à rendre compte.

## Piloter des sites multiples

Terminaux, entrepôts, agences dans plusieurs pays : un outil multi-entités, avec des risques, des contrôles et des incidents par site et une consolidation pour la direction, facilite le pilotage et l'harmonisation des pratiques.
""",
    faq=[
        ("Le criblage sanctions concerne-t-il les transitaires ?", "De plus en plus : les banques et partenaires internationaux l'attendent pour éviter les opérations avec des personnes ou destinations sanctionnées."),
        ("Comment réduire les vols en entrepôt ?", "Par le contrôle des accès, les inventaires réguliers, la séparation des tâches entre réception, stockage et expédition, et l'analyse des écarts."),
    ],
    modules=['cartographie', 'incidents', 'controle_interne', 'kri', 'multi'],
    liens=['criblage-listes-sanctions-tiers', 'evaluation-risques-fournisseurs-tiers', 'gestion-risques-export-zlecaf'],
),
dict(
    slug='gestion-risques-agro-industrie-cacao',
    titre="Agro-industrie et cacao : cartographie des risques",
    description="Approvisionnement, qualité, traçabilité, déforestation, travail des enfants, prix : les risques de l'agro-industrie et de la filière cacao.",
    h1="Agro-industrie, cacao et anacarde : cartographier et maîtriser les risques",
    chapo="Les entreprises de l'agro-industrie dépendent de milliers de producteurs, de la météo et des marchés mondiaux. Elles font aussi face à des exigences croissantes de traçabilité et de durabilité de la part de leurs acheteurs, notamment européens.",
    categorie='gestion-des-risques', cible='ci',
    mots="risques agro-industrie, risques filière cacao, traçabilité cacao, gestion des risques coopératives, règlement déforestation",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| approvisionnement | volumes insuffisants, concurrence entre acheteurs, ventes parallèles |
| qualité | humidité, moisissures, résidus, non-conformité aux normes |
| traçabilité | origine non prouvée, mélanges de lots |
| durabilité | déforestation, travail des enfants, conditions de travail |
| climat | sécheresse, maladies des plantations, baisse des rendements |
| marché | volatilité des prix, change |
| financiers | préfinancement des coopératives non remboursé |
| conformité | réglementation de la filière, exigences des importateurs |
| logistique | stockage, transport, fumigation |

## La traçabilité et la déforestation

Le règlement européen contre la déforestation impose aux entreprises qui mettent sur le marché européen certains produits, dont le cacao, le café et le caoutchouc, de démontrer qu'ils ne proviennent pas de terres déboisées après le 31 décembre 2020, avec des données de géolocalisation des parcelles. Son calendrier d'application a été reporté à plusieurs reprises ; il convient de vérifier les échéances en vigueur. Les exportateurs ivoiriens sont directement concernés par les exigences de leurs clients.

## Les contrôles clés

- enregistrement et cartographie des producteurs et des parcelles ;
- contrôle de la qualité à la réception (humidité, grainage) ;
- séparation physique et documentaire des lots certifiés ou tracés ;
- rapprochement des volumes achetés par coopérative avec les capacités de production déclarées ;
- suivi des préfinancements et de leur remboursement ;
- systèmes de suivi et de remédiation du travail des enfants ;
- contrôle des pesées et des paiements aux producteurs.

## Les indicateurs

- part des volumes tracés jusqu'à la parcelle ;
- lots non conformes à la réception ;
- préfinancements en retard de remboursement ;
- cas de travail des enfants identifiés et remédiés ;
- écarts entre volumes achetés et capacités déclarées.

## Le devoir de vigilance des acheteurs

Les acheteurs européens soumis au devoir de vigilance ou à la future directive européenne sur la vigilance demandent à leurs fournisseurs des informations sur leurs risques sociaux et environnementaux. Disposer d'une cartographie documentée devient un avantage commercial.

## Outiller la démarche

Un outil reliant cartographie des risques, questionnaires aux coopératives, contrôles, incidents et plans d'action permet de produire les éléments attendus par les acheteurs et de piloter les améliorations.
""",
    faq=[
        ("Le règlement européen sur la déforestation concerne-t-il les exportateurs ivoiriens ?", "Les obligations pèsent sur les opérateurs qui mettent les produits sur le marché européen, qui les répercutent sur leurs fournisseurs ; les exportateurs doivent fournir les données de traçabilité."),
        ("Comment évaluer les coopératives ?", "Par des questionnaires, des visites et des indicateurs (volumes, remboursements, conformité), avec un niveau de diligence proportionné au risque."),
    ],
    modules=['cartographie', 'conformite', 'kri', 'plans', 'multi'],
    liens=['cartographie-risques-climat-esg', 'devoir-de-vigilance-cartographie-risques', 'evaluation-risques-fournisseurs-tiers', 'gestion-risques-export-zlecaf'],
),
dict(
    slug='gestion-risques-distribution-commerce',
    titre="Distribution et commerce : maîtriser les risques en magasin",
    description="Démarque, caisses, stocks, fournisseurs, crédit client, sécurité, multi-sites : cartographier et maîtriser les risques d'une entreprise de distribution.",
    h1="Distribution et commerce : maîtriser les risques des magasins et des entrepôts",
    chapo="Dans la distribution, les marges sont faibles et la démarque peut les absorber. Vols, erreurs de caisse, fraudes fournisseurs, ruptures : les risques se jouent au quotidien, dans chaque magasin.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques distribution, démarque inconnue, contrôle caisse magasin, gestion des risques commerce, contrôle interne grande distribution",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| démarque | vols clients, vols internes, erreurs, casse, péremption |
| caisses | écarts, annulations abusives, remises non autorisées |
| stocks | ruptures, surstocks, inventaires faussés |
| achats | ristournes non perçues, fournisseurs favorisés |
| prix | erreurs d'étiquetage, prix non conformes |
| crédit | ventes à crédit non recouvrées |
| sécurité | incendie, braquage, sécurité des clients |
| conformité | hygiène, métrologie, protection du consommateur |

## Les contrôles clés en magasin

- arrêtés de caisse par caissier, avec écarts suivis ;
- analyse des annulations, remboursements et remises par caissier ;
- inventaires tournants sur les produits sensibles ;
- contrôle des réceptions (quantités, qualité, prix) ;
- contrôle des sorties de marchandises (casse, dons, consommation interne) ;
- vidéosurveillance et contrôle des accès aux réserves.

## Les contrôles au siège

- contrats fournisseurs et suivi des ristournes de fin d'année ;
- analyse des marges par magasin et par rayon ;
- revue des créations et modifications de prix ;
- rapprochement des ventes et des encaissements (espèces, cartes, mobile money).

## Les indicateurs par magasin

- taux de démarque ;
- écarts de caisse ;
- taux d'annulation par caissier ;
- ruptures sur les produits clés ;
- écarts d'inventaire.

Les comparaisons entre magasins font apparaître rapidement les anomalies : un magasin dont la démarque double mérite une visite.

## L'analyse de données

Les données de caisse se prêtent bien à l'analyse : annulations après encaissement, remises répétées au même client, ventes en dehors des horaires. Des tests programmés signalent les anomalies au fil de l'eau.

## Piloter un réseau

Un outil multi-sites où chaque magasin exécute ses contrôles, déclare ses incidents et suit ses actions, avec un tableau de bord comparatif pour la direction, permet d'harmoniser les pratiques et de cibler les audits.
""",
    faq=[
        ("Qu'est-ce que la démarque inconnue ?", "L'écart entre le stock théorique et le stock réel, non expliqué par des causes identifiées (vols, erreurs, casse non déclarée)."),
        ("Les données de caisse peuvent-elles détecter les fraudes ?", "Oui : l'analyse des annulations, remboursements et remises par caissier est l'un des tests les plus efficaces."),
    ],
    modules=['cartographie', 'controle_interne', 'analyse', 'kri', 'multi'],
    liens=['controle-caisse-tresorerie', 'detection-fraude-analyse-donnees', 'kri-exemples-par-processus'],
),
dict(
    slug='gestion-risques-industrie-usines',
    titre="Gestion des risques industriels : usines et production",
    description="Sécurité, qualité, maintenance, approvisionnement, environnement, continuité : cartographier et maîtriser les risques d'une entreprise industrielle.",
    h1="Gestion des risques d'une entreprise industrielle : de l'usine à la direction",
    chapo="Dans une entreprise industrielle, les risques sont concrets : un accident, une panne, un lot non conforme, une rupture d'approvisionnement. Les relier à la cartographie de la direction permet d'arbitrer les investissements de maîtrise.",
    categorie='gestion-des-risques', cible='tous',
    mots="gestion des risques industriels, risques usine, cartographie risques industrie, sécurité qualité environnement risques",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| sécurité | accidents de machines, incendie, explosion, produits chimiques |
| qualité | lots non conformes, rappels de produits, réclamations |
| production | pannes, arrêts non planifiés, goulets |
| approvisionnement | rupture de matières premières, fournisseur unique, hausse des prix |
| énergie | coupures, coût de l'énergie |
| environnement | rejets, déchets, nuisances |
| conformité | autorisations d'exploiter, normes, inspections |
| stocks | écarts, vols, obsolescence |
| continuité | sinistre sur une ligne critique |

## Les dispositifs existants à relier

Les usines disposent souvent déjà de systèmes de management (qualité ISO 9001, environnement ISO 14001, santé-sécurité ISO 45001). La gestion des risques de l'entreprise ne les remplace pas : elle en reprend les risques majeurs pour les porter au niveau de la direction et les comparer aux autres risques.

## Les contrôles clés

- maintenance préventive planifiée et suivie ;
- contrôles qualité aux étapes critiques et libération des lots ;
- permis de travail pour les travaux dangereux ;
- inventaires et rapprochement production, consommations, stocks ;
- évaluation des fournisseurs critiques et sources alternatives ;
- tests des moyens de lutte contre l'incendie.

## Les indicateurs

- taux de fréquence et de gravité des accidents ;
- taux de rendement synthétique ;
- arrêts non planifiés ;
- taux de non-conformité ;
- réclamations clients ;
- jours de couverture des stocks critiques.

## La continuité

Une ligne de production unique, un équipement sans pièce de rechange, un fournisseur unique : ces dépendances doivent être identifiées dans le BIA et traitées dans le plan de continuité.

## Du terrain à la direction

Un outil où les incidents de l'usine, les indicateurs de production et de sécurité, et les plans d'action alimentent la cartographie de l'entreprise permet à la direction de voir les risques industriels majeurs et de décider des investissements.
""",
    faq=[
        ("ISO 45001 et gestion des risques d'entreprise, est-ce la même chose ?", "Non : ISO 45001 porte sur la santé et sécurité au travail ; la gestion des risques d'entreprise couvre tous les risques et s'appuie sur les systèmes de management existants."),
        ("Comment intégrer les incidents de l'usine à la cartographie ?", "En rattachant chaque incident à un risque de la cartographie, ce qui permet de revoir sa cotation à partir de faits."),
    ],
    modules=['cartographie', 'incidents', 'kri', 'pca', 'plans'],
    liens=['plan-continuite-activite-pca', 'base-incidents-collecte-pertes', 'evaluation-risques-fournisseurs-tiers'],
),
dict(
    slug='controle-interne-universites-ecoles',
    titre="Universités et écoles : contrôle interne et risques",
    description="Scolarité, examens, diplômes, recettes, subventions, paie, données des étudiants : risques et contrôles clés des établissements d'enseignement.",
    h1="Universités et écoles : contrôle interne et gestion des risques",
    chapo="Établissements publics ou privés, les universités et écoles gèrent des recettes importantes, des examens et des diplômes dont l'intégrité fait leur réputation, et des données personnelles d'étudiants. Leurs risques sont spécifiques.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne université, risques établissement d'enseignement, fraude aux examens, gestion des risques école privée",
    corps="""
## Les familles de risques

| Famille | Exemples |
|---|---|
| recettes | frais de scolarité encaissés non enregistrés, exonérations abusives |
| examens | fuites de sujets, fraude, notes modifiées |
| diplômes | faux diplômes, diplômes délivrés sans validation complète |
| paie | vacataires fictifs, heures complémentaires non réalisées |
| subventions | utilisation non conforme, justification insuffisante |
| données | confidentialité des dossiers étudiants |
| patrimoine | entretien, sécurité des locaux |
| réputation | scandale lié aux examens ou à la gouvernance |

## Les contrôles clés

### Scolarité et recettes

- encaissements par voie bancaire ou mobile money plutôt qu'en espèces ;
- rapprochement entre inscrits, facturation et encaissements ;
- validation des exonérations et des bourses selon des règles écrites.

### Examens et diplômes

- sécurité de la préparation et de la conservation des sujets ;
- traçabilité des saisies et des modifications de notes ;
- délibérations formalisées ;
- registre des diplômes délivrés et système de vérification d'authenticité.

### Paie et heures d'enseignement

- validation des heures complémentaires sur la base des emplois du temps réalisés ;
- rapprochement des vacataires avec les contrats et les cours effectués.

## Les indicateurs

- écart entre inscrits et encaissements ;
- modifications de notes après délibération ;
- heures complémentaires par enseignant ;
- demandes de vérification de diplômes ;
- recommandations d'audit en retard.

## Les établissements publics

Les universités publiques relèvent en outre des règles des établissements publics : contrôle financier, agent comptable, tutelle, Cour des comptes. Leur cartographie des risques sert aussi au dialogue de gestion avec la tutelle.

## Outiller l'établissement

Cartographie, contrôles, incidents, audits et plans d'action réunis dans un outil donnent à la présidence ou à la direction une vision claire, et préparent les contrôles externes.
""",
    faq=[
        ("Comment sécuriser les modifications de notes ?", "Par des droits limités, une traçabilité de chaque modification et une validation formelle après délibération."),
        ("Les données des étudiants sont-elles protégées ?", "Oui, elles relèvent des lois de protection des données personnelles applicables."),
    ],
    modules=['controle_interne', 'cartographie', 'analyse', 'audit', 'rgpd'],
    liens=['controle-interne-etablissements-publics-nationaux', 'controle-caisse-tresorerie', 'risques-paie-fraude-controles'],
),
dict(
    slug='gestion-risques-infrastructures-routieres-entretien',
    titre="Entretien routier et infrastructures : gérer les risques",
    description="Programmation, passation, contrôle des travaux, réception, paiements : les risques des organismes d'entretien routier et d'infrastructures.",
    h1="Entretien routier et infrastructures : gérer les risques de bout en bout",
    chapo="Les organismes chargés de l'entretien et du financement des routes gèrent des ressources importantes, des centaines de marchés et des travaux dispersés sur le territoire. Leur efficacité et leur crédibilité reposent sur une maîtrise rigoureuse des risques.",
    categorie='gestion-des-risques', cible='afrique',
    mots="risques entretien routier, fonds d'entretien routier, gestion des risques infrastructures, contrôle des travaux routiers",
    corps="""
## Les étapes et leurs risques

| Étape | Risques |
|---|---|
| ressources | recettes affectées non reversées, prévisions surestimées |
| programmation | priorités mal établies, données d'état du réseau obsolètes |
| passation | fractionnement, collusion, entreprises sans capacité |
| exécution | travaux non conformes, quantités surévaluées, retards |
| contrôle | missions de contrôle insuffisantes ou complaisantes |
| réception | réception de travaux non réalisés, réserves non levées |
| paiement | paiements sans service fait, doubles paiements, arriérés |

## Les contrôles clés

- programmation fondée sur des données d'état du réseau à jour ;
- plan de passation des marchés et contrôle de conformité des procédures ;
- contrôle indépendant des travaux par des bureaux de contrôle ;
- vérification des quantités (métrés contradictoires, photos datées et géolocalisées) ;
- réception par une commission, avec procès-verbal ;
- rapprochement des paiements avec les attachements et les procès-verbaux ;
- détection des doublons et des fractionnements par analyse de données.

## Les indicateurs

- taux d'exécution physique et financière du programme ;
- écart entre quantités payées et quantités contrôlées ;
- délais de paiement des entreprises ;
- marchés attribués en dessous des seuils de mise en concurrence ;
- recommandations d'audit et de la Cour des comptes en retard.

## La redevabilité

Ces organismes rendent compte à l'État, aux usagers et souvent aux bailleurs. Une cartographie des risques documentée, des contrôles tracés et un suivi rigoureux des recommandations renforcent leur crédibilité et facilitent la mobilisation des ressources.

## Le contrôle à distance

Les travaux sont dispersés sur le territoire : les preuves numériques (photos géolocalisées, rapports de missions de contrôle, procès-verbaux) permettent au siège de suivre l'avancement et de cibler les visites.

## Un outil pour piloter

Cartographie, plan d'audit, contrôles, analyses de données sur les paiements et suivi des recommandations dans un même outil permettent à la direction générale et au conseil de suivre la maîtrise des risques en continu.
""",
    faq=[
        ("Comment vérifier des travaux sur des sites éloignés ?", "Par des bureaux de contrôle indépendants, des preuves datées et géolocalisées, et des visites ciblées sur les marchés à risque."),
        ("Quels tests de données sont utiles ?", "Les doublons de paiement, les fractionnements de marchés et les écarts entre quantités payées et contrôlées."),
    ],
    modules=['cartographie', 'audit', 'analyse', 'recommandations', 'controle_interne'],
    liens=['risques-projets-grands-chantiers', 'fractionnement-commandes-publiques-detection', 'doubles-paiements-detection', 'controle-interne-etablissements-publics-nationaux'],
),
dict(
    slug='controle-interne-societes-etat',
    titre="Contrôle interne des sociétés d'État : attentes et méthode",
    description="Gouvernance, tutelle, conseil, contrôle de l'État, Cour des comptes : construire le contrôle interne et la gestion des risques d'une société d'État.",
    h1="Contrôle interne et gestion des risques des sociétés d'État",
    chapo="Les sociétés d'État combinent les exigences d'une entreprise (rentabilité, clients, concurrence) et celles d'une entité publique (tutelle, contrôles de l'État, transparence). Leur dispositif de contrôle interne doit répondre aux deux.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne société d'État, gouvernance entreprise publique, gestion des risques société d'État, audit interne entreprise publique",
    corps="""
## Les acteurs

| Acteur | Rôle |
|---|---|
| conseil d'administration | oriente, contrôle la direction, approuve les comptes |
| direction générale | gère et met en œuvre le contrôle interne |
| tutelle technique et financière | oriente et contrôle selon les textes |
| contrôle de l'État | contrôle financier ou commissaire du gouvernement selon les pays |
| commissaires aux comptes | certifient les comptes |
| Cour des comptes | contrôle la gestion |
| audit interne | évalue le dispositif pour le conseil et la direction |

## Les risques spécifiques

- interférences dans la gestion ;
- objectifs de service public et de rentabilité contradictoires ;
- dépendance aux subventions ou aux paiements de l'État ;
- marchés publics et risques de corruption ;
- recrutements hors procédure ;
- patrimoine important et mal inventorié.

## Le dispositif attendu

1. **Une gouvernance claire** : statuts, règlement intérieur du conseil, comité d'audit, délégations.
2. **Une cartographie des risques** validée par le conseil.
3. **Un référentiel de contrôle interne** : procédures, contrôles clés, séparation des tâches.
4. **Un audit interne** rattaché au conseil ou à son comité d'audit.
5. **Un suivi des recommandations** de toutes origines (audit interne, commissaires aux comptes, Cour des comptes, inspection).
6. **Un reporting** au conseil et à la tutelle.

## Le cadre en Côte d'Ivoire

Les sociétés d'État ivoiriennes relèvent de la loi 2020-626 du 14 août 2020 portant définition et organisation des sociétés d'État et de l'Acte uniforme OHADA sur les sociétés commerciales. Elles sont aussi concernées par le code des marchés publics et les règles anticorruption.

## Les indicateurs pour le conseil

- risques majeurs et évolution ;
- recommandations en retard, par origine ;
- avancement du plan d'audit ;
- incidents significatifs ;
- créances sur l'État et arriérés.

## Démontrer la maîtrise

Un outil qui relie cartographie, contrôles, audits et recommandations permet de produire en quelques minutes les éléments attendus par le conseil, la tutelle et la Cour des comptes. Egalyx accompagne des organisations publiques en Côte d'Ivoire.
""",
    faq=[
        ("Une société d'État doit-elle avoir un comité d'audit ?", "L'Acte uniforme OHADA révisé prévoit un comité d'audit pour les sociétés anonymes faisant appel public à l'épargne ; pour les autres, c'est une bonne pratique souvent prévue par les textes nationaux ou les statuts."),
        ("Qui suit les recommandations de la Cour des comptes ?", "La direction générale, avec l'appui de l'audit interne qui centralise le suivi de toutes les recommandations."),
    ],
    modules=['cartographie', 'controle_interne', 'audit', 'recommandations', 'pilotage'],
    liens=['gouvernance-entreprises-publiques-afrique', 'ohada-comite-audit-societe-anonyme', 'cour-des-comptes-preparer-controle', 'gouvernance-conseil-administration-risques'],
),
dict(
    slug='gestion-risques-pme-cote-divoire',
    titre="Gestion des risques pour les PME en Côte d'Ivoire",
    description="Trésorerie, clients publics, fiscalité, dépendance au dirigeant, fraude : les risques prioritaires d'une PME ivoirienne et une démarche simple.",
    h1="Gestion des risques pour une PME en Côte d'Ivoire : une démarche simple",
    chapo="Une PME ivoirienne n'a pas besoin d'un dispositif de grand groupe. Elle a besoin d'identifier ses dix risques principaux, de mettre en place quelques contrôles et de suivre ses actions. Voici comment.",
    categorie='gestion-des-risques', cible='ci',
    mots="gestion des risques PME Côte d'Ivoire, risques entreprise Abidjan, contrôle interne PME ivoirienne, PME risques",
    corps="""
## Les risques les plus fréquents

| Risque | Exemple |
|---|---|
| trésorerie | retards de paiement des clients, notamment publics |
| dépendance | un client, un fournisseur ou un marché représente l'essentiel de l'activité |
| dirigeant | tout repose sur le fondateur |
| fiscal et social | redressement, pénalités, retards de déclaration |
| fraude | détournement d'espèces, faux fournisseur, paie |
| informatique | perte de données, absence de sauvegarde, fraude au faux RIB |
| juridique | contrats non écrits, litiges |
| conformité | données personnelles (loi 2013-450), règles sectorielles |

## Une démarche en quatre temps

### 1. Identifier

Une demi-journée avec le dirigeant et deux ou trois collaborateurs clés : quels événements pourraient mettre l'entreprise en difficulté dans les deux ans ?

### 2. Évaluer

Pour chaque risque, une note de probabilité et d'impact sur une échelle simple de 1 à 4, et une décision : accepter, réduire, transférer (assurance), éviter.

### 3. Agir

Pour les cinq à dix risques prioritaires, une ou deux actions concrètes, un responsable, une échéance.

### 4. Suivre

Une revue trimestrielle de quinze minutes en réunion de direction : les actions avancent-elles ? de nouveaux risques sont-ils apparus ?

## Les contrôles essentiels

- revue mensuelle des relevés bancaires par le dirigeant ;
- double signature au-delà d'un seuil ;
- contre-appel avant toute modification de RIB fournisseur ;
- suivi mensuel des créances échues ;
- sauvegardes testées ;
- calendrier fiscal et social suivi.

## Un argument commercial

Les grands donneurs d'ordre, les banques et les bailleurs demandent de plus en plus à leurs partenaires de démontrer leur maîtrise des risques. Une PME qui peut présenter sa cartographie, ses contrôles et ses plans d'action se distingue.

## Un outil adapté à la taille

Egalyx propose des offres adaptées aux PME, avec un accompagnement en Côte d'Ivoire par son représentant à Abidjan. Les modules sont activés selon les besoins, pour éviter la complexité inutile.
""",
    faq=[
        ("Combien de temps pour mettre en place une gestion des risques en PME ?", "Quelques jours de travail répartis sur quelques semaines suffisent pour une première cartographie et un plan d'action."),
        ("Une PME a-t-elle besoin d'un logiciel ?", "Pas toujours au démarrage ; un outil devient utile dès que les risques, contrôles et actions se multiplient ou que plusieurs personnes y contribuent."),
    ],
    modules=['cartographie', 'plans', 'controle_interne', 'kri'],
    liens=['controle-interne-pme-sans-equipe-dediee', 'logiciel-grc-cote-divoire', 'cote-divoire', 'risque-credit-clients-impayes'],
),
dict(
    slug='controle-interne-groupe-familial-afrique',
    titre="Groupe familial en Afrique : contrôle interne et gouvernance",
    description="Fondateur, famille, filiales, flux intragroupe, succession : structurer le contrôle interne et la gouvernance d'un groupe familial africain.",
    h1="Groupe familial en Afrique : structurer le contrôle interne et la gouvernance",
    chapo="Beaucoup de groupes africains sont nés de l'initiative d'un fondateur et sont restés familiaux. Leur croissance, l'arrivée de la génération suivante ou d'un investisseur rendent nécessaire un contrôle interne structuré.",
    categorie='gouvernance-rse', cible='afrique',
    mots="groupe familial gouvernance, contrôle interne entreprise familiale, succession entreprise familiale Afrique, holding familiale",
    corps="""
## Les risques spécifiques

| Risque | Exemple |
|---|---|
| concentration du pouvoir | toutes les décisions passent par le fondateur |
| confusion des patrimoines | dépenses personnelles réglées par l'entreprise |
| flux intragroupe | prêts, refacturations et garanties non documentés |
| recrutements | membres de la famille sans adéquation au poste |
| succession | absence de successeur préparé, conflits familiaux |
| information | comptes peu fiables, consolidation absente |
| financement | dépendance à un banquier ou à des garanties personnelles |

## Les étapes de structuration

### 1. Séparer la famille et l'entreprise

- règles écrites sur les rémunérations et avantages des membres de la famille ;
- interdiction des dépenses personnelles réglées par l'entreprise ;
- conventions écrites pour les flux avec les sociétés de la famille.

### 2. Installer une gouvernance

- un conseil d'administration avec au moins un ou deux administrateurs indépendants ;
- éventuellement un conseil de famille, distinct du conseil d'administration ;
- un comité d'audit dès que la taille le justifie.

### 3. Formaliser les délégations

Matrice des délégations et des signatures, appliquée dans toutes les filiales.

### 4. Construire le contrôle interne

Procédures communes, contrôles clés sur la trésorerie, les achats, la paie et les flux intragroupe, reporting mensuel homogène.

### 5. Créer un audit interne de groupe

Une petite équipe, rattachée au conseil, qui audite les filiales selon un plan fondé sur les risques.

### 6. Préparer la succession

Identifier et former les successeurs, professionnaliser le management, organiser la transmission.

## L'arrivée d'un investisseur

Un fonds d'investissement ou un partenaire stratégique exigera une gouvernance, un reporting et un contrôle interne structurés. Les préparer en amont valorise l'entreprise et accélère la transaction.

## Piloter les filiales

Un outil multi-entités permet au groupe d'appliquer un référentiel commun dans toutes les filiales, de comparer leurs niveaux de maîtrise et de consolider les risques, sans que chaque filiale perde la main sur son dispositif.
""",
    faq=[
        ("Faut-il des administrateurs indépendants dans un groupe familial ?", "C'est une bonne pratique : ils apportent un regard extérieur et facilitent l'arbitrage entre intérêts familiaux et intérêt de l'entreprise."),
        ("Par où commencer ?", "Souvent par la séparation des patrimoines et la matrice des délégations, qui ont un effet immédiat."),
    ],
    modules=['multi', 'controle_interne', 'audit', 'cartographie', 'pilotage'],
    liens=['logiciel-grc-groupe-multi-filiales', 'risque-rh-personnes-cles', 'delegations-pouvoirs-signatures', 'gouvernance-conseil-administration-risques'],
),
dict(
    slug='gestion-risques-fintech-afrique',
    titre="Fintech en Afrique : gestion des risques et conformité",
    description="Agrément, LBC/FT, fraude, cybersécurité, partenaires bancaires, croissance : bâtir le dispositif de risques et de conformité d'une fintech.",
    h1="Fintech en Afrique : bâtir la gestion des risques et la conformité dès le départ",
    chapo="Les fintechs africaines croissent vite, souvent plus vite que leur dispositif de contrôle. Or leurs partenaires bancaires, leurs investisseurs et les régulateurs attendent un niveau de maîtrise comparable à celui d'un établissement financier.",
    categorie='conformite', cible='afrique',
    mots="gestion des risques fintech, conformité fintech Afrique, LBC/FT fintech, risques startup paiement",
    corps="""
## Les risques principaux

| Famille | Exemples |
|---|---|
| réglementaire | activité exercée sans agrément adapté, évolution des règles |
| LBC/FT | clients mal identifiés, transactions suspectes non détectées |
| fraude | usurpation d'identité, prise de contrôle de comptes, fraude interne |
| cybersécurité | attaque, fuite de données, indisponibilité |
| partenaires | dépendance à une banque, un agrégateur, un opérateur |
| croissance | processus qui ne suivent pas, recrutements rapides |
| financiers | trésorerie, levées de fonds, change |
| données | conformité aux lois de protection des données |

## Les attentes des partenaires

Les banques partenaires et les investisseurs demandent souvent :

- une cartographie des risques ;
- une politique LBC/FT et un dispositif de surveillance des transactions ;
- un responsable conformité identifié ;
- des politiques de sécurité de l'information ;
- un plan de continuité ;
- un reporting régulier des incidents.

## Les étapes pour une fintech en croissance

1. **Clarifier le statut réglementaire** dans chaque pays (agrément, partenariat, régime applicable).
2. **Nommer un responsable conformité et risques**, même à temps partiel au début.
3. **Rédiger les politiques essentielles** : LBC/FT, sécurité, protection des données, gestion des incidents.
4. **Mettre en place les contrôles clés** : identification des clients, criblage, surveillance des transactions, gestion des accès.
5. **Collecter les incidents** dès le départ.
6. **Rendre compte** au conseil et aux partenaires.

## Les indicateurs

- délai de traitement des alertes de surveillance ;
- taux de fraude ;
- disponibilité du service ;
- incidents de sécurité ;
- obligations réglementaires en retard.

## Éviter la dette de conformité

Comme la dette technique, la dette de conformité s'accumule quand on reporte la mise en place des contrôles. Elle se paie ensuite cher : suspension d'un partenariat bancaire, sanction, retard d'une levée de fonds. Un outil simple, adopté tôt, accompagne la croissance sans freiner l'activité.
""",
    faq=[
        ("Une fintech doit-elle avoir un responsable conformité ?", "Dans la plupart des cas oui, en particulier si elle traite des paiements ou des fonds de clients."),
        ("Quand mettre en place une cartographie des risques ?", "Dès les premières phases de croissance : elle est souvent demandée par les partenaires bancaires et les investisseurs."),
    ],
    modules=['conformite', 'lcbft', 'incidents', 'cartographie', 'pca'],
    liens=['gestion-risques-telecoms-mobile-money', 'approche-par-les-risques-lbc-ft', 'criblage-listes-sanctions-tiers', 'responsable-conformite-missions'],
),
]
