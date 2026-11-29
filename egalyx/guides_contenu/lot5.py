"""Guides — lot 5 : processus métiers et secteurs (6), pilotage et outils (4)."""

ARTICLES = [
    dict(
        slug='controle-interne-caisse-especes',
        theme='processus-metiers',
        titre='Contrôle interne de la caisse : les règles essentielles',
        h1='Contrôle interne de la caisse et des espèces : les règles essentielles',
        description='Les contrôles d’une caisse : plafond d’encaisse, arrêté quotidien, double contrôle, comptage surprise, écarts, transferts de fonds et séparation des tâches.',
        intro='Les espèces sont l’actif le plus facile à détourner et le plus difficile à retracer. Que ce soit au guichet d’une banque, dans une agence de microfinance ou à la caisse d’un magasin, quelques règles simples réduisent fortement le risque de perte et de vol.',
        sections=[
            ('Les règles de base', """- **Plafond d’encaisse** : au-delà, l’excédent est remis au coffre ou à la banque.
- **Un caissier, une caisse** : chaque caissier est seul responsable de sa caisse, avec son propre accès.
- **Arrêté quotidien** : comptage en fin de journée, comparé au solde théorique, signé par le caissier et un contrôleur.
- **Coffre à double clé ou double code**, ouvert à deux personnes.
- **Séparation des tâches** : celui qui tient la caisse n’enregistre pas les écritures et ne fait pas le [rapprochement](/guides/rapprochement-bancaire-controle)."""),
            ('Le comptage surprise', """Le comptage inopiné, à une date que le caissier ne connaît pas, est l’un des contrôles les plus dissuasifs. Il est réalisé par une personne indépendante (contrôle permanent, responsable d’agence), en présence du caissier, et donne lieu à un procès-verbal signé. Fréquence indicative : au moins une fois par trimestre et par caisse, plus souvent pour les caisses importantes."""),
            ('Traiter les écarts', """| Écart | Traitement |
| Excédent | Mis en compte d’attente, recherché, jamais conservé par le caissier |
| Manquant faible et isolé | Enregistré, expliqué, suivi par caissier |
| Manquants répétés | Analyse, entretien, éventuellement enquête |
| Écart important | Information immédiate de la hiérarchie et du contrôle |

> Attention : des excédents réguliers peuvent masquer une pratique de compensation entre journées ; ils doivent être analysés au même titre que les manquants."""),
            ('Les transferts de fonds', """Approvisionnements et dégagements entre caisse, coffre et banque se font à deux personnes, avec un bordereau signé des deux côtés et un rapprochement des bordereaux émis et reçus. Les écarts de transfert sont un signal classique de détournement."""),
            ('Ce que l’audit vérifie', """Sur un échantillon de jours : arrêtés signés, respect du plafond, traitement des écarts, procès-verbaux de comptages surprises. Les [données de caisse](/guides/analyse-de-donnees-audit-tests) permettent aussi de repérer des écarts récurrents par caissier ou des opérations en dehors des heures d’ouverture."""),
        ],
        faq=[
            ('Qu’est-ce qu’un arrêté de caisse ?', 'Le comptage des espèces en fin de journée, comparé au solde théorique, signé par le caissier et un contrôleur.'),
            ('À quelle fréquence faire un comptage surprise ?', 'Au moins une fois par trimestre et par caisse, à une date inconnue du caissier, plus souvent pour les caisses importantes.'),
            ('Que faire d’un excédent de caisse ?', 'Le placer en compte d’attente et le rechercher ; un excédent ne doit jamais rester au caissier.'),
        ],
        retenir='Plafond d’encaisse, arrêté quotidien à deux, coffre à double accès, comptages surprises et analyse de tous les écarts, y compris des excédents.',
        liens=['rapprochement-bancaire-controle', 'separation-des-taches-matrice', 'controle-interne-microfinance-sfd'],
        page_produit=('Campagnes de contrôle dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='controle-interne-stocks-inventaire',
        theme='processus-metiers',
        titre='Contrôle interne des stocks et inventaire physique',
        h1='Contrôle interne des stocks : inventaire physique et contrôles clés',
        description='Contrôles des stocks : réceptions, sorties, inventaire physique annuel et tournant, analyse des écarts, stocks dormants et dépréciation.',
        intro='Les stocks représentent souvent une part importante de l’actif, et les pertes y sont fréquentes : vols, casse, erreurs de saisie, péremption. Un bon contrôle interne des stocks combine des règles sur les mouvements et des inventaires physiques fiables.',
        sections=[
            ('Les mouvements : entrées et sorties', """- **Réception** : contrôle des quantités et de la qualité, rapproché du bon de commande ; la réception déclenche l’entrée en stock.
- **Sorties** : uniquement sur bon validé (commande client, bon de consommation interne).
- **Accès** : magasin fermé, accès limité aux personnes habilitées.
- **Séparation des tâches** : celui qui garde le stock ne saisit pas seul les ajustements d’inventaire. Voir la [matrice](/guides/separation-des-taches-matrice)."""),
            ('L’inventaire physique', """Deux approches complémentaires :

- **Inventaire annuel complet** à la clôture, avec arrêt des mouvements pendant le comptage.
- **Inventaire tournant** : on compte chaque semaine une partie des articles, en priorité ceux de forte valeur ou à forte rotation.

Bonnes pratiques : instructions écrites, équipes de comptage en binôme dont au moins une personne extérieure au magasin, double comptage des articles de valeur, étiquettes numérotées, gel des mouvements ou maîtrise du « cut-off » (opérations de la veille et du lendemain)."""),
            ('Analyser les écarts', """| Type d’écart | Cause fréquente |
| Manquant sur articles de valeur | Vol, sortie non saisie |
| Excédent | Réception non saisie, erreur d’unité |
| Écart compensé entre deux références | Erreur de codification |
| Écart récurrent sur un site | Faiblesse de procédure ou fraude |

Les ajustements d’inventaire sont validés par un responsable indépendant du magasin, et les écarts significatifs expliqués avant d’être passés."""),
            ('Stocks dormants et dépréciation', """Repérez les articles sans mouvement depuis longtemps (6 ou 12 mois selon le secteur) et les produits périmés ou endommagés. Ils doivent être dépréciés, vendus ou détruits avec procès-verbal. Une destruction non documentée est une porte ouverte aux détournements."""),
            ('Les tests utiles', """L’[analyse de données](/guides/analyse-de-donnees-audit-tests) permet de détecter : stocks négatifs, sorties sans commande client, ajustements fréquents par un même utilisateur, mouvements le week-end. Combinée à quelques comptages de contrôle, elle donne une bonne vision du risque."""),
        ],
        faq=[
            ('Quelle différence entre inventaire annuel et tournant ?', 'L’inventaire annuel compte tout le stock à une date ; l’inventaire tournant compte une partie des articles chaque semaine ou chaque mois, en priorité les plus sensibles.'),
            ('Qui doit valider les ajustements d’inventaire ?', 'Un responsable indépendant du magasin, après explication des écarts significatifs.'),
            ('Que faire des stocks périmés ?', 'Les déprécier, puis les vendre, les retourner ou les détruire avec un procès-verbal signé.'),
        ],
        retenir='Contrôlez chaque entrée et sortie, comptez en binôme avec une personne indépendante, expliquez les écarts avant de les passer et documentez toute destruction.',
        liens=['controle-interne-achats-procure-to-pay', 'separation-des-taches-matrice', 'analyse-de-donnees-audit-tests'],
        page_produit=('Contrôles terrain dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='controle-interne-paie-fraude',
        theme='processus-metiers',
        titre='Contrôle interne de la paie : prévenir la fraude',
        h1='Contrôle interne de la paie : prévenir les erreurs et la fraude',
        description='Contrôles clés de la paie : fichier du personnel, salariés fictifs, variables de paie, changements de RIB, séparation des tâches et tests d’analyse de données.',
        intro='La paie est l’un des premiers postes de charges, et une cible classique de fraude : salariés fictifs, heures supplémentaires gonflées, salaire maintenu après un départ, coordonnées bancaires modifiées. Les contrôles portent sur le fichier du personnel, les éléments variables et le paiement.',
        sections=[
            ('Le fichier du personnel', """- Toute création de salarié repose sur un contrat signé et un dossier complet, validés par les RH.
- Toute sortie est saisie dès la date de départ, avec solde de tout compte.
- Les modifications de salaire de base exigent une décision écrite signée par une personne habilitée.
- La personne qui saisit la paie ne peut pas créer seule un salarié **et** valider le virement."""),
            ('Les éléments variables', """Heures supplémentaires, primes, indemnités, avances : ce sont les éléments les plus exposés. Chaque élément variable doit être justifié (état signé par le responsable hiérarchique) et la paie du mois comparée à celle du mois précédent : tout écart important s’explique."""),
            ('Le paiement', """- Changement de coordonnées bancaires : demande écrite du salarié, contrôle par une seconde personne, et vérification par contre-appel en cas de doute.
- Rapprochement entre le total du journal de paie et le montant viré.
- Vérification que le nombre de virements correspond au nombre de salariés payés."""),
            ('Les tests d’analyse de données', """| Test | Ce qu’il révèle |
| Même compte bancaire pour plusieurs salariés | Salariés fictifs ou détournement |
| Salarié payé après sa date de sortie | Sortie non saisie, fraude |
| Salarié sans absence ni congé sur deux ans | Salarié fictif possible |
| Hausse forte des variables pour un service | Heures non justifiées |
| Salarié dont l’adresse ou le RIB correspond à un fournisseur | Conflit d’intérêts ou fraude |

Voir la fiche sur l’[analyse de données en audit](/guides/analyse-de-donnees-audit-tests)."""),
            ('La revue périodique', """Une fois par an au moins, faites confirmer par chaque responsable la liste des personnes de son équipe : un salarié inconnu de son responsable est un signal d’alerte immédiat. Cette revue simple est l’un des contrôles les plus efficaces contre les salariés fictifs."""),
        ],
        faq=[
            ('Comment détecter un salarié fictif ?', 'En recherchant les comptes bancaires partagés, les salariés sans absence ni congé, et en faisant confirmer les effectifs par chaque responsable.'),
            ('Qui doit valider un changement de RIB d’un salarié ?', 'Une personne différente de celle qui saisit la paie, sur demande écrite du salarié, avec vérification en cas de doute.'),
            ('Quels éléments de paie sont les plus risqués ?', 'Les éléments variables : heures supplémentaires, primes, indemnités et avances.'),
        ],
        retenir='Sécurisez les entrées et sorties du fichier du personnel, justifiez chaque élément variable, contrôlez les changements de RIB et faites confirmer les effectifs par les responsables.',
        liens=['separation-des-taches-matrice', 'analyse-de-donnees-audit-tests', 'triangle-de-la-fraude-cressey'],
        page_produit=('Tests de paie dans Egalyx', '/audit-interne-automatise'),
    ),
    dict(
        slug='controle-interne-achats-procure-to-pay',
        theme='processus-metiers',
        titre='Contrôle interne des achats : du besoin au paiement',
        h1='Contrôle interne des achats : du besoin au paiement (procure-to-pay)',
        description='Les contrôles clés du cycle achats : expression du besoin, mise en concurrence, commande, réception, rapprochement à trois voies, fichier fournisseurs et paiement.',
        intro='Le cycle achats, du besoin au paiement, concentre de nombreux risques : achats inutiles, favoritisme, surfacturation, paiement de biens non reçus, fournisseurs fictifs, doubles paiements. Les contrôles s’enchaînent tout au long du cycle ; une seule faille suffit à les rendre inefficaces.',
        sections=[
            ('Les étapes et leurs contrôles', """| Étape | Contrôle clé |
| Expression du besoin | Demande d’achat validée par le budget |
| Choix du fournisseur | Mise en concurrence au-delà d’un seuil, critères écrits |
| Commande | Bon de commande approuvé selon les délégations |
| Réception | Constat des quantités et de la qualité, saisi dans le système |
| Facture | Rapprochement commande, réception, facture |
| Paiement | Validation à deux personnes, vers un RIB contrôlé |"""),
            ('Le rapprochement à trois voies', """C’est le contrôle central : une facture n’est payée que si elle correspond à une **commande** approuvée et à une **réception** constatée, en quantité et en prix. Idéalement, le logiciel bloque le paiement en cas d’écart au-delà d’une tolérance. Sans réception saisie, il n’y a pas de rapprochement possible : c’est une constatation d’audit fréquente."""),
            ('Le fichier fournisseurs', """- création et modification réservées à une personne qui ne paie pas ;
- justificatifs (registre du commerce, RIB au nom du fournisseur) ;
- contrôle des [listes de sanctions](/guides/gel-des-avoirs-listes-sanctions) ;
- revue périodique : fournisseurs inactifs désactivés, doublons fusionnés ;
- changements de RIB vérifiés par contre-appel.

Voir aussi l’[évaluation des tiers](/guides/evaluation-risque-fournisseur-tiers)."""),
            ('Les signaux d’alerte', """- commandes fractionnées juste sous les seuils de validation ([délégations](/guides/delegation-de-pouvoirs-signature)) ;
- factures sans commande, ou commande créée après la facture ;
- fournisseur unique sur un marché qui devrait être concurrentiel ;
- même facture payée deux fois (numéro identique, ou montant et date identiques) ;
- adresse ou RIB de fournisseur identique à celui d’un salarié.

Ces tests se font sur 100 % des données avec l’[analyse de données](/guides/analyse-de-donnees-audit-tests)."""),
        ],
        faq=[
            ('Qu’est-ce que le rapprochement à trois voies ?', 'La vérification, avant paiement, que la facture correspond à une commande approuvée et à une réception constatée, en quantité et en prix.'),
            ('Qui doit pouvoir créer un fournisseur ?', 'Une personne qui ne peut pas valider ni exécuter les paiements, sur la base de justificatifs.'),
            ('Comment repérer un double paiement ?', 'En recherchant les factures de même numéro, ou de même montant et même date chez un même fournisseur, sur l’ensemble des paiements.'),
        ],
        retenir='Commande approuvée, réception saisie, facture rapprochée, fournisseur contrôlé et paiement à deux : chaque maillon compte, et l’analyse de données repère les contournements.',
        liens=['delegation-de-pouvoirs-signature', 'evaluation-risque-fournisseur-tiers', 'analyse-de-donnees-audit-tests'],
        page_produit=('Tests achats dans Egalyx', '/audit-interne-automatise'),
    ),
    dict(
        slug='controle-interne-microfinance-sfd',
        theme='processus-metiers',
        titre='Contrôle interne en microfinance (SFD) : priorités',
        h1='Contrôle interne dans une institution de microfinance (SFD) : les priorités',
        description='Priorités du contrôle interne en microfinance : crédit et portefeuille à risque, caisse, épargne, systèmes d’information, LCB-FT et réseau d’agences.',
        intro='Une institution de microfinance — système financier décentralisé (SFD) dans l’espace UEMOA — gère de nombreuses petites opérations, souvent en espèces, dans des agences dispersées. Les risques de fraude et d’erreur y sont élevés, et la réglementation exige un dispositif de contrôle interne adapté. Voici les priorités.',
        sections=[
            ('Le crédit et le portefeuille', """C’est le premier risque :

- analyse et décision de crédit selon les [délégations](/guides/delegation-de-pouvoirs-signature), avec comité au-delà d’un seuil ;
- vérification de l’existence réelle des emprunteurs (visites, pièces) : les **crédits fictifs** sont une fraude classique en microfinance ;
- suivi du **portefeuille à risque** (PAR 30, PAR 90) par agent et par agence ;
- contrôle des rééchelonnements et passages en perte, qui peuvent masquer des impayés."""),
            ('La caisse et l’épargne', """Les espèces circulent dans toutes les agences : plafonds d’encaisse, arrêtés quotidiens, comptages surprises, transferts sécurisés (voir le [contrôle de la caisse](/guides/controle-interne-caisse-especes)). Côté épargne : confirmation périodique des soldes auprès d’un échantillon de membres, surveillance des comptes dormants qui se réactivent."""),
            ('Les agents de crédit', """Un agent qui instruit, décaisse et recouvre seul ses crédits cumule toutes les fonctions. Contrôles utiles :

- rotation des portefeuilles entre agents ;
- visites de contrôle auprès d’un échantillon de clients par une personne indépendante ;
- comparaison des performances : un PAR anormalement bas peut aussi cacher des remboursements fictifs ou des rééchelonnements non déclarés."""),
            ('Systèmes, LCB-FT et gouvernance', """- [Contrôles informatiques](/guides/itgc-controles-generaux-informatiques) : droits d’accès, modifications de taux et d’échéanciers tracées.
- [LCB-FT](/guides/approche-par-les-risques-lcb-ft) : identification des membres, surveillance des dépôts en espèces inhabituels.
- Gouvernance : rapports réguliers au conseil, fonction d’audit interne indépendante, réponse aux observations de l’autorité de supervision (BCEAO et ministère des Finances dans l’UEMOA)."""),
        ],
        faq=[
            ('Quels sont les principaux risques en microfinance ?', 'Le risque de crédit (dont les crédits fictifs), la gestion des espèces dans les agences, la fraude des agents de crédit, les systèmes d’information et la LCB-FT.'),
            ('Qu’est-ce que le PAR 30 ?', 'Le portefeuille à risque à 30 jours : la part de l’encours de crédit dont au moins une échéance est impayée depuis plus de 30 jours.'),
            ('Comment détecter des crédits fictifs ?', 'Par des visites de contrôle auprès d’un échantillon de clients, la rotation des portefeuilles et l’analyse des données de crédit par agent.'),
        ],
        retenir='En microfinance, priorité au crédit (existence des emprunteurs, PAR, rééchelonnements), aux espèces en agence et à l’indépendance des contrôles vis-à-vis des agents de crédit.',
        liens=['controle-interne-caisse-especes', 'approche-par-les-risques-lcb-ft', 'controle-permanent-periodique-banque'],
        page_produit=('Contrôle interne pour la finance dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='controle-permanent-periodique-banque',
        theme='processus-metiers',
        titre='Contrôle permanent et contrôle périodique en banque',
        h1='Contrôle permanent et contrôle périodique en banque : qui fait quoi ?',
        description='Différence entre contrôle permanent (niveaux 1 et 2) et contrôle périodique (niveau 3) dans les banques, rôles, indépendance et articulation avec les trois lignes.',
        intro='La réglementation bancaire distingue deux grandes familles de contrôles : le contrôle permanent, exercé au quotidien par les opérationnels et des équipes dédiées, et le contrôle périodique, confié à l’audit interne. Les confondre crée des trous dans le dispositif ou des doublons coûteux.',
        sections=[
            ('Le contrôle permanent', """Il s’exerce en continu et comprend deux niveaux :

- **Premier niveau** : les contrôles réalisés par les opérationnels eux-mêmes et leur hiérarchie (vérifications à la saisie, double validation, arrêtés).
- **Deuxième niveau** : des équipes dédiées, indépendantes des opérations (contrôle permanent, conformité, risques), vérifient que les contrôles de premier niveau sont faits et efficaces, par des [tests réguliers](/guides/tester-efficacite-controle-cle)."""),
            ('Le contrôle périodique', """C’est le **troisième niveau** : l’audit interne (ou inspection générale) évalue de façon indépendante et périodique l’ensemble du dispositif, y compris le contrôle permanent. Il intervient par missions, selon un [plan fondé sur les risques](/guides/plan-audit-fonde-sur-les-risques), et rend compte à l’organe de surveillance."""),
            ('Le cadre réglementaire', """En France, l’arrêté du 3 novembre 2014 relatif au contrôle interne des entreprises du secteur bancaire organise cette distinction. Dans l’UMOA, la Commission bancaire a précisé les exigences de contrôle interne des établissements de crédit par circulaire. Ces textes exigent notamment l’indépendance des fonctions de contrôle, des moyens suffisants et un reporting à l’organe de surveillance. Vérifiez les textes en vigueur pour votre établissement."""),
            ('Bien articuler les niveaux', """| Niveau | Qui | Comment | Fréquence |
| 1 | Opérationnels et hiérarchie | Contrôles intégrés aux opérations | Continue |
| 2 | Contrôle permanent, conformité, risques | Tests, indicateurs, revues | Continue, plans annuels |
| 3 | Audit interne | Missions d’évaluation | Périodique, cycle pluriannuel |

Le niveau 2 ne refait pas les opérations du niveau 1 ; il les vérifie. Le niveau 3 s’appuie sur les travaux du niveau 2 après en avoir évalué la qualité, sans s’y substituer. Le partage d’un même référentiel de risques et de contrôles évite doublons et angles morts."""),
        ],
        faq=[
            ('Quelle différence entre contrôle permanent et périodique ?', 'Le contrôle permanent s’exerce en continu par les opérationnels (niveau 1) et des équipes indépendantes des opérations (niveau 2) ; le contrôle périodique est réalisé par l’audit interne lors de missions (niveau 3).'),
            ('Le contrôle permanent peut-il être rattaché aux opérations ?', 'Les équipes de deuxième niveau doivent être indépendantes des activités qu’elles contrôlent ; c’est une exigence des réglementations bancaires.'),
            ('L’audit interne peut-il s’appuyer sur le contrôle permanent ?', 'Oui, après avoir évalué la qualité de ses travaux, mais il conserve son appréciation indépendante.'),
        ],
        retenir='Niveau 1 : les opérationnels ; niveau 2 : le contrôle permanent indépendant qui teste ; niveau 3 : l’audit interne qui évalue l’ensemble périodiquement.',
        liens=['tester-efficacite-controle-cle', 'plan-audit-fonde-sur-les-risques', 'controle-interne-microfinance-sfd'],
        page_produit=('Contrôle de niveau 2 dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='tableau-de-bord-risques-comite',
        theme='pilotage',
        titre='Tableau de bord des risques pour le comité : modèle',
        h1='Le tableau de bord des risques présenté au comité : quoi montrer',
        description='Construire un tableau de bord des risques pour la direction et le comité : risques majeurs, KRI, incidents, recommandations en retard, format et fréquence.',
        intro='Un comité dispose de peu de temps et doit pourtant comprendre en quelques minutes où en sont les risques de l’organisation. Le tableau de bord des risques doit donc être court, comparable d’une séance à l’autre et orienté décision.',
        sections=[
            ('Le contenu essentiel', """| Rubrique | Ce qu’on montre |
| Risques majeurs | Les 10 à 15 risques résiduels les plus élevés, avec leur tendance |
| Indicateurs clés de risque | KRI en dépassement de seuil, par rapport à l’appétence |
| Incidents | Incidents majeurs de la période, pertes cumulées |
| Contrôle | Résultats des tests, déficiences significatives |
| Audit | Avancement du plan, recommandations en retard |
| Conformité | Sujets réglementaires, contrôles des autorités |"""),
            ('Les principes de présentation', """- **Une page de synthèse** en tête, avec trois à cinq messages clés et les décisions attendues.
- Des **tendances** plutôt que des chiffres isolés : flèches, comparaison avec la séance précédente.
- Un code couleur lié aux seuils de l’[appétence au risque](/guides/appetence-au-risque-definition), pas à l’humeur.
- Les détails en annexe, pour ceux qui veulent approfondir.
- Les mêmes indicateurs d’une séance à l’autre : la comparabilité compte plus que l’exhaustivité."""),
            ('Choisir les indicateurs', """Un bon indicateur est **mesurable** automatiquement, **compréhensible** sans explication, et **relié à un risque** et à un seuil. Exemples : taux de créances en souffrance, nombre de comptes à privilèges, taux de dossiers clients incomplets, pertes opérationnelles du trimestre, part de [recommandations en retard](/guides/suivi-des-recommandations-audit)."""),
            ('Fréquence et circuit', """Mensuel pour la direction générale, trimestriel pour le [comité d’audit](/guides/comite-d-audit-role-missions) ou le comité des risques. Produisez-le à partir des mêmes données que celles utilisées par les équipes (registre des risques, base des incidents, suivi des recommandations) : un tableau de bord ressaisi à la main est vite faux."""),
        ],
        faq=[
            ('Que mettre dans un tableau de bord des risques ?', 'Les risques majeurs et leur tendance, les KRI en dépassement, les incidents de la période, les déficiences significatives, l’avancement du plan d’audit et les recommandations en retard.'),
            ('Combien de pages pour un comité ?', 'Une page de synthèse avec les messages clés et les décisions attendues, le détail étant en annexe.'),
            ('À quelle fréquence le présenter ?', 'Mensuellement à la direction générale, trimestriellement au comité d’audit ou des risques.'),
        ],
        retenir='Une page de synthèse, des tendances, des couleurs liées aux seuils d’appétence et des indicateurs stables d’une séance à l’autre, alimentés par les données réelles.',
        liens=['appetence-au-risque-definition', 'comite-d-audit-role-missions', 'rapport-annuel-controle-interne'],
        page_produit=('Tableaux de bord dans Egalyx', '/indicateurs-risques-kri'),
    ),
    dict(
        slug='rapport-annuel-controle-interne',
        theme='pilotage',
        titre='Rapport annuel sur le contrôle interne : plan type',
        h1='Rédiger le rapport annuel sur le contrôle interne : plan type',
        description='Plan type d’un rapport annuel sur le contrôle interne : organisation, évaluation des risques, résultats des contrôles, déficiences, actions et perspectives.',
        intro='De nombreuses organisations — et les établissements financiers en particulier — doivent présenter chaque année un rapport sur leur contrôle interne à leur organe de gouvernance et parfois au régulateur. C’est aussi l’occasion de faire le point sur l’année et de fixer les priorités de la suivante.',
        sections=[
            ('Le plan type', """1. **Synthèse** : appréciation globale du dispositif, principales évolutions, déficiences majeures.
2. **Organisation du contrôle interne** : gouvernance, trois lignes, effectifs et moyens des fonctions de contrôle.
3. **Évaluation des risques** : évolution de la [cartographie](/guides/registre-des-risques-modele), risques majeurs, appétence.
4. **Résultats du contrôle permanent** : contrôles testés, taux d’efficacité, principales anomalies.
5. **Résultats du contrôle périodique** : missions réalisées, principaux constats.
6. **Incidents et pertes** : synthèse de la [base des incidents](/guides/base-incidents-pertes-operationnelles).
7. **Conformité et LCB-FT** : évolutions réglementaires, contrôles des autorités, déclarations.
8. **Déficiences et plans d’action** : état d’avancement, retards.
9. **Perspectives** : priorités de l’année suivante."""),
            ('Des chiffres et des appréciations', """Le rapport n’est pas un inventaire d’activités (« 42 contrôles réalisés »). Il doit dire **ce que les travaux ont permis de conclure** : quels risques sont bien maîtrisés, lesquels ne le sont pas, ce qui a changé depuis l’an dernier. Les indicateurs du [tableau de bord](/guides/tableau-de-bord-risques-comite) donnent les chiffres ; le texte apporte l’appréciation."""),
            ('Le calendrier de préparation', """Un rapport annuel se prépare sur plusieurs semaines. Un calendrier type :

| Moment | Étape |
| Clôture de l’exercice | Extraction des indicateurs : tests, incidents, recommandations, KRI |
| Un mois après | Contributions des directions, du contrôle permanent, de la conformité et de l’audit |
| Six semaines après | Rédaction de la synthèse et des appréciations |
| Deux mois après | Relecture par la direction générale, puis présentation au comité d’audit |

Préparez les indicateurs au fil de l’année : si les données sont tenues à jour dans le registre des risques et le suivi des plans d’action, l’extraction prend quelques heures au lieu de plusieurs semaines. Gardez la même structure d’une année sur l’autre pour que le conseil puisse comparer."""),
            ('Les pièges à éviter', """- Un rapport rassurant qui contredit les constats de l’audit ou du régulateur.
- Des déficiences connues mais non mentionnées.
- Des plans d’action sans date ni responsable.
- Un document trop long pour être lu par le conseil : visez une synthèse de deux pages.

Pour les établissements soumis à un rapport réglementaire, respectez le plan et les délais imposés par l’autorité de supervision."""),
        ],
        faq=[
            ('Qui rédige le rapport annuel sur le contrôle interne ?', 'En général la fonction de contrôle permanent ou de conformité, avec les contributions de l’audit interne et des risques, sous la responsabilité de la direction générale.'),
            ('À qui est-il présenté ?', 'À l’organe de gouvernance (conseil, comité d’audit) et, pour les établissements régulés, au superviseur selon les règles applicables.'),
            ('Quelle longueur viser ?', 'Une synthèse de deux pages lisible par le conseil, le détail étant développé dans le corps du rapport et les annexes.'),
        ],
        retenir='Le rapport annuel doit conclure sur la maîtrise des risques, pas énumérer des activités : synthèse courte, déficiences assumées, actions datées et priorités claires.',
        liens=['tableau-de-bord-risques-comite', 'comite-d-audit-role-missions', 'deficience-controle-interne-classement'],
        page_produit=('Rapports dans Egalyx', '/gouvernance-entreprise-logiciel'),
    ),
    dict(
        slug='analyse-de-donnees-audit-tests',
        theme='pilotage',
        titre='Analyse de données en audit : 15 tests utiles',
        h1='Analyse de données en audit : quinze tests utiles et comment les lancer',
        description='Quinze tests d’analyse de données pour l’audit et le contrôle : doublons, fournisseurs, paie, écritures comptables, espèces, crédit, et méthode pour démarrer.',
        intro='L’analyse de données permet de tester 100 % des opérations au lieu d’un échantillon, et de concentrer le travail manuel sur les anomalies réelles. Pas besoin d’être data scientist : la plupart des tests utiles reposent sur des comparaisons simples. Voici quinze tests éprouvés.',
        sections=[
            ('Achats et fournisseurs', """1. **Factures en double** : même fournisseur, même numéro, ou même montant et même date.
2. **Paiements sans facture** ou sans commande.
3. **Fournisseurs sans commande** mais avec des paiements.
4. **Fractionnement** : plusieurs commandes juste sous un seuil de validation, sur une courte période.
5. **Fournisseurs partageant un RIB ou une adresse** avec un salarié ou un autre fournisseur.
6. **Changements de RIB** suivis d’un paiement dans les jours qui suivent."""),
            ('Paie et ressources humaines', """7. **Comptes bancaires partagés** entre plusieurs salariés.
8. **Salariés payés après leur date de sortie**.
9. **Comptes informatiques actifs** de personnes parties (croisement RH et annuaire). Voir la [fiche paie](/guides/controle-interne-paie-fraude)."""),
            ('Comptabilité et trésorerie', """10. **Écritures passées le week-end, la nuit ou un jour férié**.
11. **Écritures manuelles sur des comptes sensibles** (attente, caisse, virements internes).
12. **Montants ronds** inhabituels.
13. **Opérations en espèces fractionnées** juste sous les seuils de déclaration — utile aussi en [LCB-FT](/guides/declaration-de-soupcon-blanchiment).
14. **Comptes dormants réactivés** avec des mouvements importants.
15. **Crédits accordés au-delà de la délégation** du décideur."""),
            ('Comment démarrer', """1. Choisissez trois ou quatre tests liés à vos risques majeurs.
2. Obtenez les extractions (grand livre, fichiers fournisseurs et paie, paiements) au bon format, sur une période définie.
3. Vérifiez l’**exhaustivité** des données : totaux comparés à la comptabilité.
4. Lancez les tests, puis **examinez chaque anomalie** : beaucoup ont une explication légitime.
5. Documentez dans la [feuille de travail](/guides/feuille-de-travail-audit) et transformez les vraies anomalies en constats.
6. Répétez les tests chaque mois ou chaque trimestre : c’est le début de l’[audit continu](/guides/audit-continu-surveillance-continue)."""),
            ('Les précautions', """- Les données personnelles (paie) exigent un accès limité et une finalité claire.
- Un test n’est pas une preuve de fraude : c’est un signal à analyser.
- Commencez petit et utile plutôt que par cinquante tests qui produiront des milliers d’alertes."""),
        ],
        faq=[
            ('Quels tests d’analyse de données faire en premier ?', 'Les factures en double, les paiements sans commande, les fournisseurs partageant un RIB avec un salarié, et les écritures manuelles sur des comptes sensibles.'),
            ('Faut-il des compétences en programmation ?', 'Non pour la plupart des tests : ils reposent sur des comparaisons et des filtres, réalisables avec un outil d’analyse ou un logiciel spécialisé.'),
            ('Une anomalie détectée est-elle une fraude ?', 'Non : c’est un signal qui doit être analysé ; beaucoup d’anomalies ont une explication légitime.'),
        ],
        retenir='Testez 100 % des opérations sur quelques critères liés à vos risques majeurs, vérifiez l’exhaustivité des données et analysez chaque anomalie avant d’en faire un constat.',
        liens=['audit-continu-surveillance-continue', 'controle-interne-achats-procure-to-pay', 'controle-interne-paie-fraude'],
        page_produit=('Analyse de données dans Egalyx', '/audit-interne-automatise'),
    ),
    dict(
        slug='audit-continu-surveillance-continue',
        theme='pilotage',
        titre='Audit continu et surveillance continue : démarrer',
        h1='Audit continu et surveillance continue : principes et mise en route',
        description='Différence entre audit continu et surveillance continue, tests automatisés et périodiques, traitement des alertes, gouvernance et étapes pour démarrer.',
        intro='Plutôt que de découvrir une anomalie lors de la mission d’audit suivante, pourquoi ne pas la repérer le mois même ? L’audit continu et la surveillance continue reposent sur des tests automatisés exécutés régulièrement sur les données de l’organisation.',
        sections=[
            ('Deux notions proches', """- La **surveillance continue** (continuous monitoring) est assurée par le management et les fonctions de contrôle de deuxième niveau : elle fait partie du dispositif de contrôle.
- L’**audit continu** (continuous auditing) est mené par l’audit interne : il utilise les mêmes techniques pour orienter ses missions et suivre les risques entre deux audits.

Les deux reposent sur les mêmes tests ; ce qui change, c’est qui traite les alertes et dans quel but."""),
            ('Comment ça marche', """1. Des **tests automatisés** (voir [quinze tests utiles](/guides/analyse-de-donnees-audit-tests)) sont programmés sur des sources de données : mensuels, hebdomadaires, voire quotidiens.
2. Chaque exécution produit des **anomalies nouvelles**, comparées aux précédentes pour ne pas réafficher les mêmes.
3. Les anomalies sont **attribuées** à un responsable qui les analyse et les justifie ou les corrige.
4. Les tendances alimentent des **indicateurs** de risque."""),
            ('Le traitement des alertes, clé du succès', """Le principal écueil est la **fatigue des alertes** : trop d’anomalies, peu pertinentes, que personne ne traite. Pour l’éviter :

- calibrez les seuils au démarrage et ajustez-les ;
- éliminez les faux positifs récurrents par des règles d’exclusion documentées ;
- fixez un délai de traitement et suivez-le ;
- commencez par quelques tests à forte valeur."""),
            ('Gouvernance', """| Question | Réponse à formaliser |
| Qui possède chaque test ? | Le propriétaire du risque ou la fonction de contrôle |
| Qui traite les alertes ? | L’opérationnel concerné, avec un délai |
| Qui supervise ? | Le contrôle de deuxième niveau |
| Que fait l’audit ? | Vérifie le dispositif, exploite les résultats pour ses missions |

Les résultats remontent dans le [tableau de bord](/guides/tableau-de-bord-risques-comite) et peuvent alimenter les [KRI](/guides/appetence-au-risque-definition)."""),
        ],
        faq=[
            ('Quelle différence entre audit continu et surveillance continue ?', 'La surveillance continue est exercée par le management et le contrôle de deuxième niveau ; l’audit continu par l’audit interne. Les techniques sont les mêmes, l’usage diffère.'),
            ('À quelle fréquence exécuter les tests ?', 'Selon le rythme des opérations et le risque : mensuel pour la plupart, hebdomadaire ou quotidien pour les flux sensibles comme les paiements.'),
            ('Comment éviter la fatigue des alertes ?', 'En commençant par peu de tests pertinents, en calibrant les seuils, en excluant les faux positifs documentés et en suivant les délais de traitement.'),
        ],
        retenir='Programmez quelques tests à forte valeur sur vos données, n’affichez que les anomalies nouvelles, attribuez-les avec un délai et faites remonter les tendances.',
        liens=['analyse-de-donnees-audit-tests', 'tableau-de-bord-risques-comite', 'controle-permanent-periodique-banque'],
        page_produit=('Audit continu dans Egalyx', '/audit-interne-automatise'),
    ),
]
