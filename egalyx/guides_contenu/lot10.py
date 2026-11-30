"""Guides — lot 10 : contrôle interne par secteur (10 articles)."""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='controle-interne-operateur-telecoms',
        theme='processus-metiers',
        titre='Contrôle interne d’un opérateur télécoms : priorités',
        h1='Contrôle interne d’un opérateur de télécommunications : les priorités',
        description='Priorités du contrôle interne chez un opérateur télécoms : assurance revenus, fraude, identification des abonnés, distribution, données de trafic et mobile money.',
        intro='Un opérateur de télécommunications traite des millions de transactions par jour, à travers un réseau de distributeurs et souvent un service de monnaie électronique. Les fuites de revenus et les fraudes y sont massives et rapides. Le contrôle interne s’organise autour de quelques priorités.',
        sections=[
            ('Assurance revenus', """La **revenue assurance** vérifie que tout service rendu est facturé et encaissé : rapprochement entre le trafic réseau, la tarification, la facturation et les encaissements. Les écarts révèlent des erreurs de paramétrage, des services non facturés ou des fraudes."""),
            ('Fraude et identification', """| Risque | Contrôle |
| Contournement de l’interconnexion (SIM box) | Détection des profils d’appels anormaux |
| Échange de SIM frauduleux | Vérification d’identité renforcée pour les duplicatas |
| Fraude interne (crédit, forfaits) | Séparation des droits, revue des opérations sensibles |
| Lignes mal identifiées | Contrôle de l’identification obligatoire des abonnés |"""),
            ('Distribution et monnaie électronique', """Les distributeurs et agents manipulent du crédit et des espèces : plafonds, rapprochements quotidiens, surveillance des volumes inhabituels. Si l’opérateur émet de la monnaie électronique, les exigences du régulateur financier s’ajoutent (voir [monnaie électronique](/guides/controle-interne-monnaie-electronique))."""),
            ('Données de trafic et outils', """Les données de trafic et d’identité sont très sensibles : accès limité, traçé, procédure pour les réquisitions. Côté outils, la cartographie des risques, la base d’incidents de fraude et les tests sur toutes les données ([analyse de données](/guides/logiciel-analyse-de-donnees-audit)) forment le socle. Egalyx propose en plus une formation métier télécoms (fraude, identification des abonnés, données clients) dans son module e-learning."""),
        ],
        faq=[
            ('Qu’est-ce que la revenue assurance ?', 'Le contrôle qui vérifie que tout service rendu par l’opérateur est correctement tarifé, facturé et encaissé.'),
            ('Quelles fraudes touchent les opérateurs télécoms ?', 'Le contournement de l’interconnexion (SIM box), l’échange de SIM frauduleux, la fraude à la souscription et la fraude interne sur le crédit et les forfaits.'),
            ('Pourquoi protéger les données de trafic ?', 'Parce qu’elles révèlent la vie privée des abonnés ; leur accès doit être limité, tracé et encadré.'),
        ],
        retenir='Chez un opérateur, priorité à l’assurance revenus, à la fraude (SIM box, duplicatas), aux distributeurs et à la protection des données de trafic.',
        liens=['triangle-de-la-fraude-cressey', 'logiciel-analyse-de-donnees-audit', 'controle-interne-monnaie-electronique'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-societe-miniere',
        theme='processus-metiers',
        titre='Contrôle interne d’une société minière : repères',
        h1='Contrôle interne d’une société minière ou pétrolière : les repères',
        description='Repères de contrôle interne pour une société minière : production, stocks de minerai, sous-traitance, achats, HSE, corruption, ITIE et relations communautaires.',
        intro='Une société minière ou pétrolière opère sur des sites éloignés, avec de gros volumes, de nombreux sous-traitants et une forte exposition aux autorités publiques. Le contrôle interne doit couvrir la production, les achats, la sécurité et la corruption.',
        sections=[
            ('Production et stocks', """- mesure de la production à chaque étape (extraction, traitement, expédition) et rapprochement des quantités ;
- inventaires physiques des stocks de minerai, de carburant et de pièces ;
- contrôle des pertes et écarts de rendement ;
- sécurisation des produits de valeur (or, concentrés)."""),
            ('Achats, carburant et sous-traitance', """Les achats sur site et la consommation de carburant sont des zones classiques de fraude : surfacturation, quantités livrées inférieures aux quantités payées, détournement. Rapprochez livraisons, consommations et heures d’engins ; contrôlez les sous-traitants recommandés par des tiers ([évaluation des tiers](/guides/evaluation-risque-fournisseur-tiers))."""),
            ('Sécurité, corruption et transparence', """| Domaine | Points de contrôle |
| Santé-sécurité | Permis de travail, consignation, déclaration des presque-accidents |
| Corruption | Permis, douanes, intermédiaires, dons aux communautés |
| ITIE | Paiements aux États déclarés exacts et justifiables |
| Communautés et environnement | Engagements documentés et suivis |

Voir la [cartographie des risques de corruption](/guides/cartographie-risques-corruption-sapin-2)."""),
            ('Les outils', """Cartographie des risques par site, incidents HSE et opérationnels dans un même registre, plans d’action suivis et formation du personnel. Egalyx propose des formations métier mines et énergie (santé-sécurité sur site, corruption, transparence et communautés), une bibliothèque de risques par secteur et un [logiciel de gestion des incidents](/guides/logiciel-gestion-des-incidents) avec escalade."""),
        ],
        faq=[
            ('Quels sont les principaux risques d’une société minière ?', 'Les écarts de production et de stocks, la fraude aux achats et au carburant, la sous-traitance, la santé-sécurité, la corruption et les engagements environnementaux et communautaires.'),
            ('Comment contrôler la consommation de carburant ?', 'En rapprochant livraisons, consommations et heures de fonctionnement des engins, et en analysant les écarts.'),
            ('Qu’est-ce que l’ITIE ?', 'L’Initiative pour la transparence dans les industries extractives, qui demande la publication des paiements des entreprises aux États et des recettes reçues.'),
        ],
        retenir='Rapprocher les quantités à chaque étape, surveiller achats et carburant, encadrer la sous-traitance, et traiter sécurité et corruption comme des risques majeurs.',
        liens=['cartographie-risques-corruption-sapin-2', 'evaluation-risque-fournisseur-tiers', 'controle-interne-stocks-inventaire'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-ong-projets',
        theme='processus-metiers',
        titre='Contrôle interne d’une ONG ou d’un projet financé',
        h1='Contrôle interne d’une ONG ou d’un projet financé par des bailleurs',
        description='Contrôle interne des ONG et projets financés : éligibilité des dépenses, pièces justificatives, achats, per diem, criblage des partenaires et audits des bailleurs.',
        intro='Les ONG et les projets de développement gèrent des fonds confiés par des bailleurs qui en contrôlent l’usage. Une dépense mal justifiée devient inéligible et doit être remboursée. Le contrôle interne protège donc à la fois la mission et la trésorerie de l’organisation.',
        sections=[
            ('Les règles des bailleurs', """Chaque convention fixe ses règles : dépenses éligibles, seuils d’achat, justificatifs, taux de change, délais de rapport. La première étape est d’en faire une **fiche synthétique par bailleur**, connue des équipes de terrain."""),
            ('Les contrôles clés', """| Domaine | Contrôle |
| Dépenses | Pièce justificative complète, imputation au bon budget |
| Achats | Devis selon les seuils, comité sans conflit d’intérêts |
| Per diem et espèces | Émargement signé, barème respecté |
| Biens | Inventaire, carnets de bord des véhicules |
| Partenaires | Criblage des listes de sanctions, évaluation |
| Double financement | Une dépense, un bailleur |"""),
            ('Préparer les audits des bailleurs', """Les audits des bailleurs examinent les pièces justificatives sur échantillon et les procédures. Classez les pièces par bailleur et par ligne budgétaire, rapprochez chaque mois les dépenses et les budgets, et suivez les recommandations des audits précédents dans un [registre unique](/guides/logiciel-suivi-des-recommandations)."""),
            ('Les outils', """Le [criblage des partenaires](/guides/outil-criblage-listes-sanctions), le [dispositif d’alerte](/guides/plateforme-signalement-lanceur-alerte) ouvert aux bénéficiaires et partenaires, et la formation des équipes sont attendus par la plupart des bailleurs. Egalyx propose ces briques, et une formation métier « ONG et projets : bien gérer les fonds des bailleurs » dans son module e-learning."""),
        ],
        faq=[
            ('Qu’est-ce qu’une dépense inéligible ?', 'Une dépense qui ne respecte pas les règles du bailleur (hors budget, sans justificatif complet, hors période) ; elle doit être remboursée sur les fonds propres.'),
            ('Comment éviter le double financement ?', 'En imputant chaque dépense à un seul bailleur et en rapprochant régulièrement les dépenses déclarées à chacun.'),
            ('Pourquoi cribler les partenaires d’un projet ?', 'Parce que les bailleurs interdisent de financer des personnes ou entités sanctionnées et le vérifient lors des audits.'),
        ],
        retenir='Une fiche de règles par bailleur, des pièces complètes, des achats selon les seuils, des partenaires criblés et un suivi rigoureux des audits des bailleurs.',
        liens=['outil-criblage-listes-sanctions', 'plateforme-signalement-lanceur-alerte', 'gel-des-avoirs-listes-sanctions'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-monnaie-electronique',
        theme='processus-metiers',
        titre='Contrôle interne d’un émetteur de monnaie électronique',
        h1='Contrôle interne d’un émetteur de monnaie électronique (mobile money)',
        description='Contrôle interne d’un émetteur de monnaie électronique : couverture des fonds de la clientèle, agents et distributeurs, KYC par paliers, LCB-FT, fraude et systèmes.',
        intro='Les services de mobile money ont transformé l’accès aux paiements en Afrique, mais ils concentrent des risques spécifiques : réseau étendu d’agents, opérations en espèces, ouverture de comptes à distance, attaques informatiques. Dans l’UEMOA, les émetteurs de monnaie électronique sont agréés et contrôlés par la BCEAO.',
        sections=[
            ('La couverture des fonds de la clientèle', """La monnaie électronique émise doit être couverte par des fonds placés sur des comptes dédiés auprès de banques. Le contrôle clé est le **rapprochement quotidien** entre l’encours de monnaie électronique dans le système et les soldes des comptes de couverture. Tout écart s’analyse immédiatement."""),
            ('Agents et distributeurs', """- sélection et contrat des agents, avec vérifications ;
- plafonds de transactions et de liquidité par agent ;
- surveillance des volumes inhabituels, des dépôts fractionnés, des comptes multiples ;
- visites de contrôle sur un échantillon d’agents ;
- formation des agents aux signaux d’alerte."""),
            ('KYC, LCB-FT et fraude', """| Risque | Contrôle |
| Comptes ouverts avec de fausses pièces | Vérification d’identité, plafonds par palier de KYC |
| Blanchiment par fractionnement | Tests sur les opérations, déclarations de soupçon |
| Échange de SIM pour vider un compte | Vérification renforcée des duplicatas |
| Fraude interne | Séparation des droits sur la plateforme, revue des opérations manuelles |

Voir l’[approche par les risques LCB-FT](/guides/approche-par-les-risques-lcb-ft) et la [déclaration de soupçon](/guides/declaration-de-soupcon-blanchiment)."""),
            ('Les outils', """Tests automatisés sur les opérations (fractionnement, comptes de transit, comptes dormants réactivés), base d’incidents de fraude, contrôle permanent tracé et formation : Egalyx réunit ces briques, avec le profil réglementaire UEMOA. Voir le [logiciel KYC et LCB-FT](/guides/logiciel-kyc-lcb-ft)."""),
        ],
        faq=[
            ('Comment contrôler la couverture de la monnaie électronique ?', 'Par un rapprochement quotidien entre l’encours de monnaie électronique et les soldes des comptes de couverture, avec analyse immédiate des écarts.'),
            ('Quels sont les risques liés aux agents de mobile money ?', 'Les détournements d’espèces, le fractionnement d’opérations pour contourner les seuils, l’ouverture de comptes frauduleux et les erreurs de manipulation.'),
            ('Qui supervise les émetteurs de monnaie électronique dans l’UEMOA ?', 'La BCEAO, qui délivre l’agrément et contrôle leur activité.'),
        ],
        retenir='Rapprochement quotidien de la couverture, agents surveillés, KYC par paliers, tests LCB-FT automatisés et protection contre les échanges de SIM.',
        liens=['approche-par-les-risques-lcb-ft', 'controle-interne-operateur-telecoms', 'logiciel-kyc-lcb-ft'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-groupe-filiales',
        theme='processus-metiers',
        titre='Contrôle interne d’un groupe et de ses filiales',
        h1='Contrôle interne dans un groupe multi-filiales : organiser sans tout centraliser',
        description='Contrôle interne d’un groupe : référentiel commun, autonomie des filiales, consolidation des risques, intragroupe, reporting et cloisonnement des données.',
        intro='Dans un groupe, chaque filiale a ses activités, sa réglementation et parfois sa langue, mais la holding doit avoir une vision consolidée des risques. Le défi : imposer un socle commun sans étouffer les filiales.',
        sections=[
            ('Un socle commun', """- un **référentiel** de risques, de contrôles et d’échelles de cotation partagé ;
- des **standards minimaux** : séparation des tâches, délégations, LCB-FT, sécurité ;
- un calendrier commun (cartographie annuelle, tests, reporting) ;
- un vocabulaire et des statuts identiques pour les plans d’action."""),
            ('L’autonomie des filiales', """Chaque filiale complète le socle avec ses risques propres et son cadre réglementaire (par exemple UEMOA pour une filiale ivoirienne, France pour une filiale française), dans sa devise et son fuseau horaire. Les droits d’accès sont **cloisonnés** : une filiale voit ses données, la holding voit la consolidation."""),
            ('Les sujets propres au groupe', """| Sujet | Contrôle |
| Opérations intragroupe | Rapprochement des comptes réciproques |
| Remontée d’information | Reporting normé, délais fixés |
| Délégations | Ce qui relève de la holding, ce qui relève de la filiale |
| Audit interne | Plan couvrant toutes les filiales sur un cycle |
| Risques consolidés | Cartographie de groupe à partir des filiales |"""),
            ('Les outils', """Un outil commun évite la consolidation de fichiers hétérogènes. Egalyx gère l’organisation en pays, pôles, filiales, directions et services, avec des droits cloisonnés, un profil réglementaire, une devise et un fuseau par organisation, et des rapports aux couleurs de chacune. Voir aussi le [reporting au comité](/guides/logiciel-rapport-comite-d-audit)."""),
        ],
        faq=[
            ('Comment organiser le contrôle interne d’un groupe ?', 'Avec un socle commun (référentiel, standards minimaux, calendrier) complété par chaque filiale selon ses risques et sa réglementation.'),
            ('Faut-il un outil unique pour tout le groupe ?', 'C’est préférable pour consolider sans ressaisie, à condition de cloisonner les accès entre filiales.'),
            ('Comment contrôler les opérations intragroupe ?', 'Par le rapprochement régulier des comptes réciproques entre entités.'),
        ],
        retenir='Socle commun pour comparer, autonomie des filiales pour coller au terrain, accès cloisonnés et outil partagé pour consolider sans ressaisie.',
        liens=['delegation-de-pouvoirs-signature', 'logiciel-rapport-comite-d-audit', 'registre-des-risques-modele'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-btp-chantiers',
        theme='processus-metiers',
        titre='Contrôle interne dans le BTP : chantiers et marchés',
        h1='Contrôle interne dans le BTP : maîtriser chantiers, achats et sous-traitance',
        description='Contrôle interne dans le BTP : suivi des chantiers, situations de travaux, achats et matériaux, sous-traitance, main-d’œuvre, sécurité et marchés publics.',
        intro='Dans le bâtiment et les travaux publics, chaque chantier est une petite entreprise avec ses achats, son personnel, ses sous-traitants et ses risques. Les marges se perdent vite en dérives de coûts, en pertes de matériaux ou en litiges. Le contrôle interne s’organise chantier par chantier.',
        sections=[
            ('Le suivi économique des chantiers', """- budget de chaque chantier validé avant le démarrage ;
- comparaison mensuelle des dépenses réelles au budget et à l’avancement ;
- **situations de travaux** facturées selon l’avancement réellement constaté ;
- avenants et travaux supplémentaires validés et facturés."""),
            ('Achats, matériaux et matériel', """| Risque | Contrôle |
| Matériaux livrés en moindre quantité | Réception contrôlée sur chantier, bon signé |
| Détournement de matériaux | Inventaire des stocks de chantier |
| Carburant et engins | Rapprochement consommations et heures |
| Achats locaux non justifiés | Plafonds et justificatifs |"""),
            ('Sous-traitance et main-d’œuvre', """- sous-traitants agréés, contrats écrits, attestations à jour ;
- vérification des travaux avant paiement ;
- pointage du personnel de chantier, rapproché de la paie ;
- sécurité : plans de prévention, équipements, déclaration des accidents."""),
            ('Marchés publics et outils', """Les marchés publics imposent leurs règles de soumission et d’exécution (voir le [secteur public](/guides/controle-interne-secteur-public)). Pour suivre plusieurs chantiers, une cartographie des risques par chantier, des campagnes de contrôle et un registre d’incidents (accidents, litiges) dans un même outil aident à comparer et à réagir tôt. Les [tests d’analyse de données](/guides/analyse-de-donnees-audit-tests) repèrent doublons et fractionnements d’achats."""),
        ],
        faq=[
            ('Quels sont les principaux risques dans le BTP ?', 'Les dérives de coûts des chantiers, les pertes de matériaux, la sous-traitance, la main-d’œuvre fictive, la sécurité et les litiges sur les marchés.'),
            ('Comment suivre la rentabilité d’un chantier ?', 'En comparant chaque mois dépenses réelles, budget et avancement, et en facturant les situations de travaux selon l’avancement constaté.'),
            ('Comment contrôler la main-d’œuvre de chantier ?', 'Par un pointage quotidien rapproché de la paie et des présences constatées.'),
        ],
        retenir='Budget et avancement suivis chaque mois, réceptions contrôlées sur chantier, sous-traitants encadrés et pointage rapproché de la paie.',
        liens=['controle-interne-achats-procure-to-pay', 'controle-interne-secteur-public', 'controle-interne-stocks-inventaire'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-distribution-commerce',
        theme='processus-metiers',
        titre='Contrôle interne dans la distribution et le commerce',
        h1='Contrôle interne dans la distribution et le commerce : magasins, stocks, caisses',
        description='Contrôle interne dans la distribution : démarque, caisses, inventaires, remises, retours, achats fournisseurs, réseau de magasins et analyse des données de ventes.',
        intro='Dans la distribution, les marges sont faibles et les pertes se cachent partout : vols, erreurs de caisse, remises abusives, retours fictifs, ruptures. Avec un réseau de magasins, le contrôle interne doit être simple, répétable et appuyé sur les données.',
        sections=[
            ('La démarque et les stocks', """- inventaires tournants sur les articles à forte valeur ou forte démarque ;
- analyse de la démarque par magasin et par famille ;
- réceptions contrôlées, écarts fournisseurs réclamés ;
- destructions et casses documentées.

Voir le guide [stocks et inventaire](/guides/controle-interne-stocks-inventaire)."""),
            ('Les caisses', """| Risque | Contrôle |
| Écart de caisse | Arrêté quotidien, comptages surprises |
| Annulations de tickets abusives | Autorisation d’un responsable, analyse par caissier |
| Remises non autorisées | Plafonds par profil, revue des remises |
| Retours fictifs | Ticket d’origine exigé, validation |

Voir le [contrôle de la caisse](/guides/controle-interne-caisse-especes)."""),
            ('Achats et conditions fournisseurs', """Ristournes de fin d’année, primes de référencement, conditions promotionnelles : les accords commerciaux doivent être écrits et leur facturation suivie, faute de quoi des montants significatifs ne sont jamais encaissés. Les conflits d’intérêts des acheteurs se déclarent et se contrôlent."""),
            ('Les données de ventes', """L’analyse des données de caisse par magasin et par caissier est l’outil le plus efficace : annulations et remises au-dessus de la moyenne, ventes après la fermeture, retours sans ticket. Ces tests peuvent être programmés chaque semaine avec un [logiciel d’analyse de données](/guides/logiciel-analyse-de-donnees-audit), et les anomalies traitées par les responsables de magasin."""),
        ],
        faq=[
            ('Qu’est-ce que la démarque ?', 'L’écart entre le stock théorique et le stock réel, dû aux vols, casses, erreurs et fraudes.'),
            ('Comment contrôler les caisses d’un réseau de magasins ?', 'Par des arrêtés quotidiens, des comptages surprises et l’analyse des annulations, remises et retours par caissier.'),
            ('Pourquoi suivre les accords commerciaux fournisseurs ?', 'Parce que ristournes et primes non facturées représentent des pertes importantes et invisibles sans suivi.'),
        ],
        retenir='Démarque analysée par magasin, caisses contrôlées, remises et retours encadrés, accords fournisseurs facturés, et données de ventes exploitées chaque semaine.',
        liens=['controle-interne-caisse-especes', 'controle-interne-stocks-inventaire', 'analyse-de-donnees-audit-tests'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-transport-logistique',
        theme='processus-metiers',
        titre='Contrôle interne dans le transport et la logistique',
        h1='Contrôle interne dans le transport et la logistique : flotte, carburant, marchandises',
        description='Contrôle interne dans le transport et la logistique : carburant, flotte, entretien, marchandises confiées, douane, sous-traitants, sécurité et facturation.',
        intro='Une entreprise de transport ou de logistique gère des actifs mobiles, des marchandises qui ne lui appartiennent pas et de fortes dépenses de carburant. Les risques de perte, de vol et de fraude sont élevés, et les contrôles doivent suivre les véhicules sur le terrain.',
        sections=[
            ('Carburant et flotte', """| Risque | Contrôle |
| Surconsommation de carburant | Consommation par véhicule comparée aux kilomètres |
| Cartes carburant détournées | Plafonds, rapprochement des pleins et des trajets |
| Entretien fictif ou surfacturé | Bons validés, historique par véhicule |
| Usage non autorisé des véhicules | Ordres de mission, suivi des trajets |"""),
            ('Marchandises confiées', """- documents de transport signés au chargement et à la livraison ;
- écarts et avaries constatés contradictoirement ;
- entrepôts sécurisés, inventaires réguliers ;
- assurance adaptée et déclaration rapide des sinistres."""),
            ('Douane, sous-traitance, facturation', """Les opérations de transit exposent aux sollicitations : paiements de facilitation, intermédiaires non contrôlés (voir [corruption](/guides/cartographie-risques-corruption-sapin-2)). Les transporteurs sous-traitants sont évalués et leurs prestations vérifiées avant paiement. Chaque transport effectué doit être facturé : rapprochez les livraisons et les factures."""),
            ('Les outils', """Les tests sur les données de carburant, d’entretien et de facturation révèlent rapidement les anomalies ; les incidents (accidents, vols, avaries) se suivent dans un [registre d’incidents](/guides/logiciel-gestion-des-incidents) avec leurs coûts. Une cartographie des risques par agence ou par axe permet de comparer et de cibler les contrôles."""),
        ],
        faq=[
            ('Comment contrôler le carburant d’une flotte ?', 'En comparant la consommation de chaque véhicule aux kilomètres parcourus, en plafonnant les cartes carburant et en rapprochant pleins et trajets.'),
            ('Comment limiter les pertes de marchandises ?', 'Par des documents signés au chargement et à la livraison, des constats contradictoires des écarts et des entrepôts sécurisés et inventoriés.'),
            ('Pourquoi la douane est-elle un risque ?', 'Parce que le transit expose à des sollicitations et au recours à des intermédiaires qu’il faut évaluer et encadrer.'),
        ],
        retenir='Carburant rapproché des kilomètres, marchandises documentées de bout en bout, sous-traitants vérifiés, transports tous facturés et incidents suivis avec leurs coûts.',
        liens=['cartographie-risques-corruption-sapin-2', 'logiciel-gestion-des-incidents', 'evaluation-risque-fournisseur-tiers'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-agro-industrie',
        theme='processus-metiers',
        titre='Contrôle interne dans l’agro-industrie : repères',
        h1='Contrôle interne dans l’agro-industrie : collecte, transformation, stocks, export',
        description='Contrôle interne dans l’agro-industrie : achats aux producteurs, pesées, qualité, stocks, transformation, export, paiements en espèces et traçabilité.',
        intro='L’agro-industrie — cacao, café, coton, hévéa, huile de palme, fruits — achète auprès de nombreux producteurs, souvent en espèces, transforme et exporte. Les risques portent sur les pesées, la qualité, les stocks, les paiements et la traçabilité exigée par les acheteurs.',
        sections=[
            ('Achats aux producteurs', """| Risque | Contrôle |
| Pesées faussées | Balances étalonnées, pesée en présence du producteur, ticket |
| Producteurs fictifs | Registre des producteurs vérifié, visites |
| Prix non conformes | Barèmes officiels ou validés, contrôle des bordereaux |
| Paiements en espèces détournés | Paiement tracé, émargement, paiement mobile quand c’est possible |"""),
            ('Qualité, stocks et transformation', """- contrôle qualité à la réception (humidité, grade), traçé ;
- stocks en magasin inventoriés régulièrement ;
- rendement de transformation suivi : un écart inexpliqué signale une perte ou un détournement ;
- sous-produits et déchets comptabilisés."""),
            ('Export et traçabilité', """Les acheteurs internationaux exigent de plus en plus une **traçabilité** jusqu’à la parcelle et des preuves sur le travail des enfants, la déforestation ou les certifications. Le contrôle interne vérifie la fiabilité de ces données, autant que celle des documents d’export (qualité, poids, douane)."""),
            ('Les outils', """L’analyse des données d’achat (producteurs, poids, prix, paiements) repère les anomalies sur toutes les transactions ; la cartographie des risques par site et les campagnes de contrôle structurent le suivi. Les principes d’achat rejoignent ceux du [cycle achats](/guides/controle-interne-achats-procure-to-pay) et des [stocks](/guides/controle-interne-stocks-inventaire)."""),
        ],
        faq=[
            ('Quels sont les risques des achats aux producteurs ?', 'Les pesées faussées, les producteurs fictifs, les prix non conformes et le détournement des paiements en espèces.'),
            ('Comment repérer un détournement en usine ?', 'En suivant le rendement de transformation : un écart inexpliqué entre matière entrée et produit sorti est un signal d’alerte.'),
            ('Pourquoi la traçabilité devient-elle un enjeu de contrôle interne ?', 'Parce que les acheteurs exigent des preuves fiables sur l’origine et les conditions de production, et que ces données doivent être contrôlées.'),
        ],
        retenir='Pesées et producteurs vérifiés, paiements tracés, qualité et rendement suivis, données de traçabilité fiabilisées pour l’export.',
        liens=['controle-interne-achats-procure-to-pay', 'controle-interne-stocks-inventaire', 'analyse-de-donnees-audit-tests'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-hotellerie-tourisme',
        theme='processus-metiers',
        titre='Contrôle interne dans l’hôtellerie et la restauration',
        h1='Contrôle interne dans l’hôtellerie et la restauration : recettes, stocks, achats',
        description='Contrôle interne en hôtellerie-restauration : recettes et caisses, chambres non facturées, stocks de bar et cuisine, achats, personnel, réservations en ligne.',
        intro='Un hôtel ou un restaurant encaisse de nombreuses petites recettes, souvent en espèces, et consomme des stocks faciles à détourner (boissons, denrées). Les fraudes classiques — chambres non déclarées, ventes non enregistrées, surconsommation — se maîtrisent avec quelques contrôles réguliers.',
        sections=[
            ('Recettes et caisses', """- toute vente enregistrée dans le logiciel avant le service ;
- annulations et offerts autorisés par un responsable, analysés chaque semaine ;
- caisses arrêtées par service, écarts expliqués ;
- rapprochement des encaissements par carte et des relevés."""),
            ('Hébergement', """| Risque | Contrôle |
| Chambres occupées non facturées | Rapprochement du rapport de ménage et des chambres facturées |
| Tarifs modifiés sans accord | Remises au-delà du plafond validées |
| Réservations en ligne non enregistrées | Rapprochement avec les relevés des plateformes |
| Nuitées en espèces non déclarées | Analyse du taux d’occupation et des encaissements |"""),
            ('Stocks de bar et de cuisine', """- inventaires fréquents des boissons, au moins hebdomadaires ;
- coût matière comparé aux ventes : un ratio qui dérive signale des pertes ;
- réceptions contrôlées, accès aux réserves limité ;
- pertes et casses enregistrées.

Voir aussi le [contrôle de la caisse](/guides/controle-interne-caisse-especes) et des [stocks](/guides/controle-interne-stocks-inventaire)."""),
            ('Achats et personnel', """Achats regroupés auprès de fournisseurs référencés, plannings rapprochés de la paie, et formation du personnel aux règles de caisse. Un tableau de bord hebdomadaire (taux d’occupation, prix moyen, coût matière, écarts de caisse) permet à la direction de repérer les dérives tôt."""),
        ],
        faq=[
            ('Comment repérer des chambres non facturées ?', 'En rapprochant chaque jour le rapport du service de ménage et la liste des chambres facturées.'),
            ('Comment contrôler un bar ?', 'Par des inventaires fréquents des boissons, la comparaison du coût matière aux ventes et l’analyse des offerts et annulations.'),
            ('Quel indicateur suivre en restauration ?', 'Le ratio de coût matière : sa dérive signale des pertes, gaspillages ou détournements.'),
        ],
        retenir='Toute vente enregistrée, offerts et annulations analysés, chambres rapprochées du ménage, stocks de bar inventoriés et coût matière surveillé.',
        liens=['controle-interne-caisse-especes', 'controle-interne-stocks-inventaire', 'tableau-de-bord-risques-comite'],
        page_produit=_DEMO,
    ),
]
