"""Pages « logiciel » — lot B : fraude, habilitations, comptabilité, alerte, anticorruption, tiers, veille, qualité, caisse."""
MAJ = '2026-12-09'
PAGES = {}


def page(slug, **k):
    k.setdefault('maj', MAJ)
    k['sections'] = [dict(id=i, h2=h, html=t) for i, h, t in k['sections']]
    PAGES[slug] = k


# ---------------------------------------------------------------------------------------------------------------
page('logiciel-detection-fraude',
     titre="Logiciel de détection de fraude | Egalyx",
     description="Détectez la fraude sur 100 % des opérations : paiements en double, RIB modifié, fournisseur lié à un salarié, paie, écritures suspectes. 63 tests.",
     court="Détection de fraude",
     resume="63 tests sur les achats, paiements, paie, comptabilité, ventes, crédit et LCB-FT.",
     h1="Détecter la fraude en testant 100 % des opérations, pas un échantillon",
     chapo="La plupart des fraudes laissent une trace dans les données : un RIB changé juste avant un paiement, un "
           "fournisseur qui partage l'adresse d'un salarié, un salaire versé après un départ. Egalyx passe toute la "
           "population au crible avec 63 tests explicites et classe les anomalies par priorité.",
     points=[("63 tests prêts", "Achats, paiements, fournisseurs, paie, comptabilité, ventes, crédit, habilitations, LCB-FT."),
             ("Des règles explicites", "Chaque test dit ce qu'il cherche et pourquoi : les résultats sont reproductibles et vérifiables."),
             ("De l'anomalie au constat", "Une anomalie confirmée devient un constat d'audit ou un incident en un clic.")],
     sections=[
         ('exemples', "Ce que les tests repèrent", """
<ul>
<li><strong>Paiements</strong> : paiements en double, RIB modifié peu avant un paiement, paiement sur un autre
compte que celui du fournisseur, paiements sans facture, paiements le week-end ;</li>
<li><strong>Fournisseurs</strong> : fournisseur lié à un salarié, RIB partagé entre fournisseurs, fournisseur
récent payé rapidement, fournisseur bloqué encore payé ;</li>
<li><strong>Achats</strong> : achats fractionnés sous le seuil, factures sans bon de commande, commandes passées
après la facture, approbations hors délégation ;</li>
<li><strong>Paie</strong> : salaires versés après le départ, double paie sur un même mois, compte bancaire partagé
entre salariés, salariés payés absents du fichier du personnel ;</li>
<li><strong>Comptabilité</strong> : écritures manuelles sur comptes sensibles, saisies la nuit ou un jour férié,
écritures après la clôture, loi de Benford, montants ronds.</li>
</ul>"""),
         ('donnees', "Vos données, sans projet informatique", """
<p>Les données arrivent par fichier Excel, CSV ou FEC, avec un modèle fourni pour chaque type, ou par connexion à
vos bases et logiciels (bases SQL, Odoo, Microsoft Business Central, Xero, QuickBooks, Zoho Books, SFTP,
Microsoft 365, Google Drive). Les seuils s'adaptent à votre pays et à votre monnaie.</p>"""),
         ('continu', "De l'analyse ponctuelle à l'audit continu", """
<p>Un test lancé pour une mission peut être programmé chaque semaine ou chaque mois : c'est l'<a
href="/audit-interne-automatise">audit continu</a>. Les nouvelles anomalies sont signalées aux bonnes personnes, et
l'historique montre si les corrections tiennent dans la durée.</p>"""),
         ('suite', "Après la détection", """
<p>Une anomalie n'est pas une fraude : elle doit être expliquée. Chaque anomalie peut être justifiée, écartée ou
transformée en <a href="/logiciel-risque-operationnel">incident</a> ou en constat d'audit. L'assistant d'IA,
activable par organisation, peut aider à expliquer une anomalie ; les tests eux-mêmes n'utilisent pas d'IA.</p>"""),
     ],
     faq=[("Faut-il des compétences en programmation ?", "Non : on importe un fichier ou on connecte une source, on "
                                                         "choisit les tests, on lit les résultats."),
          ("Les tests utilisent-ils l'intelligence artificielle ?", "Non. Ce sont des règles explicites et "
                                                                    "reproductibles ; l'IA ne sert qu'à aider à rédiger ou expliquer."),
          ("Peut-on tester la paie ?", "Oui : six tests sur la paie, à partir du fichier de paie et du fichier du personnel."),
          ("Les données restent-elles confidentielles ?", "Oui : données cloisonnées par organisation et accès réservé "
                                                          "aux personnes habilitées.")],
     liens=['audit-interne-automatise', 'logiciel-controle-interne-comptable', 'logiciel-revue-des-habilitations', 'logiciel-anticorruption'],
     blog=['detection-fraude-analyse-donnees', 'doubles-paiements-detection', 'risques-achats-fraude-fournisseurs',
           'risques-paie-fraude-controles'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-revue-des-habilitations',
     titre="Logiciel de revue des habilitations et des accès | Egalyx",
     description="Revue des habilitations informatiques : comptes de personnes parties, comptes génériques, comptes inutilisés et droits incompatibles détectés automatiquement.",
     court="Revue des habilitations",
     resume="Comptes de personnes parties, comptes génériques, droits incompatibles : la revue des accès outillée.",
     h1="La revue des habilitations : repérer en quelques minutes les accès à risque",
     chapo="Un ancien salarié dont le compte est resté actif, un compte générique partagé par toute une agence, "
           "un utilisateur qui peut à la fois créer un fournisseur et le payer : ces situations sont fréquentes et "
           "faciles à détecter si l'on croise les bons fichiers. Egalyx le fait pour vous.",
     points=[("Quatre tests ciblés", "Comptes de personnes parties, comptes génériques, comptes inutilisés, cumuls de droits incompatibles."),
             ("Des fichiers simples", "Export des comptes de l'application et fichier du personnel, en Excel ou CSV."),
             ("Un suivi", "Chaque accès à corriger devient une action suivie jusqu'à sa suppression.")],
     sections=[
         ('pourquoi', "Pourquoi la revue des accès est un contrôle clé", """
<p>Les accès aux applications sensibles (comptabilité, paiements, système bancaire, paie) sont le point de départ
de nombreuses fraudes et fuites de données. Les commissaires aux comptes, les régulateurs bancaires et les
référentiels de sécurité comme l'ISO 27001 attendent une revue régulière des habilitations, documentée et suivie.</p>"""),
         ('tests', "Ce qu'Egalyx vérifie", """
<ul><li><strong>Comptes actifs de personnes parties</strong> : rapprochement avec le fichier du personnel ;</li>
<li><strong>Comptes génériques actifs</strong> : comptes « agence », « stagiaire », « admin » sans titulaire nominatif ;</li>
<li><strong>Comptes actifs inutilisés</strong> : pas de connexion depuis une durée que vous fixez ;</li>
<li><strong>Cumuls de droits incompatibles</strong> : la même personne peut saisir et valider, créer un tiers et le payer.</li></ul>
<p>Les écritures comptables saisies par des personnes non habilitées sont aussi repérées par le test dédié de la
<a href="/logiciel-controle-interne-comptable">revue comptable</a>.</p>"""),
         ('suivi', "Corriger et prouver", """
<p>Chaque anomalie est confirmée ou justifiée par le responsable de l'application, puis corrigée. La campagne
suivante montre si les corrections ont tenu. La revue devient un contrôle de 2e niveau planifié, avec ses preuves,
dans le <a href="/logiciel-controle-permanent">plan de contrôle</a>.</p>"""),
     ],
     faq=[("Faut-il connecter Egalyx à nos applications ?", "Non, un export Excel ou CSV des comptes et des droits suffit ; "
                                                            "une connexion directe est possible pour automatiser."),
          ("Quelle fréquence pour la revue des accès ?", "Au moins une fois par an, et plus souvent pour les applications "
                                                         "critiques (paiements, système bancaire)."),
          ("Peut-on définir nos propres incompatibilités ?", "Oui, la matrice des droits incompatibles se règle selon "
                                                             "votre organisation.")],
     liens=['logiciel-detection-fraude', 'logiciel-controle-permanent', 'logiciel-controle-interne-comptable', 'conformite-rgpd-logiciel'],
     blog=['revue-des-habilitations-acces', 'separation-des-taches-matrice', 'controles-generaux-informatiques-itgc',
           'iso-27001-gestion-risques-securite-information'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-controle-interne-comptable',
     titre="Logiciel de contrôle interne comptable | Egalyx",
     description="Contrôle interne comptable et financier : tests sur le grand livre (FEC, SYSCOHADA), écritures sensibles, clôture, rapprochements et plans d'action.",
     court="Contrôle interne comptable",
     resume="Tests sur le grand livre, écritures sensibles, clôture et suivi des anomalies.",
     h1="Le contrôle interne comptable, testé sur toutes les écritures",
     chapo="La fiabilité des comptes repose sur des contrôles réguliers : écritures sensibles, opérations de "
           "clôture, comptes d'attente, séparation des tâches. Egalyx teste toutes les écritures du grand livre et "
           "relie chaque anomalie aux contrôles et aux plans d'action.",
     points=[("Toutes les écritures", "Import du grand livre ou du FEC, SYSCOHADA ou plan comptable général."),
             ("Onze tests comptables", "Doublons, écritures déséquilibrées, après clôture, comptes d'attente, saisies hors horaires…"),
             ("Un dispositif documenté", "Contrôles clés de clôture, tests et preuves pour les commissaires aux comptes.")],
     sections=[
         ('tests', "Les tests sur le grand livre", """
<ul><li>écritures en double, déséquilibrées, sans pièce ou sans libellé ;</li>
<li>écritures passées après la clôture et écritures de fin de période contre-passées ;</li>
<li>écritures manuelles sur des comptes sensibles (trésorerie, capitaux, comptes de liaison) ;</li>
<li>saisies la nuit, le week-end ou un jour férié, ou par des personnes non habilitées ;</li>
<li>comptes d'attente non soldés, montants ronds et loi de Benford.</li></ul>"""),
         ('dispositif', "Les contrôles clés de l'information financière", """
<p>Au-delà des tests, le <a href="/logiciel-controle-interne">référentiel de contrôle interne</a> décrit les
contrôles clés du processus comptable : rapprochements bancaires, revue des écritures manuelles, contrôle des
délégations, inventaires. Chaque contrôle est testé, et ses preuves sont prêtes pour l'audit légal.</p>"""),
         ('pays', "SYSCOHADA révisé ou plan comptable général", """
<p>Le profil de votre organisation fixe le référentiel comptable et les comptes sensibles par défaut : SYSCOHADA
révisé en zone OHADA, plan comptable général en France (avec le fichier des écritures comptables, FEC). Vous
pouvez ajuster la liste des comptes sensibles.</p>"""),
     ],
     faq=[("Peut-on importer un FEC ?", "Oui, le fichier des écritures comptables s'importe directement."),
          ("Egalyx remplace-t-il le commissaire aux comptes ?", "Non : il outille votre contrôle interne ; un dispositif "
                                                                "documenté facilite en revanche le travail du commissaire aux comptes."),
          ("Les tests fonctionnent-ils avec SYSCOHADA ?", "Oui, les comptes sensibles par défaut suivent le SYSCOHADA révisé "
                                                          "pour les organisations de la zone OHADA.")],
     liens=['logiciel-detection-fraude', 'logiciel-controle-interne', 'conformite-ohada-logiciel', 'logiciel-revue-des-habilitations'],
     blog=['syscohada-revise-controle-interne-comptable', 'commissaires-aux-comptes-attentes-controle-interne',
           'controle-caisse-tresorerie', 'tests-analyse-donnees-audit-interne'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-dispositif-alerte',
     titre="Logiciel de dispositif d'alerte (lanceurs d'alerte) | Egalyx",
     description="Dispositif d'alerte interne : lien de signalement, accusé de réception, délais suivis, confidentialité du lanceur d'alerte et traitement tracé.",
     court="Dispositif d'alerte",
     resume="Signalements confidentiels, accusé de réception, délais et traitement tracé.",
     h1="Un dispositif d'alerte confidentiel, avec des délais tenus et prouvés",
     chapo="Le dispositif d'alerte doit permettre de signaler sans crainte et garantir que chaque signalement est "
           "traité dans les délais. Egalyx fournit le lien de signalement, l'accusé de réception, le suivi "
           "confidentiel et la trace de chaque étape.",
     points=[("Un lien public", "Les collaborateurs et, si vous le souhaitez, les tiers signalent par un lien dédié."),
             ("La confidentialité", "Accès réservé aux personnes habilitées ; l'identité du lanceur d'alerte est protégée."),
             ("Les délais", "Accusé de réception sous 7 jours et retour sous 3 mois suivis ; les retards sont signalés.")],
     sections=[
         ('obligations', "Ce que la loi demande", """
<p>En France, la loi Sapin II modifiée par la loi Waserman impose un dispositif de recueil des signalements aux
entreprises d'au moins 50 salariés, avec un accusé de réception sous sept jours et un retour à l'auteur dans un
délai raisonnable (trois mois au plus). En Afrique francophone, les programmes anticorruption et les attentes des
bailleurs et des régulateurs vont dans le même sens.</p>"""),
         ('traitement', "Du signalement à la clôture", """
<p>Chaque signalement reçoit une référence, un accusé de réception et un responsable de traitement. L'enquête, les
échanges et la décision sont tracés. Un signalement fondé peut ouvrir un <a href="/logiciel-risque-operationnel">incident</a>,
une mission d'audit ou un plan d'action ; les statistiques anonymisées alimentent le reporting à la direction.</p>"""),
     ],
     faq=[("Les signalements anonymes sont-ils possibles ?", "Le dispositif peut accepter les signalements sans "
                                                             "identité ; le suivi se fait alors avec la référence du signalement."),
          ("Qui voit les signalements ?", "Uniquement les personnes désignées pour les traiter."),
          ("Faut-il un outil distinct de la messagerie ?", "C'est recommandé : une adresse électronique ne garantit ni "
                                                           "la confidentialité ni la trace des délais.")],
     liens=['logiciel-anticorruption', 'logiciel-conformite', 'conformite-rgpd-logiciel', 'logiciel-risque-operationnel'],
     blog=['loi-waserman-lanceurs-alerte-entreprise', 'dispositif-alerte-interne-entreprise-50-salaries',
           'programme-conformite-anticorruption-afrique'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-anticorruption',
     titre="Logiciel anticorruption : Sapin II et Afrique | Egalyx",
     description="Programme anticorruption outillé : cartographie des risques de corruption, évaluation des tiers, contrôles comptables, alerte, formation et preuves.",
     court="Anticorruption",
     resume="Cartographie des risques de corruption, tiers, contrôles comptables, alerte et formation.",
     h1="Un programme anticorruption outillé, de la cartographie aux preuves",
     chapo="Un programme anticorruption crédible repose sur une cartographie des risques, l'évaluation des tiers, "
           "des contrôles comptables, un dispositif d'alerte et la formation des équipes exposées. Egalyx réunit ces "
           "piliers et garde les preuves que demandent l'AFA, les bailleurs ou vos partenaires.",
     points=[("Cartographie dédiée", "Risques de corruption par processus et par situation (marchés publics, douane, cadeaux…)."),
             ("Tiers évalués", "Questionnaires, pièces, niveau de risque et décision tracée pour chaque partenaire."),
             ("Contrôles et preuves", "Contrôles comptables, formation, alerte : chaque pilier est documenté.")],
     sections=[
         ('piliers', "Les piliers d'un programme anticorruption", """
<p>Les référentiels se rejoignent (loi Sapin II et recommandations de l'AFA en France, norme ISO 37001,
dispositions nationales en Afrique) : engagement de la direction, cartographie des risques, code de conduite,
évaluation des tiers, contrôles comptables, formation, dispositif d'alerte, sanctions, contrôle et évaluation du
dispositif.</p>"""),
         ('outils', "Ce qu'Egalyx outille", """
<ul><li>la <a href="/logiciel-cartographie-des-risques">cartographie</a> des risques de corruption, avec les scénarios propres à vos activités ;</li>
<li>l'<a href="/logiciel-gestion-des-tiers">évaluation des tiers</a> et le <a href="/logiciel-criblage-sanctions">criblage des sanctions</a> ;</li>
<li>les contrôles comptables anticorruption et les <a href="/logiciel-detection-fraude">tests sur les paiements</a> (fournisseur lié à un salarié, paiement sans facture…) ;</li>
<li>le <a href="/logiciel-dispositif-alerte">dispositif d'alerte</a> et l'e-learning anticorruption.</li></ul>"""),
     ],
     faq=[("Egalyx aide-t-il à préparer un contrôle de l'AFA ?", "Il rassemble les preuves de chaque pilier "
                                                                 "(cartographie, tiers, contrôles, formation, alerte) que l'AFA examine."),
          ("Est-ce adapté aux entreprises africaines ?", "Oui : marchés publics, relations avec les administrations "
                                                         "et exigences des bailleurs font partie des scénarios proposés."),
          ("Faut-il viser la certification ISO 37001 ?", "Ce n'est pas obligatoire ; la norme reste un bon cadre pour "
                                                         "structurer le programme.")],
     liens=['logiciel-dispositif-alerte', 'logiciel-gestion-des-tiers', 'logiciel-conformite', 'logiciel-detection-fraude'],
     blog=['sapin-2-cartographie-risques-corruption', 'cartographie-risques-corruption-afrique',
           'afa-controle-ce-que-verifie-agence-francaise-anticorruption', 'iso-37001-systeme-management-anticorruption'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-gestion-des-tiers',
     titre="Logiciel d'évaluation des tiers et fournisseurs | Egalyx",
     description="Évaluation des tiers : questionnaire rempli par le fournisseur via un lien, pièces déposées, note de risque, vigilance, criblage et revue périodique.",
     court="Évaluation des tiers",
     resume="Questionnaires, pièces, note de risque, vigilance et revue périodique des fournisseurs et clients.",
     h1="Évaluer vos fournisseurs et partenaires sans relances par courriel",
     chapo="Fournisseurs, sous-traitants, distributeurs, clients importants : chaque tiers apporte ses risques. "
           "Avec le portail tiers d'Egalyx, le partenaire remplit lui-même son questionnaire et dépose ses pièces "
           "par un lien personnel ; vous obtenez une note, une décision et une date de revue.",
     points=[("Portail tiers", "Un lien personnel par tiers : questionnaire et pièces, sans compte à créer."),
             ("Une note de risque", "Calculée à partir des réponses, complétée par votre analyse."),
             ("Une vigilance suivie", "Niveau de vigilance, criblage des sanctions et date de la prochaine revue.")],
     sections=[
         ('pourquoi', "Pourquoi évaluer les tiers", """
<p>Les tiers sont à l'origine d'une part importante des incidents : défaillance d'un fournisseur unique,
corruption par un intermédiaire, blanchiment par un client, fuite de données chez un sous-traitant. Les lois
anticorruption, LCB-FT et de protection des données demandent de connaître ses partenaires et d'adapter la
vigilance à leur risque.</p>"""),
         ('portail', "Le portail tiers", """
<p>Vous choisissez le questionnaire (identité, actionnaires, conformité, sécurité, finances…), Egalyx génère un
lien personnel et sécurisé. Le tiers répond et dépose ses pièces ; la réponse arrive dans sa fiche avec une note
calculée. Vous revoyez, décidez et fixez la prochaine revue.</p>"""),
         ('vigilance', "Vigilance, sanctions et suivi", """
<p>Chaque tiers a un niveau de vigilance, un historique de revues et, si besoin, un <a
href="/logiciel-criblage-sanctions">criblage contre les listes de sanctions</a>. Les tiers critiques sont reliés
aux risques de la cartographie (dépendance, continuité, corruption) et aux contrôles qui les couvrent.</p>"""),
     ],
     faq=[("Le fournisseur doit-il créer un compte ?", "Non, il répond par un lien personnel valable pour son questionnaire."),
          ("Peut-on évaluer des clients aussi ?", "Oui, le même dispositif sert pour les clients, distributeurs ou partenaires."),
          ("Quelle fréquence de revue ?", "Elle dépend du niveau de risque : plus le tiers est risqué, plus la revue est fréquente.")],
     liens=['logiciel-criblage-sanctions', 'logiciel-anticorruption', 'logiciel-conformite', 'conformite-rgpd-logiciel'],
     blog=['evaluation-risques-fournisseurs-tiers', 'criblage-listes-sanctions-tiers', 'devoir-de-vigilance-cartographie-risques'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-criblage-sanctions',
     titre="Logiciel de criblage des listes de sanctions | Egalyx",
     description="Criblage des clients et fournisseurs contre les listes de sanctions et de gel des avoirs, correspondances à lever, décision tracée et KYC.",
     court="Criblage des sanctions",
     resume="Criblage des tiers contre les listes de sanctions, levée des correspondances et KYC.",
     h1="Cribler vos clients et fournisseurs contre les listes de sanctions",
     chapo="Avant d'entrer en relation, puis régulièrement, il faut vérifier qu'un client, un fournisseur ou un "
           "bénéficiaire n'est pas visé par une mesure de sanction ou de gel des avoirs. Egalyx crible vos tiers, "
           "présente les correspondances à lever et garde la trace de chaque décision.",
     points=[("Des listes tenues à jour", "Les listes de sanctions sont chargées et mises à jour dans l'outil."),
             ("Des correspondances à lever", "Les homonymes possibles sont présentés avec leur degré de ressemblance."),
             ("Une décision tracée", "Qui a levé ou confirmé une correspondance, quand et pourquoi.")],
     sections=[
         ('obligation', "Une obligation pour les assujettis LCB-FT", """
<p>Banques, institutions de microfinance, assurances, sociétés de transfert d'argent, mais aussi professions
assujetties (immobilier, comptables, avocats, notaires, commerce de métaux précieux) doivent appliquer les mesures
de gel des avoirs et vérifier leurs relations d'affaires. En zone UEMOA, l'ordonnance ivoirienne n° 2023-875 et la
loi uniforme LBC/FT en fixent le cadre ; en France, le code monétaire et financier.</p>"""),
         ('fonctionnement', "Comment se passe le criblage", """
<p>Le criblage compare le nom et les informations du tiers aux listes chargées, en tolérant les variations
d'écriture. Les correspondances apparaissent avec leur degré de ressemblance ; l'analyste les lève (homonyme) ou
les confirme (escalade). La décision et sa justification sont conservées dans la fiche du tiers, avec le dossier
de <a href="/logiciel-gestion-des-tiers">connaissance du client ou du fournisseur</a>.</p>"""),
         ('lcbft', "Dans un dispositif LCB-FT complet", """
<p>Le criblage s'inscrit dans la LCB-FT : approche par les risques, vigilance adaptée, et <a
href="/logiciel-detection-fraude">tests sur les opérations</a> (dépôts fractionnés sous le seuil, comptes dormants
réactivés, opérations avec des pays à haut risque, dossiers KYC incomplets).</p>"""),
     ],
     faq=[("Quelles listes sont utilisées ?", "Les listes de sanctions chargées dans l'outil, par exemple celles des "
                                              "Nations unies et de l'Union européenne, selon vos obligations."),
          ("Faut-il recribler les tiers existants ?", "Oui, à chaque mise à jour des listes et lors des revues périodiques."),
          ("Que faire en cas de correspondance confirmée ?", "Suivre votre procédure interne : gel, information de la "
                                                              "cellule de renseignement financier ou de l'autorité compétente, et décision documentée.")],
     liens=['logiciel-gestion-des-tiers', 'logiciel-conformite', 'logiciel-detection-fraude', 'logiciel-anticorruption'],
     blog=['criblage-listes-sanctions-tiers', 'lbc-ft-cote-divoire-ordonnance-2023-875', 'approche-par-les-risques-lbc-ft',
           'logiciel-lcb-ft-conformite'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-veille-reglementaire',
     titre="Logiciel de veille réglementaire | Egalyx",
     description="Veille réglementaire suivie jusqu'à l'action : textes applicables, impacts, directions concernées, actions de mise en conformité et contrôles.",
     court="Veille réglementaire",
     resume="Textes applicables, impacts, actions de mise en conformité et contrôles associés.",
     h1="Une veille réglementaire qui ne s'arrête pas à la lecture des textes",
     chapo="Repérer un nouveau texte n'est que le début. Il faut savoir qui est concerné, ce qui change, ce qu'il "
           "faut faire et comment vérifier que c'est fait. Egalyx suit chaque texte jusqu'aux actions et aux "
           "contrôles qui prouvent son application.",
     points=[("Un registre des textes", "Référence, date d'effet, domaine, directions concernées."),
             ("Des impacts évalués", "Ce qui change pour vous, et le niveau d'effort à prévoir."),
             ("Des actions et des contrôles", "Mise en conformité suivie, puis contrôle de l'application.")],
     sections=[
         ('registre', "Le registre des textes applicables", """
<p>Chaque texte suivi (loi, règlement, circulaire, instruction du régulateur) est enregistré avec sa référence,
sa date d'effet et les directions concernées. La recherche par mot ou par référence permet de retrouver
rapidement ce qui s'applique à une activité.</p>"""),
         ('action', "De l'impact à la preuve", """
<p>Pour chaque texte, le responsable conformité décrit l'impact et les actions de mise en conformité, avec
responsables et échéances ; des rappels partent avant et après la date limite. Une fois le texte appliqué, un
contrôle du <a href="/logiciel-controle-permanent">plan de contrôle</a> vérifie qu'il l'est durablement.</p>"""),
     ],
     faq=[("Egalyx fournit-il les textes ?", "Vous enregistrez les textes qui vous concernent ; l'outil organise leur "
                                             "suivi, leurs impacts et les actions qui en découlent."),
          ("Peut-on suivre plusieurs pays ?", "Oui, chaque texte est rattaché aux entités concernées."),
          ("Les échéances sont-elles rappelées ?", "Oui, par notification et par courriel avant et après la date limite.")],
     liens=['logiciel-conformite', 'logiciel-controle-permanent', 'conformite-ohada-logiciel', 'logiciel-rapport-controle-interne-reglementaire'],
     blog=['veille-reglementaire-organiser', 'plan-de-controle-conformite', 'nis2-france-loi-resilience-entreprises'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-audit-qualite',
     titre="Logiciel d'audit qualité et d'évaluation de l'audit | Egalyx",
     description="Audits qualité internes, plans qualité et évaluation de la qualité de la fonction d'audit interne selon les Normes mondiales de l'IIA (2024).",
     court="Audit qualité",
     resume="Plans et audits qualité, et évaluation de la qualité de la fonction d'audit interne.",
     h1="Audits qualité et évaluation de la qualité de l'audit interne",
     chapo="Deux besoins voisins : conduire des audits qualité internes sur vos processus, et évaluer la qualité de "
           "votre propre fonction d'audit, comme le demandent les Normes mondiales d'audit interne. Egalyx outille "
           "les deux, avec les mêmes plans d'action.",
     points=[("Plans et audits qualité", "Planification, déroulé, écarts et actions correctives."),
             ("Qualité de la fonction d'audit", "Autoévaluation selon les Normes mondiales de l'IIA (2024)."),
             ("Des actions suivies", "Les écarts rejoignent le registre unique des plans d'action.")],
     sections=[
         ('qualite', "Les audits qualité internes", """
<p>Le module qualité planifie les audits internes de vos processus, enregistre les écarts constatés et ouvre les
actions correctives. Les processus audités sont ceux de votre <a href="/logiciel-controle-interne">référentiel</a>,
ce qui évite de tenir deux cartographies séparées pour la qualité et le contrôle interne.</p>"""),
         ('iia', "Le programme d'assurance et d'amélioration de la qualité de l'audit", """
<p>Les Normes mondiales d'audit interne publiées par l'IIA en 2024 demandent un programme d'assurance et
d'amélioration de la qualité, avec des évaluations internes régulières et une évaluation externe au moins tous les
cinq ans. Egalyx propose une grille d'autoévaluation de la fonction, des indicateurs de performance (taux de
réalisation du plan, délais de rapport, satisfaction des audités) et le suivi des améliorations.</p>"""),
     ],
     faq=[("Egalyx est-il un logiciel ISO 9001 ?", "Il outille vos audits qualité internes et leurs actions ; il n'est "
                                                   "pas un système documentaire qualité complet."),
          ("L'évaluation externe de l'audit est-elle possible dans l'outil ?", "L'évaluateur externe peut consulter "
                                                                              "l'autoévaluation et les preuves, avec un accès dédié."),
          ("Les audités peuvent-ils évaluer les missions ?", "Oui, un questionnaire de satisfaction peut être envoyé à la clôture.")],
     liens=['logiciel-audit-interne', 'logiciel-planification-audit', 'plan-action-correctif-logiciel', 'logiciel-reporting-comite-audit'],
     blog=['programme-assurance-qualite-audit-interne', 'indicateurs-performance-fonction-audit', 'normes-iia-2024-afrique-francophone'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-controle-de-caisse',
     titre="Logiciel de contrôle de caisse et inventaire | Egalyx",
     description="Inventaire de caisse, constat et visite d'agence saisis sur téléphone, même sans réseau : photos, écarts, incident créé automatiquement.",
     court="Contrôle de caisse",
     resume="Inventaire de caisse et visites terrain sur téléphone, hors ligne, avec photos et écarts.",
     h1="Contrôler les caisses et les agences sur le terrain, même sans réseau",
     chapo="Les contrôles inopinés de caisse et les visites d'agence se font loin du bureau, souvent avec une "
           "connexion faible. Avec Egalyx, le contrôleur saisit l'inventaire sur son téléphone, prend des photos, "
           "et tout part dès que le réseau revient. Un écart crée un incident à traiter.",
     points=[("Hors ligne", "La saisie fonctionne sans réseau ; l'envoi se fait au retour de la connexion."),
             ("Photos et constats", "Billetage, écarts, observations et photos dans le même relevé."),
             ("Suite automatique", "Un écart significatif devient un incident rattaché au risque de caisse.")],
     sections=[
         ('pourquoi', "Pourquoi les contrôles de caisse comptent", """
<p>Les espèces restent la première cible des détournements, en particulier dans les agences bancaires, les
institutions de microfinance, la distribution et les régies de recettes publiques. Un inventaire inopiné, réalisé
par une personne autre que le caissier, est l'un des contrôles les plus efficaces, à condition d'être fait
régulièrement et documenté.</p>"""),
         ('terrain', "Le relevé terrain", """
<p>Le contrôleur ouvre le relevé sur son téléphone (inventaire de caisse, constat ou visite), saisit le billetage
et le solde théorique, ajoute ses observations et ses photos. Sans réseau, le relevé est conservé sur le téléphone
et envoyé automatiquement au retour de la connexion. Au bureau, le relevé apparaît dans la liste, avec l'écart
calculé.</p>"""),
         ('suite', "Des écarts aux actions", """
<p>Un écart ouvre un incident rattaché au risque de détournement d'espèces, et l'historique des relevés montre les
agences ou les caisses où les écarts se répètent. Les relevés servent de preuves pour le <a
href="/logiciel-controle-permanent">contrôle permanent</a> et l'audit interne.</p>"""),
     ],
     faq=[("Faut-il installer une application ?", "Non, la page de saisie s'ouvre dans le navigateur du téléphone et "
                                                  "reste disponible hors ligne."),
          ("Les photos sont-elles conservées ?", "Oui, avec le relevé, dans l'espace de votre organisation."),
          ("Peut-on faire d'autres relevés que la caisse ?", "Oui : constat sur place et visite d'agence ou de site.")],
     liens=['logiciel-controle-permanent', 'logiciel-detection-fraude', 'logiciel-risque-operationnel', 'logiciel-feuilles-de-travail-audit'],
     blog=['controle-caisse-tresorerie', 'controle-interne-microfinance-sfd-umoa', 'kri-exemples-par-processus'])
