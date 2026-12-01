"""Guides — lot 12 : contrôle interne (fin) et audit interne, la méthode (10 articles)."""

ARTICLES = [
    dict(
        slug='plan-de-remediation-deficiences',
        theme='controle-interne',
        titre='Plan de remédiation des déficiences de contrôle',
        h1='Corriger les déficiences de contrôle : bâtir un plan de remédiation crédible',
        description='Construire et suivre un plan de remédiation après une déficience de contrôle : analyse de cause, actions, responsables, échéances, preuve et test de clôture.',
        intro='Constater qu’un contrôle ne fonctionne pas n’est que la moitié du travail. La remédiation — corriger la cause, prouver que le contrôle fonctionne à nouveau — est ce qui réduit réellement le risque. C’est aussi ce que regardent le comité d’audit et le régulateur.',
        sections=[
            ('Partir de la cause, pas du symptôme', """Une déficience a souvent une cause plus large que l’anomalie relevée : formation absente, outil inadapté, charge de travail, procédure ambiguë. Avant d’écrire l’action, faites l’[analyse de cause racine](/guides/cause-racine-analyse-5-pourquoi). Sinon, vous corrigez l’échantillon testé et le problème réapparaît au test suivant."""),
            ('Les composantes d’une bonne action', """| Élément | Exigence |
| Description | Précise et vérifiable (« paramétrer le blocage », pas « renforcer le contrôle ») |
| Responsable | Une personne nommée, avec l’autorité pour agir |
| Échéance | Réaliste, avec jalons pour les actions longues |
| Livrable | La preuve attendue à la clôture |
| Mesure transitoire | Ce qui couvre le risque en attendant |"""),
            ('Prouver la remédiation', """Une action « réalisée » n’est pas une déficience corrigée. La clôture demande :

1. la **preuve** de la mise en œuvre (procédure publiée, paramétrage, formation tenue) ;
2. une **période de fonctionnement** suffisante (par exemple deux mois pour un contrôle mensuel) ;
3. un **test** par une fonction indépendante, sur un échantillon de la nouvelle période.

Les principes du [classement des déficiences](/guides/deficience-controle-interne-classement) déterminent le niveau de validation requis."""),
            ('Suivre et rendre compte', """Le plan de remédiation se suit dans le même registre que les [recommandations](/guides/suivi-des-recommandations-audit) : statut, avancement, retards, reports justifiés. Les déficiences significatives et leurs mesures transitoires sont présentées à chaque comité d’audit jusqu’à leur clôture effective."""),
        ],
        faq=[
            ('Qu’est-ce qu’un plan de remédiation ?', 'L’ensemble des actions décidées pour corriger une déficience de contrôle, avec responsables, échéances, preuves et test de clôture.'),
            ('Quand peut-on clôturer une déficience ?', 'Quand l’action est réalisée, que le contrôle a fonctionné pendant une période suffisante et qu’un test indépendant l’a confirmé.'),
            ('Que faire en attendant la correction ?', 'Mettre en place une mesure transitoire, souvent un contrôle compensatoire, pour couvrir le risque.'),
        ],
        retenir='Corrigez la cause, nommez un responsable, prévoyez une mesure transitoire et ne clôturez qu’après un test indépendant sur une période de fonctionnement suffisante.',
        liens=['deficience-controle-interne-classement', 'cause-racine-analyse-5-pourquoi', 'modele-plan-d-action-correctif'],
        page_produit=('Logiciel de gestion des plans d’action', '/guides/logiciel-gestion-plans-d-action'),
    ),
    dict(
        slug='controle-interne-information-financiere-icfr',
        theme='controle-interne',
        titre='Contrôle interne de l’information financière',
        h1='Contrôle interne de l’information comptable et financière : méthode',
        description='Sécuriser l’information financière : assertions, comptes significatifs, contrôles de clôture, contrôles informatiques et documentation pour l’auditeur légal.',
        intro='Des comptes faux coûtent cher : décisions erronées, redressements, perte de confiance des banques et des actionnaires. Le contrôle interne de l’information financière vise à ce que chaque chiffre publié soit exact, complet et rattaché à la bonne période.',
        sections=[
            ('Partir des comptes significatifs', """On identifie les comptes et les informations dont une erreur changerait la lecture des états financiers : chiffre d’affaires, créances, stocks, trésorerie, provisions, dettes fiscales. Pour chacun, on repère les **processus** qui les alimentent (ventes, achats, paie, clôture) et les **assertions** en jeu."""),
            ('Les assertions à couvrir', """| Assertion | Question |
| Existence / réalité | L’opération ou l’actif existe-t-il ? |
| Exhaustivité | Tout est-il enregistré ? |
| Exactitude / évaluation | Les montants sont-ils justes ? |
| Séparation des exercices | La bonne période est-elle retenue ? |
| Droits et obligations | L’entité possède-t-elle l’actif, doit-elle la dette ? |
| Présentation | L’information est-elle bien classée et décrite ? |"""),
            ('Les contrôles de clôture', """La clôture concentre les risques : estimations, écritures manuelles, cut-off. Les contrôles typiques sont la revue analytique des variations, la justification de chaque compte de bilan, la revue des [écritures manuelles](/guides/controle-des-ecritures-manuelles-comptables) et un calendrier de clôture suivi. La [checklist de clôture](/guides/checklist-cloture-comptable) les rassemble."""),
            ('Le socle informatique', """Les montants comptables sortent en grande partie des systèmes. Sans [contrôles généraux informatiques](/guides/itgc-controles-generaux-informatiques) fiables (accès, changements, exploitation), les contrôles automatiques et les états utilisés pour la revue ne peuvent pas être considérés comme fiables."""),
            ('Documenter pour les commissaires aux comptes', """Une matrice des comptes significatifs, des processus, des risques et des contrôles clés, accompagnée des preuves de tests, permet au commissaire aux comptes de s’appuyer sur votre dispositif et de réduire ses propres travaux."""),
        ],
        faq=[
            ('Qu’est-ce que l’ICFR ?', 'Internal Control over Financial Reporting : le contrôle interne relatif à l’élaboration et au traitement de l’information comptable et financière.'),
            ('Quelles sont les assertions comptables ?', 'Existence, exhaustivité, exactitude et évaluation, séparation des exercices, droits et obligations, présentation.'),
            ('Le commissaire aux comptes peut-il s’appuyer sur nos contrôles ?', 'Oui, s’ils sont documentés, testés et jugés efficaces ; cela peut réduire l’étendue de ses travaux.'),
        ],
        retenir='Identifiez les comptes significatifs, couvrez leurs assertions par des contrôles clés, sécurisez la clôture et l’informatique, et documentez le tout.',
        liens=['checklist-cloture-comptable', 'controle-des-ecritures-manuelles-comptables', 'itgc-controles-generaux-informatiques'],
        page_produit=('Logiciel d’analyse de données pour l’audit', '/guides/logiciel-analyse-de-donnees-audit'),
    ),
    dict(
        slug='normes-mondiales-audit-interne-2024',
        theme='audit-interne',
        titre='Normes internationales d’audit interne 2024 : l’essentiel',
        h1='Les Normes internationales d’audit interne (IIA, 2024) : ce qui change',
        description='Les Global Internal Audit Standards de l’IIA : entrée en vigueur en 2025, 5 domaines, 15 principes, nouveautés sur la gouvernance, la stratégie et la qualité.',
        intro='L’IIA a publié en janvier 2024 de nouvelles normes, les Global Internal Audit Standards, entrées en vigueur le 9 janvier 2025. Elles remplacent l’ancien cadre (IPPF 2017) et renforcent les attentes envers la direction de l’audit et le conseil.',
        sections=[
            ('Une structure en 5 domaines et 15 principes', """| Domaine | Principes |
| I. Raison d’être de l’audit interne | Énoncé de la mission |
| II. Éthique et professionnalisme | 1 Intégrité, 2 Objectivité, 3 Compétence, 4 Conscience professionnelle, 5 Confidentialité |
| III. Gouvernance de la fonction | 6 Autorisée par le conseil, 7 Positionnée de manière indépendante, 8 Supervisée par le conseil |
| IV. Gestion de la fonction | 9 Planifier stratégiquement, 10 Gérer les ressources, 11 Communiquer efficacement, 12 Améliorer la qualité |
| V. Réalisation des missions | 13 Planifier la mission, 14 Conduire la mission, 15 Communiquer les résultats et suivre les plans d’action |"""),
            ('Les nouveautés marquantes', """- Un domaine entier consacré à la **gouvernance** : le conseil a des responsabilités explicites (approuver la charte, garantir l’indépendance, superviser la qualité).
- Une **stratégie** de l’audit interne à formaliser, alignée sur celle de l’organisation.
- Des exigences renforcées sur le **programme d’assurance et d’amélioration de la qualité**, avec une évaluation externe au moins tous les cinq ans.
- Des **exigences thématiques** (topical requirements) qui précisent les attentes sur certains sujets, comme la cybersécurité."""),
            ('Ce qu’une fonction d’audit doit revoir', """1. Mettre à jour la [charte d’audit interne](/guides/charte-audit-interne-modele) et la faire approuver.
2. Formaliser la stratégie et l’[univers d’audit](/guides/univers-d-audit-construire).
3. Revoir la méthode de mission : planification, documentation, communication des résultats.
4. Mettre à niveau le [programme qualité](/guides/programme-assurance-qualite-audit-interne).
5. Faire une autoévaluation de conformité aux 15 principes."""),
        ],
        faq=[
            ('Quand les nouvelles normes IIA sont-elles entrées en vigueur ?', 'Le 9 janvier 2025, un an après leur publication en janvier 2024.'),
            ('Combien de principes comptent les normes de 2024 ?', '15 principes, répartis en 5 domaines.'),
            ('Les normes s’appliquent-elles aux petites fonctions d’audit ?', 'Oui ; elles prévoient de la proportionnalité, mais les principes restent les mêmes, y compris pour un auditeur unique.'),
        ],
        retenir='Les normes 2024 s’organisent en 5 domaines et 15 principes, renforcent le rôle du conseil, la stratégie et la qualité : mettez à jour charte, méthode et programme qualité.',
        liens=['charte-audit-interne-modele', 'programme-assurance-qualite-audit-interne', 'evaluation-externe-qualite-audit-interne'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='univers-d-audit-construire',
        theme='audit-interne',
        titre='Construire l’univers d’audit',
        h1='Univers d’audit : recenser tout ce qui peut être audité',
        description='Construire l’univers d’audit : choix des entités auditables, notation des risques, cycle de couverture, lien avec la cartographie et le plan d’audit pluriannuel.',
        intro='Avant de décider quoi auditer cette année, il faut savoir tout ce qui pourrait l’être. L’univers d’audit est cette liste structurée des entités auditables, notées selon leur risque : c’est le point de départ du plan d’audit fondé sur les risques.',
        sections=[
            ('Choisir le découpage', """Les entités auditables peuvent être des processus (achats, paie), des entités (filiales, agences), des systèmes (ERP, applications de paiement), des projets ou des thèmes transverses (cybersécurité, LCB-FT). Le plus courant est un **découpage mixte** : processus pour le siège, entités pour le réseau. L’important est de couvrir toute l’organisation sans chevauchements."""),
            ('Noter chaque entité', """| Critère | Exemple de mesure |
| Importance financière | Volume d’opérations, actifs, chiffre d’affaires |
| Risques de la cartographie | Nombre et niveau des risques rattachés |
| Changements récents | Nouveau système, nouvelle équipe, réorganisation |
| Historique | Résultat du dernier audit, incidents |
| Exigence réglementaire | Contrôle imposé par un texte |
| Ancienneté du dernier audit | Années depuis la dernière mission |

La note combinée classe les entités en priorité forte, moyenne ou faible."""),
            ('Fixer un cycle de couverture', """Un cycle courant est : priorité forte tous les ans ou tous les deux ans, moyenne tous les trois ans, faible tous les quatre à cinq ans. Le cycle alimente directement le [plan d’audit](/guides/plan-audit-fonde-sur-les-risques) et le [modèle de plan annuel](/guides/modele-plan-d-audit-annuel)."""),
            ('Tenir l’univers à jour', """L’univers évolue avec l’organisation : nouvelle filiale, nouveau produit, cession. Revoyez-le chaque année lors de la préparation du plan, et ponctuellement lors d’un changement majeur. Le relier à la [cartographie des risques](/guides/cartographie-des-risques-methode) évite les décalages entre ce que l’audit regarde et ce que la direction juge risqué."""),
        ],
        faq=[
            ('Qu’est-ce qu’un univers d’audit ?', 'La liste structurée de toutes les entités auditables de l’organisation, notées selon leur niveau de risque.'),
            ('Quelle différence avec le plan d’audit ?', 'L’univers recense tout ce qui peut être audité ; le plan sélectionne, pour une période, les missions qui seront effectivement réalisées.'),
            ('Combien d’entités dans un univers d’audit ?', 'Cela dépend de la taille : de quelques dizaines dans une PME à plusieurs centaines dans un groupe bancaire.'),
        ],
        retenir='Recensez toutes les entités auditables, notez-les selon des critères de risque explicites, fixez un cycle de couverture et mettez l’univers à jour chaque année.',
        liens=['plan-audit-fonde-sur-les-risques', 'modele-plan-d-audit-annuel', 'cartographie-des-assurances-assurance-map'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='cartographie-des-assurances-assurance-map',
        theme='audit-interne',
        titre='Cartographie des assurances (assurance map)',
        h1='Cartographie des assurances : qui donne quelle assurance sur quels risques',
        description='Construire une cartographie des assurances : risques majeurs, fournisseurs d’assurance des trois lignes et externes, niveau de couverture, trous et doublons.',
        intro='Le comité d’audit reçoit des rapports de l’audit interne, de la conformité, des risques, des commissaires aux comptes, du régulateur… sans toujours savoir si les risques majeurs sont bien couverts. La cartographie des assurances répond à cette question sur une seule page.',
        sections=[
            ('Le principe', """On croise les **risques majeurs** (en lignes) avec les **fournisseurs d’assurance** (en colonnes) : management, contrôle permanent, conformité, risques, audit interne, commissaires aux comptes, régulateur, certificateurs. Dans chaque case, on indique le niveau d’assurance apporté et la date des derniers travaux."""),
            ('Exemple de tableau', """| Risque majeur | 1re ligne | 2e ligne | Audit interne | Externe | Couverture |
| Fraude aux paiements | Contrôles quotidiens | Tests trimestriels | Audit 2025 | CAC annuel | Suffisante |
| Cyberattaque | Supervision SOC | Aucun | Jamais audité | Aucun | Insuffisante |
| Blanchiment | KYC à l’entrée en relation | Revue conformité | Audit 2024 | Inspection régulateur | Suffisante |"""),
            ('Ce qu’elle révèle', """- **les trous** : un risque majeur sans assurance indépendante (souvent la cybersécurité, les tiers, la continuité) ;
- **les doublons** : trois fonctions qui testent le même contrôle la même année ;
- **les sujets où l’audit peut s’appuyer** sur les travaux d’autres fonctions, à condition d’en évaluer la qualité."""),
            ('Comment s’en servir', """La cartographie des assurances alimente le [plan d’audit](/guides/plan-audit-fonde-sur-les-risques) (combler les trous), la coordination entre les [trois lignes](/guides/trois-lignes-de-maitrise-modele-iia) et le rapport annuel au comité d’audit. Mettez-la à jour chaque année, en même temps que l’[univers d’audit](/guides/univers-d-audit-construire)."""),
        ],
        faq=[
            ('Qu’est-ce qu’une cartographie des assurances ?', 'Un tableau qui montre, pour chaque risque majeur, quelles fonctions internes et externes donnent une assurance, à quel niveau et à quelle date.'),
            ('Qui la construit ?', 'Souvent l’audit interne, en lien avec les fonctions risques et conformité, pour le comité d’audit.'),
            ('À quoi sert-elle ?', 'À repérer les risques insuffisamment couverts, éviter les doublons et coordonner les travaux des différentes fonctions.'),
        ],
        retenir='Croisez risques majeurs et fournisseurs d’assurance sur une page : comblez les trous, supprimez les doublons et présentez le résultat au comité d’audit.',
        liens=['trois-lignes-de-maitrise-modele-iia', 'plan-audit-fonde-sur-les-risques', 'comite-d-audit-role-missions'],
        page_produit=('Logiciel de rapport au comité d’audit', '/guides/logiciel-rapport-comite-d-audit'),
    ),
    dict(
        slug='preparation-mission-audit-prise-de-connaissance',
        theme='audit-interne',
        titre='Préparer une mission d’audit : la prise de connaissance',
        h1='Prise de connaissance : bien préparer une mission d’audit interne',
        description='La phase de préparation d’une mission d’audit : collecte documentaire, entretiens, analyse des risques, objectifs, périmètre et programme de travail.',
        intro='Une mission bien préparée se gagne avant le terrain. La prise de connaissance permet de comprendre l’activité, d’identifier les risques et de cibler les tests : elle évite de passer trois semaines sur des sujets sans enjeu.',
        sections=[
            ('Collecter l’information', """- organigramme, effectifs, délégations ;
- procédures, logigrammes, matrices de contrôles ;
- cartographie des risques et KRI du périmètre ;
- incidents, réclamations, signalements récents ;
- rapports d’audit et de contrôle antérieurs, recommandations en cours ;
- principales données chiffrées (volumes, montants, évolutions).

Envoyez la demande avec la [lettre de mission](/guides/lettre-de-mission-audit-interne), en laissant un délai raisonnable."""),
            ('Rencontrer les acteurs clés', """Quelques entretiens d’ouverture (responsable du périmètre, opérationnels clés, contrôle permanent) permettent de comprendre le fonctionnement réel et les préoccupations. Voir nos [techniques d’entretien](/guides/entretien-audit-techniques)."""),
            ('Analyser les risques du périmètre', """Construisez un tableau des risques : pour chacun, le contrôle attendu, l’information disponible sur son fonctionnement et le niveau de préoccupation. C’est ce tableau qui justifie les objectifs retenus et les tests prévus."""),
            ('Arrêter objectifs, périmètre et programme', """| Élément | Exemple |
| Objectif | S’assurer que les paiements fournisseurs sont autorisés et exacts |
| Périmètre | Siège et deux filiales, janvier à septembre |
| Exclusions | Achats de projets, audités en 2025 |
| Tests | Échantillon de 40 paiements, revue des créations de fournisseurs |

Le [programme de travail](/guides/modele-programme-de-travail-audit) détaille chaque test, la population, l’échantillon et la preuve attendue."""),
        ],
        faq=[
            ('Combien de temps consacrer à la préparation ?', 'Souvent 15 à 25 % de la durée totale de la mission.'),
            ('Que contient le dossier de prise de connaissance ?', 'La documentation collectée, les comptes rendus d’entretien, l’analyse des risques et la justification des objectifs et du périmètre.'),
            ('La préparation se termine-t-elle par une réunion ?', 'Oui, généralement par la réunion d’ouverture, où objectifs, périmètre et calendrier sont présentés aux audités.'),
        ],
        retenir='Collectez, rencontrez, analysez les risques, puis arrêtez des objectifs et un programme de travail ciblés sur ce qui compte vraiment.',
        liens=['lettre-de-mission-audit-interne', 'modele-programme-de-travail-audit', 'reunion-d-ouverture-audit'],
        page_produit=('Logiciel de papiers de travail d’audit', '/guides/logiciel-papiers-de-travail-audit'),
    ),
    dict(
        slug='reunion-d-ouverture-audit',
        theme='audit-interne',
        titre='Réussir la réunion d’ouverture d’un audit',
        h1='Réunion d’ouverture d’audit : ordre du jour et bonnes pratiques',
        description='Préparer et animer la réunion d’ouverture d’une mission d’audit interne : participants, ordre du jour type, messages clés et suites à donner.',
        intro='La réunion d’ouverture donne le ton de toute la mission. Bien menée, elle rassure les audités, clarifie les attentes et accélère l’accès à l’information. Mal préparée, elle installe la méfiance pour plusieurs semaines.',
        sections=[
            ('Qui inviter', """Le responsable du périmètre audité, ses principaux collaborateurs, l’équipe d’audit (chef de mission et auditeurs) et, selon les cas, le directeur de l’audit. Le contrôle permanent du périmètre peut être associé."""),
            ('Ordre du jour type', """1. Présentation de l’équipe et des interlocuteurs.
2. Rappel du cadre : [charte d’audit](/guides/charte-audit-interne-modele), droits d’accès, confidentialité.
3. Objectifs, périmètre et exclusions de la mission.
4. Démarche : entretiens, tests, visites, échantillons.
5. Calendrier, points d’étape et date prévisionnelle du rapport.
6. Documents attendus et personnes ressources.
7. Questions et préoccupations des audités."""),
            ('Les messages qui comptent', """- l’audit évalue un **dispositif**, pas des personnes ;
- les constats seront **partagés au fil de l’eau**, sans surprise au rapport ;
- les audités pourront **répondre** et proposer leurs actions ;
- toute difficulté ou tout risque connu peut être signalé dès maintenant."""),
            ('Après la réunion', """Envoyez un compte rendu court avec la liste des documents demandés, les échéances et les interlocuteurs. Tracez-le dans le dossier de mission ; il servira de référence en cas de retard dans l’accès à l’information."""),
        ],
        faq=[
            ('La réunion d’ouverture est-elle obligatoire ?', 'Elle est fortement recommandée par les bonnes pratiques : elle cadre la mission et facilite la collaboration.'),
            ('Combien de temps doit-elle durer ?', 'Généralement 45 minutes à une heure et demie.'),
            ('Que faire si l’audité conteste le périmètre ?', 'Écouter ses arguments, les noter et, si besoin, faire arbitrer par le directeur de l’audit ; le périmètre final est confirmé par écrit.'),
        ],
        retenir='Présentez cadre, objectifs, démarche et calendrier, rassurez sur la transparence du processus, puis confirmez par écrit les documents et échéances.',
        liens=['lettre-de-mission-audit-interne', 'reunion-de-cloture-audit', 'preparation-mission-audit-prise-de-connaissance'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='reunion-de-cloture-audit',
        theme='audit-interne',
        titre='Réunion de clôture d’audit : présenter les constats',
        h1='Réunion de clôture d’audit : présenter les constats et obtenir l’adhésion',
        description='Préparer la réunion de clôture d’une mission d’audit : support, présentation des constats, gestion des désaccords, plans d’action et suite du rapport.',
        intro='La réunion de clôture transforme les constats en engagements. C’est le moment de valider les faits, de discuter des risques et d’obtenir des plans d’action réalistes avant l’émission du rapport.',
        sections=[
            ('Préparer le support', """- un rappel des objectifs et du périmètre ;
- l’opinion globale ou la [notation de la mission](/guides/opinion-audit-notation-mission) ;
- les constats classés par importance, chacun avec fait, risque et recommandation ;
- les points forts observés (ils comptent pour l’adhésion) ;
- la suite : calendrier du rapport provisoire et des réponses."""),
            ('Présenter les constats', """Commencez par les constats majeurs, présentés de façon factuelle : ce qui a été observé, le critère attendu, la cause et la conséquence. La méthode de [rédaction des constats](/guides/rediger-un-constat-d-audit) s’applique aussi à l’oral. Évitez les jugements de personnes ; parlez de contrôles et de processus."""),
            ('Gérer les désaccords', """| Situation | Réponse |
| Contestation des faits | Vérifier les preuves, corriger si l’audit s’est trompé |
| Accord sur les faits, désaccord sur le risque | Noter la position de l’audité dans le rapport |
| Refus d’agir | Acceptation formelle du risque par le niveau habilité |"""),
            ('Obtenir des plans d’action', """Pour chaque recommandation, notez en séance l’action envisagée, le responsable et l’échéance. Ces engagements alimentent le [suivi des recommandations](/guides/suivi-des-recommandations-audit) et la réponse écrite au rapport provisoire."""),
        ],
        faq=[
            ('Les constats doivent-ils être connus avant la réunion de clôture ?', 'Oui : ils sont normalement partagés au fil de la mission ; la clôture ne doit pas créer de surprise.'),
            ('Que faire si l’audité refuse une recommandation ?', 'Documenter sa position et, si le risque reste significatif, le faire accepter formellement par le niveau de direction habilité.'),
            ('Qui participe à la réunion de clôture ?', 'Le responsable du périmètre et ses collaborateurs concernés, l’équipe d’audit et souvent le directeur de l’audit.'),
        ],
        retenir='Présentez les constats de façon factuelle et hiérarchisée, traitez les désaccords avec les preuves et repartez avec des plans d’action datés et attribués.',
        liens=['rediger-un-constat-d-audit', 'opinion-audit-notation-mission', 'modele-rapport-d-audit-interne'],
        page_produit=('Logiciel de suivi des recommandations', '/guides/logiciel-suivi-des-recommandations'),
    ),
    dict(
        slug='cause-racine-analyse-5-pourquoi',
        theme='audit-interne',
        titre='Analyse des causes racines : méthode des 5 pourquoi',
        h1='Analyse des causes racines en audit : 5 pourquoi et diagramme d’Ishikawa',
        description='Trouver la cause racine d’un constat d’audit ou d’un incident : méthode des 5 pourquoi, diagramme d’Ishikawa (5M), exemples et pièges.',
        intro='Une recommandation qui traite le symptôme fait revenir le problème. L’analyse des causes racines remonte jusqu’à ce qui a rendu l’anomalie possible, pour proposer une action qui l’empêche durablement. Les normes d’audit interne de 2024 l’encouragent explicitement.',
        sections=[
            ('La méthode des 5 pourquoi', """On pose successivement la question « pourquoi ? » à partir du constat :

1. Des factures ont été payées deux fois. **Pourquoi ?** Elles ont été saisies deux fois.
2. **Pourquoi ?** Le fournisseur a envoyé un duplicata, saisi comme une nouvelle facture.
3. **Pourquoi ?** Le logiciel n’a pas bloqué le doublon.
4. **Pourquoi ?** Le contrôle des doublons n’a pas été paramétré lors de la migration.
5. **Pourquoi ?** La recette de la migration ne couvrait pas les contrôles.

La cause racine est un défaut de gestion des changements, pas une erreur de saisie."""),
            ('Le diagramme d’Ishikawa', """Pour les problèmes à causes multiples, on classe les causes possibles en familles (méthode des 5M) :

| Famille | Exemples de causes |
| Méthodes | Procédure absente, ambiguë, non à jour |
| Main-d’œuvre | Formation, effectifs, rotation, charge |
| Matériel / systèmes | Paramétrage, absence de blocage, panne |
| Milieu | Pression commerciale, éloignement, culture |
| Matière / données | Données de base erronées, référentiels incomplets |"""),
            ('Bien conduire l’analyse', """- travailler avec les opérationnels, pas seuls depuis le bureau ;
- s’appuyer sur des faits (journaux, documents, chronologie) ;
- s’arrêter à une cause sur laquelle l’organisation peut agir ;
- vérifier si la même cause explique d’autres constats ou [incidents](/guides/base-incidents-pertes-operationnelles)."""),
            ('De la cause à la recommandation', """Une bonne recommandation vise la cause racine : dans l’exemple, « intégrer les contrôles applicatifs dans la recette de toute migration » plutôt que « vérifier les doublons ». Elle s’accompagne d’une correction immédiate du symptôme. Voir notre guide sur la [rédaction des constats](/guides/rediger-un-constat-d-audit)."""),
        ],
        faq=[
            ('Faut-il toujours poser cinq fois « pourquoi » ?', 'Non : cinq est un repère ; on s’arrête quand on atteint une cause sur laquelle l’organisation peut agir durablement.'),
            ('Quelle différence entre cause et conséquence ?', 'La cause explique pourquoi l’anomalie s’est produite ; la conséquence décrit l’impact réel ou potentiel pour l’organisation.'),
            ('Qui doit faire l’analyse de cause racine ?', 'L’auditeur avec les opérationnels concernés ; pour un incident, le propriétaire du processus avec la fonction risques.'),
        ],
        retenir='Remontez par des « pourquoi » successifs jusqu’à une cause actionnable, appuyez-vous sur des faits et formulez la recommandation sur cette cause.',
        liens=['rediger-un-constat-d-audit', 'plan-de-remediation-deficiences', 'base-incidents-pertes-operationnelles'],
        page_produit=('Logiciel de papiers de travail d’audit', '/guides/logiciel-papiers-de-travail-audit'),
    ),
    dict(
        slug='opinion-audit-notation-mission',
        theme='audit-interne',
        titre='Opinion et notation d’une mission d’audit',
        h1='Noter une mission d’audit : échelle d’opinion et critères',
        description='Donner une opinion globale à une mission d’audit : échelles courantes (satisfaisant à insatisfaisant), critères, lien avec la gravité des constats.',
        intro='Le lecteur pressé d’un rapport d’audit veut une réponse simple : le dispositif est-il maîtrisé ? L’opinion globale — ou notation — de la mission donne cette réponse, à condition de reposer sur des critères stables et connus.',
        sections=[
            ('Une échelle courante à quatre niveaux', """| Opinion | Signification |
| Satisfaisant | Risques maîtrisés ; constats mineurs seulement |
| Globalement satisfaisant | Quelques faiblesses modérées, sans risque majeur |
| À améliorer | Faiblesses significatives à corriger rapidement |
| Insatisfaisant | Déficiences majeures : risques non maîtrisés |"""),
            ('Relier l’opinion aux constats', """Pour que la notation soit cohérente d’une mission à l’autre, fixez des règles :

- un constat **critique** entraîne au mieux « insatisfaisant » ;
- deux constats **majeurs** ou plus entraînent au mieux « à améliorer » ;
- l’auditeur peut ajuster d’un niveau avec une justification écrite.

Le classement des constats suit l’échelle de [classement des déficiences](/guides/deficience-controle-interne-classement)."""),
            ('Communiquer l’opinion', """L’opinion figure en tête du [rapport d’audit](/guides/modele-rapport-d-audit-interne), dans la synthèse, avec deux ou trois phrases d’explication. Elle est présentée en [réunion de clôture](/guides/reunion-de-cloture-audit) : une note défavorable ne doit jamais être découverte à la lecture du rapport."""),
            ('Exploiter les notations', """Les notations alimentent l’[univers d’audit](/guides/univers-d-audit-construire) (une entité « insatisfaisante » est revue plus tôt), le rapport annuel au comité d’audit et les indicateurs de la fonction. Comparées d’une année sur l’autre, elles montrent la progression du dispositif."""),
        ],
        faq=[
            ('Une mission d’audit doit-elle avoir une note ?', 'Ce n’est pas obligatoire, mais c’est une pratique très répandue qui facilite la lecture du rapport et le suivi dans le temps.'),
            ('Combien de niveaux prévoir ?', 'Trois à cinq ; quatre niveaux évitent une position médiane trop confortable.'),
            ('L’audité peut-il contester la note ?', 'Il peut faire valoir ses arguments ; la note reste de la responsabilité de l’audit interne, qui peut mentionner le désaccord.'),
        ],
        retenir='Utilisez une échelle courte, reliez-la à la gravité des constats par des règles écrites et présentez-la avant le rapport.',
        liens=['deficience-controle-interne-classement', 'modele-rapport-d-audit-interne', 'reunion-de-cloture-audit'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
]
