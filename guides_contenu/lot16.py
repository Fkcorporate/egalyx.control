"""Guides — lot 16 : conformité (6) et processus métiers (4)."""

_CONF = ('Logiciel de gestion de la conformité', '/guides/logiciel-gestion-conformite')
_CI = ('Logiciel de contrôle interne', '/guides/logiciel-controle-interne')

ARTICLES = [
    dict(
        slug='protection-donnees-personnelles-cote-d-ivoire-artci',
        theme='conformite',
        titre='Protection des données personnelles en Côte d’Ivoire (ARTCI)',
        h1='Protection des données personnelles en Côte d’Ivoire : la loi de 2013 et le rôle de l’ARTCI',
        description='Protection des données personnelles en Côte d’Ivoire : loi n° 2013-450, rôle de l’ARTCI, formalités, droits des personnes, sécurité et transferts.',
        intro='En Côte d’Ivoire, la protection des données à caractère personnel est encadrée par la loi n° 2013-450 du 19 juin 2013. L’Autorité de régulation des télécommunications/TIC de Côte d’Ivoire (ARTCI) est chargée de veiller à son application. Toute organisation qui traite des données de clients, de salariés ou de fournisseurs est concernée.',
        sections=[
            ('Les principes', """La loi repose sur des principes proches de ceux du RGPD européen :

- **licéité** et loyauté de la collecte, en principe avec le consentement de la personne ou sur une autre base prévue par la loi ;
- **finalité** déterminée, explicite et légitime ;
- **proportionnalité** : seules les données nécessaires ;
- **exactitude** et durée de conservation limitée ;
- **sécurité** et **confidentialité** des données."""),
            ('Les formalités auprès de l’ARTCI', """Selon la nature du traitement, la loi prévoit une **déclaration** préalable ou une **autorisation** de l’ARTCI ; les traitements sensibles (données de santé, données biométriques, transferts vers certains pays, interconnexions) relèvent en général du régime d’autorisation. Vérifiez sur le site de l’ARTCI les formalités et formulaires en vigueur avant de lancer un traitement."""),
            ('Les droits des personnes', """| Droit | Ce que l’organisation doit prévoir |
| Information | Mention claire lors de la collecte |
| Accès | Réponse à la demande d’une personne sur ses données |
| Rectification et suppression | Procédure de correction |
| Opposition | Notamment à la prospection commerciale |"""),
            ('Mettre en conformité', """1. Recenser les traitements dans un registre, sur le modèle du [registre RGPD](/guides/rgpd-registre-des-traitements).
2. Accomplir les formalités auprès de l’ARTCI pour chaque traitement concerné.
3. Mettre à jour les mentions d’information (formulaires, contrats, site web).
4. Sécuriser les données : habilitations, sauvegardes, chiffrement ([sécurité informatique](/guides/checklist-audit-securite-informatique)).
5. Encadrer les sous-traitants et les transferts à l’étranger par contrat.
6. Désigner un correspondant et former le personnel."""),
        ],
        faq=[
            ('Quelle loi protège les données personnelles en Côte d’Ivoire ?', 'La loi n° 2013-450 du 19 juin 2013 relative à la protection des données à caractère personnel.'),
            ('Quel est le rôle de l’ARTCI ?', 'Elle reçoit les déclarations, délivre les autorisations, contrôle le respect de la loi et peut sanctionner les manquements.'),
            ('Une entreprise ivoirienne est-elle soumise au RGPD ?', 'Seulement si elle cible des personnes situées dans l’Union européenne ; elle reste dans tous les cas soumise à la loi ivoirienne.'),
        ],
        retenir='Recensez vos traitements, accomplissez les formalités auprès de l’ARTCI, informez les personnes, sécurisez les données et encadrez sous-traitants et transferts.',
        liens=['rgpd-registre-des-traitements', 'analyse-impact-protection-donnees-aipd', 'checklist-audit-securite-informatique'],
        page_produit=_CONF,
    ),
    dict(
        slug='due-diligence-anticorruption-tiers',
        theme='conformite',
        titre='Due diligence anticorruption des tiers',
        h1='Évaluer l’intégrité des tiers : la due diligence anticorruption',
        description='Due diligence anticorruption des tiers (agents, intermédiaires, fournisseurs) : classification, questionnaire, vérifications, décision et suivi.',
        intro='La majorité des grandes affaires de corruption impliquent un intermédiaire : agent commercial, consultant, transitaire, partenaire local. Les lois anticorruption, dont la loi Sapin 2 en France, exigent d’évaluer ces tiers avant et pendant la relation.',
        sections=[
            ('Classer les tiers par risque', """| Facteur | Risque plus élevé |
| Nature de la prestation | Intermédiaire commercial, obtention de licences, dédouanement |
| Pays | Indice de perception de la corruption défavorable |
| Contact avec des agents publics | Fréquent ou nécessaire à la mission |
| Rémunération | Commission élevée, paiement en espèces ou à l’étranger |
| Structure | Actionnariat opaque, société récente sans références |

Une classification en trois niveaux détermine la profondeur des vérifications, sur le principe de l’[évaluation des tiers](/guides/evaluation-risque-fournisseur-tiers)."""),
            ('Les vérifications', """- questionnaire d’intégrité rempli et signé par le tiers ;
- identification des actionnaires et [bénéficiaires effectifs](/guides/beneficiaire-effectif-identification) ;
- [criblage](/guides/outil-criblage-listes-sanctions) sur les listes de sanctions et les médias négatifs ;
- recherche de liens avec des [PPE](/guides/personne-politiquement-exposee-ppe) ;
- références et vérification de la compétence réelle ;
- justification de la rémunération au regard du marché."""),
            ('Décider et contractualiser', """La décision (accepter, accepter sous conditions, refuser) est prise par un niveau adapté au risque, avec avis de la conformité pour les tiers à risque élevé. Le contrat comprend une clause anticorruption, un droit d’audit et une clause de résiliation en cas de manquement."""),
            ('Suivre dans la durée', """Les tiers à risque élevé sont réévalués chaque année ; les paiements qui leur sont faits font l’objet de [contrôles comptables](/guides/controles-comptables-anticorruption) spécifiques. Un changement d’actionnaire ou une information négative déclenche une nouvelle évaluation."""),
        ],
        faq=[
            ('Quels tiers évaluer en priorité ?', 'Les intermédiaires et agents en contact avec des agents publics, dans des pays à risque, ou rémunérés à la commission.'),
            ('Que contient un questionnaire de due diligence ?', 'Identité, actionnariat, liens avec des agents publics, antécédents judiciaires, politique anticorruption et références.'),
            ('Faut-il réévaluer les tiers ?', 'Oui, périodiquement selon le niveau de risque et à chaque événement significatif.'),
        ],
        retenir='Classez les tiers par risque, adaptez la profondeur des vérifications, contractualisez des clauses anticorruption et réévaluez régulièrement les tiers à risque élevé.',
        liens=['cartographie-risques-corruption-sapin-2', 'evaluation-risque-fournisseur-tiers', 'controles-comptables-anticorruption'],
        page_produit=('Logiciel d’évaluation des fournisseurs', '/guides/logiciel-evaluation-fournisseurs'),
    ),
    dict(
        slug='controles-comptables-anticorruption',
        theme='conformite',
        titre='Contrôles comptables anticorruption',
        h1='Contrôles comptables anticorruption : détecter les flux suspects',
        description='Mettre en place des contrôles comptables anticorruption : comptes à risque, contrôles de premier et deuxième niveau, analyse de données, signaux d’alerte et audit.',
        intro='Un pot-de-vin finit toujours par passer quelque part dans les comptes, souvent déguisé en commission, en frais de conseil ou en cadeau. Les contrôles comptables anticorruption — exigés notamment par la loi Sapin 2 — visent à empêcher que les livres ne servent à masquer de tels flux.',
        sections=[
            ('Les comptes à risque', """| Compte ou opération | Pourquoi |
| Commissions et honoraires d’intermédiaires | Vecteur classique de rémunération occulte |
| Frais de conseil sans livrable | Prestation fictive |
| Cadeaux, invitations, réceptions | Avantages à des décideurs |
| Dons, mécénat, sponsoring | Contrepartie déguisée |
| Notes de frais | Dépenses au profit de tiers |
| Paiements en espèces | Absence de traçabilité |
| Remises et avoirs exceptionnels | Rétrocession à un acheteur |"""),
            ('Les contrôles de premier et deuxième niveau', """- **premier niveau** : vérification de la pièce justificative, du livrable et de l’approbation avant paiement ;
- **deuxième niveau** : revue périodique par la conformité ou le contrôle interne d’un échantillon d’opérations sur les comptes à risque ;
- respect de la [politique cadeaux et invitations](/guides/modele-politique-cadeaux-invitations) et des délégations."""),
            ('L’analyse de données', """Sur la population complète des écritures, recherchez : paiements à des tiers non évalués, montants ronds, paiements vers des pays sans lien avec la prestation, fractionnements sous le seuil d’approbation, écritures manuelles sur les comptes à risque. Voir les [tests sur le journal](/guides/data-analytics-tests-journal)."""),
            ('Les signaux d’alerte', """Facture vague (« prestations diverses »), commission supérieure aux usages, demande de paiement à un tiers ou sur un compte à l’étranger, intermédiaire recommandé par un agent public, urgence injustifiée. Chaque signal doit être analysé et documenté, et les cas avérés traités par une [enquête interne](/guides/enquete-interne-fraude-conduire)."""),
        ],
        faq=[
            ('Que sont les contrôles comptables anticorruption ?', 'Des contrôles qui garantissent que les livres et comptes ne servent pas à masquer des faits de corruption.'),
            ('Quels comptes surveiller en priorité ?', 'Commissions, honoraires, cadeaux et réceptions, dons et mécénat, notes de frais, paiements en espèces.'),
            ('Qui réalise les contrôles de deuxième niveau ?', 'La conformité ou le contrôle interne, de façon indépendante des équipes comptables.'),
        ],
        retenir='Identifiez les comptes à risque, combinez contrôles avant paiement, revues de deuxième niveau et analyse de données, et traitez chaque signal d’alerte.',
        liens=['cartographie-risques-corruption-sapin-2', 'due-diligence-anticorruption-tiers', 'data-analytics-tests-journal'],
        page_produit=('Logiciel d’analyse de données pour l’audit', '/guides/logiciel-analyse-de-donnees-audit'),
    ),
    dict(
        slug='conformite-fiscale-risques',
        theme='conformite',
        titre='Conformité fiscale : maîtriser les risques fiscaux',
        h1='Maîtriser le risque fiscal : organisation, calendrier et contrôles',
        description='Organiser la conformité fiscale : risques fiscaux, calendrier déclaratif, TVA, retenues à la source, prix de transfert et préparation des contrôles.',
        intro='Un redressement fiscal peut coûter plus que plusieurs années de bénéfice. Le risque fiscal tient rarement à une fraude : il naît le plus souvent d’oublis, de mauvaises interprétations ou d’une documentation insuffisante.',
        sections=[
            ('Les risques fiscaux fréquents', """| Domaine | Risque |
| Calendrier | Déclaration ou paiement hors délai, pénalités |
| TVA | Déduction sur facture non conforme, mauvais taux, crédit non justifié |
| Retenues à la source | Oubli sur prestations de non-résidents ou honoraires |
| Charges déductibles | Dépenses sans justificatif ou non engagées dans l’intérêt de l’entreprise |
| Prix de transfert | Facturations intragroupe non documentées |
| Paie | Avantages en nature non déclarés |"""),
            ('Le calendrier fiscal', """Un calendrier annuel liste chaque obligation (déclaration, paiement, acompte), son échéance, le responsable et le contrôleur. Il est suivi chaque mois ; un retard est remonté immédiatement. C’est un contrôle simple qui évite la majorité des pénalités."""),
            ('Les contrôles', """- revue de la déclaration de TVA et rapprochement avec la comptabilité ;
- contrôle des retenues à la source sur les paiements aux prestataires ;
- revue des charges à la [clôture](/guides/checklist-cloture-comptable) ;
- documentation des positions fiscales incertaines et validation par un conseil ;
- archivage des justificatifs pendant la durée de prescription applicable."""),
            ('Préparer un contrôle fiscal', """Tenez un dossier permanent (statuts, contrats, documentation des prix de transfert, rescrits obtenus) et organisez la réponse : interlocuteur unique, traçabilité de chaque document remis, analyse des propositions de rectification avec un conseil. L’approche est proche de la [préparation à une inspection du régulateur](/guides/checklist-inspection-regulateur)."""),
        ],
        faq=[
            ('Qu’est-ce que le risque fiscal ?', 'Le risque de redressement, de pénalités ou de litige lié au non-respect ou à une mauvaise interprétation des règles fiscales.'),
            ('Quel est le contrôle fiscal le plus efficace ?', 'Un calendrier déclaratif tenu à jour avec un responsable et un contrôleur pour chaque échéance.'),
            ('Combien de temps garder les pièces fiscales ?', 'Au moins pendant le délai de prescription fixé par la loi fiscale du pays, souvent plusieurs années.'),
        ],
        retenir='Tenez un calendrier fiscal avec responsables, contrôlez TVA, retenues et charges, documentez les positions incertaines et organisez à l’avance la réponse à un contrôle.',
        liens=['checklist-cloture-comptable', 'controle-interne-information-financiere-icfr', 'checklist-inspection-regulateur'],
        page_produit=_CONF,
    ),
    dict(
        slug='enquete-interne-fraude-conduire',
        theme='conformite',
        titre='Conduire une enquête interne en cas de fraude',
        h1='Enquête interne pour fraude : la méthode pas à pas',
        description='Conduire une enquête interne après un soupçon de fraude : saisine, préservation des preuves, plan d’enquête, entretiens, rapport, droits des personnes et suites.',
        intro='Un signalement, une anomalie détectée par l’audit, un écart de caisse inexpliqué : le soupçon de fraude appelle une enquête interne. Mal conduite, elle peut détruire des preuves, exposer l’entreprise à des contentieux ou innocenter un coupable.',
        sections=[
            ('Les premières heures', """1. Désigner un responsable de l’enquête, indépendant des personnes concernées.
2. Informer un cercle restreint (direction, juridique, conformité) en toute confidentialité.
3. **Préserver les preuves** : copie des données informatiques, sécurisation des documents, suspension éventuelle des droits d’accès.
4. Limiter les pertes : blocage de paiements, changement des signatures bancaires si nécessaire."""),
            ('Le plan d’enquête', """| Élément | Contenu |
| Faits allégués | Ce qui est reproché, période, montants |
| Hypothèses | Qui, comment, avec quelle complicité |
| Preuves à rechercher | Documents, écritures, courriels, journaux de connexion |
| Personnes à entendre | Témoins puis personnes mises en cause |
| Contraintes | Droit du travail, protection des données, délais |"""),
            ('Les entretiens', """Entendez d’abord les témoins, puis la personne mise en cause en dernier, une fois les preuves réunies. Menez les entretiens à deux, posez des questions ouvertes, laissez la personne s’expliquer et rédigez un compte rendu. Respectez les droits prévus par le droit du travail et la [procédure d’alerte](/guides/dispositif-d-alerte-lanceur) ; les techniques sont proches de l’[entretien d’audit](/guides/entretien-audit-techniques)."""),
            ('Le rapport et les suites', """Le rapport expose les faits établis, les preuves, les explications recueillies et les conclusions, en distinguant clairement faits et appréciations. Les suites possibles : sanction disciplinaire, plainte, récupération des sommes, déclaration à l’assureur, renforcement des contrôles. L’analyse des [causes racines](/guides/cause-racine-analyse-5-pourquoi) évite la répétition."""),
        ],
        faq=[
            ('Qui doit conduire une enquête interne ?', 'Une personne ou une équipe indépendante des faits, souvent l’audit interne ou la conformité, avec l’appui du juridique et parfois d’experts externes.'),
            ('Quand entendre la personne soupçonnée ?', 'En dernier, une fois les preuves documentaires et les témoignages réunis.'),
            ('Faut-il porter plainte ?', 'La décision appartient à la direction, sur avis juridique, au vu des preuves et des enjeux.'),
        ],
        retenir='Préservez les preuves dès les premières heures, bâtissez un plan d’enquête, entendez la personne mise en cause en dernier et rédigez un rapport factuel suivi de mesures correctives.',
        liens=['triangle-de-la-fraude-cressey', 'dispositif-d-alerte-lanceur', 'logiciel-gestion-fraude'],
        page_produit=('Logiciel de gestion de la fraude', '/guides/logiciel-gestion-fraude'),
    ),
    dict(
        slug='ethique-des-affaires-programme',
        theme='conformite',
        titre='Programme d’éthique des affaires : les composantes',
        h1='Construire un programme d’éthique des affaires',
        description='Les composantes d’un programme d’éthique et de conformité : engagement de la direction, code de conduite, risques, formation, alerte, contrôles, sanctions et évaluation.',
        intro='Un programme d’éthique des affaires ne se résume pas à une charte affichée dans le hall. Il combine engagement de la direction, règles claires, formation, canal d’alerte, contrôles et sanctions — les mêmes briques que celles exigées par les lois anticorruption.',
        sections=[
            ('Les composantes', """| Composante | Contenu |
| Engagement de la direction | Message clair, exemplarité, moyens |
| Évaluation des risques | [Cartographie](/guides/cartographie-risques-corruption-sapin-2) éthique et anticorruption |
| Code de conduite | Règles et exemples concrets ([modèle](/guides/modele-code-de-conduite-anticorruption)) |
| Politiques spécifiques | Cadeaux, conflits d’intérêts, tiers, mécénat |
| Formation | Ciblée sur les populations exposées |
| Alerte | Canal confidentiel et protection des lanceurs d’alerte |
| Contrôles | Comptables et de deuxième niveau |
| Sanctions | Régime disciplinaire appliqué |
| Évaluation | Indicateurs et audit du programme |"""),
            ('Rendre les règles concrètes', """Les collaborateurs retiennent des situations, pas des principes. Illustrez chaque règle par des cas : « un client vous offre un séjour », « un agent public demande un paiement pour accélérer un dossier », « votre beau-frère répond à un appel d’offres ». Indiquez à qui poser une question en cas de doute."""),
            ('Faire vivre le programme', """- déclaration annuelle des [conflits d’intérêts](/guides/conflit-d-interets-declaration) ;
- [formation](/guides/formation-conformite-e-learning-entreprise) à l’arrivée et périodique ;
- communication régulière de la direction ;
- traitement visible et équitable des manquements ;
- prise en compte de l’éthique dans l’évaluation des managers."""),
            ('Mesurer', """Taux de formation, nombre et délai de traitement des alertes, déclarations de conflits reçues, résultats d’enquêtes de climat éthique, constats d’audit. Présentez ces indicateurs au conseil une fois par an."""),
        ],
        faq=[
            ('Qu’est-ce qu’un programme d’éthique des affaires ?', 'Un ensemble de mesures (code, formation, alerte, contrôles, sanctions) pour que l’organisation agisse avec intégrité et respecte les règles.'),
            ('Le code de conduite suffit-il ?', 'Non : sans formation, canal d’alerte, contrôles et sanctions, il reste lettre morte.'),
            ('Qui porte le programme ?', 'La direction générale, avec un responsable éthique ou conformité chargé de sa mise en œuvre.'),
        ],
        retenir='Un programme d’éthique combine engagement de la direction, règles illustrées de cas concrets, formation, alerte, contrôles et sanctions, et se mesure chaque année.',
        liens=['modele-code-de-conduite-anticorruption', 'conflit-d-interets-declaration', 'dispositif-d-alerte-lanceur'],
        page_produit=_CONF,
    ),
    dict(
        slug='controle-interne-tresorerie-paiements',
        theme='processus-metiers',
        titre='Contrôle interne de la trésorerie et des paiements',
        h1='Contrôle interne de la trésorerie : sécuriser les paiements',
        description='Les contrôles clés de la trésorerie : signatures, double validation, RIB fournisseurs, rapprochements, accès bancaires et fraude au président.',
        intro='La trésorerie est la cible directe de la fraude : faux RIB, fraude au président, détournement de paiements. Quelques contrôles simples, appliqués sans exception, protègent l’essentiel.',
        sections=[
            ('Les risques principaux', """- paiement à un faux fournisseur ou sur un RIB modifié frauduleusement ;
- fraude au président (ordre urgent et confidentiel d’un faux dirigeant) ;
- paiement en double ;
- détournement par une personne cumulant saisie et validation ;
- position de trésorerie mal anticipée, découvert coûteux."""),
            ('Les contrôles clés', """| Risque | Contrôle |
| Faux RIB | Modification de RIB validée par une seconde personne après contre-appel au numéro connu du fournisseur |
| Fraude au président | Procédure écrite : aucun paiement hors circuit, rappel systématique |
| Cumul des fonctions | Saisie, validation et rapprochement par des personnes différentes ([séparation des tâches](/guides/separation-des-taches-matrice)) |
| Paiement non justifié | Paiement uniquement sur facture rapprochée de la commande et de la réception |
| Accès bancaires | Habilitations revues, double signature au-delà d’un seuil |
| Erreurs ou détournements | [Rapprochement bancaire](/guides/rapprochement-bancaire-controle) mensuel revu par un responsable |"""),
            ('Les accès aux banques en ligne', """Listez les personnes habilitées sur chaque banque, leurs plafonds et leurs droits (saisie, validation). Retirez immédiatement les accès des personnes qui quittent l’entreprise et revoyez la liste au moins deux fois par an, selon la logique de la [revue des habilitations](/guides/revue-des-habilitations-acces)."""),
            ('Les prévisions de trésorerie', """Un plan de trésorerie à 13 semaines, mis à jour chaque semaine et comparé au réalisé, permet d’anticiper les tensions. Pour aller plus loin, consultez la [checklist d’audit de la trésorerie](/guides/checklist-audit-tresorerie) et la gestion du [risque de change](/guides/risque-de-change-couverture-pme)."""),
        ],
        faq=[
            ('Comment éviter la fraude au faux RIB ?', 'En exigeant pour chaque modification de RIB un contre-appel au numéro connu du fournisseur et une validation par une seconde personne.'),
            ('Qu’est-ce que la fraude au président ?', 'Une escroquerie où un fraudeur se fait passer pour un dirigeant afin d’obtenir un virement urgent et confidentiel.'),
            ('Qui doit faire le rapprochement bancaire ?', 'Une personne qui n’a ni saisi ni validé les paiements, avec revue par un responsable.'),
        ],
        retenir='Sécurisez les modifications de RIB par contre-appel, séparez saisie, validation et rapprochement, encadrez les accès bancaires et interdisez tout paiement hors circuit.',
        liens=['checklist-audit-tresorerie', 'rapprochement-bancaire-controle', 'controle-interne-caisse-especes'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-ventes-facturation',
        theme='processus-metiers',
        titre='Contrôle interne des ventes et de la facturation',
        h1='Contrôle interne du cycle ventes : de la commande à l’encaissement',
        description='Les contrôles clés du cycle ventes : tarifs, remises, commandes, livraisons, facturation exhaustive, avoirs, encaissements et séparation des tâches.',
        intro='Le cycle ventes conditionne le chiffre d’affaires et la trésorerie. Les risques y sont nombreux : livraisons non facturées, remises excessives, avoirs fictifs, encaissements détournés. Voici les contrôles qui comptent.',
        sections=[
            ('Les étapes et leurs risques', """| Étape | Risque | Contrôle clé |
| Tarifs | Prix modifiés sans autorisation | Fichier des prix protégé, modifications validées |
| Commande | Vente à un client insolvable | Limite d’encours et [évaluation du crédit](/guides/gestion-du-risque-de-credit-clients) |
| Remise | Remise excessive ou de complaisance | Grille de délégation des remises |
| Livraison | Livraison non facturée | Rapprochement bons de livraison / factures |
| Facturation | Erreur de prix ou de quantité | Facture générée depuis la commande et la livraison |
| Avoir | Avoir fictif masquant un détournement | Avoir validé par un responsable sur justificatif |
| Encaissement | Détournement | Séparation encaissement / comptabilisation / relance |"""),
            ('L’exhaustivité de la facturation', """Le risque le plus coûteux est souvent silencieux : ce qui a été livré ou presté mais jamais facturé. Le contrôle consiste à rapprocher périodiquement les bons de livraison, les feuilles de temps ou les relevés de consommation avec les factures émises, et à analyser les écarts."""),
            ('Les avoirs et remises', """Analysez chaque mois les avoirs par commercial, par client et par motif. Un volume d’avoirs inhabituel, des avoirs émis peu après la clôture ou concentrés sur un client sont des signaux classiques d’erreur ou de fraude."""),
            ('Tester le cycle', """L’auditeur suit quelques ventes de bout en bout, rapproche les livraisons et les factures sur la population complète par [analyse de données](/guides/analyse-de-donnees-audit-tests) et vérifie les droits dans le système de facturation. La [checklist ventes et créances](/guides/checklist-audit-ventes-creances-clients) détaille les tests."""),
        ],
        faq=[
            ('Quel est le principal risque du cycle ventes ?', 'Souvent les livraisons ou prestations non facturées, ainsi que les remises et avoirs non autorisés.'),
            ('Comment contrôler les avoirs ?', 'Par une validation hiérarchique sur justificatif et une analyse mensuelle par commercial, client et motif.'),
            ('Qui ne doit pas cumuler les fonctions dans le cycle ventes ?', 'La même personne ne doit pas à la fois encaisser, comptabiliser et relancer les clients.'),
        ],
        retenir='Protégez les tarifs, encadrez remises et avoirs par délégation, rapprochez livraisons et factures pour garantir l’exhaustivité et séparez encaissement et comptabilisation.',
        liens=['checklist-audit-ventes-creances-clients', 'gestion-du-risque-de-credit-clients', 'controle-interne-recouvrement-creances'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-immobilisations',
        theme='processus-metiers',
        titre='Contrôle interne des immobilisations',
        h1='Contrôle interne des immobilisations : acquisition, suivi et inventaire physique',
        description='Les contrôles clés des immobilisations : autorisation des investissements, enregistrement, étiquetage, inventaire physique, cessions, amortissements et dépréciations.',
        intro='Véhicules, matériel informatique, machines, bâtiments : les immobilisations représentent souvent une part importante du bilan. Elles sont aussi exposées aux pertes, aux vols et aux erreurs d’enregistrement si personne ne vérifie qu’elles existent encore.',
        sections=[
            ('Les risques', """- investissement réalisé sans autorisation ou au-delà du budget ;
- immobilisation inscrite mais disparue (vol, mise au rebut non déclarée) ;
- bien utilisé mais non inscrit ;
- cession à un prix anormalement bas ou au profit d’un salarié sans contrôle ;
- amortissements erronés ou dépréciations non constatées."""),
            ('Les contrôles clés', """| Étape | Contrôle |
| Acquisition | Demande d’investissement validée selon les délégations et le budget |
| Enregistrement | Fiche d’immobilisation créée à réception, avec numéro d’inventaire |
| Étiquetage | Étiquette ou code-barres sur chaque bien, localisation et responsable |
| Inventaire physique | Rapprochement périodique du fichier et des biens présents |
| Cession ou rebut | Autorisation écrite, prix justifié, sortie comptable |
| Clôture | Revue des amortissements et indices de perte de valeur |"""),
            ('Réussir l’inventaire physique', """Organisez-le par site, avec des équipes qui ne sont pas responsables des biens comptés. Partez du fichier pour retrouver les biens (existence) et des biens pour retrouver le fichier (exhaustivité). Analysez et régularisez les écarts, avec une validation de la direction financière pour les sorties. La [checklist dédiée](/guides/checklist-audit-immobilisations) détaille les tests."""),
            ('Les projets d’investissement', """Pour les investissements importants, le contrôle porte aussi sur le choix du projet, le suivi des coûts et des délais et l’atteinte des bénéfices attendus, comme le décrit notre guide sur le [contrôle des projets d’investissement](/guides/controle-interne-projets-investissement)."""),
        ],
        faq=[
            ('À quelle fréquence inventorier les immobilisations ?', 'Une fois par an pour les biens sensibles ou mobiles, au moins tous les deux à trois ans pour les autres.'),
            ('Que faire d’un bien introuvable ?', 'Rechercher l’explication, documenter, faire valider la sortie par la direction financière et analyser la cause.'),
            ('Qui autorise une cession d’immobilisation ?', 'Un responsable désigné par les délégations, sur la base d’un prix justifié.'),
        ],
        retenir='Autorisez les investissements selon les délégations, étiquetez chaque bien, inventoriez dans les deux sens et encadrez strictement cessions et mises au rebut.',
        liens=['checklist-audit-immobilisations', 'controle-interne-projets-investissement', 'delegation-de-pouvoirs-signature'],
        page_produit=_CI,
    ),
    dict(
        slug='controle-interne-octroi-de-credit-banque',
        theme='processus-metiers',
        titre='Contrôle interne de l’octroi de crédit en banque et microfinance',
        h1='Contrôle interne du processus de crédit : de la demande au recouvrement',
        description='Les contrôles clés du crédit en banque et microfinance : analyse, délégations, comité, garanties, décaissement, suivi, classement et provisions.',
        intro='Le risque de crédit est le premier risque d’une banque ou d’un système financier décentralisé. Il se maîtrise par un processus clair, de l’analyse de la demande au recouvrement, et par des contrôles qui empêchent qu’un crédit soit accordé ou décaissé hors des règles.',
        sections=[
            ('Les étapes et les contrôles', """| Étape | Contrôle clé |
| Demande | Dossier complet selon une liste type, [KYC](/guides/kyc-connaissance-client-procedure) à jour |
| Analyse | Capacité de remboursement, endettement global, visite si nécessaire |
| Décision | Respect des délégations ; comité de crédit au-delà des seuils |
| Garanties | Prise et enregistrement effectifs avant décaissement |
| Décaissement | Vérification des conditions préalables par une fonction distincte de l’analyste |
| Suivi | Revue des impayés, visites, mise à jour des notations |
| Recouvrement | Procédure graduée, restructurations encadrées |"""),
            ('Les délégations et le comité', """Les limites de décision par niveau (agent, chef d’agence, direction, comité) sont écrites et paramétrées dans le système. Le procès-verbal du comité trace la décision et ses motifs. Les crédits aux administrateurs, dirigeants et personnel suivent un circuit spécifique, conformément à la réglementation prudentielle."""),
            ('Classement et provisionnement', """Les créances en souffrance sont classées et provisionnées selon les règles du régulateur et la politique interne. Le contrôle vérifie que le classement est automatique ou revu, que les restructurations ne masquent pas des impayés et que les garanties retenues sont réelles et évaluées."""),
            ('Les signaux d’alerte', """Concentration de crédits accordés par un même agent, dossiers incomplets décaissés, restructurations répétées, crédits à des personnes liées, impayés dès les premières échéances. Le [contrôle permanent](/guides/controle-permanent-periodique-banque) et l’audit les suivent, notamment en [microfinance](/guides/controle-interne-microfinance-sfd)."""),
        ],
        faq=[
            ('Qui décide d’octroyer un crédit ?', 'Un décideur selon la grille de délégations ; au-delà de certains seuils, un comité de crédit.'),
            ('Pourquoi séparer analyse et décaissement ?', 'Pour qu’une personne distincte vérifie que toutes les conditions (garanties, signatures) sont remplies avant de verser les fonds.'),
            ('Qu’est-ce qu’un crédit restructuré ?', 'Un crédit dont les conditions ont été modifiées en raison de difficultés de l’emprunteur ; il doit être suivi de près.'),
        ],
        retenir='Formalisez les délégations, séparez analyse, décision et décaissement, vérifiez les garanties avant de verser et suivez impayés, restructurations et concentrations.',
        liens=['controle-interne-microfinance-sfd', 'controle-permanent-periodique-banque', 'kyc-connaissance-client-procedure'],
        page_produit=('Logiciel GRC pour banques et microfinance', '/guides/logiciel-grc-banque-microfinance'),
    ),
]
