"""Guides — lot 17 : processus métiers et secteurs (10 articles)."""

_CI = ('Logiciel de contrôle interne', '/guides/logiciel-controle-interne')

ARTICLES = [
    dict(
        slug='controle-interne-recouvrement-creances',
        theme='processus-metiers',
        titre='Contrôle interne du recouvrement des créances',
        h1='Contrôle interne du recouvrement : réduire les impayés et éviter les détournements',
        description='Les contrôles clés du recouvrement : relances graduées, suivi de la balance âgée, échéanciers, contentieux, passages en perte, encaissements et séparation des tâches.',
        intro='Une créance non recouvrée est une vente offerte. Le recouvrement doit être organisé, suivi et contrôlé, d’autant qu’il expose à des risques de détournement : encaissement non reversé, avoir fictif pour masquer un vol, passage en perte de complaisance.',
        sections=[
            ('Une procédure graduée', """| Délai après échéance | Action |
| J+1 à J+15 | Relance amiable (courriel, appel) |
| J+30 | Relance écrite, blocage des nouvelles commandes |
| J+45 à J+60 | Mise en demeure |
| Au-delà | Transmission au contentieux ou à un organisme de recouvrement |

Les délais s’adaptent à l’activité ; l’essentiel est qu’ils soient écrits et appliqués."""),
            ('Les contrôles clés', """- revue mensuelle de la **balance âgée** par la direction financière ;
- échéanciers de paiement validés selon les délégations et suivis ;
- **passages en perte** autorisés par un responsable sur dossier documenté ;
- séparation entre la personne qui relance, celle qui encaisse et celle qui comptabilise ;
- confirmation périodique des soldes auprès d’un échantillon de clients."""),
            ('Les signaux de fraude', """Paiement client reçu mais non affecté, client qui affirme avoir payé, avoirs émis juste après un encaissement, créances anciennes passées en perte sans relance documentée. Ces cas méritent une analyse, voire une [enquête interne](/guides/enquete-interne-fraude-conduire)."""),
            ('Les indicateurs', """DSO, taux de créances échues à plus de 90 jours, montant passé en perte, taux de recouvrement des dossiers transmis au contentieux. Ils complètent la gestion du [risque de crédit clients](/guides/gestion-du-risque-de-credit-clients)."""),
        ],
        faq=[
            ('Qui doit relancer les clients ?', 'Une personne ou un service qui n’encaisse pas et ne comptabilise pas les règlements.'),
            ('Quand passer une créance en perte ?', 'Lorsque le recouvrement est jugé impossible, sur dossier documenté et avec l’autorisation d’un responsable.'),
            ('Pourquoi confirmer les soldes clients ?', 'Pour détecter les paiements détournés et les écarts que le client ne reconnaît pas.'),
        ],
        retenir='Écrivez et appliquez une procédure de relance graduée, suivez la balance âgée chaque mois, autorisez strictement les passages en perte et séparez relance, encaissement et comptabilisation.',
        liens=['gestion-du-risque-de-credit-clients', 'controle-interne-ventes-facturation', 'checklist-audit-ventes-creances-clients'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-notes-de-frais',
        theme='processus-metiers',
        titre='Contrôle interne des notes de frais',
        h1='Notes de frais : les contrôles pour éviter abus et fraudes',
        description='Encadrer les notes de frais : politique, plafonds, justificatifs, validation, contrôles par sondage, analyse de données, cartes d’entreprise et signaux d’alerte.',
        intro='Les notes de frais représentent rarement des montants énormes, mais elles sont le terrain de fraude le plus fréquent dans beaucoup d’organisations. Elles sont aussi un sujet sensible, car elles touchent tous les niveaux hiérarchiques, y compris la direction.',
        sections=[
            ('La politique de frais', """Elle fixe les dépenses remboursables, les plafonds (hôtel, repas, transport), les justificatifs exigés, le délai de soumission et les règles pour les invitations de tiers, en cohérence avec la [politique cadeaux et invitations](/guides/modele-politique-cadeaux-invitations)."""),
            ('Les contrôles', """| Contrôle | Qui |
| Justificatif original pour chaque dépense | Le salarié, vérifié par la comptabilité |
| Validation par le supérieur hiérarchique | Le manager, jamais le bénéficiaire lui-même |
| Frais de la direction validés par une autre instance | Président, comité ou directeur financier |
| Contrôle de conformité à la politique | Comptabilité |
| Revue par sondage | Contrôle interne |"""),
            ('Les fraudes classiques', """- même justificatif présenté deux fois (ou par deux salariés) ;
- kilométrage gonflé ou trajets fictifs ;
- dépenses personnelles déguisées ;
- reçus modifiés ou fabriqués ;
- invitations de proches présentées comme des clients."""),
            ('L’analyse de données', """Sur l’ensemble des notes : doublons de montant, date et fournisseur ; dépenses le week-end ou pendant les congés ; montants juste sous les plafonds ; montants ronds ; fréquence anormale chez un même salarié. Les [tests sur données](/guides/analyse-de-donnees-audit-tests) ciblent l’échantillon à examiner en détail."""),
        ],
        faq=[
            ('Qui doit valider les notes de frais du directeur général ?', 'Une instance indépendante de lui : président du conseil, comité d’audit ou directeur financier selon l’organisation.'),
            ('Quelles sont les fraudes les plus fréquentes ?', 'Doublons de justificatifs, kilométrage gonflé, dépenses personnelles et reçus falsifiés.'),
            ('Comment contrôler efficacement les notes de frais ?', 'En combinant validation hiérarchique, contrôle de conformité et analyse de données sur la totalité des notes.'),
        ],
        retenir='Fixez une politique claire, faites valider chaque note par une personne différente du bénéficiaire, y compris pour la direction, et analysez toutes les notes pour cibler les contrôles.',
        liens=['modele-politique-cadeaux-invitations', 'triangle-de-la-fraude-cressey', 'analyse-de-donnees-audit-tests'],
        page_produit=('Logiciel d’analyse de données pour l’audit', '/guides/logiciel-analyse-de-donnees-audit'),
    ),
    dict(
        slug='controle-interne-marches-publics',
        theme='processus-metiers',
        titre='Contrôle interne des marchés et appels d’offres',
        h1='Contrôle interne des marchés et appels d’offres : transparence et traçabilité',
        description='Les contrôles clés des marchés publics et appels d’offres : besoin, publicité, ouverture des plis, évaluation, attribution, exécution, collusion.',
        intro='Les marchés publics — et plus largement les appels d’offres des grandes entreprises — concentrent des montants importants et des risques de favoritisme, de collusion et de corruption. Le contrôle interne vise à garantir l’égalité de traitement et la traçabilité de chaque étape.',
        sections=[
            ('Les étapes à risque', """| Étape | Risque | Contrôle |
| Expression du besoin | Cahier des charges taillé pour un fournisseur | Revue du cahier des charges par une personne indépendante |
| Choix de la procédure | Fractionnement pour éviter l’appel d’offres | Suivi des cumuls par nature d’achat |
| Publicité | Information réservée à certains candidats | Publication selon les règles, registre des retraits |
| Ouverture des plis | Modification d’offres | Commission, procès-verbal signé, horodatage |
| Évaluation | Notation orientée | Grille publiée à l’avance, évaluateurs multiples, déclaration de conflits |
| Attribution | Décision non motivée | Rapport d’analyse, validation selon délégations |
| Exécution | Avenants injustifiés, réception de complaisance | Contrôle des avenants, réception par une commission |"""),
            ('Les signaux de collusion', """Offres aux prix très proches ou en écart constant, rotation des attributaires, candidats qui se retirent, sous-traitance au perdant, fautes de frappe identiques dans plusieurs offres. Ces signaux justifient une analyse approfondie."""),
            ('Les conflits d’intérêts', """Chaque membre de commission signe une [déclaration d’absence de conflit d’intérêts](/guides/conflit-d-interets-declaration) pour chaque procédure. Les liens entre agents et soumissionnaires peuvent être recherchés par croisement de données (adresses, comptes bancaires, dirigeants)."""),
            ('Spécificités du secteur public', """Les règles de passation sont fixées par le code des marchés publics de chaque pays, avec des organes de contrôle et de régulation dédiés. Le contrôle interne vérifie le respect de ces règles et la conservation de l’ensemble du dossier. Voir aussi le [contrôle interne dans le secteur public](/guides/controle-interne-secteur-public) et les [achats](/guides/controle-interne-achats-procure-to-pay)."""),
        ],
        faq=[
            ('Quels sont les principaux risques des appels d’offres ?', 'Favoritisme, collusion entre candidats, corruption, fractionnement pour éviter la mise en concurrence et avenants injustifiés.'),
            ('Comment détecter une collusion ?', 'Par l’analyse des prix, de la rotation des attributaires, des retraits de candidats et des similitudes entre offres.'),
            ('Les membres de commission doivent-ils déclarer leurs conflits ?', 'Oui, pour chaque procédure, par écrit, avec retrait en cas de conflit.'),
        ],
        retenir='Faites revoir les cahiers des charges, publiez la grille d’évaluation, tracez l’ouverture des plis, faites déclarer les conflits d’intérêts et surveillez avenants et signaux de collusion.',
        liens=['controle-interne-achats-procure-to-pay', 'controle-interne-secteur-public', 'conflit-d-interets-declaration'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-carburant-flotte-vehicules',
        theme='processus-metiers',
        titre='Contrôle interne du carburant et de la flotte de véhicules',
        h1='Flotte de véhicules et carburant : les contrôles contre les pertes',
        description='Maîtriser les coûts et les fraudes sur le carburant et la flotte : cartes carburant, consommation théorique, carnets de bord, géolocalisation, entretien et sinistres.',
        intro='Pour une entreprise de transport, de BTP, de distribution ou une administration, le carburant est un poste majeur et une source de fraude fréquente : cartes utilisées pour des véhicules personnels, siphonnage, kilométrage falsifié. Des contrôles simples réduisent fortement les pertes.',
        sections=[
            ('Les risques', """- carte carburant utilisée pour un autre véhicule ou revendue ;
- volume facturé supérieur au volume servi (complicité avec la station) ;
- siphonnage ou revente de carburant de la cuve interne ;
- usage privé des véhicules ;
- entretien facturé mais non réalisé ;
- sinistres non déclarés ou mal gérés."""),
            ('Les contrôles clés', """| Contrôle | Principe |
| Carte nominative par véhicule | Plafond par plein et par mois, code confidentiel |
| Carnet de bord ou relevé kilométrique | Kilométrage saisi à chaque plein |
| Consommation théorique | Comparaison litres / 100 km au standard du véhicule |
| Gestion de la cuve interne | Jaugeage, bons de sortie, rapprochement entrées/sorties |
| Géolocalisation | Comparaison des trajets avec les missions |
| Entretien | Contrôle des factures avec les interventions planifiées |"""),
            ('L’analyse des données de cartes', """Les relevés des cartes carburant se prêtent bien à l’[analyse de données](/guides/analyse-de-donnees-audit-tests) : pleins supérieurs à la capacité du réservoir, deux pleins rapprochés, pleins le week-end ou loin des zones d’activité, consommation anormale par véhicule ou chauffeur."""),
            ('Le suivi de la flotte', """Tenez un registre des véhicules (affectation, assurance, visites techniques, sinistres) et des indicateurs : coût au kilomètre, consommation moyenne, taux d’immobilisation. Le secteur du [transport et de la logistique](/guides/controle-interne-transport-logistique) a des enjeux spécifiques."""),
        ],
        faq=[
            ('Comment détecter une fraude au carburant ?', 'En comparant la consommation réelle à la consommation théorique et en analysant les relevés de cartes (pleins excessifs, horaires, lieux).'),
            ('La géolocalisation des véhicules est-elle permise ?', 'Oui sous conditions : information des salariés et respect des règles de protection des données du pays.'),
            ('Faut-il une carte par véhicule ou par chauffeur ?', 'Une carte par véhicule, avec saisie du kilométrage, facilite le contrôle de la consommation.'),
        ],
        retenir='Affectez une carte par véhicule avec plafonds, saisissez le kilométrage à chaque plein, comparez à la consommation théorique et analysez les relevés de cartes.',
        liens=['controle-interne-transport-logistique', 'analyse-de-donnees-audit-tests', 'controle-interne-btp-chantiers'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-projets-investissement',
        theme='processus-metiers',
        titre='Contrôle interne des projets d’investissement',
        h1='Projets d’investissement : contrôler la décision, l’exécution et les bénéfices',
        description='Les contrôles clés des projets d’investissement : étude de rentabilité, validation, gouvernance, suivi budgétaire, avenants, réception et revue post-investissement.',
        intro='Construction d’une usine, déploiement d’un système informatique, ouverture d’agences : les projets d’investissement engagent des montants élevés sur plusieurs années. Les dépassements de budget et de délai sont fréquents, et les bénéfices promis rarement vérifiés.',
        sections=[
            ('Avant la décision', """- étude de faisabilité et de rentabilité avec hypothèses explicites ;
- analyse des risques du projet ;
- comparaison d’alternatives ;
- validation selon les [délégations](/guides/delegation-de-pouvoirs-signature), par le conseil au-delà d’un seuil."""),
            ('Pendant l’exécution', """| Contrôle | Objectif |
| Comité de pilotage régulier | Décisions, arbitrages, alertes |
| Suivi budget engagé / réalisé / reste à faire | Anticiper les dépassements |
| Validation des avenants | Éviter les dérives de périmètre et de coût |
| Contrôle des situations de travaux ou jalons | Payer ce qui est réellement réalisé |
| Registre des risques du projet | Suivre et traiter les risques |"""),
            ('La réception', """La réception (travaux, système) est prononcée par une commission sur la base de tests ou de constats, avec liste des réserves et suivi de leur levée. Le dernier paiement et la libération des retenues de garantie dépendent de cette levée."""),
            ('La revue post-investissement', """Six à dix-huit mois après la mise en service, comparez coûts, délais et bénéfices réels aux hypothèses de départ. Cette revue, souvent négligée, améliore les décisions suivantes. L’audit interne peut la mener dans le cadre d’un [audit de performance](/guides/audit-de-performance-efficacite)."""),
        ],
        faq=[
            ('Qu’est-ce qu’une revue post-investissement ?', 'Une comparaison, après mise en service, des coûts, délais et bénéfices réels avec ceux prévus lors de la décision.'),
            ('Comment éviter les dépassements de budget ?', 'Par un suivi engagé, réalisé et reste à faire, une validation stricte des avenants et un comité de pilotage actif.'),
            ('L’audit interne doit-il intervenir pendant un projet ?', 'Oui, sur les grands projets, par des revues à des étapes clés, sans se substituer au pilotage.'),
        ],
        retenir='Décidez sur des hypothèses explicites, suivez engagé et reste à faire, validez chaque avenant, réceptionnez avec réserves et vérifiez les bénéfices après la mise en service.',
        liens=['controle-interne-immobilisations', 'audit-de-performance-efficacite', 'controle-interne-btp-chantiers'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-etablissement-sante',
        theme='processus-metiers',
        titre='Contrôle interne dans les établissements de santé',
        h1='Contrôle interne en clinique et hôpital : les risques et les contrôles clés',
        description='Contrôle interne en établissement de santé : facturation des actes, tiers payants, pharmacie, caisse, gardes et protection des données de santé.',
        intro='Cliniques, hôpitaux et centres de santé combinent des risques financiers classiques et des enjeux propres : facturation complexe, médicaments à forte valeur, données de santé sensibles et continuité des soins. Le contrôle interne y protège autant les finances que les patients.',
        sections=[
            ('Les risques spécifiques', """| Domaine | Risque |
| Facturation | Actes réalisés non facturés, actes facturés non réalisés |
| Tiers payants | Rejets d’assureurs non suivis, créances anciennes |
| Pharmacie | Vols, péremption, sorties non justifiées |
| Caisse | Encaissements non reversés, remises non autorisées |
| Ressources humaines | Gardes et heures supplémentaires non justifiées |
| Données | Accès non autorisé aux dossiers patients |"""),
            ('La chaîne de facturation', """Le contrôle clé est le rapprochement entre l’activité (actes, séjours, examens enregistrés dans le dossier patient) et la facturation. Suivez les dossiers non facturés, les rejets des assureurs et mutuelles et l’ancienneté des créances par payeur."""),
            ('La pharmacie et les stocks', """- inventaires tournants des produits à forte valeur ;
- traçabilité des sorties par service et par patient ;
- gestion des périmés ;
- accès restreint et contrôle renforcé des produits sensibles.

Les principes rejoignent ceux du [contrôle des stocks](/guides/controle-interne-stocks-inventaire)."""),
            ('Caisse, paie et données', """La [caisse](/guides/controle-interne-caisse-especes) suit les règles classiques (clôture quotidienne, dépôt, séparation). Les gardes et heures supplémentaires sont rapprochées des plannings validés ([contrôle de la paie](/guides/controle-interne-paie-fraude)). L’accès aux dossiers patients est limité au besoin et tracé, conformément à la réglementation sur les données de santé."""),
        ],
        faq=[
            ('Quel est le principal risque financier d’une clinique ?', 'Souvent la perte de recettes : actes non facturés, rejets d’assureurs non traités et créances anciennes.'),
            ('Comment contrôler la pharmacie hospitalière ?', 'Par des inventaires tournants, la traçabilité des sorties et un accès restreint aux produits sensibles.'),
            ('Les données de santé exigent-elles des mesures particulières ?', 'Oui : accès limité au besoin, traçabilité et formalités spécifiques auprès de l’autorité de protection des données.'),
        ],
        retenir='Rapprochez activité et facturation, suivez les rejets des payeurs, sécurisez la pharmacie par inventaires et traçabilité, et protégez strictement les données de santé.',
        liens=['controle-interne-stocks-inventaire', 'controle-interne-caisse-especes', 'controle-interne-paie-fraude'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-etablissement-enseignement',
        theme='processus-metiers',
        titre='Contrôle interne dans les établissements d’enseignement',
        h1='Contrôle interne en école et université : frais de scolarité, bourses et examens',
        description='Les contrôles clés des écoles et universités : inscriptions, frais de scolarité, bourses, réductions, examens et diplômes, paie des enseignants vacataires et achats.',
        intro='Écoles privées, universités, centres de formation : leurs recettes reposent sur les frais de scolarité et leur réputation sur l’intégrité des examens. Ces deux domaines concentrent l’essentiel des risques.',
        sections=[
            ('Les frais de scolarité', """| Risque | Contrôle |
| Étudiant inscrit sans paiement | Rapprochement des listes de classe et des encaissements |
| Réduction ou exonération non autorisée | Grille de réductions et validation hiérarchique |
| Encaissement détourné | Paiement bancaire ou mobile privilégié, reçus numérotés |
| Créances anciennes | Suivi par promotion, règles de blocage des résultats |"""),
            ('Les bourses et aides', """Critères écrits, commission d’attribution, conservation des justificatifs, contrôle de l’effectivité de l’inscription des bénéficiaires et rapprochement avec les financeurs."""),
            ('Les examens et diplômes', """- sécurité des sujets avant l’épreuve ;
- anonymat des copies lorsque c’est possible ;
- traçabilité des modifications de notes, validées par le jury ;
- registre des diplômes délivrés et protection contre la falsification ;
- séparation entre saisie et validation des notes dans le système."""),
            ('Paie et achats', """Les heures des enseignants vacataires sont rapprochées des emplois du temps et des feuilles d’émargement avant paiement, selon les principes du [contrôle de la paie](/guides/controle-interne-paie-fraude). Les achats suivent les règles habituelles ([achats](/guides/controle-interne-achats-procure-to-pay)). Les établissements financés par des bailleurs appliquent aussi les exigences des [projets financés](/guides/controle-interne-ong-projets)."""),
        ],
        faq=[
            ('Comment vérifier que tous les étudiants ont payé ?', 'En rapprochant régulièrement les listes de classe ou d’inscription avec les encaissements.'),
            ('Comment sécuriser la modification des notes ?', 'Par une traçabilité de chaque modification et une validation par le jury, avec séparation saisie-validation.'),
            ('Comment contrôler les heures des vacataires ?', 'En rapprochant les heures déclarées des emplois du temps et des feuilles d’émargement avant paiement.'),
        ],
        retenir='Rapprochez inscriptions et encaissements, encadrez réductions et bourses, tracez toute modification de note et payez les vacataires sur heures vérifiées.',
        liens=['controle-interne-paie-fraude', 'controle-interne-caisse-especes', 'controle-interne-ong-projets'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-societe-immobiliere',
        theme='processus-metiers',
        titre='Contrôle interne dans une société immobilière',
        h1='Contrôle interne en gestion immobilière : loyers, charges, travaux et ventes',
        description='Les contrôles clés d’une société immobilière ou foncière : baux, quittancement, impayés, charges récupérables, travaux, ventes de lots et vigilance LCB-FT.',
        intro='Gestion locative, promotion, vente de terrains ou de logements : l’immobilier combine des flux réguliers (loyers, charges) et des opérations ponctuelles importantes (ventes, travaux). C’est aussi un secteur exposé au blanchiment.',
        sections=[
            ('Gestion locative', """| Risque | Contrôle |
| Lot loué non quittancé | Rapprochement état locatif / quittancement |
| Loyer non révisé | Suivi des dates d’indexation |
| Impayés | Relance graduée, dépôts de garantie, procédure contentieuse |
| Charges non refacturées | Régularisation annuelle des charges récupérables |
| Remise ou franchise de loyer non autorisée | Validation selon délégations |"""),
            ('Travaux et maintenance', """Mise en concurrence au-delà d’un seuil, validation des devis, contrôle de la réalisation avant paiement, suivi par immeuble. Les gros travaux suivent les principes des [projets d’investissement](/guides/controle-interne-projets-investissement) et des [chantiers](/guides/controle-interne-btp-chantiers)."""),
            ('Ventes de lots et de terrains', """- grille de prix validée et suivi des remises ;
- titre de propriété et situation foncière vérifiés ;
- contrats signés selon les délégations ;
- encaissements rapprochés des ventes ;
- prévention de la double vente d’un même lot."""),
            ('Vigilance LCB-FT', """L’immobilier est un secteur classique de blanchiment : paiements en espèces importants, acquisition via des sociétés écrans, prix sans rapport avec le marché. Selon les pays, les professionnels de l’immobilier sont assujettis aux obligations de [connaissance client](/guides/kyc-connaissance-client-procedure) et de [déclaration de soupçon](/guides/declaration-de-soupcon-blanchiment)."""),
        ],
        faq=[
            ('Quel est le contrôle clé de la gestion locative ?', 'Le rapprochement entre l’état locatif (lots loués) et le quittancement, pour s’assurer que tout lot loué est facturé.'),
            ('Comment éviter la double vente d’un lot ?', 'Par un registre unique des lots avec statut (disponible, réservé, vendu) mis à jour à chaque étape.'),
            ('L’immobilier est-il concerné par la LCB-FT ?', 'Oui, dans de nombreux pays les agents immobiliers et promoteurs sont assujettis aux obligations de vigilance.'),
        ],
        retenir='Rapprochez état locatif et quittancement, régularisez les charges, contrôlez les travaux avant paiement, tenez un registre unique des lots et appliquez la vigilance LCB-FT.',
        liens=['controle-interne-btp-chantiers', 'kyc-connaissance-client-procedure', 'controle-interne-recouvrement-creances'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-industrie-production',
        theme='processus-metiers',
        titre='Contrôle interne dans l’industrie et la production',
        h1='Contrôle interne en entreprise industrielle : production, stocks et coûts',
        description='Les contrôles clés d’une entreprise industrielle : consommations matières, rendements, rebuts, en-cours, coût de revient, maintenance et qualité.',
        intro='Dans l’industrie, la valeur se crée — et se perd — dans l’usine : consommations de matières supérieures aux normes, rebuts non déclarés, stocks surévalués, arrêts de machines. Le contrôle interne relie les flux physiques aux chiffres.',
        sections=[
            ('Les risques principaux', """| Domaine | Risque |
| Matières | Consommation supérieure à la nomenclature, vols |
| Production | Quantités produites mal déclarées, rendements dégradés |
| Rebuts | Rebuts non enregistrés ou revendus |
| Stocks | En-cours et produits finis surévalués |
| Coûts | Coût de revient erroné, prix de vente inadaptés |
| Maintenance | Pannes répétées, pièces détachées détournées |
| Sécurité et qualité | Accidents, non-conformités produits |"""),
            ('Les contrôles clés', """- comparaison des consommations réelles aux **nomenclatures** et analyse des écarts ;
- déclaration de production contrôlée par une fonction distincte (magasin, qualité) ;
- enregistrement et destruction ou vente encadrée des rebuts ;
- [inventaires](/guides/controle-interne-stocks-inventaire) des matières, en-cours et produits finis ;
- revue du calcul du coût de revient par le contrôle de gestion ;
- suivi des indicateurs de maintenance et sorties de pièces sur bons."""),
            ('Les indicateurs', """Rendement matière, taux de rebut, taux de rendement synthétique des équipements, écarts de coût standard, accidents du travail. Leur dérive est souvent le premier signal d’un problème de contrôle."""),
            ('Qualité et sécurité', """Les systèmes de management de la qualité et de la sécurité (souvent certifiés ISO 9001 ou ISO 45001) apportent leurs propres contrôles. Coordonnez-les avec la [cartographie des risques](/guides/cartographie-des-risques-methode) et suivez leurs actions correctives dans un même outil de [plans d’action](/guides/modele-plan-d-action-correctif)."""),
        ],
        faq=[
            ('Comment détecter des pertes de matières en usine ?', 'En comparant les consommations réelles aux nomenclatures et en analysant les écarts par produit et par période.'),
            ('Qui doit déclarer la production ?', 'La production déclare, mais une fonction distincte (magasin ou qualité) doit contrôler les quantités entrées en stock.'),
            ('Le contrôle interne remplace-t-il la certification qualité ?', 'Non, ils se complètent : la qualité vise la conformité des produits, le contrôle interne la maîtrise globale des risques.'),
        ],
        retenir='Comparez consommations et nomenclatures, contrôlez les déclarations de production, encadrez les rebuts, inventoriez les en-cours et coordonnez qualité, sécurité et contrôle interne.',
        liens=['controle-interne-stocks-inventaire', 'controle-interne-agro-industrie', 'controle-interne-achats-procure-to-pay'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-ecommerce',
        theme='processus-metiers',
        titre='Contrôle interne dans le e-commerce',
        h1='Contrôle interne d’une activité e-commerce : paiements, stocks, retours et fraude',
        description='Les contrôles clés du e-commerce : rapprochement commandes-paiements-expéditions, fraude au paiement, retours, codes promo, stocks et données.',
        intro='Une boutique en ligne traite un grand nombre de petites transactions, souvent via plusieurs prestataires : plateforme, passerelle de paiement, transporteur, marketplace. Le risque majeur est de perdre la trace entre ce qui est commandé, payé, expédié et remboursé.',
        sections=[
            ('Le rapprochement à trois voies', """| Source | Donnée |
| Plateforme de vente | Commandes et montants |
| Prestataire de paiement | Montants encaissés, frais, remboursements |
| Transporteur / logistique | Colis expédiés et livrés |

Le rapprochement régulier de ces trois sources détecte les commandes payées non expédiées, les expéditions sans paiement et les remboursements sans retour. C’est le contrôle clé de l’activité."""),
            ('Fraude et abus', """- **paiements frauduleux** (cartes volées) et rétrofacturations : règles de filtrage, vérification renforcée au-delà d’un montant ;
- **codes promotionnels** détournés : plafonds, usage unique, suivi par code ;
- **retours abusifs** : contrôle de l’état du produit avant remboursement ;
- **fraude interne** : remboursements manuels validés par une seconde personne."""),
            ('Stocks et prestataires', """Rapprochez le stock affiché en ligne, le stock de l’entrepôt ou du logisticien et la comptabilité. Pour les prestataires (logistique, marketplace, paiement), suivez les relevés, les frais facturés et la qualité de service, selon les principes de l’[évaluation des tiers](/guides/evaluation-risque-fournisseur-tiers)."""),
            ('Données clients', """Les données personnelles et de paiement doivent être protégées : accès limité, mots de passe forts, double authentification pour l’administration de la boutique, conformité aux règles de [protection des données](/guides/rgpd-registre-des-traitements). Les données de carte ne doivent jamais être stockées par le commerçant lui-même hors d’un prestataire certifié."""),
        ],
        faq=[
            ('Quel est le contrôle clé en e-commerce ?', 'Le rapprochement entre commandes, paiements encaissés et colis expédiés.'),
            ('Comment limiter la fraude à la carte bancaire ?', 'Par les règles de filtrage du prestataire de paiement, l’authentification forte et une vérification renforcée des commandes importantes.'),
            ('Qui doit valider un remboursement manuel ?', 'Une personne différente de celle qui l’a saisi, au-delà d’un montant défini.'),
        ],
        retenir='Rapprochez commandes, paiements et expéditions, encadrez codes promo, retours et remboursements, réconciliez les stocks avec le logisticien et protégez les données clients.',
        liens=['controle-interne-distribution-commerce', 'controle-interne-stocks-inventaire', 'controle-interne-monnaie-electronique'],
        page_produit=_CI,
    ),
]
