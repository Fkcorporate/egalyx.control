"""Guides — lot 30 : comparaisons, alternatives et choix d'un logiciel GRC (10 articles).

Pages de décision : critères équilibrés, pas de fausse affirmation de « meilleur », pas de prix inventés.
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-grc-ou-erp',
        theme='logiciels',
        titre='Logiciel GRC ou module de l’ERP : que choisir ?',
        h1='Logiciel GRC ou module de l’ERP : comparaison pour l’audit, les risques et le contrôle interne',
        description='Logiciel GRC dédié ou module GRC de l’ERP ? Couverture fonctionnelle, indépendance de l’audit, coût, délai, données : comparaison et cas où chacun convient.',
        intro='L’ERP contient les transactions ; le logiciel GRC organise les risques, les contrôles et l’audit. Certains éditeurs d’ERP proposent un module GRC. Faut-il l’utiliser ou choisir un outil dédié ? La réponse dépend de votre périmètre et de l’indépendance attendue de l’audit.',
        sections=[
            ('Comparaison', """| Critère | Module ERP | Logiciel GRC dédié |
| Contrôles automatiques dans l’ERP | Très fort | Par connecteurs ou import |
| Cartographie, campagnes, comité | Variable | Cœur du produit |
| Audit interne complet | Souvent limité | Univers, missions, rapports |
| Indépendance de l’audit | Données de l’audité | Outil propre à l’audit |
| Plusieurs ERP ou filiales | Difficile | Prévu |
| Délai de déploiement | Lié au projet ERP | Quelques semaines |"""),
            ('Le meilleur des deux', """L’ERP reste la source des données ; le logiciel GRC les lit en **lecture seule** pour l’analyse et l’audit continu. Egalyx se connecte notamment à Sage 100 (SQL Server), Odoo, Business Central, Xero, QuickBooks, Zoho Books et aux bases PostgreSQL, MySQL, Oracle ; il importe aussi les fichiers Excel, CSV, FEC et SYSCOHADA."""),
            ('Quand le module ERP suffit', """Une seule entité, un seul ERP, un besoin centré sur la séparation des tâches et les contrôles applicatifs, sans fonction d’audit interne structurée. Dès qu’il faut une cartographie partagée, un comité, des missions d’audit ou plusieurs entités, un outil dédié devient plus adapté."""),
            ('Aller plus loin', """Voir [connecteurs Sage et Odoo](/guides/connecteur-sage-odoo-audit-donnees) et [audit continu](/guides/logiciel-audit-continu)."""),
        ],
        faq=[
            ('Un logiciel GRC remplace-t-il l’ERP ?', 'Non : l’ERP gère les opérations, le logiciel GRC organise risques, contrôles et audit en lisant ses données.'),
            ('Le logiciel GRC modifie-t-il les données de l’ERP ?', 'Non, Egalyx lit les données en lecture seule.'),
            ('Et avec plusieurs ERP ?', 'Un outil GRC dédié consolide plusieurs sources et entités plus facilement.'),
        ],
        retenir='Gardez l’ERP comme source de données et utilisez un logiciel GRC dédié dès que vous avez besoin de cartographie partagée, d’audit interne ou de plusieurs entités.',
        liens=['connecteur-sage-odoo-audit-donnees', 'logiciel-audit-continu', 'plateforme-grc-tout-en-un'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-open-source',
        theme='logiciels',
        titre='Logiciel GRC open source : avantages, limites, alternatives',
        h1='Logiciel GRC open source : est-ce une bonne idée ?',
        description='Logiciel GRC open source : coût réel, hébergement, sécurité, maintenance, fonctionnalités audit et risques ; comparaison avec un logiciel GRC maintenu par un éditeur.',
        intro='Un logiciel GRC open source semble gratuit. Il l’est pour la licence, mais pas pour l’installation, l’hébergement, la sécurité, les mises à jour et l’adaptation. Voici comment comparer honnêtement.',
        sections=[
            ('Le coût réel', """| Poste | Open source | Logiciel d’éditeur |
| Licence | Gratuite | Abonnement ou licence |
| Installation et paramétrage | À votre charge | Accompagné |
| Hébergement et sauvegardes | À votre charge | Inclus en SaaS |
| Correctifs de sécurité | À surveiller vous-même | Fournis |
| Évolutions réglementaires | Communauté, variable | Éditeur |
| Support | Forums ou prestataire | Inclus |"""),
            ('Les limites fréquentes', """Les projets open source en GRC sont souvent orientés sécurité de l’information (ISO 27001) plutôt qu’audit interne, cartographie de comité ou contrôle interne financier ; les rapports d’audit, les campagnes d’évaluation et l’IA demandent alors des développements."""),
            ('Egalyx, pour être clair', """Egalyx **n’est pas un logiciel open source**. Il est proposé en **SaaS** ou **sur site** (installation sur vos serveurs), avec mises à jour, support, et une IA qui peut être désactivée. Si votre contrainte est la maîtrise des données, l’installation sur site répond souvent mieux qu’un outil open source à maintenir seul."""),
            ('Aller plus loin', """Voir [SaaS ou sur site](/guides/logiciel-grc-on-premise-ou-saas), [installation sous licence](/guides/logiciel-grc-on-premise-licence) et [logiciel gratuit de cartographie](/guides/logiciel-cartographie-des-risques-gratuit)."""),
        ],
        faq=[
            ('Un logiciel GRC open source est-il gratuit ?', 'La licence oui ; l’installation, l’hébergement, la sécurité et l’adaptation restent à votre charge.'),
            ('Egalyx est-il open source ?', 'Non ; il est proposé en SaaS ou installé sur vos serveurs.'),
            ('Comment garder la maîtrise des données sans open source ?', 'Avec une installation sur site ou un hébergement adapté à vos exigences.'),
        ],
        retenir='Comparez le coût total, pas la licence : un logiciel GRC open source déplace l’installation, la sécurité et la maintenance chez vous.',
        liens=['logiciel-grc-on-premise-ou-saas', 'logiciel-grc-on-premise-licence', 'logiciel-cartographie-des-risques-gratuit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-francais',
        theme='logiciels',
        titre='Logiciel GRC français et francophone',
        h1='Logiciel GRC en français : pourquoi la langue et les référentiels comptent',
        description='Choisir un logiciel GRC en français : interface, rapports, IA et aide en français, référentiels France/UE et UEMOA/OHADA, support francophone.',
        intro='Un logiciel GRC conçu en anglais puis traduit laisse souvent des termes approximatifs, des rapports à retoucher et des référentiels absents. Pour des équipes francophones, la langue n’est pas un détail : c’est l’adoption qui en dépend.',
        sections=[
            ('Ce que « en français » doit couvrir', """| Élément | Pourquoi |
| Interface et aide | Adoption par les opérationnels |
| Rapports d’audit et de comité | Diffusés sans retouche |
| Rédaction par l’IA | Constats et rapports en français professionnel |
| Référentiels | France/UE, UEMOA/OHADA |
| Formats comptables | FEC, SYSCOHADA |
| Support | Même langue, mêmes fuseaux |"""),
            ('Avec Egalyx', """Egalyx est conçu en français : interface, centre d’aide, assistant, rapports et rédaction IA. Les **profils réglementaires** UEMOA/OHADA et France/UE adaptent les référentiels ; l’import comprend le **FEC** et le **grand livre SYSCOHADA** ; le paiement local est possible (Mobile Money via CinetPay ou carte)."""),
            ('Vérifier en démonstration', """Demandez à voir un rapport d’audit généré, un rapport au comité et une réponse de l’assistant : la qualité du français s’y voit immédiatement."""),
            ('Aller plus loin', """Voir [logiciel GRC en France](/guides/logiciel-grc-france) et [en Afrique francophone](/guides/logiciel-grc-afrique-francophone)."""),
        ],
        faq=[
            ('Egalyx est-il en français ?', 'Oui : interface, aide, rapports et rédaction IA.'),
            ('Gère-t-il les référentiels africains ?', 'Oui, avec un profil UEMOA/OHADA et l’import du grand livre SYSCOHADA.'),
            ('Et pour la France ?', 'Un profil France/UE et l’import du FEC sont disponibles.'),
        ],
        retenir='Un logiciel GRC francophone doit l’être jusque dans ses rapports, son IA, ses référentiels et ses formats comptables — vérifiez-le en démonstration.',
        liens=['logiciel-grc-france', 'logiciel-grc-afrique-francophone', 'logiciel-grc-saas-afrique'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-saas-afrique',
        theme='logiciels',
        titre='Logiciel GRC en SaaS pour l’Afrique',
        h1='Logiciel GRC en SaaS en Afrique : connexion, paiement, mobile, données',
        description='Logiciel GRC en SaaS pour l’Afrique : connexion variable, application mobile, paiement Mobile Money, référentiels UEMOA/OHADA, option d’installation sur site.',
        intro='En Afrique, un logiciel GRC en SaaS doit fonctionner avec des connexions parfois irrégulières, se payer simplement, être utilisable sur téléphone et respecter les exigences locales sur les données. Voici les critères concrets.',
        sections=[
            ('Les critères terrain', """| Critère | Réponse attendue |
| Connexion variable | Pages légères, application mobile |
| Paiement | Mobile Money, carte, virement |
| Mobile | Saisie d’incidents et suivi depuis le téléphone |
| Référentiels | UEMOA/OHADA, SYSCOHADA |
| Données sensibles | Option sur site |
| Langue | Français |"""),
            ('Avec Egalyx', """- **Application mobile** (installable depuis le navigateur) : « Ma semaine », « Signaler un incident ».
- **Paiement** Mobile Money via CinetPay ou par carte.
- **Profil UEMOA/OHADA**, import du grand livre **SYSCOHADA**.
- **SaaS** ou **installation sur site** pour les organisations qui doivent garder les données chez elles.
- **SSO** Microsoft ou Google et **double authentification**."""),
            ('Banques et secteur public', """Certaines organisations exigent que les données restent sur leurs serveurs : l’installation sur site sous licence répond à ce besoin. Vérifiez toujours vos obligations auprès de votre régulateur."""),
            ('Aller plus loin', """Voir [Côte d’Ivoire](/guides/logiciel-grc-cote-d-ivoire), [UEMOA](/guides/logiciel-grc-uemoa-afrique-de-l-ouest) et [application mobile](/guides/application-mobile-grc)."""),
        ],
        faq=[
            ('Peut-on payer par Mobile Money ?', 'Oui, via CinetPay, ou par carte.'),
            ('Le logiciel fonctionne-t-il sur téléphone ?', 'Oui, avec une application mobile installable depuis le navigateur.'),
            ('Peut-on garder les données dans le pays ?', 'Oui, avec l’installation sur site.'),
        ],
        retenir='En Afrique, choisissez un SaaS léger, utilisable sur mobile, payable localement, adapté à l’OHADA — avec une option sur site pour les données sensibles.',
        liens=['logiciel-grc-cote-d-ivoire', 'logiciel-grc-uemoa-afrique-de-l-ouest', 'application-mobile-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-on-premise-licence',
        theme='logiciels',
        titre='Logiciel GRC installé sur site sous licence',
        h1='Installer un logiciel GRC sur vos serveurs : fonctionnement de la licence',
        description='Logiciel GRC sur site (on-premise) : installation unique sur vos serveurs, clé de licence avec date d’échéance, renouvellement, mises à jour, données chez vous.',
        intro='Certaines organisations — banques, administrations, groupes industriels — veulent que leurs données de risques et d’audit restent sur leurs propres serveurs. L’installation sur site répond à ce besoin, avec un fonctionnement de licence simple.',
        sections=[
            ('Comment ça fonctionne', """1. Le logiciel est **installé une fois** sur vos serveurs.
2. Une **clé de licence** l’active, avec une **date d’échéance**.
3. À l’échéance, la licence se **renouvelle** par une nouvelle clé, sans réinstallation.
4. Les **mises à jour** sont fournies selon le contrat."""),
            ('SaaS ou sur site', """| Critère | SaaS | Sur site |
| Données | Chez l’hébergeur | Chez vous |
| Infrastructure | Rien à gérer | Vos serveurs, votre DSI |
| Démarrage | Immédiat | Après installation |
| Sauvegardes | Incluses | Votre responsabilité |
| Exigence réglementaire forte | Selon le cas | Souvent préféré |"""),
            ('Avec Egalyx', """Egalyx existe en **SaaS** et **sur site** avec les mêmes fonctions : cartographie, contrôle interne, audit, conformité, IA (désactivable, ou utilisable selon votre politique). L’authentification peut passer par votre **SSO** Microsoft."""),
            ('Aller plus loin', """Voir [SaaS ou on-premise](/guides/logiciel-grc-on-premise-ou-saas) et [hébergement et sécurité](/guides/logiciel-grc-hebergement-securite-donnees)."""),
        ],
        faq=[
            ('Faut-il réinstaller à chaque renouvellement ?', 'Non : le logiciel est installé une fois, la licence se renouvelle par une nouvelle clé.'),
            ('Les fonctions sont-elles les mêmes qu’en SaaS ?', 'Oui, avec les mêmes modules.'),
            ('Qui fait les sauvegardes ?', 'En installation sur site, votre DSI.'),
        ],
        retenir='Sur site : installation unique, clé de licence datée, renouvellement sans réinstallation, données chez vous — et votre DSI responsable de l’infrastructure.',
        liens=['logiciel-grc-on-premise-ou-saas', 'logiciel-grc-hebergement-securite-donnees', 'appel-d-offres-logiciel-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='meilleur-logiciel-audit-interne',
        theme='logiciels',
        titre='Meilleur logiciel d’audit interne : comment choisir',
        h1='Le meilleur logiciel d’audit interne : 12 critères pour choisir le vôtre',
        description='Quel est le meilleur logiciel d’audit interne ? 12 critères objectifs : univers d’audit, missions, feuilles de travail, rapports, IA, analyse de données, normes IIA.',
        intro='Il n’existe pas de « meilleur » logiciel d’audit interne dans l’absolu : il y a celui qui correspond à la taille de votre service, à votre maturité et à vos contraintes. Voici une grille de 12 critères pour comparer les solutions sur pièces.',
        sections=[
            ('La grille des 12 critères', """| # | Critère | Question à poser |
| 1 | Univers d’audit | Le plan se construit-il à partir des risques ? |
| 2 | Missions | Lettre de mission, programme, chronogramme ? |
| 3 | Feuilles de travail | Preuves, revue, dossier figé ? |
| 4 | Constats | Structure condition-critère-cause-conséquence ? |
| 5 | Rapport | Circuit provisoire, réponses, définitif ? |
| 6 | Recommandations | Suivi jusqu’à la clôture, relances ? |
| 7 | Analyse de données | Tests prêts, imports, connecteurs ? |
| 8 | IA | Rédaction assistée, garde-fous, désactivable ? |
| 9 | Qualité | Normes IIA, enquête de satisfaction ? |
| 10 | Liens risques | Réévaluation de la cartographie ? |
| 11 | Hébergement | SaaS, sur site, sécurité ? |
| 12 | Langue et support | Français, proximité ? |"""),
            ('Comment Egalyx se positionne', """Egalyx couvre ces 12 points : univers d’audit, lettre de mission, programme et chronogramme, feuilles de travail et dossier figé, rapport provisoire puis définitif avec signature électronique simple (empreinte SHA-256), registre des recommandations, 63 tests d’analyse de données, IA avec garde-fous, qualité sur les 15 principes IIA, réévaluation des risques, SaaS ou sur site, en français. À vous de le comparer sur pièces."""),
            ('La méthode', """Faites une démonstration sur **une de vos missions réelles**, notez chaque solution sur la grille, puis un **pilote** de quelques semaines. Voir [préparer une démo](/guides/demo-logiciel-grc-preparer) et [essai pilote](/guides/essai-pilote-logiciel-grc)."""),
            ('Aller plus loin', """Voir [logiciel d’audit interne](/guides/logiciel-audit-interne) et [logiciel IA pour l’audit](/guides/logiciel-ia-audit-interne)."""),
        ],
        faq=[
            ('Quel est le meilleur logiciel d’audit interne ?', 'Celui qui répond le mieux à vos critères ; comparez sur une mission réelle avec une grille identique.'),
            ('Faut-il de l’IA ?', 'Elle fait gagner du temps de rédaction, à condition d’avoir des garde-fous et de pouvoir la désactiver.'),
            ('Combien de temps pour choisir ?', 'Quelques semaines : grille, démonstrations, pilote.'),
        ],
        retenir='Le meilleur logiciel d’audit interne est celui qui gagne sur votre grille, testé sur votre mission réelle — pas celui qui le proclame.',
        liens=['logiciel-audit-interne', 'demo-logiciel-grc-preparer', 'essai-pilote-logiciel-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='meilleur-logiciel-gestion-des-risques',
        theme='logiciels',
        titre='Meilleur logiciel de gestion des risques : comment choisir',
        h1='Le meilleur logiciel de gestion des risques : la grille pour comparer',
        description='Quel est le meilleur logiciel de gestion des risques ? Grille de critères : cartographie, campagnes, matrice, KRI, incidents, appétence, comité, IA, déploiement.',
        intro='Les comparatifs « meilleur logiciel de gestion des risques » classent souvent selon des critères qui ne sont pas les vôtres. Une banque, une PME et une collectivité n’ont pas les mêmes besoins. Voici une grille pour décider vous-même.',
        sections=[
            ('Les critères décisifs', """| Critère | Ce qu’il faut voir |
| Cartographie | Par processus, entité, catégorie |
| Évaluation | Campagnes, validation, historique |
| Matrice | Échelles et seuils paramétrables |
| Dispositifs de maîtrise | Calcul du net, lien incidents |
| KRI | Seuils, alimentation automatique |
| Incidents | Escalade, impact sur les contrôles |
| Appétence | Risques hors appétence signalés |
| Comité | Rapport généré |
| IA | Analyse, garde-fous, désactivable |
| Import | Reprise de votre Excel |
| Déploiement | SaaS, sur site, délai |"""),
            ('Comment Egalyx se positionne', """Egalyx couvre ces critères : bibliothèque de 84 risques, import Excel avec aperçu, évaluation en trois phases, matrice 5×5 avec trois vues, dispositifs avec calcul du net, KRI et incidents reliés, appétence, rapport au comité, « analyse IA ultra » de la cartographie, SaaS ou sur site."""),
            ('Le piège à éviter', """Choisir sur la richesse fonctionnelle plutôt que sur l’**adoption** : un outil puissant que les propriétaires de risques n’utilisent pas ne vaut rien. Testez la saisie par un opérationnel pendant le pilote."""),
            ('Aller plus loin', """Voir [logiciel de gestion des risques](/guides/logiciel-gestion-des-risques) et [prix d’un logiciel de gestion des risques](/guides/prix-logiciel-gestion-des-risques)."""),
        ],
        faq=[
            ('Quel est le meilleur logiciel de gestion des risques ?', 'Celui qui répond à vos critères et que vos opérationnels utilisent réellement.'),
            ('Peut-on reprendre notre cartographie Excel ?', 'Oui, par import avec aperçu avant validation.'),
            ('Quel critère est sous-estimé ?', 'L’adoption par les propriétaires de risques.'),
        ],
        retenir='Comparez sur votre grille, reprenez votre cartographie existante pendant le pilote et jugez sur l’adoption réelle par les opérationnels.',
        liens=['logiciel-gestion-des-risques', 'prix-logiciel-gestion-des-risques', 'importer-cartographie-excel-logiciel'],
        page_produit=_DEMO,
    ),
    dict(
        slug='meilleur-logiciel-controle-interne',
        theme='logiciels',
        titre='Meilleur logiciel de contrôle interne : comment choisir',
        h1='Le meilleur logiciel de contrôle interne : critères et méthode de choix',
        description='Quel est le meilleur logiciel de contrôle interne ? Critères : référentiel de contrôles, campagnes, preuves, non-conformités, logigrammes, autoévaluation, reporting.',
        intro='Un logiciel de contrôle interne doit d’abord rendre les contrôles exécutables et prouvables, ensuite les rendre visibles. Voici les critères qui permettent de comparer les solutions sans se laisser impressionner par les démonstrations.',
        sections=[
            ('Les critères', """| Critère | Question |
| Référentiel de contrôles | Contrôles reliés aux risques et processus ? |
| Planification | Fréquences, responsables, rappels ? |
| Exécution et preuves | Pièces jointes, validation ? |
| Non-conformités | Suivi jusqu’à la correction ? |
| Campagnes | Autoévaluation, relances ? |
| Logigrammes | Processus versionnés ? |
| Lien risques | Efficacité qui fait varier le net ? |
| Reporting | Taux de réalisation, conformité ? |"""),
            ('Comment Egalyx se positionne', """Egalyx propose un **référentiel de contrôle de niveau 2**, la **planification**, la **validation**, le suivi des **non-conformités**, les **campagnes**, les **logigrammes** versionnés, et relie les contrôles aux **dispositifs de maîtrise** dont l’efficacité baisse quand un incident leur est rattaché."""),
            ('La méthode', """Prenez **un processus réel** (achats, paie), faites-le modéliser pendant la démonstration, puis exécuter un contrôle avec preuve et une non-conformité. Voir [préparer une démo](/guides/demo-logiciel-grc-preparer)."""),
            ('Aller plus loin', """Voir [logiciel de contrôle interne](/guides/logiciel-controle-interne) et [remplacer Excel](/guides/remplacer-excel-controle-interne)."""),
        ],
        faq=[
            ('Quel est le meilleur logiciel de contrôle interne ?', 'Celui qui rend vos contrôles exécutables, prouvables et visibles sur vos propres processus.'),
            ('Comment tester ?', 'Sur un processus réel : modélisation, exécution d’un contrôle, non-conformité.'),
            ('Le contrôle interne est-il relié aux risques ?', 'Dans Egalyx, oui : les contrôles sont rattachés aux risques et influent sur le net.'),
        ],
        retenir='Jugez un logiciel de contrôle interne sur un processus réel : contrôle exécuté, preuve jointe, non-conformité suivie, effet visible sur le risque.',
        liens=['logiciel-controle-interne', 'remplacer-excel-controle-interne', 'logiciel-referentiel-de-controles'],
        page_produit=_DEMO,
    ),
    dict(
        slug='plateforme-grc-tout-en-un',
        theme='logiciels',
        titre='Plateforme GRC tout-en-un : risques, contrôle, audit, conformité',
        h1='Plateforme GRC tout-en-un : une seule base pour les trois lignes de maîtrise',
        description='Plateforme GRC tout-en-un : risques, contrôle interne, audit interne, conformité, incidents et KRI sur une même base ; avantages par rapport à plusieurs outils.',
        intro='Beaucoup d’organisations utilisent un outil pour les risques, un autre pour l’audit, des fichiers pour le contrôle interne et la conformité. Résultat : des référentiels qui divergent et un comité qui reçoit des chiffres incohérents. Une plateforme tout-en-un partage les mêmes données.',
        sections=[
            ('Ce que partagent les modules', """| Donnée commune | Utilisée par |
| Risques | Gestion des risques, audit, contrôle |
| Dispositifs de maîtrise | Contrôle interne, cotation nette |
| Incidents | Risques, contrôle, audit |
| Recommandations et plans d’action | Audit, risques, conformité |
| Structure (directions, entités) | Tous |"""),
            ('Avec Egalyx', """- **Gestion des risques** : cartographie, campagnes, KRI, incidents, appétence, PCA.
- **Contrôle interne** : dispositifs, contrôle de niveau 2, non-conformités, logigrammes.
- **Audit interne** : univers, missions, rapports, recommandations, qualité.
- **Conformité** : veille, tiers LCB-FT, criblage, fournisseurs, alerte, e-learning.
- **Analyse de données** et **audit continu**.
- **IA** transverse, désactivable."""),
            ('Commencer par un module', """Tout-en-un ne veut pas dire tout déployer d’un coup : commencez par la cartographie ou l’audit, puis étendez. Voir [déployer un logiciel GRC](/guides/deployer-logiciel-grc-etapes)."""),
            ('Aller plus loin', """Voir [trois lignes de maîtrise](/guides/trois-lignes-de-maitrise-modele-iia) et [ROI d’un logiciel GRC](/guides/roi-logiciel-grc)."""),
        ],
        faq=[
            ('Pourquoi une plateforme unique ?', 'Pour que risques, contrôles, incidents et recommandations soient les mêmes pour tous et que le comité reçoive des chiffres cohérents.'),
            ('Faut-il tout déployer en même temps ?', 'Non, on commence souvent par un module puis on étend.'),
            ('Chacun voit-il tout ?', 'Non, les droits limitent l’accès selon le rôle et le périmètre.'),
        ],
        retenir='Une plateforme GRC tout-en-un fait partager aux trois lignes les mêmes risques, contrôles et incidents ; déployez-la module par module.',
        liens=['deployer-logiciel-grc-etapes', 'trois-lignes-de-maitrise-modele-iia', 'roi-logiciel-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='migrer-vers-logiciel-grc',
        theme='logiciels',
        titre='Migrer d’Excel ou d’un ancien outil vers un logiciel GRC',
        h1='Migrer vers un logiciel GRC : reprise des données sans tout perdre',
        description='Migrer d’Excel ou d’un ancien outil vers un logiciel GRC : inventaire, nettoyage, import de la cartographie, historique, recommandations en cours, bascule.',
        intro='La crainte de « tout ressaisir » retarde souvent le passage à un logiciel GRC. En pratique, l’essentiel se reprend par import : la cartographie, les contrôles, les recommandations en cours. Encore faut-il préparer la migration.',
        sections=[
            ('Les étapes', """1. **Inventaire** des fichiers et outils existants.
2. **Nettoyage** : doublons, risques mal formulés, responsables partis.
3. **Correspondance** des échelles de cotation.
4. **Import** de la cartographie, avec aperçu avant validation.
5. **Reprise** des recommandations en cours.
6. **Bascule** : date à partir de laquelle l’ancien fichier n’est plus mis à jour."""),
            ('Ce qu’il faut reprendre, ou non', """| Donnée | Reprendre ? |
| Cartographie actuelle | Oui |
| Recommandations ouvertes | Oui |
| Contrôles clés | Oui |
| Historique ancien détaillé | Archivé en l’état, pas forcément importé |
| Rapports passés | Conservés en PDF |"""),
            ('Avec Egalyx', """La cartographie s’importe depuis **Excel avec aperçu** ; le registre des recommandations accepte aussi les **recommandations externes** ; la bibliothèque de **84 risques** aide à compléter. La campagne d’évaluation suivante sert de première revue complète dans l’outil."""),
            ('Aller plus loin', """Voir [importer une cartographie Excel](/guides/importer-cartographie-excel-logiciel), [remplacer Excel](/guides/remplacer-excel-controle-interne) et [déployer un logiciel GRC](/guides/deployer-logiciel-grc-etapes)."""),
        ],
        faq=[
            ('Faut-il tout ressaisir ?', 'Non, la cartographie et les recommandations se reprennent par import.'),
            ('Que faire de l’historique ?', 'L’archiver en l’état ; l’outil démarre avec la situation actuelle.'),
            ('Combien de temps prend une migration ?', 'Cela dépend de la qualité des fichiers ; le nettoyage est souvent l’étape la plus longue.'),
        ],
        retenir='Nettoyez avant d’importer, reprenez la cartographie et les recommandations ouvertes, archivez l’historique et fixez une date de bascule claire.',
        liens=['importer-cartographie-excel-logiciel', 'remplacer-excel-controle-interne', 'deployer-logiciel-grc-etapes'],
        page_produit=_DEMO,
    ),
]
