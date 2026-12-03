"""Guides — lot 27 : logiciels GRC par secteur (10 articles).

Ne décrire que des fonctions qui existent dans Egalyx. Bibliothèque : 84 risques types, 8 secteurs
(banque, microfinance, assurance, industrie, services, secteur public, télécoms, santé…).
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-grc-assurance',
        theme='logiciels',
        titre='Logiciel GRC pour compagnie d’assurance',
        h1='Logiciel GRC pour l’assurance : risques, contrôle interne, audit et conformité',
        description='Logiciel GRC pour compagnies d’assurance et courtiers : cartographie des risques, contrôle permanent, audit, LCB-FT, fraude aux sinistres, reporting au régulateur.',
        intro='Les compagnies d’assurance doivent démontrer à leur régulateur — la CIMA dans la zone franc, l’ACPR en France — un dispositif de gestion des risques, de contrôle interne et d’audit. Le volume de contrats et de sinistres rend l’outillage indispensable.',
        sections=[
            ('Les risques propres à l’assurance', """| Domaine | Exemples |
| Souscription | Tarification inadaptée, sélection des risques |
| Sinistres | Fraude, provisionnement insuffisant |
| Placements | Risque de marché, concentration |
| Distribution | Intermédiaires, commissions |
| Conformité | LCB-FT, protection de la clientèle |"""),
            ('Avec Egalyx', """- **Bibliothèque de risques** comprenant le secteur de l’assurance.
- **Cartographie**, **KRI** (sinistralité, délais de règlement) et **incidents**.
- **Contrôle interne de niveau 2** et **campagnes** (dossiers sinistres, souscription).
- **Audit interne** et suivi des recommandations, y compris celles du régulateur.
- **Tiers** et vigilance **LCB-FT**, **criblage** des sanctions.
- **Plan de continuité** et rapport au comité."""),
            ('Points d’attention', """La fraude aux sinistres se détecte mieux par l’analyse des données (sinistres rapprochés, mêmes bénéficiaires, montants atypiques) ; la gouvernance des intermédiaires passe par l’évaluation des tiers. Voir [contrôle interne en assurance CIMA](/guides/controle-interne-assurance-cima)."""),
            ('Aller plus loin', """Voir [logiciel GRC banque et microfinance](/guides/logiciel-grc-banque-microfinance) et [logiciel de gestion de la fraude](/guides/logiciel-gestion-fraude)."""),
        ],
        faq=[
            ('Le logiciel couvre-t-il les exigences de la CIMA ?', 'Il structure risques, contrôle interne, audit et conformité attendus ; la conformité dépend de leur mise en œuvre effective.'),
            ('Peut-on suivre les recommandations du régulateur ?', 'Oui, comme recommandations externes dans le registre commun.'),
            ('La bibliothèque inclut-elle des risques d’assurance ?', 'Oui, l’assurance fait partie des secteurs de la bibliothèque.'),
        ],
        retenir='Une compagnie d’assurance a besoin d’un outil qui relie cartographie, contrôle permanent, audit, LCB-FT et suivi des recommandations du régulateur.',
        liens=['controle-interne-assurance-cima', 'logiciel-grc-banque-microfinance', 'logiciel-gestion-fraude'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-secteur-public',
        theme='logiciels',
        titre='Logiciel GRC pour le secteur public et les sociétés d’État',
        h1='Logiciel GRC pour administrations, établissements publics et sociétés d’État',
        description='Logiciel GRC pour le secteur public : cartographie par direction, contrôle interne, audit, recommandations des corps de contrôle, continuité, hébergement souverain.',
        intro='Ministères, agences, établissements publics et sociétés d’État sont de plus en plus attendus sur la maîtrise des risques par leurs tutelles, leurs bailleurs et les juridictions financières. Un outil commun aide à structurer la démarche entre de nombreuses directions.',
        sections=[
            ('Les besoins', """- cartographie des risques par direction et par programme ;
- contrôle interne sur les processus financiers et la commande publique ;
- audit interne et suivi de **toutes** les recommandations (inspection, cour des comptes, bailleurs) ;
- continuité des services essentiels ;
- hébergement maîtrisé des données."""),
            ('Avec Egalyx', """- **Structure** décrivant directions, services et entités, avec organigramme et niveau de gouvernance (conseil, direction générale).
- **Bibliothèque de risques** incluant le secteur public.
- **Registre des recommandations** internes et externes.
- **Plans de continuité d’activité** et exercices.
- **Installation sur site** possible."""),
            ('Démarrer', """| Étape | Durée indicative |
| Cartographie de deux directions pilotes | 1 à 2 mois |
| Extension aux autres directions | 3 à 6 mois |
| Contrôle interne et audit outillés | En parallèle |"""),
            ('Aller plus loin', """Voir [audit interne dans le secteur public](/guides/logiciel-audit-interne-secteur-public) et [contrôle interne en collectivité](/guides/logiciel-controle-interne-collectivite)."""),
        ],
        faq=[
            ('Le logiciel convient-il à une société d’État ?', 'Oui, il couvre risques, contrôle, audit et conformité avec une structure multi-directions.'),
            ('Peut-on l’héberger sur l’infrastructure publique ?', 'Oui, avec une installation sur site.'),
            ('Comment l’acheter ?', 'Généralement par une procédure de marché public sur cahier des charges.'),
        ],
        retenir='Dans le secteur public, un outil GRC commun structure la démarche entre directions et suit toutes les recommandations des corps de contrôle, avec un hébergement maîtrisé.',
        liens=['controle-interne-secteur-public', 'logiciel-audit-interne-secteur-public', 'appel-d-offres-logiciel-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-risques-hopital-clinique',
        theme='logiciels',
        titre='Logiciel de gestion des risques pour hôpital et clinique',
        h1='Gestion des risques en établissement de santé : quel logiciel ?',
        description='Logiciel de gestion des risques pour hôpitaux et cliniques : risques administratifs et financiers, incidents, contrôle interne, continuité, données de santé.',
        intro='Un établissement de santé gère deux familles de risques : les risques liés aux soins, souvent suivis par des outils de qualité spécialisés, et les risques de gestion — facturation, pharmacie, achats, continuité, données. C’est sur ces derniers qu’un logiciel GRC apporte le plus.',
        sections=[
            ('Les risques de gestion', """| Domaine | Risque |
| Facturation | Actes non facturés, rejets des payeurs |
| Pharmacie | Vols, péremptions, sorties non tracées |
| Achats | Fournisseurs, marchés |
| Continuité | Panne électrique, informatique |
| Données | Accès aux dossiers patients |"""),
            ('Avec Egalyx', """- **Bibliothèque de risques** comprenant le secteur de la santé.
- **Incidents** déclarés depuis l’application mobile, avec escalade.
- **Contrôle interne** : campagnes sur la facturation, la pharmacie, la caisse.
- **Plan de continuité** avec analyse d’impact et exercices.
- **Plans qualité** et actions d’amélioration.
- **Audit interne**."""),
            ('Articulation avec la qualité des soins', """Les événements indésirables liés aux soins relèvent souvent d’outils et de circuits propres ; le logiciel GRC couvre la gestion de l’établissement. Les deux doivent alimenter un même reporting à la direction. Voir [contrôle interne en établissement de santé](/guides/controle-interne-etablissement-sante)."""),
            ('Aller plus loin', """Voir [logiciel de plan de continuité](/guides/logiciel-plan-de-continuite-activite) et [gestion des incidents](/guides/logiciel-gestion-des-incidents)."""),
        ],
        faq=[
            ('Un logiciel GRC remplace-t-il le logiciel qualité des soins ?', 'Non : il couvre surtout les risques de gestion ; les deux se complètent.'),
            ('Peut-on gérer la continuité d’activité ?', 'Oui, avec plans de continuité, analyse d’impact et exercices.'),
            ('Les incidents peuvent-ils être déclarés sur le terrain ?', 'Oui, depuis l’application installée sur téléphone.'),
        ],
        retenir='En établissement de santé, le logiciel GRC couvre les risques de gestion — facturation, pharmacie, achats, continuité, données — en complément des outils qualité des soins.',
        liens=['controle-interne-etablissement-sante', 'logiciel-plan-de-continuite-activite', 'logiciel-gestion-des-incidents'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-risques-industrie-mines',
        theme='logiciels',
        titre='Logiciel de gestion des risques pour l’industrie et les mines',
        h1='Gestion des risques industriels et miniers : un logiciel pour la direction et les sites',
        description='Logiciel de gestion des risques pour l’industrie et les mines : sites, production, sécurité, environnement, approvisionnement, incidents, KRI, continuité.',
        intro='Arrêt de production, accident grave, rupture d’approvisionnement, défaut qualité, pollution : les risques industriels et miniers ont des conséquences lourdes. Les sites sont souvent éloignés du siège ; un outil commun donne à la direction une vue à jour.',
        sections=[
            ('Les risques majeurs', """| Famille | Exemples |
| Opérations | Arrêt des équipements lourds, défaillance technique |
| Sécurité | Accident industriel grave |
| Approvisionnement | Rupture de matières premières |
| Qualité | Produits non conformes |
| Environnement | Pollution, conformité environnementale |
| Fraude | Carburant, stocks, achats |"""),
            ('Avec Egalyx', """- **Cartographie par direction ou par site**, bibliothèque de risques incluant l’industrie.
- **Incidents** déclarés sur le terrain depuis le téléphone, avec escalade.
- **KRI** (disponibilité des équipements, incidents de sécurité, stocks critiques).
- **Plan de continuité** et stress test des plans.
- **Contrôle interne** et **analyse de données** sur achats, stocks et paie.
- **Tableau de bord stratégique** filtrable par entité."""),
            ('Exemple de tableau de bord', """Une direction de l’exploitation suit ses risques en surveillance renforcée (défaut qualité, rupture d’approvisionnement, accident grave, défaillance technique) et les risques sans dispositif de maîtrise, signalés automatiquement."""),
            ('Aller plus loin', """Voir [contrôle interne dans l’industrie](/guides/controle-interne-industrie-production) et [contrôle interne dans une société minière](/guides/controle-interne-societe-miniere)."""),
        ],
        faq=[
            ('Peut-on cartographier les risques par site ?', 'Oui, la structure décrit pays, filiales, directions et services, chacun avec sa cartographie.'),
            ('Les sites éloignés peuvent-ils déclarer des incidents ?', 'Oui, depuis l’application installée sur téléphone.'),
            ('Le logiciel gère-t-il la continuité ?', 'Oui, avec plans de continuité, exercices et stress test.'),
        ],
        retenir='Pour l’industrie et les mines, outillez cartographie par site, incidents de terrain, KRI et continuité, avec une vue consolidée pour la direction.',
        liens=['controle-interne-industrie-production', 'controle-interne-societe-miniere', 'logiciel-plan-de-continuite-activite'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-risques-btp',
        theme='logiciels',
        titre='Logiciel de gestion des risques pour le BTP',
        h1='Gestion des risques dans le BTP : chantiers, marchés, sous-traitance',
        description='Logiciel de gestion des risques pour entreprises de BTP : risques de chantier, marchés, sous-traitants, sécurité, matériel, carburant, trésorerie, incidents.',
        intro='Dans le BTP, chaque chantier est un projet à risques : dépassements, accidents, sous-traitants défaillants, vols de matériaux, retards de paiement. Le siège doit suivre ces risques sans se rendre sur chaque chantier.',
        sections=[
            ('Les risques à suivre', """| Domaine | Risque |
| Marchés | Prix sous-estimés, avenants non obtenus |
| Chantier | Retards, malfaçons, accidents |
| Sous-traitance | Défaillance, travail dissimulé |
| Matériel et carburant | Vols, usage privé |
| Trésorerie | Retards de paiement des maîtres d’ouvrage |"""),
            ('Avec Egalyx', """- **Cartographie** des risques par direction ou par activité.
- **Incidents** déclarés depuis le chantier sur téléphone.
- **Évaluation des fournisseurs et sous-traitants**.
- **Analyse de données** sur achats et paie.
- **KRI** (créances échues, accidents, avancement).
- **Plans d’action** suivis jusqu’à la clôture."""),
            ('Les contrôles clés', """Validation des avenants, réception des travaux par une personne distincte, suivi du carburant par véhicule, rapprochement des heures déclarées et des présences. Voir [contrôle interne dans le BTP](/guides/controle-interne-btp-chantiers) et [carburant et flotte](/guides/controle-interne-carburant-flotte-vehicules)."""),
            ('Aller plus loin', """Voir [projets d’investissement](/guides/controle-interne-projets-investissement) et [évaluation des fournisseurs](/guides/logiciel-evaluation-fournisseurs)."""),
        ],
        faq=[
            ('Peut-on suivre les risques chantier par chantier ?', 'Oui en créant des cartographies par activité ou par entité, avec incidents rattachés.'),
            ('Les sous-traitants peuvent-ils être évalués ?', 'Oui, avec le module d’évaluation des fournisseurs.'),
            ('Le chef de chantier peut-il utiliser l’outil ?', 'Oui, depuis son téléphone pour déclarer un incident ou mettre à jour une action.'),
        ],
        retenir='Dans le BTP, suivez les risques par activité, faites déclarer les incidents depuis le chantier, évaluez les sous-traitants et contrôlez carburant, matériel et avenants.',
        liens=['controle-interne-btp-chantiers', 'controle-interne-carburant-flotte-vehicules', 'logiciel-evaluation-fournisseurs'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-ong',
        theme='logiciels',
        titre='Logiciel GRC pour ONG et projets financés',
        h1='Gestion des risques et contrôle interne pour les ONG : quel outil ?',
        description='Logiciel GRC pour ONG et projets financés par des bailleurs : risques par projet, contrôle des dépenses, fraude, partenaires, audits, suivi des recommandations.',
        intro='Les ONG et organisations gérant des projets financés doivent rassurer leurs bailleurs : dépenses justifiées, partenaires fiables, fraude maîtrisée, recommandations d’audit mises en œuvre. Un outil GRC structure cette démonstration.',
        sections=[
            ('Les attentes des bailleurs', """- cartographie des risques par projet ou par pays ;
- procédures et contrôles sur les dépenses ;
- évaluation des partenaires de mise en œuvre ;
- dispositif d’alerte et de lutte contre la fraude ;
- suivi des recommandations des audits externes."""),
            ('Avec Egalyx', """- **Cartographie** par pays, projet ou entité.
- **Évaluation des tiers** (partenaires, fournisseurs) et **criblage** des listes de sanctions.
- **Dispositif d’alerte** confidentiel.
- **Registre des recommandations** incluant celles des auditeurs externes et des bailleurs.
- **Formations conformité** (anticorruption, protection des données) avec preuve de suivi.
- **Paiement** de l’abonnement par Mobile Money ou carte selon les moyens activés."""),
            ('Les contrôles prioritaires', """| Domaine | Contrôle |
| Dépenses | Pièces justificatives, validation selon délégation |
| Partenaires | Évaluation avant contrat, suivi des rapports |
| Trésorerie | Double signature, rapprochements |
| Sanctions | Criblage des bénéficiaires et fournisseurs |"""),
            ('Aller plus loin', """Voir [contrôle interne des ONG et projets](/guides/controle-interne-ong-projets) et [criblage des listes de sanctions](/guides/outil-criblage-listes-sanctions)."""),
        ],
        faq=[
            ('Le criblage des sanctions est-il utile pour une ONG ?', 'Oui, les bailleurs l’exigent souvent pour les partenaires, fournisseurs et parfois bénéficiaires.'),
            ('Peut-on suivre les recommandations des auditeurs du bailleur ?', 'Oui, comme recommandations externes.'),
            ('Le logiciel convient-il à une petite ONG ?', 'Oui en commençant par la cartographie, les tiers et le suivi des recommandations.'),
        ],
        retenir='Pour une ONG, un outil GRC démontre aux bailleurs la maîtrise des risques par projet, l’évaluation des partenaires, le criblage et le suivi des recommandations.',
        liens=['controle-interne-ong-projets', 'outil-criblage-listes-sanctions', 'logiciel-evaluation-fournisseurs'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-fintech-monnaie-electronique',
        theme='logiciels',
        titre='Logiciel GRC pour fintech et établissement de monnaie électronique',
        h1='Fintech, Mobile Money, établissements de paiement : quel logiciel GRC ?',
        description='Logiciel GRC pour fintech, émetteurs de monnaie électronique et établissements de paiement : LCB-FT, risque opérationnel, fraude, agents, continuité, régulateur.',
        intro='Les émetteurs de monnaie électronique et les fintech grandissent vite, avec des volumes de transactions énormes, un réseau d’agents et un régulateur exigeant. La gestion des risques doit suivre ce rythme sans freiner l’activité.',
        sections=[
            ('Les risques spécifiques', """| Domaine | Risque |
| LCB-FT | Fractionnement, comptes de passage, agents complices |
| Fraude | Prise de contrôle de comptes, fraude interne |
| Opérationnel | Indisponibilité de la plateforme |
| Réseau d’agents | Non-respect des procédures, liquidité |
| Conformité | Exigences du régulateur, protection des données |"""),
            ('Avec Egalyx', """- **Tests LCB-FT** dans l’analyse de données (KYC, dépôts fractionnés, PPE, pays à risque, transit) et **audit continu** sur les transactions.
- **Tiers** et niveau de vigilance, **criblage** des sanctions.
- **Incidents** et **KRI** (disponibilité, fraude, alertes non traitées).
- **Contrôle de niveau 2** sur le réseau d’agents.
- **Plan de continuité** et stress test.
- **Profil réglementaire UEMOA** (BCEAO, CENTIF) ou France / UE."""),
            ('Avancer vite sans perdre la maîtrise', """Commencez par la cartographie LCB-FT et opérationnelle, quelques KRI quotidiens et les tests de transactions programmés ; élargissez ensuite. Voir [contrôle interne de la monnaie électronique](/guides/controle-interne-monnaie-electronique) et [surveillance des transactions](/guides/surveillance-des-transactions-scenarios)."""),
            ('Aller plus loin', """Voir [logiciel KYC et LCB-FT](/guides/logiciel-kyc-lcb-ft) et [audit continu](/guides/logiciel-audit-continu)."""),
        ],
        faq=[
            ('Le logiciel remplace-t-il un outil de surveillance des transactions en temps réel ?', 'Non : il teste et audite les données de façon programmée ; un outil temps réel reste nécessaire pour bloquer les opérations.'),
            ('Peut-on contrôler les agents ?', 'Oui, par des campagnes de contrôle de niveau 2 et des tests sur les données de transactions.'),
            ('Le profil UEMOA est-il disponible ?', 'Oui, avec les références BCEAO, CENTIF et la loi uniforme.'),
        ],
        retenir='Une fintech a besoin d’une cartographie LCB-FT et opérationnelle, de tests de transactions programmés, de KRI quotidiens et d’un contrôle du réseau d’agents.',
        liens=['controle-interne-monnaie-electronique', 'logiciel-kyc-lcb-ft', 'surveillance-des-transactions-scenarios'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-risques-pme',
        theme='logiciels',
        titre='Logiciel de gestion des risques pour PME',
        h1='Gestion des risques en PME : un logiciel utile dès les premières semaines',
        description='Logiciel de gestion des risques pour PME : cartographie rapide, incidents, plans d’action, contrôles clés, tableau de bord du dirigeant, coût adapté.',
        intro='La gestion des risques n’est pas réservée aux grands groupes. Une PME qui perd son principal client, subit une fraude au faux RIB ou un incendie peut disparaître. Un outil simple aide le dirigeant à voir ses risques et à agir.',
        sections=[
            ('Ce dont une PME a besoin', """- une cartographie de 20 à 40 risques ;
- quelques **contrôles clés** sur la trésorerie et les achats ;
- la **déclaration des incidents** ;
- des **plans d’action** suivis ;
- un **tableau de bord** pour le dirigeant ;
- un plan de continuité minimal."""),
            ('Avec Egalyx', """Bibliothèque de risques pour démarrer, import Excel, évaluation guidée, matrice et tableau d’analyse automatiques, incidents depuis le téléphone, plans d’action avec relances, tableau de bord, assistant intégré. Les modules s’activent progressivement selon les besoins."""),
            ('Les cinq risques à traiter en priorité', """| Risque | Mesure simple |
| Fraude au faux RIB / au président | Contre-appel et double validation |
| Dépendance à un client | Suivi de la part du premier client |
| Trésorerie | Plan à 13 semaines |
| Informatique | Sauvegardes testées |
| Personnes clés | Suppléants identifiés |"""),
            ('Aller plus loin', """Voir [cartographie des risques pour PME](/guides/logiciel-cartographie-risques-pme) et [contrôle interne en PME](/guides/controle-interne-pme)."""),
        ],
        faq=[
            ('Une PME a-t-elle besoin d’un logiciel de gestion des risques ?', 'Pas toujours au départ ; il devient utile dès qu’il faut suivre incidents, actions et plusieurs responsables.'),
            ('Combien de temps pour démarrer ?', 'Quelques semaines avec une bibliothèque de risques et un outil guidé.'),
            ('Le dirigeant peut-il l’utiliser seul ?', 'Oui, l’outil est conçu pour être pris en main sans consultant.'),
        ],
        retenir='En PME, cartographiez 20 à 40 risques, outillez quelques contrôles clés et les incidents, et suivez les actions dans un tableau de bord simple.',
        liens=['logiciel-cartographie-risques-pme', 'controle-interne-pme', 'logiciel-controle-interne-pme'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-groupe-filiales',
        theme='logiciels',
        titre='Logiciel GRC pour groupe et filiales',
        h1='Logiciel GRC pour un groupe : piloter les risques et le contrôle de toutes les filiales',
        description='Logiciel GRC pour groupes multi-pays : structure pays, pôles, filiales, échelles communes, droits par entité, consolidation, audit des filiales, reporting groupe.',
        intro='La direction d’un groupe veut une vue consolidée ; chaque filiale veut garder la main sur son périmètre. Un logiciel GRC de groupe doit concilier les deux : référentiels communs, droits cloisonnés, consolidation automatique.',
        sections=[
            ('Les exigences d’un groupe', """| Exigence | Traduction |
| Référentiels communs | Échelles, taxonomie, bibliothèque de risques |
| Autonomie des filiales | Droits par périmètre |
| Consolidation | Tableau de bord groupe filtrable |
| Audit des filiales | Missions, univers d’audit par entité |
| Suivi des recommandations | Registre commun, vue par filiale |"""),
            ('Avec Egalyx', """La structure décrit **pays, pôles, filiales, directions et services** ; l’**organigramme** en arbre la représente, avec en option le niveau de gouvernance (conseil, direction générale, fonctions rattachées). Les permissions limitent chacun à son périmètre. Le **tableau de bord stratégique** filtre par pays, pôle et direction ; l’**univers d’audit** peut inclure chaque filiale ; le **registre des recommandations** se lit par direction."""),
            ('Mettre en place', """1. Fixer les référentiels communs au niveau groupe.
2. Décrire la structure.
3. Déployer filiale par filiale.
4. Consolider et présenter au comité du groupe."""),
            ('Aller plus loin', """Voir [contrôle interne dans un groupe](/guides/controle-interne-groupe-filiales) et [cartographie multi-entités](/guides/logiciel-cartographie-risques-groupe-multi-entites)."""),
        ],
        faq=[
            ('Chaque filiale peut-elle avoir ses propres utilisateurs ?', 'Oui, avec des droits limités à son périmètre.'),
            ('La direction du groupe voit-elle tout ?', 'Oui, avec une vue consolidée filtrable par pays, pôle et direction.'),
            ('Peut-on gérer plusieurs devises ?', 'L’organisation a une devise de référence réglable ; les analyses utilisent celle du profil.'),
        ],
        retenir='Un logiciel GRC de groupe impose des référentiels communs, cloisonne les filiales et consolide automatiquement pour la direction.',
        liens=['controle-interne-groupe-filiales', 'logiciel-cartographie-risques-groupe-multi-entites', 'gouvernance-grc-integree'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-transport-logistique',
        theme='logiciels',
        titre='Logiciel GRC pour le transport et la logistique',
        h1='Gestion des risques dans le transport et la logistique : quel outil ?',
        description='Logiciel GRC pour transporteurs et logisticiens : flotte, carburant, sinistres, sécurité, sous-traitance, douane, continuité, incidents et KRI.',
        intro='Transporteurs, transitaires et logisticiens gèrent des flottes, des entrepôts, des sous-traitants et des marchandises de clients. Accidents, vols, carburant, retards et litiges douaniers composent un profil de risques très opérationnel.',
        sections=[
            ('Les risques à suivre', """| Domaine | Risque |
| Flotte | Accidents, entretien, carburant |
| Marchandises | Vols, avaries, litiges clients |
| Sous-traitance | Transporteurs affrétés non fiables |
| Douane | Déclarations erronées, pénalités |
| Continuité | Indisponibilité d’un entrepôt ou du système |"""),
            ('Avec Egalyx', """- **Incidents** déclarés par les équipes depuis le téléphone (accident, vol, avarie), avec escalade.
- **KRI** : sinistralité, consommation de carburant, retards.
- **Évaluation des fournisseurs** et sous-traitants.
- **Analyse de données** sur achats et paie.
- **Plan de continuité** pour les sites critiques.
- **Plans d’action** suivis."""),
            ('Le carburant, poste sensible', """Le rapprochement consommation réelle / consommation théorique et l’analyse des relevés de cartes carburant sont les contrôles les plus rentables. Voir [carburant et flotte](/guides/controle-interne-carburant-flotte-vehicules)."""),
            ('Aller plus loin', """Voir [contrôle interne transport et logistique](/guides/controle-interne-transport-logistique)."""),
        ],
        faq=[
            ('Les chauffeurs peuvent-ils déclarer des incidents ?', 'Oui, depuis l’application installée sur leur téléphone, selon leurs droits.'),
            ('Peut-on suivre la consommation de carburant ?', 'Comme KRI, alimenté manuellement ou automatiquement depuis une source.'),
            ('Les transporteurs affrétés peuvent-ils être évalués ?', 'Oui, avec le module d’évaluation des fournisseurs.'),
        ],
        retenir='Dans le transport et la logistique, outillez la déclaration d’incidents sur le terrain, les KRI de flotte et de carburant, l’évaluation des sous-traitants et la continuité.',
        liens=['controle-interne-transport-logistique', 'controle-interne-carburant-flotte-vehicules', 'logiciel-gestion-des-incidents'],
        page_produit=_DEMO,
    ),
]
