"""Guides — lot 7 : logiciels et outils par besoin, suite (10 articles, intention de conversion)."""

_DEMO = ('Demander une démo d’Egalyx', '/contact')
_TARIFS = ('Voir les tarifs d’Egalyx', '/tarifs')

ARTICLES = [
    dict(
        slug='formation-conformite-e-learning-entreprise',
        theme='logiciels',
        titre='Formation conformité en e-learning : la plateforme',
        h1='Former le personnel à la conformité en e-learning : ce qu’il faut attendre d’une plateforme',
        description='Plateforme e-learning de formation à la conformité : modules LCB-FT, anticorruption, données, cybersécurité, quiz, campagnes, relances, attestations et preuves.',
        intro='Lutte contre le blanchiment, anticorruption, protection des données, cybersécurité : les régulateurs attendent que le personnel soit formé, et surtout que l’organisation puisse le prouver. Une plateforme d’e-learning de conformité diffuse les modules, suit qui a validé quoi et conserve les preuves.',
        sections=[
            ('Les fonctions qui comptent', """| Fonction | Pourquoi |
| Modules prêts à l’emploi | Démarrer sans tout rédiger |
| Modules modifiables | Adapter à vos procédures |
| Quiz avec score minimum | Vérifier la compréhension |
| Campagnes ciblées avec date limite | Former les bonnes personnes à temps |
| Relances automatiques | Atteindre 100 % sans courir après chacun |
| Attestations nominatives | Prouver la formation |
| Suivi et export | Répondre au régulateur et au comité |"""),
            ('Ce que fait Egalyx', """Le module de formation à la conformité d’Egalyx propose une bibliothèque de modules prêts à l’emploi : parcours contrôle interne, parcours conformité (LCB-FT en version UEMOA ou France, anticorruption, données personnelles, cybersécurité, éthique et alerte) et parcours métier par secteur d’activité (banque, assurance, mines et énergie, secteur public, industrie, télécoms, santé, ONG). Chaque module se lit chapitre par chapitre, se termine par un quiz et délivre une attestation PDF nominative. Les campagnes envoient des relances automatiques avant et après l’échéance et peuvent alimenter un KRI. Le module s’active par organisation."""),
            ('Former utile, pas seulement conforme', """Un module efficace est court (10 à 20 minutes), illustré par des cas concrets du secteur, et se termine par des questions de mise en situation. Renouvelez les formations obligatoires chaque année et ciblez davantage les fonctions exposées : guichet, achats, crédit, direction. Le [triangle de la fraude](/guides/triangle-de-la-fraude-cressey) rappelle que la culture compte autant que les contrôles."""),
        ],
        faq=[
            ('Quelles formations de conformité sont attendues ?', 'Selon le secteur : LCB-FT, anticorruption, protection des données, cybersécurité, éthique et dispositif d’alerte, avec un renouvellement régulier.'),
            ('Comment prouver que le personnel est formé ?', 'Avec un suivi nominatif des validations, les scores aux quiz et des attestations datées, exportables pour le régulateur.'),
            ('Les modules Egalyx sont-ils adaptés à l’Afrique francophone ?', 'Oui : la LCB-FT existe en version UEMOA (CENTIF) et France (Tracfin), et des parcours métier couvrent la banque, l’assurance, les mines, le secteur public, les télécoms, la santé et les ONG.'),
        ],
        retenir='Modules prêts à l’emploi et modifiables, quiz, campagnes avec relances et attestations nominatives : c’est ce qui permet de former tout le monde et de le prouver.',
        liens=['approche-par-les-risques-lcb-ft', 'cartographie-risques-corruption-sapin-2', 'dispositif-d-alerte-lanceur'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-plans-d-action',
        theme='logiciels',
        titre='Logiciel de gestion des plans d’action correctifs',
        h1='Logiciel de gestion des plans d’action : un registre unique jusqu’à la clôture',
        description='Logiciel de plans d’action : actions issues des risques, audits, contrôles et incidents, sous-actions, avancement, retards, preuves et tableaux de bord.',
        intro='Risques à réduire, recommandations d’audit, non-conformités, incidents : chaque dispositif produit ses actions correctives. Si elles vivent dans des fichiers séparés, personne ne sait vraiment ce qui avance. Un logiciel de plans d’action les réunit et les suit jusqu’à la clôture.',
        sections=[
            ('Un registre pour toutes les origines', """Le plan d’action doit garder son **origine** (risque, audit, contrôle de niveau 2, incident, régulateur) tout en étant suivi au même endroit, avec les mêmes statuts. Cela permet au comité de voir l’ensemble, et à chaque responsable de voir ses actions, quelle que soit leur provenance."""),
            ('Les fonctions essentielles', """- responsable, échéance, priorité ;
- sous-actions pour les plans complexes ;
- avancement en pourcentage, calculé à partir des sous-actions ;
- dépôt des preuves ;
- alertes avant échéance et signalement des retards ;
- règles de clôture claires ;
- tableaux de bord par direction et par origine."""),
            ('Ce que fait Egalyx', """Egalyx réunit dans un registre unique les plans d’action issus des risques et du contrôle de niveau 2, et suit les plans d’audit avec leurs recommandations. Chaque plan se découpe en sous-actions ; l’avancement et la clôture suivent des règles automatiques documentées, et les plans en retard sont signalés. Les plans apparaissent dans « Ma semaine » de chaque responsable et dans les tableaux de bord. Voir aussi le [suivi des recommandations](/guides/logiciel-suivi-des-recommandations)."""),
            ('Les indicateurs à suivre', """| Indicateur | Lecture |
| Taux de clôture dans les délais | Discipline d’exécution |
| Plans en retard par direction | Où relancer |
| Ancienneté moyenne des plans ouverts | Sujets qui s’enlisent |
| Plans par origine | D’où viennent les faiblesses |"""),
        ],
        faq=[
            ('Pourquoi centraliser les plans d’action ?', 'Pour suivre au même endroit et avec les mêmes règles les actions issues des risques, audits, contrôles et incidents, et donner une vue d’ensemble au comité.'),
            ('Egalyx gère-t-il les sous-actions ?', 'Oui : un plan se découpe en sous-actions et son avancement en découle automatiquement.'),
            ('Comment repérer les plans en retard ?', 'Le logiciel signale les échéances dépassées et les présente par responsable et par direction.'),
        ],
        retenir='Un registre unique qui garde l’origine de chaque action, des sous-actions, des preuves et des retards visibles : c’est ainsi qu’un plan d’action aboutit.',
        liens=['suivi-des-recommandations-audit', 'deficience-controle-interne-classement', 'logiciel-suivi-des-recommandations'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-evaluation-fournisseurs',
        theme='logiciels',
        titre='Logiciel d’évaluation des fournisseurs et des tiers',
        h1='Logiciel d’évaluation des fournisseurs : criticité, vigilance et criblage',
        description='Évaluer fournisseurs et tiers dans un logiciel : criticité, niveau de vigilance, criblage des sanctions, réévaluations périodiques et lien avec les achats.',
        intro='Évaluer les fournisseurs dans un tableur fonctionne pour dix tiers, pas pour cinq cents. Un logiciel d’évaluation des tiers applique la même grille à tous, déclenche les vérifications selon le niveau de risque et rappelle quand réévaluer.',
        sections=[
            ('Ce que l’outil doit permettre', """- une fiche par tiers, avec ses informations légales et bancaires ;
- un **calcul de criticité** (dépendance, accès aux données, montants, pays) ;
- un **niveau de vigilance** pour les tiers exposés à la corruption ou au blanchiment ;
- le **criblage** des listes de sanctions ;
- une date de réévaluation selon le niveau ;
- un historique des évaluations.

La méthode est détaillée dans notre guide [évaluer un fournisseur ou un tiers](/guides/evaluation-risque-fournisseur-tiers)."""),
            ('Ce que fait Egalyx', """Egalyx enregistre les tiers et permet d’évaluer chaque fournisseur selon sa criticité, de calculer son niveau de vigilance LCB-FT et de le cribler contre les listes de sanctions. L’analyse de données complète le dispositif côté achats : fournisseurs sans commande, coordonnées bancaires partagées avec un salarié, changements de RIB suivis d’un paiement. Voir le [logiciel KYC et LCB-FT](/guides/logiciel-kyc-lcb-ft)."""),
            ('Commencer par les tiers critiques', """Inutile d’évaluer tous les fournisseurs le premier mois. Classez d’abord par criticité, évaluez en profondeur les tiers critiques (hébergeurs, sous-traitants clés, intermédiaires commerciaux), puis traitez les autres par vagues. Le contrôle des coordonnées bancaires, lui, s’applique à tous dès le départ."""),
            ('Les indicateurs du dispositif tiers', """- part des tiers critiques évalués dans l’année ;
- tiers en retard de réévaluation ;
- alertes de criblage ouvertes et délai de levée de doute ;
- fournisseurs actifs sans évaluation ;
- changements de coordonnées bancaires du mois, tous vérifiés.

Ces indicateurs trouvent leur place dans le [tableau de bord présenté au comité](/guides/tableau-de-bord-risques-comite) et montrent que le dispositif fonctionne, pas seulement qu’il existe."""),
        ],
        faq=[
            ('Comment évaluer des centaines de fournisseurs ?', 'En les classant par criticité, en approfondissant les tiers critiques et en traitant les autres par vagues, avec une grille identique dans un logiciel.'),
            ('Egalyx crible-t-il les fournisseurs ?', 'Oui : chaque tiers enregistré, fournisseur compris, peut être criblé contre les listes de sanctions.'),
            ('À quelle fréquence réévaluer un fournisseur ?', 'Chaque année pour les tiers critiques, tous les deux ou trois ans pour les autres, et immédiatement en cas d’alerte.'),
        ],
        retenir='Une grille unique, une criticité calculée, un criblage systématique et des réévaluations planifiées : c’est ce qu’apporte un logiciel d’évaluation des tiers.',
        liens=['evaluation-risque-fournisseur-tiers', 'controle-interne-achats-procure-to-pay', 'outil-criblage-listes-sanctions'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-veille-reglementaire',
        theme='logiciels',
        titre='Logiciel de veille réglementaire : suivre les textes',
        h1='Logiciel de veille réglementaire : du texte publié à la mise en conformité prouvée',
        description='Logiciel de veille réglementaire : registre des textes, analyse d’impact, actions de mise en conformité, organismes régulateurs, preuves et suivi.',
        intro='La veille réglementaire n’a de valeur que si chaque texte pertinent est analysé et transformé en actions, et si l’on peut le prouver. Un logiciel de veille remplace la boîte de réception pleine de lettres d’information par un registre suivi.',
        sections=[
            ('Le circuit à outiller', """1. **Enregistrer** le texte : référence, organisme émetteur, date d’entrée en vigueur.
2. **Qualifier** : nous concerne-t-il ? quel domaine ?
3. **Analyser l’impact** sur les processus, procédures et systèmes.
4. **Décider** des actions, avec responsables et échéances.
5. **Prouver** la mise en conformité.

La méthode est décrite dans notre guide pour [organiser la veille réglementaire](/guides/veille-reglementaire-organiser)."""),
            ('Ce que fait Egalyx', """Egalyx permet de suivre chaque texte réglementaire dans un registre de veille, de le rattacher aux organismes régulateurs concernés et d’en tirer des plans d’action suivis comme les autres. Le profil réglementaire de l’organisation (Côte d’Ivoire / UEMOA ou France / UE) adapte les références utilisées dans l’outil. Les actions de mise en conformité apparaissent dans les tableaux de bord et le rapport au comité."""),
            ('Bonnes pratiques', """- un responsable de veille par domaine ;
- une liste écrite des sources suivies ;
- une revue mensuelle des textes en attente d’analyse ;
- un lien entre chaque nouvelle obligation et le registre des risques."""),
            ('Un exemple de fiche de veille', """| Rubrique | Exemple |
| Texte | Nouvelle instruction sur la connaissance client |
| Émetteur | Autorité de supervision |
| Entrée en vigueur | Dans six mois |
| Domaines touchés | Procédure KYC, formulaires, logiciel, formation |
| Actions | Mise à jour de la procédure, paramétrage, module de formation |
| Responsables et échéances | Conformité, informatique, RH |
| Preuve de clôture | Procédure diffusée, test du paramétrage, attestations |

Une fiche par texte, reliée à ses actions, suffit à répondre à la question d’un inspecteur : « comment avez-vous appliqué ce texte ? »"""),
        ],
        faq=[
            ('À quoi sert un logiciel de veille réglementaire ?', 'À enregistrer les textes, analyser leur impact, transformer les obligations en actions suivies et prouver la mise en conformité.'),
            ('Egalyx gère-t-il les organismes régulateurs ?', 'Oui : les textes de veille se rattachent aux organismes régulateurs enregistrés dans l’outil.'),
            ('Comment prouver qu’un texte a été traité ?', 'Par la trace de l’analyse, de la décision, des actions et de leur clôture dans le registre de veille.'),
        ],
        retenir='Enregistrer, qualifier, analyser, agir, prouver : un logiciel de veille transforme chaque texte pertinent en actions suivies et traçables.',
        liens=['veille-reglementaire-organiser', 'checklist-inspection-regulateur', 'logiciel-gestion-plans-d-action'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-autoevaluation-controle-interne',
        theme='logiciels',
        titre='Logiciel d’autoévaluation du contrôle interne (CSA)',
        h1='Autoévaluation du contrôle interne (CSA) : la mener avec un logiciel',
        description='Mener une autoévaluation du contrôle interne (CSA) avec un logiciel : questionnaires, campagnes, preuves, validation, consolidation et plans d’action.',
        intro='L’autoévaluation des contrôles (Control Self-Assessment) demande aux responsables opérationnels d’évaluer eux-mêmes leurs risques et leurs contrôles. C’est un excellent moyen d’impliquer le terrain, à condition d’éviter les réponses de complaisance et de consolider les résultats. Un logiciel rend l’exercice praticable à grande échelle.',
        sections=[
            ('Comment se déroule une campagne', """1. Préparer le **questionnaire** : questions fermées, preuve demandée pour les points clés.
2. Lancer la **campagne** auprès des responsables, avec une date limite.
3. Les responsables répondent et joignent leurs preuves.
4. Le contrôle interne **valide** ou conteste les réponses.
5. Les écarts deviennent des **plans d’action**.
6. Les résultats sont consolidés par entité et par processus.

Un modèle de questionnaire est proposé dans notre [questionnaire d’autoévaluation](/guides/questionnaire-autoevaluation-controle-interne)."""),
            ('Éviter les réponses de complaisance', """- demander une **preuve** pour les contrôles clés ;
- faire valider par une personne indépendante ;
- tester un échantillon de réponses (voir [tester un contrôle clé](/guides/tester-efficacite-controle-cle)) ;
- comparer avec les incidents et les constats d’audit."""),
            ('Ce que fait Egalyx', """Egalyx propose des questionnaires d’autoévaluation et des campagnes de contrôle diffusées aux responsables, avec un circuit de validation. Les réponses non conformes donnent lieu à des plans d’action, et les résultats alimentent le contrôle de niveau 2 et la cartographie des risques. Les campagnes d’évaluation des risques peuvent aussi faire valider les évaluations des opérateurs par une personne désignée."""),
            ('Les indicateurs d’une campagne', """- taux de réponse par entité et dans les délais ;
- part des réponses « oui, documenté » ;
- écart entre autoévaluation et résultats des tests du contrôle permanent ;
- nombre de plans d’action ouverts et clôturés.

L’écart entre ce que déclarent les responsables et ce que montrent les tests est l’indicateur le plus parlant : il mesure la lucidité du terrain sur son propre dispositif."""),
        ],
        faq=[
            ('Qu’est-ce que l’autoévaluation du contrôle interne ?', 'Une démarche où les responsables opérationnels évaluent eux-mêmes leurs risques et contrôles à l’aide de questionnaires, ensuite validés par le contrôle interne.'),
            ('Comment fiabiliser une autoévaluation ?', 'En exigeant des preuves pour les contrôles clés, en faisant valider les réponses et en testant un échantillon.'),
            ('Egalyx propose-t-il des questionnaires d’autoévaluation ?', 'Oui, avec des campagnes, un circuit de validation et des plans d’action pour les écarts.'),
        ],
        retenir='Questionnaire court, preuves pour les contrôles clés, validation indépendante et plans d’action : une autoévaluation bien outillée implique le terrain sans perdre en fiabilité.',
        liens=['questionnaire-autoevaluation-controle-interne', 'tester-efficacite-controle-cle', 'logiciel-controle-permanent-niveau-2'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-rapport-comite-d-audit',
        theme='logiciels',
        titre='Logiciel de reporting au comité d’audit et des risques',
        h1='Préparer le rapport au comité d’audit avec un logiciel : fini la consolidation manuelle',
        description='Logiciel de reporting au comité d’audit et des risques : risques majeurs, KRI, incidents, audits, recommandations en retard, formation, prêts à présenter.',
        intro='Avant chaque comité, les équipes passent souvent des jours à consolider des tableaux venus de partout. Quand risques, incidents, audits et plans d’action vivent dans le même outil, le rapport au comité se prépare à partir de données à jour, sans ressaisie.',
        sections=[
            ('Ce que le comité attend', """Une synthèse courte et comparable d’une séance à l’autre : risques majeurs et tendance, KRI hors seuil, incidents significatifs, avancement du plan d’audit, recommandations en retard, sujets de conformité. Le contenu type est détaillé dans notre guide sur le [tableau de bord des risques](/guides/tableau-de-bord-risques-comite)."""),
            ('Ce que fait Egalyx', """Egalyx produit un rapport au comité d’audit ou des risques à partir des données de l’outil : cartographie, KRI, incidents, audits, recommandations, contrôles et, si le module est actif, état des formations à la conformité. Le contenu du rapport est paramétrable, il se met aux couleurs de l’organisation et s’exporte en PDF. Un tableau de bord stratégique donne la vue de direction, et deux matrices de risques peuvent être comparées d’une période à l’autre."""),
            ('Les bénéfices', """| Avant | Après |
| Plusieurs jours de consolidation | Rapport généré à partir des données |
| Chiffres différents selon les sources | Une seule source |
| Format changeant d’une séance à l’autre | Même structure, tendances comparables |"""),
            ('Une structure qui reste la même d’une séance à l’autre', """1. Synthèse d’une page : messages clés et décisions attendues.
2. Risques majeurs : évolution depuis la dernière séance.
3. Indicateurs hors seuil et incidents significatifs.
4. Audit : avancement du plan, missions terminées, recommandations en retard.
5. Conformité : textes, contrôles des autorités, alertes.
6. Annexes détaillées.

Garder la même structure permet au comité de comparer les séances et de repérer les tendances. Le [modèle de charte du comité d’audit](/guides/modele-charte-comite-d-audit) peut d’ailleurs fixer ce format et le délai d’envoi."""),
        ],
        faq=[
            ('Que mettre dans le rapport au comité d’audit ?', 'Les risques majeurs et leur tendance, les KRI hors seuil, les incidents significatifs, l’avancement de l’audit, les recommandations en retard et les sujets de conformité.'),
            ('Egalyx génère-t-il le rapport au comité ?', 'Oui : le rapport est produit à partir des données de l’outil, avec un contenu paramétrable, aux couleurs de l’organisation, exportable en PDF.'),
            ('Pourquoi éviter la consolidation manuelle ?', 'Elle prend du temps, introduit des écarts entre sources et rend les tendances difficiles à comparer.'),
        ],
        retenir='Quand toutes les données GRC sont au même endroit, le rapport au comité devient une extraction, pas un projet : même structure, tendances comparables, zéro ressaisie.',
        liens=['tableau-de-bord-risques-comite', 'comite-d-audit-role-missions', 'rapport-annuel-controle-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-suivi-actions-qualite',
        theme='logiciels',
        titre='Logiciel de suivi des plans qualité et actions d’amélioration',
        h1='Suivre les plans qualité et les actions d’amélioration dans un logiciel',
        description='Logiciel de suivi qualité : plans qualité, actions d’amélioration, non-conformités, processus et logigrammes, lien avec les risques et les audits.',
        intro='Démarche qualité, contrôle interne et gestion des risques parlent souvent des mêmes processus avec des outils différents. Réunir plans qualité, non-conformités et actions d’amélioration dans le même logiciel que les risques et les audits évite les doublons et donne une vue complète.',
        sections=[
            ('Ce qu’il faut pouvoir suivre', """- les **plans qualité** et leurs objectifs ;
- les **actions d’amélioration**, avec responsables et échéances ;
- les **non-conformités** détectées en audit ou en contrôle ;
- les **processus** décrits et leurs versions validées ;
- les liens avec les risques et les audits."""),
            ('Ce que fait Egalyx', """Egalyx gère des plans qualité et des actions d’amélioration, aux côtés de la cartographie des processus et des logigrammes validés et versionnés. Les non-conformités relevées par le contrôle de niveau 2 donnent lieu à des plans d’action suivis dans le même registre. Voir aussi le [logiciel de cartographie des processus](/guides/logiciel-cartographie-des-processus)."""),
            ('Rapprocher qualité et contrôle interne', """| Démarche qualité | Contrôle interne | Point commun |
| Processus et procédures | Processus et contrôles | Même cartographie |
| Non-conformités | Déficiences | Même registre d’actions |
| Audits qualité | Audits internes | Même planification |

Un référentiel commun évite que deux équipes auditent le même processus à un mois d’intervalle avec des conclusions différentes."""),
            ('Le cycle d’amélioration outillé', """1. **Constater** : non-conformité issue d’un audit, d’un contrôle, d’une réclamation ou d’un incident.
2. **Analyser la cause** : pourquoi l’écart est-il survenu ?
3. **Agir** : action corrective avec responsable et échéance.
4. **Vérifier** : l’action a-t-elle supprimé la cause ?
5. **Capitaliser** : mise à jour du processus, du logigramme ou de la procédure.

Ce cycle est le même pour la qualité et pour le contrôle interne. Le suivre dans un seul outil évite qu’une même cause soit traitée deux fois, ou pas du tout. Les [plans d’action](/guides/logiciel-gestion-plans-d-action) en sont le support commun."""),
        ],
        faq=[
            ('Peut-on gérer qualité et contrôle interne dans le même outil ?', 'Oui, et c’est recommandé : processus, non-conformités et actions sont communs aux deux démarches.'),
            ('Egalyx gère-t-il les plans qualité ?', 'Oui : plans qualité et actions d’amélioration, avec processus et logigrammes versionnés.'),
            ('Quel intérêt de relier qualité et risques ?', 'Éviter les doublons, partager la cartographie des processus et suivre toutes les actions dans un registre unique.'),
        ],
        retenir='Plans qualité, non-conformités et actions d’amélioration gagnent à vivre avec les risques et les audits : même cartographie, même registre, moins de doublons.',
        liens=['logiciel-cartographie-des-processus', 'logiciel-gestion-plans-d-action', 'fiche-de-controle-modele'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-on-premise-ou-saas',
        theme='logiciels',
        titre='Logiciel GRC : SaaS ou installation sur site ?',
        h1='Logiciel GRC en SaaS ou installé sur vos serveurs : comment choisir',
        description='SaaS ou installation sur site pour un logiciel GRC : sécurité, localisation des données, exigences du régulateur, coûts, mises à jour et compétences internes.',
        intro='Pour un logiciel de gouvernance, risques et conformité (GRC), la question du mode de déploiement revient souvent, surtout dans les banques et administrations : faut-il un service en ligne (SaaS) ou une installation sur les serveurs de l’organisation ? Les deux se défendent ; tout dépend de vos contraintes.',
        sections=[
            ('Les critères de choix', """| Critère | SaaS | Installation sur site |
| Mise en route | Rapide | Plus longue (serveurs, réseau) |
| Mises à jour | Automatiques | À planifier par vos équipes |
| Localisation des données | Chez l’hébergeur | Dans vos locaux |
| Compétences internes | Faibles | Administration système nécessaire |
| Coût | Abonnement | Licence, infrastructure, exploitation |
| Exigences du régulateur | À vérifier (hébergement, sous-traitance) | Souvent plus simple à justifier |"""),
            ('Les questions de sécurité à poser', """Quel que soit le mode : chiffrement des données, double authentification, connexion d’entreprise (SSO), cloisonnement entre organisations, journal d’activité, sauvegardes testées, plan de reprise, réversibilité (récupérer toutes vos données dans un format exploitable). Pour le SaaS, demandez aussi où sont hébergées les données et sous quelle juridiction. Notre [modèle de cahier des charges](/guides/modele-cahier-des-charges-logiciel-grc) liste ces exigences."""),
            ('Ce que propose Egalyx', """Egalyx est proposé en SaaS, avec double authentification, connexion Microsoft ou Google (SSO), cloisonnement strict entre organisations, journal d’activité et export complet des données. Pour les organisations dont la réglementation ou la politique impose de garder les données chez elles, une installation sur leurs serveurs peut être étudiée avec l’équipe Egalyx : parlons-en lors d’une démonstration."""),
            ('Le coût total sur trois ans', """Comparez les deux options sur une même durée, en incluant tout :

| Poste | SaaS | Sur site |
| Licence ou abonnement | Abonnement annuel | Licence, maintenance |
| Infrastructure | Incluse | Serveurs, stockage, sauvegardes |
| Exploitation | Incluse | Temps de l’équipe informatique |
| Mises à jour | Incluses | Projets de montée de version |
| Sécurité | Incluse, à vérifier | À votre charge |

Un abonnement paraît souvent plus cher la première année et revient moins cher sur trois ans une fois l’exploitation comptée. Les [tarifs d’Egalyx](/tarifs) sont publics."""),
        ],
        faq=[
            ('Un logiciel GRC en SaaS est-il sûr ?', 'Il peut l’être, à condition de vérifier le chiffrement, l’authentification forte, le cloisonnement, les sauvegardes, la localisation des données et la réversibilité.'),
            ('Quand préférer une installation sur site ?', 'Quand la réglementation ou la politique interne impose de conserver les données dans l’organisation, et que vous disposez des compétences d’exploitation.'),
            ('Egalyx peut-il être installé sur nos serveurs ?', 'Egalyx est proposé en SaaS ; une installation sur vos serveurs peut être étudiée avec l’équipe Egalyx selon vos contraintes.'),
        ],
        retenir='SaaS pour la rapidité et les mises à jour, installation sur site pour la maîtrise des données : décidez selon vos contraintes réglementaires et vos compétences internes.',
        liens=['modele-cahier-des-charges-logiciel-grc', 'itgc-controles-generaux-informatiques', 'remplacer-excel-controle-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='remplacer-excel-controle-interne',
        theme='logiciels',
        titre='Remplacer Excel pour le contrôle interne : quand et comment',
        h1='Passer d’Excel à un logiciel pour le contrôle interne et les risques : quand et comment',
        description='Quand remplacer Excel par un logiciel de contrôle interne et de risques, les signaux d’alerte, la reprise des données existantes et un plan de migration en étapes.',
        intro='Excel est un excellent point de départ : chacun sait s’en servir et il ne coûte rien de plus. Mais au-delà d’une certaine taille, les cartographies, plans d’action et campagnes de contrôle en tableur coûtent cher en temps et en fiabilité. Voici comment savoir s’il est temps de changer, et comment migrer sans tout perdre.',
        sections=[
            ('Les signaux qu’Excel ne suffit plus', """- plusieurs versions du même fichier circulent par courriel ;
- la consolidation avant le comité prend plusieurs jours ;
- on ne sait plus qui a modifié une cotation, ni quand ;
- les relances des plans d’action se font à la main ;
- les preuves de contrôle sont dispersées dans des dossiers partagés ;
- l’auditeur ou le régulateur demande un historique que vous ne pouvez pas produire."""),
            ('Ce qu’apporte un logiciel', """| Besoin | Excel | Logiciel |
| Travail à plusieurs | Versions concurrentes | Une base partagée |
| Traçabilité | Faible | Journal de chaque modification |
| Relances | Manuelles | Automatiques |
| Liens risques, contrôles, plans | Copiés-collés | Reliés |
| Rapport au comité | Consolidation | Extraction |"""),
            ('Migrer en quatre étapes', """1. **Reprendre l’existant** : importez votre cartographie Excel plutôt que de tout ressaisir.
2. **Commencer petit** : un périmètre (une direction, un processus) pendant un mois.
3. **Paramétrer** les échelles de cotation, l’appétence et les droits.
4. **Étendre** module par module : contrôles, plans d’action, incidents, audits.

Dans Egalyx, une cartographie Excel existante s’importe directement, les échelles d’évaluation se paramètrent et les données peuvent être importées en masse. Une organisation de démonstration permet de tester avant de basculer."""),
        ],
        faq=[
            ('Quand faut-il abandonner Excel pour la gestion des risques ?', 'Quand plusieurs versions circulent, que la consolidation prend des jours, que la traçabilité manque ou que les relances deviennent ingérables.'),
            ('Peut-on importer une cartographie Excel dans Egalyx ?', 'Oui : la cartographie existante s’importe directement, et d’autres données peuvent être importées en masse.'),
            ('Comment réussir la migration ?', 'En reprenant l’existant, en démarrant sur un périmètre réduit, en paramétrant les échelles et les droits, puis en étendant module par module.'),
        ],
        retenir='Quand les versions se multiplient et que la consolidation prend des jours, il est temps de passer à un logiciel : importez l’existant, démarrez petit, étendez par étapes.',
        liens=['registre-des-risques-modele', 'logiciel-grc-on-premise-ou-saas', 'modele-cahier-des-charges-logiciel-grc'],
        page_produit=_TARIFS,
    ),
    dict(
        slug='logiciel-grc-banque-microfinance',
        theme='logiciels',
        titre='Logiciel GRC pour banque et microfinance (UEMOA)',
        h1='Logiciel de contrôle interne et de risques pour banques et institutions de microfinance',
        description='Ce qu’un logiciel GRC doit couvrir pour une banque ou un SFD : contrôle permanent, cartographie, incidents, LCB-FT, audit, reporting au comité et au superviseur.',
        intro='Les banques et institutions de microfinance doivent répondre à des exigences précises de contrôle interne, de gestion des risques et de LCB-FT, et en rendre compte au conseil comme au superviseur. Un logiciel GRC adapté leur permet de couvrir ces obligations dans un seul outil.',
        sections=[
            ('Les besoins propres au secteur', """- **contrôle permanent** de premier et deuxième niveau, avec preuves ([contrôle permanent et périodique](/guides/controle-permanent-periodique-banque)) ;
- **cartographie des risques** et risque opérationnel (catégories de Bâle) ;
- **base d’incidents** et de pertes ;
- **LCB-FT** : connaissance client, PPE, criblage, tests sur les opérations en espèces ;
- **audit interne** et suivi des recommandations, y compris celles du superviseur ;
- **reporting** au conseil et au comité ;
- **continuité d’activité**."""),
            ('Ce que fait Egalyx', """Egalyx couvre ces besoins dans un même outil : cartographie et KRI, contrôle de niveau 1 et 2 avec échantillons, incidents, tiers et KYC avec criblage, analyse de données (dont des tests crédit et LCB-FT : délégations, fractionnement, comptes dormants), audit interne, registre unique des recommandations (y compris régulateur), PCA et rapport au comité. Le profil réglementaire Côte d’Ivoire / UEMOA adapte les références (BCEAO, Commission bancaire de l’UMOA, CENTIF, SYSCOHADA) et les montants en FCFA ; la bibliothèque de risques propose des risques types par secteur. Voir aussi les priorités du [contrôle interne en microfinance](/guides/controle-interne-microfinance-sfd)."""),
            ('Préparer les contrôles du superviseur', """Avec toutes les preuves dans le même outil — tests de contrôle, échantillons, décisions de vigilance, plans d’action — la préparation d’une inspection devient une extraction. Notre [checklist de préparation](/guides/checklist-inspection-regulateur) liste ce qu’il faut pouvoir montrer."""),
        ],
        faq=[
            ('Quels modules pour un logiciel GRC bancaire ?', 'Contrôle permanent, cartographie des risques, incidents, LCB-FT, audit interne, suivi des recommandations, continuité et reporting au comité.'),
            ('Egalyx est-il adapté aux banques de l’UEMOA ?', 'Oui : le profil réglementaire UEMOA adapte les références (BCEAO, Commission bancaire, CENTIF, SYSCOHADA) et les montants en FCFA.'),
            ('Un logiciel aide-t-il à préparer une inspection ?', 'Oui : quand tests, échantillons, décisions et plans d’action sont tracés au même endroit, les preuves se produisent rapidement.'),
        ],
        retenir='Pour une banque ou un SFD, un logiciel GRC doit réunir contrôle permanent, risques, incidents, LCB-FT, audit et reporting — avec les références de son régulateur.',
        liens=['controle-permanent-periodique-banque', 'controle-interne-microfinance-sfd', 'checklist-inspection-regulateur'],
        page_produit=_DEMO,
    ),
]
