"""Pages « logiciel » — lot A : les grandes fonctions (contrôle interne, GRC, matrice, conformité, audit)."""
MAJ = '2026-12-09'
PAGES = {}


def page(slug, **k):
    k.setdefault('maj', MAJ)
    k['sections'] = [dict(id=i, h2=h, html=t) for i, h, t in k['sections']]
    PAGES[slug] = k


# ---------------------------------------------------------------------------------------------------------------
page('logiciel-controle-interne',
     titre="Logiciel de contrôle interne | Egalyx",
     description="Logiciel de contrôle interne : référentiel de contrôles, campagnes, tests et preuves, contrôles de 1er et 2e niveau, plans d'action et tableau de bord.",
     court="Logiciel de contrôle interne",
     resume="Référentiel de contrôles, campagnes de tests, preuves et plans d'action dans un seul outil.",
     h1="Le logiciel de contrôle interne qui relie risques, contrôles, tests et preuves",
     chapo="Egalyx tient votre référentiel de contrôles à jour, organise les campagnes de tests et d'autoévaluation, "
           "conserve les preuves et transforme chaque défaillance en plan d'action suivi. La direction voit à tout "
           "moment ce qui est contrôlé, par qui, et avec quel résultat.",
     points=[("Un référentiel vivant", "Chaque contrôle est rattaché à un processus et aux risques qu'il couvre, avec "
                                        "son responsable, sa fréquence et sa nature (préventif, détectif, manuel, automatique)."),
             ("Des tests documentés", "Campagnes de tests, échantillons, résultats et pièces justificatives restent "
                                      "attachés au contrôle, avec la trace de qui a fait quoi."),
             ("Des écarts suivis", "Une défaillance ouvre un plan d'action avec responsable, échéance et relances "
                                   "automatiques jusqu'à sa clôture.")],
     sections=[
         ('quoi', "Qu'attend-on d'un logiciel de contrôle interne ?", """
<p>Un dispositif de contrôle interne repose sur trois choses : savoir quels contrôles existent, vérifier qu'ils
fonctionnent, et corriger quand ils ne fonctionnent pas. Tant que tout cela vit dans des classeurs Excel envoyés
par courriel, il est difficile de répondre simplement à des questions pourtant essentielles : quels risques
majeurs ne sont couverts par aucun contrôle ? Quels contrôles n'ont pas été testés cette année ? Quelles
défaillances restent ouvertes ?</p>
<p>Un logiciel de contrôle interne relie ces informations. Le contrôle est rattaché au risque, le test au contrôle,
le plan d'action au test défaillant. Les réponses deviennent immédiates, et le travail d'une année sert de base
à la suivante.</p>"""),
         ('referentiel', "Le référentiel : processus, risques et contrôles rattachés", """
<p>Egalyx part de vos <a href="/logiciel-cartographie-des-risques">risques</a> et de vos processus (avec logigrammes
et organigrammes si vous le souhaitez). Pour chaque contrôle, vous décrivez l'objectif, le responsable, la
fréquence, la nature et les preuves attendues. Une bibliothèque de contrôles types par secteur permet de démarrer
sans page blanche, puis de l'adapter à votre organisation.</p>
<ul><li>contrôles rattachés à un ou plusieurs risques et processus ;</li>
<li>niveau de maîtrise évalué, qui alimente le risque net de la cartographie ;</li>
<li>séparation des tâches et délégations de pouvoirs documentées.</li></ul>"""),
         ('tests', "Campagnes de tests et d'autoévaluation", """
<p>Les <strong>campagnes</strong> regroupent les contrôles à tester sur une période : chaque testeur voit ses
contrôles, renseigne l'échantillon, le résultat et la conclusion, et joint les preuves. Les responsables
opérationnels peuvent aussi répondre à des <a href="/logiciel-autoevaluation-controle-interne">questionnaires
d'autoévaluation</a>, que le contrôle interne revoit ensuite.</p>
<p>Le <a href="/logiciel-controle-permanent">contrôle de 2e niveau</a> dispose de son propre référentiel et de sa
planification, distincts des autocontrôles des métiers, comme l'attendent les régulateurs bancaires.</p>"""),
         ('ecarts', "Des défaillances aux plans d'action", """
<p>Un contrôle jugé inefficace ou un test non concluant ouvre un <a href="/plan-action-correctif-logiciel">plan
d'action</a> : action à mener, responsable, échéance, avancement et preuve de réalisation. Les relances partent
automatiquement et les retards remontent dans le tableau de bord. Les recommandations de l'audit interne, des
commissaires aux comptes et du régulateur rejoignent le même registre.</p>"""),
         ('pilotage', "Le tableau de bord du contrôle interne", """
<p>Taux de couverture des risques majeurs, contrôles testés sur la période, taux d'efficacité, plans d'action en
retard : le tableau de bord se met à jour à chaque saisie. Le rapport au comité d'audit reprend ces chiffres sans
consolidation manuelle, et le rapport annuel exigé par certains régulateurs (UMOA, COBAC, CIMA) peut être
<a href="/logiciel-rapport-controle-interne-reglementaire">pré-rempli</a> à partir du dispositif.</p>"""),
     ],
     faq=[("Quelle est la différence entre contrôle interne et audit interne ?",
           "Le contrôle interne est l'ensemble des dispositifs que l'organisation met en place pour maîtriser ses "
           "activités ; l'audit interne évalue de façon indépendante si ces dispositifs fonctionnent. Egalyx outille "
           "les deux, dans des espaces distincts qui partagent les mêmes risques."),
          ("Peut-on reprendre notre référentiel Excel ?",
           "Oui : risques, contrôles et processus s'importent depuis un fichier Excel, puis se complètent dans l'outil."),
          ("Egalyx convient-il à une PME sans contrôleur interne ?",
           "Oui. Le diagnostic express prépare une première cartographie, des contrôles et un plan d'action à partir "
           "d'un questionnaire simple, et seuls les modules utiles sont activés."),
          ("Les contrôles de 1er et de 2e niveau sont-ils séparés ?",
           "Oui. Les autocontrôles des métiers et le contrôle permanent de 2e niveau ont chacun leur référentiel et "
           "leur planification, avec une vue consolidée pour la direction."),
          ("Faut-il installer un logiciel ?", "Non. Egalyx s'utilise dans le navigateur, sans installation.")],
     liens=['controle-interne-logiciel-pme', 'logiciel-controle-permanent', 'logiciel-autoevaluation-controle-interne', 'logiciel-trois-lignes-de-maitrise'],
     blog=['coso-2013-17-principes-controle-interne', 'controle-premier-deuxieme-niveau', 'evaluer-efficacite-des-controles',
           'tests-de-controle-echantillonnage'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-grc',
     titre="Logiciel GRC : gouvernance, risques, conformité | Egalyx",
     description="Logiciel GRC en français : risques, contrôle interne, audit interne, conformité, incidents et KRI reliés dans un seul outil, pour l'Afrique et la France.",
     court="Logiciel GRC",
     resume="Gouvernance, risques et conformité réunis : une seule source pour les trois lignes de maîtrise.",
     h1="Un logiciel GRC qui réunit risques, contrôle interne, audit et conformité",
     chapo="GRC signifie gouvernance, risques et conformité. Egalyx réunit ces fonctions dans un même outil en "
           "français : les risques de la cartographie, les contrôles qui les couvrent, les audits qui les évaluent, "
           "les incidents qui les révèlent et les obligations qui les encadrent.",
     points=[("Une seule source", "Un risque, ses contrôles, ses incidents, ses indicateurs et les constats d'audit "
                                  "sont liés : plus de chiffres différents d'un service à l'autre."),
             ("Modules à la carte", "Vous n'activez que ce qui vous sert aujourd'hui ; les autres modules s'ajoutent "
                                    "quand le besoin apparaît, sans reprise de données."),
             ("Réglé pour votre pays", "Franc CFA ou euro, SYSCOHADA ou plan comptable général, références UMOA, "
                                       "CEMAC, CIMA, ARTCI, CENTIF, CNIL ou Tracfin.")],
     sections=[
         ('definition', "Qu'est-ce qu'un logiciel GRC ?", """
<p>Un logiciel GRC (gouvernance, risques et conformité) donne à la direction, au risk manager, au contrôle interne,
à la conformité et à l'audit interne un référentiel commun. Sans lui, chaque fonction tient ses propres fichiers :
la cartographie chez le risk manager, les contrôles chez le contrôle interne, les recommandations chez l'audit.
Les mêmes risques sont décrits trois fois, différemment, et personne n'a la vue d'ensemble.</p>
<p>Avec un logiciel GRC, chaque fonction travaille dans son espace, mais sur les mêmes risques. C'est ce qui permet
au comité d'audit de voir, sur un même écran, les risques majeurs, l'efficacité des contrôles et l'avancement des
actions.</p>"""),
         ('modules', "Ce que couvre Egalyx", """
<ul>
<li><strong>Risques</strong> : <a href="/logiciel-cartographie-des-risques">cartographie</a>, cotation brute et
nette, <a href="/logiciel-matrice-des-risques">matrices</a>, <a href="/indicateurs-risques-kri">indicateurs (KRI)</a>,
registre des incidents, <a href="/logiciel-quantification-des-risques">chiffrage des pertes possibles</a>, continuité d'activité ;</li>
<li><strong>Contrôle interne</strong> : référentiel, campagnes de tests, contrôle de 2e niveau, processus et logigrammes ;</li>
<li><strong>Audit interne</strong> : univers d'audit, plan pluriannuel, missions, feuilles de travail, rapports,
<a href="/audit-interne-automatise">analyse de données</a> (63 tests) ;</li>
<li><strong>Conformité</strong> : veille réglementaire, tiers et LCB-FT, criblage des sanctions, dispositif d'alerte,
e-learning de conformité ;</li>
<li><strong>Gouvernance</strong> : tableau de bord de la direction, objectifs stratégiques, rapport au comité d'audit.</li>
</ul>"""),
         ('trois-lignes', "Les trois lignes de maîtrise sur une même base", """
<p>Le modèle des trois lignes de l'IIA distingue les opérationnels (1re ligne), les fonctions de risque et de
conformité (2e ligne) et l'audit interne (3e ligne). Egalyx respecte cette séparation — chaque ligne a ses droits
et ses écrans — et montre en plus qui contrôle quoi : la vue <a href="/logiciel-trois-lignes-de-maitrise">assurance
combinée</a> repère les risques majeurs que personne ne couvre et les doublons de contrôle.</p>"""),
         ('pays', "Pensé pour l'Afrique francophone et la France", """
<p>Chaque organisation choisit son profil réglementaire. En Côte d'Ivoire et dans l'UEMOA : franc CFA, SYSCOHADA,
circulaires de la Commission bancaire, ARTCI, CENTIF. En Afrique centrale : COBAC et règlement CEMAC. En
assurance : code CIMA. En France : euro, plan comptable général, Sapin II, CNIL, Tracfin. Les tests d'analyse de
données, les seuils et les références s'adaptent au profil choisi.</p>"""),
         ('choisir', "Comment choisir son logiciel GRC", """
<p>Commencez par les deux ou trois besoins qui pèsent aujourd'hui (souvent : cartographie, suivi des
recommandations, conformité), vérifiez que l'outil les couvre sur vos propres cas pendant une démonstration, puis
regardez comment il s'étendra. Points à vérifier : langue et références locales, cloisonnement des données entre
filiales, exports Word et Excel pour vos comités, effort de reprise de l'existant. Notre <a href="/blog/cahier-des-charges-logiciel-grc">
modèle de cahier des charges</a> détaille ces critères.</p>"""),
     ],
     faq=[("Que veut dire GRC ?", "Gouvernance, risques et conformité : l'ensemble des dispositifs qui permettent à "
                                  "une organisation de fixer ses objectifs, maîtriser ses risques et respecter ses obligations."),
          ("Faut-il acheter tous les modules ?", "Non. Les modules s'activent un par un selon vos besoins."),
          ("Egalyx gère-t-il plusieurs filiales ?", "Oui : pays, pôles, directions et filiales dans un même espace, "
                                                    "avec des accès cloisonnés et une vue consolidée pour le groupe."),
          ("Les données sont-elles protégées ?", "Les données de chaque organisation sont cloisonnées, les informations "
                                                 "sensibles chiffrées, et l'accès est protégé par double authentification ou SSO."),
          ("Combien de temps pour démarrer ?", "Quelques jours pour une première cartographie importée ; l'extension "
                                               "aux autres fonctions se fait ensuite module par module.")],
     liens=['logiciel-gestion-des-risques', 'logiciel-controle-interne', 'logiciel-audit-interne', 'logiciel-conformite'],
     blog=['cahier-des-charges-logiciel-grc', 'grc-excel-ou-logiciel-quand-changer', 'deployer-logiciel-grc-30-jours',
           'demo-logiciel-grc-questions-a-poser'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-matrice-des-risques',
     titre="Logiciel de matrice des risques 5x5 | Egalyx",
     description="Matrice des risques et matrice de criticité générées automatiquement : impact × probabilité, risque brut et net, priorisation et export pour le comité.",
     court="Matrice des risques",
     resume="Matrices de criticité brute et nette, priorisation et vue d'un risque, mises à jour à chaque évaluation.",
     h1="La matrice des risques se dessine toute seule, à jour à chaque évaluation",
     chapo="Dans Egalyx, la matrice de criticité n'est plus un graphique refait à la main avant chaque comité : elle "
           "se met à jour dès qu'un risque est évalué. Matrice nette, matrice brute contre nette, matrice de "
           "priorisation et position d'un risque précis, prêtes à présenter.",
     points=[("Lisible", "Chaque risque est une étiquette rangée dans sa case, sans chevauchement, avec une légende "
                         "qui compte les risques par niveau."),
             ("Brut et net", "La couleur montre le risque brut, la bordure le risque net : on voit d'un coup d'œil "
                             "l'effet des contrôles."),
             ("Prête pour le comité", "Les matrices s'intègrent aux rapports et aux exports ; aucune consolidation à faire.")],
     sections=[
         ('principe', "Le principe de la matrice impact × probabilité", """
<p>La matrice des risques croise l'<strong>impact</strong> d'un événement (de négligeable à critique) et sa
<strong>probabilité</strong> (de très rare à très probable), chacun noté de 1 à 5. Le produit donne un score de 1 à
25, classé en quatre niveaux : faible (1 à 4), moyen (5 à 10), élevé (11 à 16) et critique (17 à 25). C'est l'outil
le plus utilisé pour hiérarchiser les risques et décider où agir en premier.</p>"""),
         ('quatre', "Quatre matrices, quatre usages", """
<ul>
<li><strong>Matrice des risques</strong> : position de chaque risque, couleur selon le niveau net, après contrôles ;</li>
<li><strong>Matrice de criticité</strong> : couleur selon le risque brut et bordure selon le risque net, pour montrer
l'effet du dispositif de maîtrise ;</li>
<li><strong>Matrice de priorisation</strong> : score net croisé avec le niveau de maîtrise, en quatre zones (sous
contrôle, à surveiller, à améliorer, urgent) ;</li>
<li><strong>Position d'un risque</strong> : un risque mis en évidence parmi tous les autres, pour une fiche ou un comité.</li>
</ul>"""),
         ('brut-net', "Risque brut, risque net : ce que la matrice doit montrer", """
<p>Le risque brut est évalué sans tenir compte des contrôles ; le risque net, après. Un écart important entre les
deux signifie que les contrôles portent beaucoup de poids : s'ils défaillent, le risque remonte. Dans Egalyx, le
niveau de maîtrise vient des contrôles rattachés et de leurs tests, pas d'une simple estimation, ce qui rend la
matrice nette défendable devant l'audit et le régulateur.</p>"""),
         ('echelles', "Vos échelles, vos seuils", """
<p>Décrivez vos échelles d'impact par type de conséquence (financière, réglementaire, humaine, réputation)
dans votre méthodologie, pour que chacun cote de la même façon. Pour aller au-delà de la matrice qualitative, le
<a href="/logiciel-quantification-des-risques">chiffrage des risques</a> estime la perte moyenne et la perte d'une
année sur vingt en francs CFA ou en euros.</p>"""),
     ],
     faq=[("Quelle taille de matrice choisir ?", "La matrice 5 × 5 est la plus répandue : assez fine pour distinguer "
                                                 "les risques, assez simple pour que tout le monde cote de la même façon."),
          ("La matrice se met-elle à jour automatiquement ?", "Oui, à chaque évaluation ou réévaluation d'un risque."),
          ("Peut-on exporter la matrice ?", "Oui, elle figure dans les rapports et peut être téléchargée en image."),
          ("Quelle différence entre matrice des risques et cartographie des risques ?",
           "La cartographie est l'inventaire complet des risques avec leurs causes, contrôles et actions ; la "
           "matrice en est la représentation graphique.")],
     liens=['logiciel-cartographie-des-risques', 'logiciel-quantification-des-risques', 'logiciel-gestion-des-risques', 'indicateurs-risques-kri'],
     blog=['matrice-criticite-risques-5x5', 'risque-brut-risque-net-calcul', 'appetence-au-risque-definir'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-conformite',
     titre="Logiciel de conformité réglementaire | Egalyx",
     description="Logiciel de conformité : veille réglementaire, plan de contrôle, LCB-FT, criblage des sanctions, alerte, e-learning et preuves pour vos régulateurs.",
     court="Logiciel de conformité",
     resume="Veille, obligations, contrôles de conformité, LCB-FT, alerte et formation au même endroit.",
     h1="Le logiciel de conformité qui transforme les textes en contrôles et en preuves",
     chapo="Un nouveau texte arrive : qui est concerné, quelles obligations, quels contrôles, quelles actions ? "
           "Egalyx suit chaque obligation de la veille jusqu'à la preuve, et réunit la LCB-FT, le dispositif "
           "d'alerte et la formation des équipes dans le même outil.",
     points=[("De la veille à l'action", "Chaque texte suivi a ses impacts, ses actions de mise en conformité et ses "
                                         "contrôles associés."),
             ("Les grands dispositifs", "LCB-FT, criblage des sanctions, anticorruption, alerte, données "
                                        "personnelles : les registres attendus sont prêts."),
             ("Des preuves", "Contrôles réalisés, formations suivies, alertes traitées : tout est daté et justifié.")],
     sections=[
         ('pourquoi', "Pourquoi un logiciel de conformité ?", """
<p>La conformité se juge sur des preuves. Lors d'un contrôle de la Commission bancaire, de la COBAC, de l'ARTCI ou
de l'AFA, il ne suffit pas d'avoir une procédure : il faut montrer qu'elle est appliquée, contrôlée et mise à jour.
Un logiciel de conformité garde cette trace sans effort supplémentaire, parce que la preuve est produite au moment
où le travail est fait.</p>"""),
         ('veille', "Veille réglementaire et plan de contrôle", """
<p>La <a href="/logiciel-veille-reglementaire">veille réglementaire</a> recense les textes applicables, leur date
d'effet et les directions concernées. Pour chaque texte, vous décrivez l'impact, les actions de mise en conformité
et les contrôles qui vérifieront l'application. Le plan de contrôle de conformité est ensuite exécuté et suivi
comme tout contrôle de 2e niveau.</p>"""),
         ('dispositifs', "LCB-FT, sanctions, anticorruption, alerte", """
<ul>
<li><strong>Tiers et LCB-FT</strong> : connaissance du client et du fournisseur, niveau de vigilance,
<a href="/logiciel-criblage-sanctions">criblage des listes de sanctions</a> ;</li>
<li><strong>Anticorruption</strong> : <a href="/logiciel-anticorruption">cartographie des risques de corruption</a>,
évaluation des tiers, contrôles comptables ;</li>
<li><strong>Alerte</strong> : <a href="/logiciel-dispositif-alerte">signalements confidentiels</a> avec accusé de
réception et délais suivis ;</li>
<li><strong>Données personnelles</strong> : risques et contrôles sur les traitements (<a href="/conformite-rgpd-logiciel">RGPD, ARTCI</a>).</li>
</ul>"""),
         ('former', "Former et sensibiliser", """
<p>Le module d'e-learning de conformité propose des parcours en ligne avec quiz (LCB-FT, anticorruption, données
personnelles, cybersécurité), des campagnes par public, des relances et le suivi des taux de réalisation : une
preuve directe de la formation des collaborateurs, souvent demandée par les régulateurs.</p>"""),
     ],
     faq=[("Egalyx suit-il les textes de l'UEMOA et de la CEMAC ?", "Oui : le profil réglementaire de chaque "
                                                                   "organisation fixe les références (Commission bancaire, COBAC, CIMA, CENTIF, ARTCI, ou textes français)."),
          ("Peut-on y gérer la LCB-FT ?", "Oui, avec la connaissance des tiers, la vigilance, le criblage des "
                                          "sanctions et la procédure de déclaration de soupçon."),
          ("Le dispositif d'alerte est-il confidentiel ?", "Oui : lien public, accusé de réception, accès restreint "
                                                           "aux personnes habilitées et suivi des délais."),
          ("Peut-on prouver la formation des équipes ?", "Oui : taux de réalisation, résultats des quiz et attestations "
                                                         "par collaborateur.")],
     liens=['logiciel-veille-reglementaire', 'logiciel-criblage-sanctions', 'logiciel-dispositif-alerte', 'conformite-ohada-logiciel'],
     blog=['logiciel-conformite-reglementaire-choisir', 'plan-de-controle-conformite', 'responsable-conformite-missions',
           'veille-reglementaire-organiser'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-risque-operationnel',
     titre="Logiciel de gestion du risque opérationnel | Egalyx",
     description="Risque opérationnel : cartographie, collecte des incidents et des pertes, analyse des causes, KRI, plans d'action et continuité d'activité.",
     court="Risque opérationnel",
     resume="Cartographie, base incidents et pertes, KRI et plans d'action pour le risque opérationnel.",
     h1="Gérer le risque opérationnel : cartographie, incidents, pertes et indicateurs reliés",
     chapo="Fraudes, erreurs, pannes, défaillances de prestataires, accidents : le risque opérationnel se mesure "
           "autant par ce qui pourrait arriver que par ce qui arrive. Egalyx relie la cartographie, la base des "
           "incidents et des pertes, les indicateurs et les plans d'action.",
     points=[("Base incidents", "Déclaration, qualification, coût, analyse des causes et rattachement au risque et "
                                "aux contrôles concernés."),
             ("Indicateurs d'alerte", "Des KRI avec seuils et alertes pour voir le risque monter avant l'incident."),
             ("Retour sur la cartographie", "Un incident significatif conduit à réévaluer le risque et à renforcer "
                                            "les contrôles, avec un plan d'action suivi.")],
     sections=[
         ('definition', "Le risque opérationnel en pratique", """
<p>Le risque opérationnel est le risque de pertes dues à des processus, des personnes ou des systèmes inadéquats ou
défaillants, ou à des événements extérieurs. Pour une banque ou une institution de microfinance, c'est une exigence
prudentielle ; pour toute autre organisation, c'est souvent la principale source de pertes évitables.</p>"""),
         ('incidents', "Collecter les incidents et les pertes", """
<p>Chaque incident est déclaré avec sa date, sa description, son coût direct et indirect, ses causes et le risque
de la cartographie auquel il se rattache. Les incidents peuvent aussi naître d'un signalement d'un collaborateur
ou d'une anomalie détectée par l'<a href="/logiciel-detection-fraude">analyse de données</a>. L'escalade vers le
bon niveau de décision se fait selon la gravité.</p>"""),
         ('mesurer', "Mesurer : KRI et chiffrage", """
<p>Les <a href="/indicateurs-risques-kri">indicateurs de risque</a> (écarts de caisse, opérations forcées, comptes
inactifs réactivés, incidents informatiques…) sont saisis ou calculés à chaque période, avec un seuil d'alerte et
un seuil critique. Le <a href="/logiciel-quantification-des-risques">chiffrage des risques</a> estime la perte
moyenne et la perte d'une année sur vingt à partir de vos fréquences et de vos montants.</p>"""),
         ('continuite', "Continuité d'activité", """
<p>Pour les scénarios les plus graves (panne du système central, sinistre, indisponibilité d'un prestataire), le
module de continuité d'activité réunit l'analyse d'impact, les plans de continuité, les exercices et le suivi des
actions qui en découlent.</p>"""),
     ],
     faq=[("Quelle différence entre risque opérationnel et incident ?", "Le risque est l'événement possible ; "
                                                                        "l'incident est sa réalisation. Les incidents servent à vérifier et ajuster la cotation des risques."),
          ("Peut-on rattacher un incident à plusieurs risques ?", "Un incident est rattaché à un risque principal et "
                                                                  "aux contrôles qui ont défailli."),
          ("Egalyx calcule-t-il des pertes potentielles ?", "Oui, le module de chiffrage simule les pertes à partir "
                                                            "d'une fréquence et d'un montant habituel et extrême.")],
     liens=['logiciel-gestion-des-risques', 'indicateurs-risques-kri', 'logiciel-quantification-des-risques', 'logiciel-detection-fraude'],
     blog=['base-incidents-collecte-pertes', 'analyse-causes-racines-incident', 'logiciel-gestion-incidents-operationnels',
           'kri-exemples-par-processus'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-controle-permanent',
     titre="Logiciel de contrôle permanent (2e niveau) | Egalyx",
     description="Contrôle permanent de 2e niveau : référentiel, plan de contrôle, exécution, résultats, anomalies et plans d'action, distinct des autocontrôles métiers.",
     court="Contrôle permanent",
     resume="Référentiel, planification et exécution des contrôles de 2e niveau, avec suivi des anomalies.",
     h1="Le contrôle permanent de 2e niveau, planifié, exécuté et prouvé",
     chapo="Les régulateurs bancaires demandent un contrôle permanent indépendant des opérationnels. Egalyx donne "
           "au contrôle de 2e niveau son propre référentiel, son plan de contrôle et ses résultats, tout en "
           "s'appuyant sur les mêmes risques que les autres fonctions.",
     points=[("Un référentiel propre", "Contrôles de 2e niveau distincts des autocontrôles, avec méthode, "
                                       "échantillon et fréquence."),
             ("Un plan exécuté", "Planification par période et par contrôleur, résultats et preuves attachés."),
             ("Des anomalies suivies", "Chaque anomalie ouvre une action corrective avec responsable et échéance.")],
     sections=[
         ('niveaux', "Premier et deuxième niveau : qui fait quoi ?", """
<p>Le contrôle de 1er niveau est réalisé par les opérationnels et leur hiérarchie au quotidien (autocontrôle,
double validation). Le contrôle de 2e niveau est réalisé par une fonction indépendante des opérations, qui vérifie
que les contrôles de 1er niveau sont effectués et efficaces. Les circulaires de la Commission bancaire de l'UMOA et
le règlement COBAC sur le contrôle interne demandent cette séparation.</p>"""),
         ('planifier', "Planifier et exécuter", """
<p>Le plan de contrôle fixe, pour chaque contrôle de 2e niveau, sa fréquence, son périmètre (agences, directions,
filiales) et le contrôleur. À l'exécution, le contrôleur renseigne l'échantillon, les résultats et la conclusion,
et joint les pièces. Les <a href="/logiciel-controle-de-caisse">contrôles sur le terrain</a> (inventaire de caisse,
visite d'agence) se saisissent sur téléphone, même sans réseau.</p>"""),
         ('resultats', "Résultats, anomalies et reporting", """
<p>Les résultats alimentent le niveau de maîtrise des risques dans la cartographie. Les anomalies deviennent des
actions suivies dans le même registre que les recommandations d'audit. Le reporting au comité des risques et le
<a href="/logiciel-rapport-controle-interne-reglementaire">rapport annuel de contrôle interne</a> reprennent ces
chiffres.</p>"""),
     ],
     faq=[("Le contrôle permanent voit-il les autocontrôles des métiers ?", "Oui, en lecture : il peut vérifier "
                                                                           "qu'ils sont faits et en tester l'efficacité."),
          ("Peut-on contrôler plusieurs agences ou filiales ?", "Oui, le périmètre de chaque contrôle se règle par "
                                                                "entité, avec une vue consolidée."),
          ("Les contrôles peuvent-ils se faire hors connexion ?", "Oui pour les relevés terrain (caisse, constat, "
                                                                  "visite), envoyés au retour du réseau.")],
     liens=['logiciel-controle-interne', 'logiciel-trois-lignes-de-maitrise', 'logiciel-controle-de-caisse', 'logiciel-rapport-controle-interne-reglementaire'],
     blog=['controle-premier-deuxieme-niveau', 'circulaire-03-2017-cb-c-controle-interne-banques-umoa',
           'reglement-cobac-r-2016-04-controle-interne', 'fiche-de-poste-controleur-interne'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-planification-audit',
     titre="Logiciel de planification d'audit interne | Egalyx",
     description="Plan d'audit fondé sur les risques : univers d'audit, priorisation, plan pluriannuel, charge des auditeurs et suivi de réalisation pour le comité.",
     court="Plan d'audit",
     resume="Univers d'audit, plan pluriannuel fondé sur les risques et suivi de réalisation.",
     h1="Construire et suivre un plan d'audit fondé sur les risques",
     chapo="Le plan d'audit doit pouvoir se justifier devant le comité : pourquoi cette entité cette année, et pas "
           "celle-là ? Egalyx rapproche l'univers d'audit, la cartographie des risques et l'historique des missions "
           "pour bâtir un plan pluriannuel défendable, puis en suivre la réalisation.",
     points=[("Univers d'audit", "Directions, processus, filiales, projets et systèmes auditables, recensés une fois."),
             ("Priorisation", "Risque résiduel, ancienneté du dernier audit et incidents récents rapprochés pour chaque entité."),
             ("Suivi", "Missions prévues, en cours et réalisées, charge par auditeur et écarts au plan.")],
     sections=[
         ('univers', "L'univers d'audit", """
<p>L'univers d'audit recense tout ce qui peut être audité. Chaque entité est reliée aux risques de la
<a href="/logiciel-cartographie-des-risques">cartographie</a> qui la concernent et à l'historique de ses
missions. C'est la base d'un plan d'audit fondé sur les risques, tel que le demandent les Normes mondiales d'audit
interne de l'IIA.</p>"""),
         ('plan', "Du classement des entités au plan pluriannuel", """
<p>Les entités sont classées selon leur niveau de risque et le temps écoulé depuis le dernier audit. Vous en tirez
un plan sur trois à cinq ans, puis le programme de l'année, avec la charge prévue par auditeur. Les demandes de la
direction générale et du comité s'ajoutent comme missions spéciales, sans perdre la logique du plan.</p>"""),
         ('suivi', "Suivre la réalisation", """
<p>Chaque mission du plan est suivie de la lettre de mission au rapport. Le taux de réalisation du plan, les
reports et leurs motifs figurent dans le <a href="/logiciel-reporting-comite-audit">rapport au comité d'audit</a>.
La couverture des risques majeurs par les missions est visible d'un coup d'œil.</p>"""),
     ],
     faq=[("Sur combien d'années planifier ?", "Souvent trois à cinq ans pour l'univers complet, avec un programme "
                                              "annuel ajusté chaque année."),
          ("Peut-on ajouter une mission en cours d'année ?", "Oui, elle est signalée comme hors plan et son impact "
                                                             "sur la charge est visible."),
          ("Le plan est-il relié à la cartographie ?", "Oui : un risque qui monte dans la cartographie fait remonter "
                                                       "les entités concernées dans la priorisation.")],
     liens=['logiciel-audit-interne', 'logiciel-feuilles-de-travail-audit', 'logiciel-reporting-comite-audit', 'logiciel-cartographie-des-risques'],
     blog=['plan-audit-fonde-sur-les-risques', 'univers-audit-construire', 'audit-interne-frequence-planification',
           'charte-audit-interne-modele'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-feuilles-de-travail-audit',
     titre="Logiciel de feuilles de travail d'audit | Egalyx",
     description="Papiers de travail d'audit en ligne : programme de travail, tests, échantillons, pièces, revue et constats reliés au rapport final.",
     court="Feuilles de travail d'audit",
     resume="Programme de travail, tests, preuves, revue et constats documentés en ligne.",
     h1="Des feuilles de travail d'audit complètes, revues et reliées au rapport",
     chapo="Les papiers de travail prouvent ce que l'auditeur affirme. Dans Egalyx, chaque test documente son "
           "objectif, sa population, son échantillon, son résultat et sa conclusion, avec les pièces jointes, la revue "
           "du chef de mission et le lien vers le constat.",
     points=[("Structurées", "Objectif, population, échantillon, résultat, conclusion : la même structure pour chaque test."),
             ("Revues", "Le chef de mission revoit, commente et valide ; l'historique est conservé."),
             ("Reliées", "Un test non concluant devient un constat, puis une recommandation, sans ressaisie.")],
     sections=[
         ('programme', "Du programme de travail aux tests", """
<p>Le programme de travail découle de la prise de connaissance et des risques de l'entité auditée. Chaque étape
du programme devient une feuille de travail. Les programmes et checklists se réutilisent d'une mission à l'autre,
ce qui fait gagner du temps et harmonise les pratiques de l'équipe.</p>"""),
         ('preuves', "Preuves et échantillons", """
<p>Les pièces justificatives (extraits, captures, fichiers) sont attachées au test. Pour les populations
importantes, l'<a href="/audit-interne-automatise">analyse de données</a> teste 100 % des opérations et verse ses
résultats dans la feuille de travail. Les <a href="/logiciel-controle-de-caisse">relevés terrain</a> (inventaire,
constat, photos) se joignent aussi.</p>"""),
         ('constats', "Des constats bien rédigés", """
<p>Le constat suit la structure fait, critère, cause, conséquence, recommandation. L'assistant d'intelligence
artificielle, activable par organisation, peut proposer un premier jet à partir des notes ; l'auditeur relit et
décide. Le rapport s'exporte en Word ou en PDF.</p>"""),
     ],
     faq=[("Qui peut voir les feuilles de travail ?", "L'équipe de la mission et les personnes habilitées de l'audit "
                                                  "interne ; les audités ne voient que ce qui leur est communiqué."),
          ("Peut-on joindre des fichiers volumineux ?", "Oui, les pièces justificatives sont stockées avec la mission."),
          ("Plusieurs auditeurs peuvent-ils travailler en même temps ?", "Oui, chacun sur ses feuilles de travail, "
                                                                          "avec une vue d'avancement pour le chef de mission.")],
     liens=['logiciel-audit-interne', 'logiciel-planification-audit', 'audit-interne-automatise', 'plan-action-correctif-logiciel'],
     blog=['feuille-de-travail-audit-documenter', 'programme-de-travail-audit', 'rediger-constat-audit-critere-cause-consequence',
           'preuves-audit-gestion-documentaire'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-reporting-comite-audit',
     titre="Reporting au comité d'audit et des risques | Egalyx",
     description="Rapport au comité d'audit prêt à présenter : avancement du plan, constats majeurs, recommandations en retard, risques majeurs et KRI.",
     court="Reporting comité d'audit",
     resume="Le rapport au comité d'audit produit à partir des données, sans consolidation manuelle.",
     h1="Le rapport au comité d'audit, prêt à présenter sans consolidation",
     chapo="Préparer le comité d'audit prend souvent plusieurs jours de consolidation. Dans Egalyx, le rapport est "
           "produit à partir des données déjà saisies : avancement du plan, constats majeurs, recommandations en "
           "retard, risques principaux et indicateurs.",
     points=[("Chiffres justes", "Le rapport reprend les données du jour, sans copier-coller entre fichiers."),
             ("Lisible", "Une synthèse pour les administrateurs, le détail en annexe."),
             ("Prêt à diffuser", "À imprimer ou à exporter, à compléter avec vos commentaires avant envoi.")],
     sections=[
         ('contenu', "Ce que contient le rapport", """
<ul><li>avancement du <a href="/logiciel-planification-audit">plan d'audit</a> et missions reportées ;</li>
<li>constats majeurs de la période et réponses de la direction ;</li>
<li>taux de mise en œuvre des recommandations et liste des retards ;</li>
<li>risques majeurs, évolution des <a href="/indicateurs-risques-kri">indicateurs</a> et incidents significatifs ;</li>
<li>pour le comité des risques : <a href="/logiciel-matrice-des-risques">matrices</a> et couverture par les trois lignes.</li></ul>"""),
         ('direction', "Le tableau de bord de la direction", """
<p>Le module de pilotage donne à la direction générale un tableau de bord stratégique : objectifs, risques qui les
menacent, indicateurs et actions. La synthèse est produite par des règles explicites à partir des chiffres : elle
est reproductible et vérifiable.</p>"""),
     ],
     faq=[("Peut-on compléter le rapport ?", "Oui : les chiffres viennent de l'outil, vos commentaires et votre analyse s'ajoutent avant diffusion."),
          ("Le rapport couvre-t-il plusieurs filiales ?", "Oui, avec une vue consolidée et le détail par entité."),
          ("L'OHADA impose-t-elle un comité d'audit ?", "L'Acte uniforme révisé l'impose aux sociétés anonymes faisant "
                                                         "appel public à l'épargne ; beaucoup d'autres organisations s'en dotent volontairement.")],
     liens=['gouvernance-entreprise-logiciel', 'logiciel-planification-audit', 'logiciel-pilotage-strategique-risques', 'logiciel-audit-interne'],
     blog=['tableau-de-bord-comite-audit-indicateurs', 'ohada-comite-audit-societe-anonyme', 'comite-des-risques-role',
           'comite-audit-france-missions-code-commerce'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-autoevaluation-controle-interne',
     titre="Logiciel d'autoévaluation du contrôle interne | Egalyx",
     description="Campagnes d'autoévaluation du contrôle interne : questionnaires en ligne, relances, revue des réponses, pièces et plans d'action sur les écarts.",
     court="Autoévaluation du contrôle interne",
     resume="Questionnaires d'autoévaluation en ligne, relances, revue et plans d'action.",
     h1="L'autoévaluation du contrôle interne, sans courriels ni fichiers à consolider",
     chapo="Faire évaluer leurs contrôles par les responsables opérationnels est le moyen le plus rapide de couvrir "
           "toute l'organisation. Egalyx diffuse les questionnaires, suit les réponses, rassemble les pièces, et "
           "ouvre un plan d'action sur chaque écart.",
     points=[("Questionnaires en ligne", "Par processus, par entité ou par thème, avec pièces justificatives."),
             ("Taux de réponse suivi", "On voit en direct qui a répondu, qui est en retard, et on relance les retardataires."),
             ("Revue par le contrôle interne", "Les réponses sont revues, contestées ou validées avant d'alimenter la cartographie.")],
     sections=[
         ('principe', "Le principe de l'autoévaluation", """
<p>L'autoévaluation (en anglais « control self-assessment ») demande aux responsables de dire si leurs contrôles
sont en place et efficaces, et de le justifier. Elle ne remplace pas les tests indépendants, mais elle couvre
large, responsabilise les métiers et oriente les tests du contrôle interne vers les zones fragiles.</p>"""),
         ('campagne', "Une campagne en pratique", """
<p>Le contrôle interne choisit le questionnaire, le périmètre et l'échéance. Chaque répondant retrouve le
questionnaire dans son espace, répond et joint ses pièces. Les réponses « non » ou « partiellement » ouvrent des
<a href="/plan-action-correctif-logiciel">plans d'action</a>. Les résultats se comparent d'une campagne à l'autre,
ce qui montre les progrès entité par entité.</p>"""),
     ],
     faq=[("Les répondants ont-ils besoin d'un compte ?", "Les collaborateurs répondent avec leur compte ; un tiers "
                                                         "externe peut répondre par un lien personnel via le portail tiers."),
          ("Peut-on reprendre nos questionnaires existants ?", "Oui, les questions se créent ou s'importent."),
          ("L'autoévaluation suffit-elle ?", "Non : elle complète les tests indépendants de 2e niveau et l'audit interne.")],
     liens=['logiciel-controle-interne', 'logiciel-controle-permanent', 'controle-interne-logiciel-pme', 'logiciel-gestion-des-tiers'],
     blog=['evaluer-efficacite-des-controles', 'controle-interne-pme-sans-equipe-dediee', 'culture-du-risque-sensibilisation'])
