"""Guides — lot 8 : modèles, checklists et questionnaires (10 articles)."""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='modele-matrice-risques-controles',
        theme='modeles',
        titre='Modèle de matrice des risques et contrôles (RCM)',
        h1='Modèle de matrice des risques et des contrôles (RCM) : colonnes et exemple',
        description='Modèle de matrice des risques et contrôles (RCM) : colonnes, exemple rempli pour les achats, règles de rédaction et usage pour les tests et l’audit.',
        intro='La matrice des risques et des contrôles, ou RCM (Risk and Control Matrix), relie pour chaque processus les risques, les contrôles qui les couvrent et la façon de les tester. C’est le document pivot entre la cartographie des risques, le contrôle permanent et l’audit.',
        sections=[
            ('Les colonnes du modèle', """| Colonne | Contenu |
| Processus et sous-processus | Achats > Paiement fournisseurs |
| Objectif de contrôle | Ne payer que des dépenses réelles et autorisées |
| Risque | Paiement d’une facture fictive ou en double |
| Contrôle (référence) | ACH-04 : rapprochement commande, réception, facture |
| Type | Préventif, manuel ou automatisé |
| Fréquence | À chaque facture |
| Responsable | Comptable fournisseurs |
| Preuve | Visa dans le logiciel, état de rapprochement |
| Contrôle clé ? | Oui / non |
| Méthode de test | Échantillon de 25 factures sur l’année |
| Résultat du dernier test | Efficace, date |"""),
            ('Un exemple rempli : les achats', """| Risque | Contrôle | Type | Fréquence | Clé |
| Fournisseur fictif | Création validée sur justificatifs par une personne qui ne paie pas | Préventif | À chaque création | Oui |
| Paiement en double | Contrôle d’unicité du numéro de facture | Préventif automatisé | Continu | Oui |
| Achat hors budget | Validation de la demande d’achat selon les délégations | Préventif | À chaque demande | Non |
| Changement de RIB frauduleux | Contre-appel au numéro connu | Préventif | À chaque changement | Oui |

Voir aussi le guide du [cycle achats](/guides/controle-interne-achats-procure-to-pay)."""),
            ('Les règles de rédaction', """- un risque = un événement, pas une absence de contrôle ;
- un contrôle = une action précise, avec un exécutant et une preuve ;
- chaque risque majeur couvert par au moins un contrôle clé ;
- une référence stable pour chaque contrôle, réutilisée dans les tests et les rapports.

La description détaillée de chaque contrôle va dans sa [fiche de contrôle](/guides/fiche-de-controle-modele)."""),
            ('Du tableur au logiciel', """La RCM en tableur devient lourde dès qu’il faut suivre les résultats de tests et les plans d’action. Dans Egalyx, les risques de la cartographie, les dispositifs de maîtrise qui les couvrent, les contrôles rattachés aux processus et les résultats des tests de niveau 2 sont reliés : la matrice se lit directement dans l’outil, à jour."""),
        ],
        faq=[
            ('Qu’est-ce qu’une matrice des risques et des contrôles ?', 'Un tableau qui relie, processus par processus, les risques, les contrôles qui les couvrent, leurs caractéristiques et la façon de les tester.'),
            ('Quelle différence entre RCM et cartographie des risques ?', 'La cartographie évalue et hiérarchise les risques ; la RCM détaille les contrôles qui couvrent chaque risque et leur test.'),
            ('Qu’est-ce qu’un contrôle clé dans une RCM ?', 'Un contrôle dont la défaillance laisserait un risque important sans couverture ; il est testé en priorité.'),
        ],
        retenir='Une RCM relie risque, contrôle, preuve et test pour chaque processus ; elle doit montrer qu’aucun risque majeur n’est sans contrôle clé.',
        liens=['fiche-de-controle-modele', 'tester-efficacite-controle-cle', 'logiciel-controle-permanent-niveau-2'],
        page_produit=_DEMO,
    ),
    dict(
        slug='modele-rapport-d-audit-interne',
        theme='modeles',
        titre='Modèle de rapport d’audit interne : plan et exemple',
        h1='Modèle de rapport d’audit interne : le plan qui se fait lire',
        description='Modèle de rapport d’audit interne : synthèse, opinion, constats hiérarchisés, plan d’action de l’audité, annexes, et règles de rédaction pour être lu.',
        intro='Un rapport d’audit n’est utile que s’il est lu et suivi d’effets. Les dirigeants lisent la première page ; les responsables lisent leurs constats. Le plan type ci-dessous met l’essentiel au début et garde le détail pour ceux qui en ont besoin.',
        sections=[
            ('Le plan type', """1. **Page de synthèse** : objectif de la mission, opinion globale, trois à cinq constats majeurs, principales actions convenues.
2. **Contexte et périmètre** : processus, période, entités, ce qui a été exclu.
3. **Opinion** : par exemple satisfaisant, à améliorer, insuffisant, avec ses critères.
4. **Constats et recommandations**, classés par niveau de risque.
5. **Plan d’action de l’audité** : action, responsable, échéance.
6. **Annexes** : méthode, échantillons, détail des tests, liste des personnes rencontrées."""),
            ('Une fiche par constat', """| Rubrique | Contenu |
| Titre | Court et explicite |
| Niveau | Élevé, moyen, faible |
| Constat | Faits chiffrés |
| Critère | Règle de référence |
| Cause | Pourquoi l’écart existe |
| Conséquence | Risque, impact chiffré si possible |
| Recommandation | Action qui traite la cause |
| Réponse de l’audité | Accord, action, responsable, date |

C’est la structure des « 5 C » détaillée dans notre guide pour [rédiger un constat](/guides/rediger-un-constat-d-audit)."""),
            ('Les règles qui font lire un rapport', """- la synthèse tient sur une page ;
- des faits et des chiffres, pas des adjectifs ;
- des constats classés du plus au moins important ;
- des recommandations réalistes, acceptées par l’audité ;
- un rapport provisoire soumis à l’audité avant le définitif."""),
            ('Dans Egalyx', """Le rapport d’audit se construit à partir des constatations saisies pendant la mission : rapport provisoire, réponses de l’audité, rapport définitif aux couleurs de l’organisation, avec un contenu paramétrable. L’IA peut aider à rédiger un constat ou le rapport si l’organisation l’active. Les recommandations passent automatiquement au [suivi](/guides/logiciel-suivi-des-recommandations)."""),
        ],
        faq=[
            ('Que doit contenir un rapport d’audit interne ?', 'Une synthèse d’une page, le contexte et le périmètre, une opinion, des constats hiérarchisés avec recommandations, le plan d’action de l’audité et des annexes.'),
            ('Pourquoi un rapport provisoire ?', 'Pour faire valider les faits par l’audité et recueillir son plan d’action avant le rapport définitif.'),
            ('Comment classer les constats ?', 'Par niveau de risque (élevé, moyen, faible), du plus important au moins important.'),
        ],
        retenir='Synthèse d’une page, opinion claire, constats chiffrés et classés, plan d’action accepté : le rapport d’audit doit se lire en deux minutes et se suivre pendant des mois.',
        liens=['rediger-un-constat-d-audit', 'logiciel-papiers-de-travail-audit', 'suivi-des-recommandations-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='modele-programme-de-travail-audit',
        theme='modeles',
        titre='Modèle de programme de travail d’audit',
        h1='Modèle de programme de travail d’audit : objectifs, risques, tests',
        description='Modèle de programme de travail d’audit : objectifs, risques, contrôles attendus, tests, échantillons, responsables et références aux feuilles de travail.',
        intro='Le programme de travail traduit les objectifs de la mission en tests concrets. Il dit, pour chaque risque, ce que l’auditeur va vérifier, comment, sur quel échantillon et qui s’en charge. Bien construit, il guide l’équipe et prouve que la mission a couvert son périmètre.',
        sections=[
            ('La structure du modèle', """| Objectif | Risque | Contrôle attendu | Test | Échantillon | Auditeur | Feuille |
| Paiements réels et autorisés | Paiement d’une facture fictive | Rapprochement à trois voies | Vérifier commande, réception, facture | 25 paiements | A. K. | FT-04 |
| Fichier fournisseurs fiable | Fournisseur fictif | Création validée sur justificatifs | Revue des créations de l’année | Toutes (analyse de données) | M. D. | FT-05 |
| Pas de fractionnement | Contournement des seuils | Délégations paramétrées | Recherche de commandes juste sous seuil | 100 % | A. K. | FT-06 |"""),
            ('Comment le construire', """1. Partir des objectifs de la [lettre de mission](/guides/lettre-de-mission-audit-interne).
2. Lister les risques du processus (cartographie, entretiens, incidents).
3. Pour chaque risque, noter le contrôle attendu.
4. Définir le test : cheminement, test de conception, test d’efficacité, analyse de données.
5. Fixer l’échantillon (voir [taille d’échantillon](/guides/taille-echantillon-test-controle)).
6. Attribuer et référencer la feuille de travail."""),
            ('Les erreurs fréquentes', """- recopier le programme de l’an dernier sans repartir des risques ;
- des tests vagues (« vérifier les paiements ») ;
- oublier les tests sur 100 % des données quand ils sont possibles ;
- ne pas ajuster le programme en cours de mission quand un nouveau risque apparaît."""),
            ('Dans Egalyx', """Egalyx aide à préparer la mission et son programme de travail, avec une proposition par l’IA à partir des risques et du processus si l’organisation l’active. Chaque test du programme se rattache à une feuille de travail, et les tests d’analyse de données se lancent sur les données de la mission. Voir le [dossier de mission électronique](/guides/logiciel-papiers-de-travail-audit)."""),
        ],
        faq=[
            ('Qu’est-ce qu’un programme de travail d’audit ?', 'Le document qui décline les objectifs d’une mission en tests concrets : pour chaque risque, le contrôle attendu, le test, l’échantillon et l’auditeur responsable.'),
            ('Faut-il réutiliser le programme de l’année précédente ?', 'Comme base seulement : il doit être revu à partir des risques actuels du processus.'),
            ('Le programme peut-il évoluer pendant la mission ?', 'Oui, il doit être ajusté si un nouveau risque apparaît, en documentant le changement.'),
        ],
        retenir='Un bon programme part des risques, précise chaque test et son échantillon, renvoie à une feuille de travail — et s’ajuste si le terrain révèle autre chose.',
        liens=['lettre-de-mission-audit-interne', 'feuille-de-travail-audit', 'logiciel-papiers-de-travail-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='questionnaire-autoevaluation-controle-interne',
        theme='modeles',
        titre='Questionnaire d’autoévaluation du contrôle interne',
        h1='Questionnaire d’autoévaluation du contrôle interne : modèle de questions',
        description='Modèle de questionnaire d’autoévaluation du contrôle interne : questions par composante COSO et par processus, échelle de réponse et preuves à demander.',
        intro='Un questionnaire d’autoévaluation permet aux responsables de faire le point sur leurs contrôles, sans mobiliser l’audit sur chaque processus. Il doit être court, précis et exiger une preuve pour les points importants. Voici un modèle à adapter.',
        sections=[
            ('L’échelle de réponse', """| Réponse | Sens |
| Oui, documenté | Le contrôle existe, il est appliqué et une preuve existe |
| Oui, non documenté | Appliqué, mais sans preuve |
| Partiellement | Appliqué de façon irrégulière |
| Non | Le contrôle n’existe pas |
| Sans objet | Le point ne concerne pas l’entité |"""),
            ('Questions générales (environnement de contrôle)', """- Les procédures de votre service sont-elles écrites, à jour et connues des équipes ?
- Les délégations de pouvoirs et de signature sont-elles formalisées et appliquées ?
- Chaque collaborateur a-t-il suivi les formations de conformité obligatoires de l’année ?
- Les droits d’accès aux logiciels ont-ils été revus au cours des douze derniers mois ?
- Les incidents de l’année ont-ils été déclarés ?

Ces questions suivent la logique du [COSO](/guides/coso-2013-17-principes)."""),
            ('Questions par processus : l’exemple des achats', """- Toute commande au-delà du seuil fait-elle l’objet d’une mise en concurrence documentée ?
- Les réceptions sont-elles saisies avant le paiement des factures ?
- La création et la modification des fournisseurs sont-elles réservées à une personne qui ne paie pas ?
- Les changements de coordonnées bancaires sont-ils vérifiés par contre-appel ?
- Les paiements sont-ils validés par deux personnes au-delà du seuil fixé ?

Pour chaque réponse « Oui, documenté », demandez la preuve (un document, une capture, une extraction)."""),
            ('Dans Egalyx', """Les questionnaires d’autoévaluation se créent dans Egalyx et se diffusent par campagne aux responsables, avec un circuit de validation. Les réponses « non » ou « partiellement » deviennent des plans d’action. Voir aussi la démarche complète dans notre guide sur [l’autoévaluation avec un logiciel](/guides/logiciel-autoevaluation-controle-interne)."""),
        ],
        faq=[
            ('Combien de questions dans un questionnaire d’autoévaluation ?', 'Une vingtaine au maximum par processus : au-delà, les réponses deviennent mécaniques.'),
            ('Faut-il demander des preuves ?', 'Oui pour les contrôles clés : sans preuve, l’autoévaluation reste déclarative.'),
            ('Que faire des réponses négatives ?', 'Les transformer en plans d’action avec responsable et échéance, et les suivre jusqu’à la correction.'),
        ],
        retenir='Une échelle de réponse claire, des questions précises par processus, des preuves pour les points clés et des plans d’action pour chaque écart.',
        liens=['logiciel-autoevaluation-controle-interne', 'coso-2013-17-principes', 'controle-interne-achats-procure-to-pay'],
        page_produit=_DEMO,
    ),
    dict(
        slug='checklist-audit-achats',
        theme='modeles',
        titre='Checklist d’audit des achats : 20 points de contrôle',
        h1='Checklist d’audit des achats : vingt points à vérifier',
        description='Checklist d’audit des achats en 20 points : organisation, fournisseurs, mise en concurrence, commandes, réceptions, factures, paiements et tests de données.',
        intro='Le cycle achats est l’un des plus audités, parce qu’il concentre les risques de fraude et de gaspillage. Cette checklist reprend les vingt vérifications essentielles, de l’organisation au paiement, à compléter par des tests sur toutes les données.',
        sections=[
            ('Organisation et fournisseurs', """1. La procédure achats est écrite, à jour et diffusée.
2. Les délégations d’engagement sont formalisées et paramétrées dans le logiciel.
3. Création et modification des fournisseurs sont séparées du paiement.
4. Chaque fournisseur créé dispose de justificatifs (registre, RIB à son nom).
5. Les changements de RIB sont vérifiés par contre-appel.
6. Les fournisseurs inactifs sont désactivés, les doublons fusionnés.
7. Les fournisseurs sont criblés contre les listes de sanctions."""),
            ('Mise en concurrence et commandes', """8. La mise en concurrence est faite au-delà des seuils fixés, et documentée.
9. Les critères de choix sont écrits avant la consultation.
10. Les conflits d’intérêts des acheteurs sont déclarés.
11. Chaque commande est approuvée selon les délégations.
12. Aucune commande n’est créée après la facture."""),
            ('Réception, facture, paiement', """13. Les réceptions sont saisies dans le système, quantités et qualité contrôlées.
14. Chaque facture est rapprochée de la commande et de la réception.
15. Les écarts de prix ou de quantité sont validés avant paiement.
16. Les paiements sont validés par deux personnes au-delà du seuil.
17. Les avoirs et remises sont suivis."""),
            ('Tests sur toutes les données', """18. Factures en double (même numéro, ou même montant et date).
19. Commandes fractionnées juste sous les seuils.
20. Fournisseurs partageant un RIB ou une adresse avec un salarié.

Ces tests sont décrits dans [quinze tests d’analyse de données](/guides/analyse-de-donnees-audit-tests) et prêts à l’emploi dans le [logiciel d’analyse de données](/guides/logiciel-analyse-de-donnees-audit) d’Egalyx."""),
        ],
        faq=[
            ('Que vérifier en priorité dans un audit des achats ?', 'La séparation entre création des fournisseurs et paiement, le rapprochement commande-réception-facture, la mise en concurrence et les doublons de paiement.'),
            ('Comment détecter un fractionnement des achats ?', 'En recherchant sur toutes les commandes celles d’un même fournisseur juste sous un seuil, sur une période courte.'),
            ('Faut-il tester toutes les factures ?', 'Pour les critères simples (doublons, montants, dates), oui grâce à l’analyse de données ; pour les vérifications documentaires, un échantillon suffit.'),
        ],
        retenir='Vingt points couvrent l’essentiel des achats : organisation, fournisseurs, concurrence, commandes, rapprochement, paiement — et trois tests sur 100 % des données.',
        liens=['controle-interne-achats-procure-to-pay', 'analyse-de-donnees-audit-tests', 'logiciel-analyse-de-donnees-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='checklist-audit-tresorerie',
        theme='modeles',
        titre='Checklist d’audit de la trésorerie : points clés',
        h1='Checklist d’audit de la trésorerie : banques, caisses et paiements',
        description='Checklist d’audit de la trésorerie : comptes bancaires, signataires, rapprochements, caisses, moyens de paiement, virements, placements et tests de données.',
        intro='La trésorerie est la cible privilégiée des fraudes, car tout finit par un mouvement d’argent. Cette checklist couvre les comptes bancaires, les caisses, les moyens de paiement et les virements, avec les tests à faire sur l’ensemble des opérations.',
        sections=[
            ('Comptes et signataires', """- Liste exhaustive des comptes bancaires, confirmée par les banques.
- Ouverture et clôture de compte autorisées par la direction.
- Liste des signataires à jour, conforme aux délégations, communiquée aux banques.
- Double signature au-delà des seuils fixés.
- Accès aux plateformes bancaires nominatifs, avec double authentification."""),
            ('Rapprochements et caisses', """- [Rapprochements bancaires](/guides/rapprochement-bancaire-controle) mensuels, faits par une personne sans accès aux paiements, visés.
- Suspens anciens analysés et expliqués.
- Plafond d’encaisse respecté, arrêtés quotidiens signés.
- Comptages surprises réalisés et documentés ([contrôle de la caisse](/guides/controle-interne-caisse-especes)).
- Écarts de caisse analysés, y compris les excédents."""),
            ('Paiements et virements', """- Virements préparés et validés par des personnes différentes.
- Coordonnées bancaires des bénéficiaires contrôlées avant tout premier paiement.
- Procédure contre la fraude au président : contre-appel, pas d’exception « urgente ».
- Chéquiers sous clé, séquence des chèques suivie.
- Paiements en espèces limités et justifiés."""),
            ('Tests sur les données', """| Test | Ce qu’il révèle |
| Virements vers des bénéficiaires absents du fichier fournisseurs | Paiements hors circuit |
| Virements le week-end ou de nuit | Opérations inhabituelles |
| Montants ronds élevés | Opérations à justifier |
| Écritures manuelles sur comptes de trésorerie | Ajustements suspects |

Ces tests peuvent être programmés pour tourner chaque mois : voir l’[audit continu](/guides/audit-continu-surveillance-continue)."""),
        ],
        faq=[
            ('Quels sont les points clés d’un audit de trésorerie ?', 'La liste des comptes et signataires, les rapprochements bancaires, la gestion des caisses, la séparation préparation-validation des virements et le contrôle des bénéficiaires.'),
            ('Comment prévenir la fraude au président ?', 'Par une procédure de contre-appel au numéro connu et l’interdiction de toute exception « urgente » à la double validation.'),
            ('Faut-il confirmer les comptes auprès des banques ?', 'Oui : la confirmation bancaire garantit que tous les comptes sont connus et que les soldes sont exacts.'),
        ],
        retenir='Comptes et signataires connus, rapprochements visés, caisses contrôlées, virements validés à deux et bénéficiaires vérifiés : la trésorerie se protège sur tous les fronts.',
        liens=['rapprochement-bancaire-controle', 'controle-interne-caisse-especes', 'checklist-audit-achats'],
        page_produit=_DEMO,
    ),
    dict(
        slug='checklist-audit-securite-informatique',
        theme='modeles',
        titre='Checklist d’audit de la sécurité informatique',
        h1='Checklist d’audit de la sécurité informatique pour l’auditeur interne',
        description='Checklist d’audit de la sécurité informatique : gouvernance, accès, comptes à privilèges, changements, sauvegardes, postes, réseau, incidents et prestataires.',
        intro='L’auditeur interne n’a pas besoin d’être ingénieur pour vérifier l’essentiel de la sécurité informatique. Cette checklist se concentre sur les points vérifiables par des documents et des extractions, en complément des [contrôles généraux informatiques](/guides/itgc-controles-generaux-informatiques).',
        sections=[
            ('Gouvernance', """- Politique de sécurité écrite, approuvée, revue régulièrement.
- Responsable de la sécurité désigné, indépendant de l’exploitation si possible.
- Cartographie des applications et des données sensibles.
- Formation de sensibilisation du personnel (hameçonnage, mots de passe)."""),
            ('Accès et comptes', """- Création et retrait des comptes sur demande validée.
- Comptes des personnes parties désactivés rapidement (croisement RH et annuaire).
- Revue annuelle des droits par les responsables métier.
- Comptes à privilèges peu nombreux, nominatifs, surveillés.
- Double authentification sur les accès sensibles et à distance."""),
            ('Exploitation et continuité', """- Changements en production demandés, testés, approuvés.
- Sauvegardes régulières, copie hors site, **restauration testée**.
- Correctifs de sécurité appliqués dans des délais définis.
- Antivirus et chiffrement des postes portables.
- Plan de reprise informatique testé (voir [PCA](/guides/plan-continuite-activite-bia))."""),
            ('Incidents et prestataires', """- Procédure de gestion des incidents de sécurité, incidents tracés.
- Journaux conservés et consultés.
- Contrats des prestataires informatiques avec clauses de sécurité, de confidentialité et d’audit.
- Hébergeurs et services en ligne évalués comme [tiers critiques](/guides/evaluation-risque-fournisseur-tiers).

Les incidents de sécurité gagnent à être suivis dans le même [logiciel de gestion des incidents](/guides/logiciel-gestion-des-incidents) que les autres incidents opérationnels."""),
        ],
        faq=[
            ('Que peut vérifier un auditeur non informaticien ?', 'La politique de sécurité, la gestion des comptes et des droits, les sauvegardes et leurs tests de restauration, la gestion des changements, les incidents et les contrats des prestataires.'),
            ('Quel est le test le plus utile en sécurité informatique ?', 'Le croisement entre la liste des départs et les comptes actifs, suivi de la revue des comptes à privilèges.'),
            ('Pourquoi tester la restauration des sauvegardes ?', 'Parce qu’une sauvegarde jamais restaurée peut se révéler inutilisable le jour où on en a besoin.'),
        ],
        retenir='Gouvernance, comptes et droits, changements, sauvegardes restaurées et prestataires encadrés : l’essentiel de la sécurité se vérifie avec des documents et des extractions.',
        liens=['itgc-controles-generaux-informatiques', 'plan-continuite-activite-bia', 'logiciel-gestion-des-incidents'],
        page_produit=_DEMO,
    ),
    dict(
        slug='checklist-cloture-comptable',
        theme='modeles',
        titre='Checklist des contrôles de clôture comptable',
        h1='Checklist des contrôles de clôture comptable mensuelle et annuelle',
        description='Checklist de clôture comptable : rapprochements, comptes d’attente, cut-off, provisions, écritures manuelles, revue analytique et contrôles d’accès.',
        intro='La clôture comptable concentre les risques d’erreur et de manipulation : estimations, régularisations, écritures manuelles passées sous la pression des délais. Une checklist partagée garantit que les contrôles essentiels sont faits à chaque clôture, et par qui.',
        sections=[
            ('Rapprochements et comptes', """- Rapprochements bancaires faits et visés.
- Comptes de tiers (clients, fournisseurs) rapprochés des balances auxiliaires.
- **Comptes d’attente** analysés et soldés ou justifiés.
- Comptes de liaison et intragroupe rapprochés.
- Immobilisations rapprochées du registre."""),
            ('Séparation des exercices (cut-off)', """- Factures non parvenues et produits à recevoir comptabilisés.
- Charges et produits constatés d’avance.
- Réceptions et livraisons des derniers jours rattachées à la bonne période.
- Stocks inventoriés à la date de clôture ([inventaire](/guides/controle-interne-stocks-inventaire))."""),
            ('Estimations et écritures manuelles', """- Provisions (créances douteuses, litiges, stocks) calculées selon une méthode écrite et revues.
- **Écritures manuelles** au-delà d’un seuil approuvées par un responsable.
- Revue des écritures passées après la date limite ou par des utilisateurs inhabituels.
- Revue analytique : variations significatives expliquées."""),
            ('Le test qui révèle le plus', """L’analyse des écritures comptables sur toute la période : écritures manuelles sur comptes sensibles, écritures le week-end, montants ronds, extournes en début de période suivante. Le référentiel (SYSCOHADA révisé ou plan comptable général) change les numéros de comptes, pas la logique. Ces tests sont prêts à l’emploi dans le [logiciel d’analyse de données](/guides/logiciel-analyse-de-donnees-audit) d’Egalyx, avec les comptes sensibles adaptés au profil réglementaire."""),
        ],
        faq=[
            ('Quels contrôles faire à chaque clôture comptable ?', 'Rapprochements bancaires et de tiers, analyse des comptes d’attente, séparation des exercices, revue des provisions, approbation des écritures manuelles et revue analytique.'),
            ('Pourquoi surveiller les comptes d’attente ?', 'Parce qu’ils peuvent masquer des erreurs ou des opérations irrégulières s’ils ne sont pas analysés et soldés.'),
            ('Comment contrôler les écritures manuelles ?', 'En imposant leur approbation au-delà d’un seuil et en analysant celles passées sur comptes sensibles, hors heures ou en fin de période.'),
        ],
        retenir='Rapprochements, comptes d’attente soldés, cut-off maîtrisé, provisions revues et écritures manuelles approuvées : la clôture se sécurise par une checklist partagée.',
        liens=['rapprochement-bancaire-controle', 'analyse-de-donnees-audit-tests', 'controle-interne-stocks-inventaire'],
        page_produit=_DEMO,
    ),
    dict(
        slug='modele-registre-des-incidents',
        theme='modeles',
        titre='Modèle de registre des incidents opérationnels',
        h1='Modèle de registre des incidents opérationnels : les colonnes à prévoir',
        description='Modèle de registre des incidents opérationnels : colonnes, exemples de saisie, catégories, montants brut et net, causes, actions et indicateurs.',
        intro='Le registre des incidents garde la mémoire de tout ce qui a mal tourné : pertes, quasi-incidents, défaillances. Bien structuré dès le départ, il permet de mesurer les pertes réelles et d’améliorer la cartographie des risques. Voici les colonnes à prévoir.',
        sections=[
            ('Les colonnes du modèle', """| Colonne | Exemple |
| Référence | INC-2026-041 |
| Date de survenance / de détection | 12/03 / 18/03 |
| Entité, processus | Agence Plateau, crédit |
| Description factuelle | Décaissement d’un crédit sans garantie enregistrée |
| Catégorie | Exécution, livraison et gestion des processus |
| Gravité | Moyenne |
| Montant brut / récupéré / net | 4,5 M / 3 M / 1,5 M FCFA |
| Cause | Contrôle de la garantie non bloquant |
| Contrôle défaillant | CRD-07 |
| Risque associé | Octroi de crédit non conforme |
| Actions correctives | Blocage système avant décaissement |
| Statut | En cours |

Les catégories proposées sont celles de [Bâle](/guides/risque-operationnel-categories-bale)."""),
            ('Les règles de saisie', """- décrire des faits, sans jugement ;
- renseigner les deux dates : le délai de détection est un indicateur précieux ;
- distinguer perte brute, récupérations et perte nette ;
- relier chaque incident à un risque du registre ;
- déclarer aussi les quasi-incidents."""),
            ('Les indicateurs à en tirer', """- nombre d’incidents et pertes nettes par catégorie et par entité ;
- délai moyen de détection et de clôture ;
- incidents récurrents sur un même contrôle ;
- écart entre risques cotés « faibles » et incidents réels.

Voir la démarche complète dans notre guide sur la [base d’incidents](/guides/base-incidents-pertes-operationnelles)."""),
            ('Du tableur au logiciel', """Un registre partagé en tableur devient vite incomplet : déclarations par courriel, colonnes laissées vides, relances manuelles. Dans Egalyx, la déclaration se fait en ligne, l’escalade et les alertes sont automatiques, et les tableaux de bord se mettent à jour seuls : voir le [logiciel de gestion des incidents](/guides/logiciel-gestion-des-incidents)."""),
        ],
        faq=[
            ('Quelles colonnes dans un registre des incidents ?', 'Référence, dates de survenance et de détection, entité, description, catégorie, gravité, montants brut, récupéré et net, cause, contrôle défaillant, risque associé, actions et statut.'),
            ('Faut-il enregistrer les quasi-incidents ?', 'Oui : ils révèlent des failles avant qu’une perte se produise.'),
            ('Pourquoi noter deux dates ?', 'Pour mesurer le délai de détection, indicateur de l’efficacité des contrôles détectifs.'),
        ],
        retenir='Un registre utile distingue perte brute et nette, note la date de détection, relie chaque incident à un risque et à un contrôle, et inclut les quasi-incidents.',
        liens=['base-incidents-pertes-operationnelles', 'logiciel-gestion-des-incidents', 'risque-operationnel-categories-bale'],
        page_produit=_DEMO,
    ),
    dict(
        slug='modele-cahier-des-charges-logiciel-grc',
        theme='modeles',
        titre='Cahier des charges d’un logiciel GRC : modèle',
        h1='Modèle de cahier des charges pour choisir un logiciel GRC',
        description='Modèle de cahier des charges pour un logiciel GRC : modules, exigences de sécurité, déploiement, reprise des données, accompagnement et grille de notation.',
        intro='Choisir un logiciel de gouvernance, risques et conformité (GRC) engage l’organisation pour plusieurs années. Un cahier des charges structuré évite de choisir sur une belle démonstration et permet de comparer les offres sur les mêmes critères.',
        sections=[
            ('Le périmètre fonctionnel', """Listez les modules attendus et classez-les : indispensable, souhaitable, futur.

| Module | Priorité |
| Cartographie des risques, KRI, appétence | Indispensable |
| Contrôles de niveau 1 et 2, échantillons | Indispensable |
| Incidents et pertes | Indispensable |
| Audit interne et suivi des recommandations | Indispensable |
| LCB-FT, tiers, criblage | Selon le secteur |
| Continuité d’activité | Souhaitable |
| Analyse de données et audit continu | Souhaitable |
| Formation e-learning de conformité | Souhaitable |"""),
            ('Les exigences techniques et de sécurité', """- double authentification, connexion d’entreprise (SSO) ;
- cloisonnement par entité et gestion fine des droits ;
- journal d’activité ;
- hébergement : localisation, sauvegardes, plan de reprise, ou [installation sur site](/guides/logiciel-grc-on-premise-ou-saas) ;
- API pour connecter les autres logiciels ;
- export complet des données (réversibilité) ;
- langue, devise et référentiels de votre pays."""),
            ('Le déploiement et l’accompagnement', """- reprise des données existantes ([import de vos fichiers Excel](/guides/remplacer-excel-controle-interne)) ;
- paramétrage des échelles, des processus, des droits ;
- formation des utilisateurs, aide en ligne ;
- support : canaux, délais, langue ;
- feuille de route et fréquence des évolutions."""),
            ('La grille de notation', """| Critère | Poids |
| Couverture fonctionnelle | 35 % |
| Facilité d’utilisation (test par vos utilisateurs) | 20 % |
| Sécurité et conformité | 20 % |
| Coût total sur 3 ans | 15 % |
| Accompagnement et support | 10 % |

Faites tester chaque outil par vos futurs utilisateurs sur vos propres cas. Pour Egalyx, une démonstration sur vos processus et une organisation de démonstration sont disponibles."""),
        ],
        faq=[
            ('Que mettre dans un cahier des charges GRC ?', 'Le périmètre fonctionnel priorisé, les exigences de sécurité et de déploiement, la reprise des données, l’accompagnement attendu et une grille de notation.'),
            ('Comment comparer des logiciels GRC ?', 'Avec une grille pondérée identique pour tous et un test par vos futurs utilisateurs sur vos propres cas.'),
            ('Pourquoi exiger l’export complet des données ?', 'Pour garantir la réversibilité : pouvoir récupérer toutes vos données si vous changez d’outil.'),
        ],
        retenir='Priorisez les modules, écrivez les exigences de sécurité et de réversibilité, demandez la reprise de l’existant et notez chaque offre avec la même grille.',
        liens=['logiciel-grc-on-premise-ou-saas', 'remplacer-excel-controle-interne', 'logiciel-grc-banque-microfinance'],
        page_produit=('Voir les tarifs d’Egalyx', '/tarifs'),
    ),
]
