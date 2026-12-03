"""Guides — lot 25 : logiciels de contrôle interne, variantes de recherche (10 articles).

Ne décrire que des fonctions qui existent dans Egalyx (centre d'aide, catégories « controle » et « maitrise »).
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-campagne-de-controle',
        theme='logiciels',
        titre='Logiciel de campagne de contrôle',
        h1='Mener des campagnes de contrôle dans un logiciel : échantillon, anomalies, validation',
        description='Organiser des campagnes de contrôle dans un logiciel : échantillon, saisie des résultats, motifs d’anomalie, soumission, validation et non-conformités.',
        intro='Une campagne de contrôle teste un contrôle sur un échantillon de dossiers : conformes, anomalies, motifs. Gérée par tableur et courriel, elle laisse peu de traces et sa validation est floue. Un logiciel impose un circuit clair et conserve les preuves.',
        sections=[
            ('Le circuit d’une campagne', """1. Création : contrôle testé, période, contrôleur, validateur.
2. Exécution : volumes contrôlés, conformes, anomalies avec motif et criticité.
3. Soumission par le contrôleur.
4. **Une seule décision** du validateur.
5. Non-conformités créées à la validation, puis plans d’action."""),
            ('Avec Egalyx', """Menu **Campagnes de contrôle** → **Nouvelle campagne**, ou depuis une planification de contrôle de niveau 2 (la campagne en reprend le contrôleur et le validateur). L’opérateur démarre la campagne et saisit les volumes ; chaque anomalie a un motif et une criticité. Après soumission et validation, les **non-conformités** sont créées. Un **tableau de bord des campagnes** suit l’avancement et les résultats."""),
            ('Bien dimensionner', """| Fréquence du contrôle | Échantillon indicatif |
| Quotidien | 25 |
| Hebdomadaire | 10 |
| Mensuel | 3 |
| Trimestriel | 2 |
| Annuel | 1 |

Voir [taille d’échantillon](/guides/taille-echantillon-test-controle)."""),
            ('Aller plus loin', """Voir [contrôle permanent de niveau 2](/guides/logiciel-controle-permanent-niveau-2) et [tester l’efficacité d’un contrôle clé](/guides/tester-efficacite-controle-cle)."""),
        ],
        faq=[
            ('Le contrôleur peut-il valider sa propre campagne ?', 'Non : la validation revient à un validateur distinct.'),
            ('Quand les non-conformités sont-elles créées ?', 'À la validation de la campagne.'),
            ('Peut-on suivre toutes les campagnes ?', 'Oui, un tableau de bord présente avancement et résultats.'),
        ],
        retenir='Une campagne de contrôle logicielle fixe contrôleur et validateur, trace chaque anomalie et crée les non-conformités à la validation.',
        liens=['logiciel-controle-permanent-niveau-2', 'tester-efficacite-controle-cle', 'logiciel-gestion-non-conformites'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-matrice-risques-controles',
        theme='logiciels',
        titre='Logiciel de matrice risques-contrôles (RCM)',
        h1='Matrice risques-contrôles dans un logiciel : relier chaque risque à ses contrôles',
        description='Tenir la matrice risques-contrôles (RCM) dans un logiciel : risques, dispositifs de maîtrise, type, fréquence, responsable, efficacité, couverture, tests.',
        intro='La matrice risques-contrôles est au cœur du contrôle interne : pour chaque risque, quels contrôles le couvrent, qui les exécute et avec quelle efficacité. Dans un tableur, elle se déconnecte vite de la cartographie et des tests. Dans un logiciel, c’est une seule base.',
        sections=[
            ('Les colonnes de la matrice', """| Colonne | Exemple |
| Risque | Paiement à un fournisseur fictif |
| Contrôle | Validation des créations de fournisseurs |
| Type | Préventif, manuel |
| Fréquence | À chaque création |
| Responsable | Responsable comptabilité fournisseurs |
| Preuve | Formulaire signé |
| Efficacité | 4 sur 5 |"""),
            ('Avec Egalyx', """Depuis la fiche d’un risque : **Ajouter un dispositif** de maîtrise (DMR). Type préventif, détectif, correctif ou de pilotage, manuel ou automatique ; fréquence, responsable, preuve attendue ; **efficacité** et **couverture** de 1 à 5, qui déterminent le niveau de maîtrise et donc le **score net**. Un incident rattaché au dispositif fait automatiquement baisser son efficacité selon sa gravité. Les dispositifs se rattachent aussi aux **étapes des processus** et se comparent entre eux."""),
            ('Faire vivre la matrice', """- tester les contrôles clés (campagnes) ;
- mettre à jour l’efficacité après chaque test ou incident ;
- signaler les risques sans contrôle (Egalyx suggère des dispositifs pour les risques modérés ou plus sans maîtrise) ;
- exporter la matrice pour l’auditeur externe."""),
            ('Aller plus loin', """Voir le [modèle de matrice risques-contrôles](/guides/modele-matrice-risques-controles) et [dispositifs de maîtrise](/guides/logiciel-dispositifs-de-maitrise-dmr)."""),
        ],
        faq=[
            ('Qu’est-ce qu’une RCM ?', 'Risk and Control Matrix : la matrice qui relie chaque risque aux contrôles qui le couvrent.'),
            ('L’efficacité d’un contrôle change-t-elle ?', 'Oui : elle se met à jour après les tests et baisse automatiquement quand un incident est rattaché au dispositif.'),
            ('Peut-on repérer les risques sans contrôle ?', 'Oui, Egalyx suggère des dispositifs pour les risques modérés ou plus qui n’en ont pas.'),
        ],
        retenir='Une matrice risques-contrôles logicielle relie chaque risque à ses dispositifs, ajuste le score net selon leur efficacité et signale les risques non couverts.',
        liens=['modele-matrice-risques-controles', 'logiciel-dispositifs-de-maitrise-dmr', 'logiciel-controle-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-logigramme-processus',
        theme='logiciels',
        titre='Logiciel de logigramme de processus',
        h1='Dessiner ses logigrammes de processus dans un logiciel de contrôle interne',
        description='Logiciel de logigramme pour le contrôle interne : couloirs par acteur, étapes, contrôles rattachés, risques, vérification, validation et versions.',
        intro='Un logigramme dessiné dans un outil de dessin est joli mais muet : il ne sait pas quels contrôles s’appliquent à quelle étape, ni quels risques en découlent. Dessiné dans le logiciel de contrôle interne, il devient le support des tests et des audits.',
        sections=[
            ('Ce que doit offrir l’outil', """- couloirs par acteur ou par direction ;
- étapes, décisions, documents ;
- contrôles rattachés à chaque étape ;
- risques du processus ;
- circuit de vérification et de validation ;
- versions successives."""),
            ('Avec Egalyx', """Le module **Logigrammes** dessine les processus avec **couloirs**, vérification, validation et **versions**. Les **contrôles** se rattachent au processus et à ses étapes ; la **cartographie des processus** et la vue transversale des processus métier relient l’ensemble. Chaque processus peut devenir une entité de l’**univers d’audit** en un clic."""),
            ('Le bénéfice pour l’audit', """| Usage | Gain |
| Prise de connaissance | Processus déjà décrit |
| Programme de travail | Contrôles et risques connus |
| Constats | Étape précise concernée |"""),
            ('Aller plus loin', """Voir [cartographie des processus](/guides/logiciel-cartographie-des-processus) et [rédiger un manuel de procédures](/guides/manuel-de-procedures-rediger)."""),
        ],
        faq=[
            ('Pourquoi dessiner les processus dans l’outil GRC ?', 'Pour relier étapes, contrôles et risques, et réutiliser ces informations en contrôle et en audit.'),
            ('Les logigrammes sont-ils versionnés ?', 'Oui, avec un circuit de vérification et de validation.'),
            ('Peut-on archiver un logigramme ?', 'Oui, les logigrammes se gèrent aussi en archives.'),
        ],
        retenir='Un logigramme dessiné dans le logiciel de contrôle interne relie étapes, contrôles et risques, se valide et se versionne, et sert directement à l’audit.',
        liens=['logiciel-cartographie-des-processus', 'manuel-de-procedures-rediger', 'logiciel-matrice-risques-controles'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-gestion-non-conformites',
        theme='logiciels',
        titre='Logiciel de gestion des non-conformités',
        h1='Gérer les non-conformités du contrôle interne : du constat à la correction',
        description='Logiciel de gestion des non-conformités : création à la validation des contrôles, criticité, traitement, plans d’action, recommandations et suivi jusqu’à la clôture.',
        intro='Une anomalie relevée lors d’un contrôle ne sert à rien si personne ne la corrige. La gestion des non-conformités relie le contrôle à l’action : qui corrige, pour quand, et comment on vérifie.',
        sections=[
            ('Le cycle d’une non-conformité', """1. Détection lors d’un contrôle.
2. Création à la validation, avec criticité.
3. Analyse de la cause.
4. Action corrective ou recommandation.
5. Vérification et clôture."""),
            ('Avec Egalyx', """Dans le contrôle interne de niveau 2 et les campagnes de contrôle, les **non-conformités** sont créées **à la validation**. Elles se traitent jusqu’à leur correction et peuvent donner lieu à des **recommandations** et des **plans d’action**, suivis dans le registre commun. Un **journal d’audit** du contrôle de niveau 2 trace les actions."""),
            ('Indicateurs utiles', """| Indicateur | Lecture |
| Non-conformités ouvertes par criticité | Exposition |
| Délai moyen de traitement | Réactivité |
| Récidives sur un même contrôle | Cause non traitée |
| Non-conformités par direction | Charge et faiblesses |"""),
            ('Aller plus loin', """Voir [traiter une déficience](/guides/deficience-controle-interne-classement) et [plan de remédiation](/guides/plan-de-remediation-deficiences)."""),
        ],
        faq=[
            ('Qui traite une non-conformité ?', 'Le responsable du processus concerné, avec un délai fixé, sous le suivi du contrôle interne.'),
            ('Une non-conformité devient-elle un plan d’action ?', 'Oui, elle peut donner lieu à une recommandation et à un plan d’action suivis jusqu’à la clôture.'),
            ('Les actions sont-elles tracées ?', 'Oui, un journal d’audit trace les actions du contrôle de niveau 2.'),
        ],
        retenir='Créez les non-conformités à la validation, traitez la cause, transformez-les en actions suivies et mesurez délais et récidives.',
        liens=['deficience-controle-interne-classement', 'plan-de-remediation-deficiences', 'logiciel-campagne-de-controle'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-controle-interne-pme',
        theme='logiciels',
        titre='Logiciel de contrôle interne pour PME',
        h1='Contrôle interne en PME : un logiciel léger pour les contrôles qui comptent',
        description='Logiciel de contrôle interne pour PME : contrôles clés sur trésorerie, achats, ventes, paie, tests sur données, plans d’action, sans lourdeur.',
        intro='Une PME n’a pas besoin d’un référentiel de 500 contrôles. Elle a besoin de quelques contrôles clés bien exécutés sur la trésorerie, les achats, les ventes et la paie, et de savoir qu’ils sont faits.',
        sections=[
            ('Les contrôles clés d’une PME', """| Processus | Contrôle clé |
| Trésorerie | Double validation des paiements, rapprochement bancaire |
| Achats | Validation des créations et modifications de fournisseurs |
| Ventes | Rapprochement livraisons / factures |
| Paie | Rapprochement paie / fichier du personnel |
| Accès | Retrait des accès des partants |"""),
            ('Avec Egalyx', """- **Dispositifs de maîtrise** reliés aux risques, avec responsable et fréquence.
- **Campagnes de contrôle** simples, validées par une autre personne.
- **Tests sur données** (achats, paie, habilitations) à partir d’exports Excel.
- **Plans d’action** avec relances.
- **Questionnaires d’autoévaluation** pour les responsables."""),
            ('Démarrer', """Choisissez cinq à dix contrôles clés, exécutez-les chaque mois dans l’outil et revoyez les résultats en réunion de direction. Voir [contrôle interne en PME](/guides/controle-interne-pme) et [identifier un contrôle clé](/guides/controle-cle-identifier)."""),
            ('Coût', """Un abonnement adapté à quelques utilisateurs suffit souvent. Voir [prix d’un logiciel GRC](/guides/prix-logiciel-grc)."""),
        ],
        faq=[
            ('Combien de contrôles pour une PME ?', 'Dix à vingt contrôles clés bien exécutés valent mieux qu’un référentiel exhaustif non appliqué.'),
            ('Qui fait le contrôle interne dans une PME ?', 'Souvent le directeur financier ou un responsable désigné, avec validation par le dirigeant.'),
            ('Faut-il un ERP pour les tests sur données ?', 'Non, des exports Excel ou CSV suffisent.'),
        ],
        retenir='En PME, concentrez-vous sur quelques contrôles clés, exécutez-les chaque mois dans l’outil, faites-les valider et suivez les actions.',
        liens=['controle-interne-pme', 'controle-cle-identifier', 'logiciel-controle-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-controle-interne-banque',
        theme='logiciels',
        titre='Logiciel de contrôle interne pour banque',
        h1='Contrôle interne bancaire : un logiciel pour le contrôle permanent et périodique',
        description='Logiciel de contrôle interne pour banque : contrôle permanent de 2e niveau, référentiel, planification, non-conformités, audit, LCB-FT, reporting au régulateur.',
        intro='Les banques doivent organiser un contrôle permanent (premier et second niveau) et un contrôle périodique (audit interne), et en rendre compte au régulateur. Le volume de contrôles et l’exigence de traçabilité rendent un outil dédié presque indispensable.',
        sections=[
            ('Les exigences propres à la banque', """- contrôle permanent de **2e niveau** indépendant des opérations ;
- **référentiel** de points de contrôle par activité ;
- traçabilité des résultats et des validations ;
- suivi des non-conformités jusqu’à correction ;
- dispositif **LCB-FT** ;
- rapports au conseil et au régulateur."""),
            ('Avec Egalyx', """- **Contrôle interne de niveau 2** : référentiel, planification, exécution, validation (jamais par le contrôleur), non-conformités, recommandations et plans d’action ; réglages de seuils et d’échantillons ; journal d’audit.
- **Audit continu** : les anomalies des tests programmés deviennent des éléments à examiner dans la planification de niveau 2.
- **Tests crédit** (délégations, impayés non déclassés) et **LCB-FT** (KYC, dépôts fractionnés, PPE, pays à risque) dans l’analyse de données.
- **Tiers** et niveau de vigilance, **criblage** des sanctions.
- **Rapport au comité** généré."""),
            ('Le lien permanent / périodique', """| Niveau | Rôle | Dans l’outil |
| 1 | Opérationnels | Dispositifs de maîtrise |
| 2 | Contrôle permanent | Référentiel et planification N2 |
| 3 | Audit interne | Missions, recommandations |"""),
            ('Aller plus loin', """Voir [contrôle permanent et périodique en banque](/guides/controle-permanent-periodique-banque) et [logiciel GRC banque et microfinance](/guides/logiciel-grc-banque-microfinance)."""),
        ],
        faq=[
            ('Le contrôle de 2e niveau doit-il être validé ?', 'Oui, par un validateur distinct du contrôleur ; les non-conformités sont créées à la validation.'),
            ('Le logiciel couvre-t-il la LCB-FT ?', 'Oui : tiers et niveau de vigilance, criblage, tests LCB-FT sur données.'),
            ('Peut-on relier contrôle permanent et audit ?', 'Oui, les recommandations de l’audit et du niveau 2 sont suivies dans le même registre.'),
        ],
        retenir='Une banque a besoin d’un outil qui organise le contrôle de 2e niveau avec validation indépendante, le relie à l’audit et à la LCB-FT, et produit le reporting.',
        liens=['controle-permanent-periodique-banque', 'logiciel-grc-banque-microfinance', 'logiciel-controle-permanent-niveau-2'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-controle-interne-information-financiere',
        theme='logiciels',
        titre='Logiciel de contrôle interne de l’information financière',
        h1='Sécuriser l’information financière avec un logiciel de contrôle interne',
        description='Logiciel de contrôle interne de l’information financière : contrôles de clôture, tests sur le grand livre, habilitations, documentation pour l’auditeur légal.',
        intro='Le contrôle interne de l’information financière vise des comptes fiables. Il repose sur des contrôles de clôture, des contrôles informatiques et des tests sur les écritures, et doit être documenté pour les commissaires aux comptes.',
        sections=[
            ('Les contrôles à outiller', """| Domaine | Contrôle |
| Clôture | Checklist de clôture, revues analytiques |
| Écritures | Revue des écritures manuelles et tardives |
| Rapprochements | Banques, tiers, stocks |
| Accès | Habilitations au logiciel comptable |
| Séparation des tâches | Droits incompatibles |"""),
            ('Avec Egalyx', """- **Dispositifs de maîtrise** documentés et reliés aux risques de l’information financière.
- **Tests comptabilité** sur le grand livre (écritures déséquilibrées, tardives, contre-passées, comptes d’attente, montants atypiques), à partir du FEC ou d’un export SYSCOHADA.
- **Tests habilitations** (comptes de partants, génériques, droits incompatibles).
- **Campagnes** de test des contrôles clés et **non-conformités**.
- **Exports** Excel et PDF pour l’auditeur légal."""),
            ('Organiser l’année', """1. Identifier les comptes significatifs et les assertions.
2. Documenter les contrôles clés.
3. Les tester en cours d’année.
4. Corriger les déficiences avant la clôture.

Voir [contrôle interne de l’information financière](/guides/controle-interne-information-financiere-icfr) et la [checklist de clôture](/guides/checklist-cloture-comptable)."""),
            ('Aller plus loin', """Voir [détection d’anomalies comptables](/guides/logiciel-detection-anomalies-comptables)."""),
        ],
        faq=[
            ('Qu’est-ce que l’ICFR ?', 'Le contrôle interne de l’information financière (Internal Control over Financial Reporting).'),
            ('Le logiciel remplace-t-il le commissaire aux comptes ?', 'Non : il documente et teste les contrôles de l’entreprise, que l’auditeur légal peut ensuite examiner.'),
            ('Faut-il connecter le logiciel comptable ?', 'Non, un export du grand livre suffit ; une connexion permet d’automatiser.'),
        ],
        retenir='Documentez les contrôles clés de la clôture, testez écritures et habilitations sur données complètes et corrigez les déficiences avant la clôture.',
        liens=['controle-interne-information-financiere-icfr', 'checklist-cloture-comptable', 'logiciel-detection-anomalies-comptables'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-separation-des-taches',
        theme='logiciels',
        titre='Logiciel de contrôle de la séparation des tâches',
        h1='Contrôler la séparation des tâches avec un logiciel : droits incompatibles et conflits',
        description='Logiciel de séparation des tâches : matrice des droits incompatibles, tests sur les habilitations, conflits réels sur les opérations, contrôles compensatoires.',
        intro='La séparation des tâches est l’un des principes de contrôle les plus anciens, et l’un des plus souvent violés en pratique : droits accumulés au fil des remplacements, comptes partagés, petite équipe. Seule une analyse des droits et des opérations réelles permet de la vérifier.',
        sections=[
            ('Deux niveaux de vérification', """| Niveau | Question |
| Droits | Un utilisateur a-t-il des droits incompatibles ? |
| Opérations | Un utilisateur a-t-il réellement réalisé deux tâches incompatibles sur une même opération ? |

Le second est plus révélateur : un conflit de droits jamais exercé est moins grave qu’une personne qui a créé un fournisseur puis l’a payé."""),
            ('Avec Egalyx', """Les tests **habilitations** repèrent les droits incompatibles, les comptes génériques et les comptes de partants ; les tests **achats** comprennent la séparation des tâches sur les opérations. Programmés en **audit continu**, ils deviennent un contrôle permanent : chaque nouveau conflit est confié au contrôleur de 2e niveau."""),
            ('Quand la séparation est impossible', """Dans une petite équipe, des **contrôles compensatoires** s’imposent : revue a posteriori par le responsable, validation par la direction au-delà d’un seuil, rapprochements indépendants. Documentez-les comme dispositifs de maîtrise."""),
            ('Aller plus loin', """Voir la [matrice de séparation des tâches](/guides/separation-des-taches-matrice) et l’[audit des habilitations](/guides/logiciel-audit-habilitations-acces)."""),
        ],
        faq=[
            ('Comment vérifier la séparation des tâches ?', 'En analysant les droits des utilisateurs et, mieux encore, les opérations réellement réalisées par chacun.'),
            ('Que faire dans une petite équipe ?', 'Mettre en place et documenter des contrôles compensatoires.'),
            ('Peut-on automatiser ce contrôle ?', 'Oui, en programmant les tests dans l’audit continu.'),
        ],
        retenir='Vérifiez la séparation des tâches sur les droits et sur les opérations réelles, automatisez le test et documentez les contrôles compensatoires quand elle est impossible.',
        liens=['separation-des-taches-matrice', 'logiciel-audit-habilitations-acces', 'revue-des-habilitations-acces'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-referentiel-de-controles',
        theme='logiciels',
        titre='Logiciel de référentiel de contrôles',
        h1='Construire et maintenir un référentiel de contrôles dans un logiciel',
        description='Référentiel de contrôles dans un logiciel : points de contrôle, objectif, méthode, fréquence, planification, lien avec les risques et les processus.',
        intro='Un référentiel de contrôles décrit ce qui doit être vérifié, comment et à quelle fréquence. C’est la base du contrôle permanent. Tenu dans un document, il vieillit ; tenu dans le logiciel, il pilote directement la planification et l’exécution.',
        sections=[
            ('Le contenu d’un point de contrôle', """| Rubrique | Exemple |
| Objectif | S’assurer que chaque paiement est justifié |
| Méthode | Revue d’un échantillon de paiements avec pièces |
| Fréquence | Mensuelle |
| Échantillon | 3 dossiers par mois |
| Risque couvert | Paiement non justifié |
| Responsable | Contrôleur permanent |"""),
            ('Avec Egalyx', """Le **référentiel de contrôles de niveau 2** liste les points de contrôle (objectif, méthode, fréquence). Il alimente la **planification** (qui contrôle quoi, quand), puis l’exécution, la validation et les non-conformités. Des **réglages** fixent seuils et échantillons. Les analyses d’audit continu peuvent alimenter un référentiel donné."""),
            ('Maintenir le référentiel', """- revue annuelle avec la cartographie des risques ;
- suppression des contrôles sans valeur ;
- ajout après un incident ou une nouvelle réglementation ;
- lien avec les processus et leurs étapes."""),
            ('Aller plus loin', """Voir [fiche de contrôle](/guides/fiche-de-controle-modele) et [contrôle permanent de niveau 2](/guides/logiciel-controle-permanent-niveau-2)."""),
        ],
        faq=[
            ('Quelle différence entre référentiel et planification ?', 'Le référentiel décrit les contrôles ; la planification affecte qui les exécute et quand.'),
            ('Combien de points de contrôle prévoir ?', 'Autant que nécessaire pour couvrir les risques majeurs, sans multiplier les contrôles sans valeur.'),
            ('Le référentiel peut-il être alimenté automatiquement ?', 'Les analyses programmées d’audit continu peuvent alimenter un référentiel de niveau 2.'),
        ],
        retenir='Un référentiel de contrôles tenu dans le logiciel pilote directement planification, exécution et validation, et se revoit chaque année avec les risques.',
        liens=['fiche-de-controle-modele', 'logiciel-controle-permanent-niveau-2', 'logiciel-campagne-de-controle'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-controle-interne-collectivite',
        theme='logiciels',
        titre='Logiciel de contrôle interne pour collectivité territoriale',
        h1='Contrôle interne en collectivité : un logiciel pour les risques, les contrôles et l’audit',
        description='Logiciel de contrôle interne pour collectivités (départements, communes, régions) : cartographie, contrôles, audit interne, recommandations des chambres des comptes.',
        intro='Départements, régions, communes et leurs établissements gèrent des budgets importants, des marchés publics et des aides. Le contrôle interne y devient une attente forte des organes de contrôle, et suppose de coordonner de nombreuses directions.',
        sections=[
            ('Les risques prioritaires', """- marchés publics et commande publique ;
- subventions et aides versées ;
- recettes et régies ;
- paie et ressources humaines ;
- systèmes d’information et données personnelles ;
- continuité des services publics."""),
            ('Avec Egalyx', """- **Cartographie des risques** par direction, avec bibliothèque de risques incluant le secteur public.
- **Dispositifs de maîtrise**, **campagnes de contrôle** et **non-conformités**.
- **Audit interne** complet, et **registre des recommandations** intégrant celles des organes externes (chambre des comptes, inspection).
- **Plans de continuité** pour les services essentiels.
- **Profil France / UE** : euro, plan comptable, RGPD dans les références."""),
            ('Organiser la démarche', """| Étape | Pilote |
| Charte de contrôle interne | Direction générale des services |
| Cartographie par direction | Directions métiers |
| Contrôles clés | Contrôle de gestion / contrôle interne |
| Audit | Mission d’audit interne |"""),
            ('Aller plus loin', """Voir [contrôle interne dans le secteur public](/guides/controle-interne-secteur-public) et [marchés publics](/guides/controle-interne-marches-publics)."""),
        ],
        faq=[
            ('Une collectivité est-elle obligée d’avoir un contrôle interne ?', 'Les attentes des organes de contrôle sont croissantes ; un dispositif formalisé est fortement recommandé.'),
            ('Peut-on suivre les recommandations de la chambre des comptes ?', 'Oui, comme recommandations externes dans le registre commun.'),
            ('Le logiciel gère-t-il plusieurs directions ?', 'Oui, la structure décrit directions et services, avec des droits par périmètre.'),
        ],
        retenir='En collectivité, cartographiez les risques par direction, outillez les contrôles clés et suivez dans un même registre les recommandations internes et externes.',
        liens=['controle-interne-secteur-public', 'controle-interne-marches-publics', 'logiciel-grc-secteur-public'],
        page_produit=_DEMO,
    ),
]
