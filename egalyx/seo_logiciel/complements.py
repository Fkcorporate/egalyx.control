"""Compléments propres à chaque page « logiciel » : une section de mise en œuvre concrète et deux questions de plus.
Chaque texte est spécifique à sa page (aucun bloc répété d'une page à l'autre)."""

COMPLEMENTS = {
    'logiciel-veille-reglementaire': (
        ('exemple', "Un exemple : une nouvelle circulaire du régulateur", """
<p>Une circulaire de la Commission bancaire modifie les exigences de gouvernance. Le responsable conformité
l'enregistre avec sa date d'effet, rattache les directions concernées (direction générale, risques, audit,
secrétariat du conseil) et décrit l'impact : composition des comités, contenu des rapports, délais. Trois actions
sont ouvertes, chacune avec un responsable et une échéance. Quand elles sont closes, un contrôle annuel vérifie
que les comités se réunissent bien au rythme prévu et que les procès-verbaux existent. Lors de l'inspection
suivante, la trace complète, du texte à la preuve, est disponible en quelques clics.</p>
<p>Le registre sert aussi en sens inverse : avant de lancer une nouvelle activité ou un nouveau produit, une
recherche dans les textes suivis montre les obligations à prévoir dès la conception.</p>"""),
        [("Comment éviter de rater une date d'effet ?", "Chaque texte porte sa date d'effet et ses actions leurs échéances ; "
                                                         "les rappels partent avant et après la date limite."),
         ("La veille est-elle reliée à la cartographie ?", "Oui : un texte peut être rattaché au risque de non-conformité "
                                                           "qu'il concerne, ce qui alimente la cotation de ce risque.")]),
    'logiciel-pilotage-strategique-risques': (
        ('exemple', "Un exemple : l'ouverture d'une nouvelle filiale", """
<p>La direction se fixe l'objectif d'ouvrir une filiale dans un pays voisin avant la fin de l'année. L'objectif
est enregistré avec son responsable, sa cible et ses étapes. Quatre risques de la cartographie lui sont rattachés :
retard d'obtention de l'agrément, recrutement des personnes clés, non-conformité aux règles locales de change,
dépassement du budget. Deux indicateurs suivent l'avancement réel : nombre de postes clés pourvus et écart au
budget de lancement.</p>
<p>Au comité de direction de mars, l'objectif est à 40 % d'avancement mais le risque d'agrément est passé en
critique : le tableau de bord le montre en tête, avec l'action prévue pour y répondre. La discussion porte sur les
décisions à prendre, pas sur la consolidation des chiffres.</p>"""),
        [("Combien d'objectifs suivre ?", "Mieux vaut peu d'objectifs, ceux du plan stratégique : cinq à dix suffisent "
                                          "en général pour une direction générale."),
         ("Les risques stratégiques sont-ils différents des autres ?", "Ils figurent dans la même cartographie, mais sont "
                                                                       "reliés aux objectifs et suivis au niveau de la direction.")]),
    'logiciel-reporting-comite-audit': (
        ('preparer', "Préparer un comité en une matinée", """
<p>Sans outil, la préparation d'un comité d'audit commence souvent deux semaines avant : demande des chiffres aux
équipes, relances, consolidation dans un classeur, mise en forme dans une présentation, vérification des écarts
entre versions. Avec Egalyx, les chiffres sont déjà là, parce que chaque mission, chaque recommandation et chaque
risque est mis à jour au fil du travail.</p>
<p>Le responsable de l'audit ouvre le rapport, vérifie les points saillants, ajoute son analyse et ses messages
clés, puis le diffuse. Les administrateurs disposent d'une synthèse courte, avec le détail en annexe pour ceux qui
veulent approfondir. Les décisions du comité (report d'une mission, acceptation d'un risque, demande de
contre-audit) sont notées et suivies jusqu'au comité suivant.</p>"""),
        [("À quelle fréquence réunir le comité d'audit ?", "Le plus souvent quatre fois par an, avec un point annuel sur "
                                                            "le plan d'audit et le rapport de contrôle interne."),
         ("Le comité des risques peut-il avoir son propre rapport ?", "Oui : risques majeurs, indicateurs, incidents et "
                                                                     "matrices, sans les détails de l'audit.")]),
    'logiciel-audit-interne-ong': (
        ('bailleurs', "Répondre aux exigences des bailleurs sans tout reconstruire", """
<p>Chaque bailleur a ses procédures : seuils d'achat, nombre de devis, règles d'éligibilité, rapports d'audit
annuels, clauses anticorruption et antiterrorisme. Dans Egalyx, ces règles deviennent des contrôles rattachés au
projet : vérification des devis pour chaque achat au-delà du seuil, revue mensuelle des dépenses, criblage des
nouveaux partenaires et fournisseurs. Les résultats de ces contrôles constituent la preuve que demandera
l'auditeur du bailleur.</p>
<p>À la fin du projet, l'historique complet (contrôles, anomalies, alertes traitées, recommandations closes) est
disponible pour le rapport de clôture et pour la préparation des projets suivants.</p>"""),
        [("Comment traiter une dépense jugée inéligible ?", "Comme une anomalie : justification, décision, éventuel "
                                                              "remboursement et action pour éviter la répétition, le tout tracé."),
         ("Les partenaires locaux peuvent-ils être évalués à distance ?", "Oui, avec le portail tiers : ils répondent "
                                                                         "au questionnaire et déposent leurs pièces par un lien personnel.")]),
    'logiciel-grc-cemac': (
        ('demarrer', "Démarrer depuis Douala, Libreville ou Brazzaville", """
<p>Egalyx s'utilise dans le navigateur : il n'y a rien à installer sur vos serveurs. La démonstration et la mise
en route se font à distance, sur vos propres cas. Le profil réglementaire de l'organisation est réglé pour
l'Afrique centrale (franc CFA d'Afrique centrale, COBAC, règlement CEMAC sur la LBC/FT, SYSCOHADA, CIMA pour les
assureurs). La première cartographie peut être importée depuis votre fichier Excel ou préparée à partir des
bibliothèques sectorielles.</p>
<p>Pour un groupe présent dans plusieurs pays de la CEMAC et de l'UEMOA, chaque filiale garde ses références
locales, et la direction du groupe dispose d'une vue consolidée.</p>"""),
        [("Les montants peuvent-ils être consolidés entre XAF et XOF ?", "Les deux francs CFA ont la même parité avec "
                                                                          "l'euro ; chaque filiale garde sa monnaie dans ses données."),
         ("Le rapport COBAC est-il disponible ?", "Oui, le rapport sur le contrôle interne au format COBAC est pré-rempli "
                                                  "à partir du dispositif.")]),
    'logiciel-rapport-controle-interne-reglementaire': (
        ('calendrier', "Un rapport qui se prépare toute l'année", """
<p>Le rapport annuel est difficile quand l'information est dispersée : les missions dans les dossiers de l'audit,
les incidents dans la messagerie, les plans d'action dans des tableaux. Quand le dispositif vit dans Egalyx, le
rapport devient un état de fin d'année : le nombre de missions réalisées, les recommandations émises et closes,
les incidents significatifs et les actions terminées sont déjà comptés.</p>
<p>Il reste le travail qui demande votre jugement : appréciation globale du dispositif, faiblesses majeures et
mesures prises, perspectives pour l'année suivante. Ces parties sont signalées dans le document pour qu'aucune ne
soit oubliée avant la validation par le conseil.</p>"""),
        [("Qui valide le rapport ?", "Selon les textes, le conseil d'administration ou son comité d'audit, avant envoi au "
                                     "régulateur ; Egalyx prépare le document, la validation reste la vôtre."),
         ("Peut-on reprendre le rapport de l'an dernier ?", "Les chiffres de l'année sont recalculés ; vos analyses "
                                                             "rédigées l'an passé peuvent servir de base.")]),
    'logiciel-audit-qualite': (
        ('indicateurs', "Mesurer la performance de la fonction d'audit", """
<p>Une fonction d'audit se pilote avec quelques indicateurs simples : taux de réalisation du plan, délai entre la
fin des travaux et l'envoi du rapport, taux de mise en œuvre des recommandations, satisfaction des audités,
formation des auditeurs. Egalyx les calcule à partir des missions et des recommandations, sans saisie
supplémentaire.</p>
<p>L'autoévaluation annuelle de la fonction s'appuie sur ces chiffres et sur la grille des Normes mondiales :
indépendance, compétences, méthode, communication des résultats. Les points faibles deviennent des actions
d'amélioration suivies, et l'évaluateur externe dispose d'un dossier prêt le moment venu.</p>"""),
        [("Quand faire l'évaluation externe ?", "Les Normes mondiales de l'IIA demandent une évaluation externe au moins "
                                                "tous les cinq ans."),
         ("Les audits qualité et les audits internes partagent-ils les mêmes processus ?", "Oui, les deux s'appuient sur "
                                                                                           "le référentiel de processus de l'organisation.")]),
    'logiciel-autoevaluation-controle-interne': (
        ('questions', "Écrire de bonnes questions d'autoévaluation", """
<p>Une bonne question porte sur un contrôle précis et demande une preuve : « Le rapprochement bancaire du mois
est-il signé par une personne autre que celle qui l'a préparé ? Joignez le dernier rapprochement signé. » plutôt
que « Le rapprochement bancaire est-il bien fait ? ». Les réponses possibles sont simples (oui, partiellement,
non, non applicable) et un commentaire est demandé dès que la réponse n'est pas « oui ».</p>
<p>Le contrôle interne revoit ensuite un échantillon de réponses positives en vérifiant les pièces : c'est ce qui
donne sa valeur à l'exercice. Les écarts entre réponse et réalité sont eux-mêmes un indicateur de culture du risque.</p>"""),
        [("Combien de questions par campagne ?", "Une vingtaine par répondant reste raisonnable ; au-delà, la qualité "
                                                 "des réponses baisse."),
         ("Peut-on comparer les entités entre elles ?", "Oui, les résultats par entité et par thème se comparent sur une même campagne.")]),
    'logiciel-anticorruption': (
        ('scenarios', "Des scénarios concrets plutôt qu'une liste générique", """
<p>Une cartographie des risques de corruption utile décrit des situations réelles : obtention d'une autorisation
administrative, dédouanement de marchandises, attribution d'un marché, recours à un intermédiaire commercial,
cadeaux et invitations, mécénat, recrutement d'un proche d'un décideur public. Pour chaque scénario, on note les
fonctions exposées, les contrôles existants et les mesures à renforcer.</p>
<p>Egalyx relie ces scénarios aux tiers concernés (agents, intermédiaires, fournisseurs), aux contrôles
comptables qui vérifient les paiements correspondants et aux formations des personnes exposées. Le dispositif
devient cohérent : chaque risque identifié a ses mesures, et chaque mesure sa preuve.</p>"""),
        [("Qui doit être formé en priorité ?", "Les fonctions les plus exposées : achats, commercial, relations avec "
                                               "les administrations, finance et direction."),
         ("Un registre des cadeaux est-il possible ?", "Oui, sous forme de déclarations suivies, rattachées au risque "
                                                       "et contrôlées périodiquement.")]),
    'logiciel-trois-lignes-de-maitrise': (
        ('exemple', "Un exemple : le risque de fraude aux paiements", """
<p>Pour le risque de fraude aux paiements fournisseurs, la vue d'assurance combinée montre : en 1re ligne, la
double validation des virements et le contre-appel en cas de changement de RIB ; en 2e ligne, un contrôle
trimestriel des modifications de coordonnées bancaires ; en 3e ligne, une mission d'audit des achats il y a quatre
ans. Constat : l'assurance indépendante est ancienne alors que le risque est critique. L'audit interne inscrit une
mission au plan de l'année suivante, et l'analyse de données sur les paiements est programmée chaque mois en attendant.</p>
<p>À l'inverse, un risque modéré contrôlé à la fois par la conformité, le contrôle permanent et l'audit peut être
allégé : les fonctions se répartissent le travail au lieu de le répéter.</p>"""),
        [("Les auditeurs externes figurent-ils dans la vue ?", "Leurs travaux et recommandations peuvent être enregistrés "
                                                               "comme une assurance complémentaire."),
         ("À quelle fréquence mettre à jour la vue ?", "Elle se met à jour d'elle-même à chaque contrôle ou mission ; "
                                                        "une revue annuelle avant le plan d'audit est conseillée.")]),
    'logiciel-grc-industrie-distribution': (
        ('stocks', "Les stocks : là où la perte passe inaperçue", """
<p>Dans le commerce et l'industrie, une démarque de un ou deux pour cent peut absorber une part importante de la
marge sans que personne ne la voie. Les inventaires tournants, saisis sur téléphone dans l'entrepôt, permettent
de repérer les articles et les dépôts où les écarts se répètent. Un indicateur d'écart d'inventaire, avec seuil
d'alerte, suit la tendance mois après mois.</p>
<p>Côté ventes, les tests sur les remises, les avoirs et les ventes à des clients bloqués repèrent les
arrangements entre vendeurs et clients ; côté achats, les écarts de prix pour un même article et les commandes
passées après la facture signalent les faiblesses du circuit d'approbation.</p>"""),
        [("Peut-on suivre plusieurs entrepôts ?", "Oui, chaque entrepôt ou magasin peut être une entité avec ses relevés et indicateurs."),
         ("La qualité produit est-elle couverte ?", "Oui, avec le risque de non-conformité, les audits qualité et les "
                                                    "incidents de réclamation client.")]),
    'logiciel-grc-telecoms': (
        ('revenus', "Pertes de revenus et fraude : piloter, pas seulement détecter", """
<p>Les systèmes spécialisés détectent la fraude sur le réseau ; ce qui manque souvent, c'est le pilotage :
qui suit les pertes de revenus mois après mois, quelles actions sont décidées, sont-elles mises en œuvre ? Egalyx
apporte cette couche : chaque type de fraude est un risque avec ses indicateurs (minutes suspectes, écarts entre
trafic et facturation, réclamations), ses incidents chiffrés et ses plans d'action.</p>
<p>Pour le mobile money, les exigences de la banque centrale (identification des clients, plafonds, LBC/FT) se
traduisent en contrôles et en tests sur les opérations, avec un reporting prêt pour la conformité.</p>"""),
        [("Peut-on suivre les distributeurs et dealers ?", "Oui, comme des tiers évalués, avec les risques de fraude "
                                                           "interne dans la distribution."),
         ("La cybersécurité est-elle couverte ?", "Oui, par les risques, les contrôles et la revue des habilitations ; "
                                                  "Egalyx n'est pas un outil de sécurité réseau.")]),
    'logiciel-dispositif-alerte': (
        ('mise-en-place', "Mettre en place le dispositif en pratique", """
<p>La mise en place tient en quelques étapes : désigner les personnes chargées de recevoir et traiter les
signalements, rédiger la procédure (qui peut signaler, quoi, comment, avec quelles garanties), publier le lien de
signalement sur l'intranet et dans les locaux, informer les salariés. Egalyx fournit le lien et le circuit de
traitement ; la procédure reste la vôtre.</p>
<p>Ensuite, le suivi compte autant que la réception : délais d'accusé de réception tenus, retours à l'auteur,
enquêtes documentées, décisions motivées. Les statistiques (nombre, nature, délais, suites) nourrissent le rapport
annuel à la direction sans jamais exposer l'identité des lanceurs d'alerte.</p>"""),
        [("Le lien peut-il être utilisé par des fournisseurs ?", "Oui, si vous le diffusez à l'extérieur ; le dispositif "
                                                                 "peut être ouvert aux tiers."),
         ("Les signalements sont-ils conservés indéfiniment ?", "Non, ils doivent être conservés seulement le temps "
                                                                 "nécessaire ; votre procédure fixe les durées.")]),
    'logiciel-grc-mines-energie': (
        ('sites', "Du site au siège", """
<p>Sur un site minier ou une centrale, les contrôles se font sur place : inspections de sécurité, suivi des
consommations de carburant, contrôle des accès, visites des installations de stockage. Les relevés terrain hors
ligne permettent de saisir ces contrôles même loin de toute connexion, avec photos et observations, puis de les
envoyer au retour du réseau.</p>
<p>Au siège, la direction voit l'ensemble des sites : risques majeurs, incidents de sécurité et
d'environnement, indicateurs et actions en retard. Les obligations liées aux permis, aux conventions et au contenu
local sont suivies comme des échéances, avec des responsables nommés.</p>"""),
        [("Les incidents de sécurité sont-ils suivis ?", "Oui, dans le registre des incidents, avec gravité, causes et "
                                                         "actions correctives."),
         ("Peut-on suivre les engagements envers les communautés ?", "Oui, comme des obligations avec actions et "
                                                                     "échéances, rattachées au risque social.")]),
    'logiciel-gestion-risques-pme': (
        ('exemple', "Un exemple : une entreprise de distribution de 30 personnes", """
<p>Le dirigeant répond aux questions en dix minutes : beaucoup d'espèces, un seul signataire pour les paiements,
pas de contre-appel en cas de changement de RIB, des retards de paiement des clients, des sauvegardes jamais
testées. Le diagnostic propose une quinzaine de risques, dont cinq prioritaires : détournement d'espèces, fraude
au faux RIB, impayés, perte de données, dépendance à une personne clé.</p>
<p>Les cinq actions du trimestre sont claires : inventaire de caisse inopiné chaque mois, double validation des
paiements au-delà d'un seuil, contre-appel systématique, relance des clients dès l'échéance, test de restauration
des sauvegardes. Un an plus tard, le dirigeant refait le diagnostic et voit sa cotation moyenne baisser.</p>"""),
        [("Le diagnostic est-il adapté à notre pays ?", "Oui : les textes cités et certaines cotations dépendent du "
                                                        "pays choisi (Côte d'Ivoire, UEMOA, CEMAC, France)."),
         ("Peut-on désigner des responsables ?", "Oui, depuis la synthèse : chaque risque reçoit un responsable, "
                                                 "qui hérite de ses actions, contrôles et indicateurs.")]),
    'logiciel-feuilles-de-travail-audit': (
        ('revue', "La revue du chef de mission", """
<p>La qualité d'une mission dépend de la revue : le chef de mission vérifie que chaque test répond à son
objectif, que l'échantillon est justifié et que la conclusion découle des résultats. Dans Egalyx, la revue se fait
dans la feuille de travail : commentaires, demandes de complément, validation. L'auditeur voit ce qui lui est
demandé, et l'historique des échanges reste attaché au test.</p>
<p>Au moment du rapport, seuls les constats issus de tests revus y figurent. Lors d'une évaluation externe de la
fonction d'audit, cette traçabilité est l'un des premiers points examinés.</p>"""),
        [("Peut-on réutiliser un programme de travail ?", "Oui, les programmes et checklists se copient d'une mission à l'autre."),
         ("Les pièces de l'audité peuvent-elles être déposées directement ?", "Les demandes de documents à l'audité "
                                                                              "peuvent passer par des questionnaires en ligne.")]),
    'logiciel-gestion-des-tiers': (
        ('categories', "Adapter l'effort au risque du tiers", """
<p>Tous les tiers ne méritent pas la même vigilance. Un fournisseur de fournitures de bureau n'appelle pas le
même examen qu'un intermédiaire qui vous représente auprès d'une administration ou qu'un prestataire qui héberge
vos données. Egalyx permet de classer les tiers par catégorie et par niveau de risque, et d'adapter le
questionnaire, les pièces demandées et la fréquence de revue.</p>
<p>Le premier tri peut se faire à partir de votre fichier fournisseurs : montant des achats, pays, nature de la
prestation, contact avec des agents publics. Les tiers les plus exposés passent en premier par le portail ; les
autres suivent une procédure allégée.</p>"""),
        [("Que contient un questionnaire type ?", "Identité et actionnaires, références, conformité (anticorruption, "
                                                  "sanctions, données), sécurité, situation financière, selon la catégorie."),
         ("Peut-on refuser un tiers ?", "Oui, la décision (acceptation, acceptation sous conditions, refus) est tracée "
                                        "avec sa justification.")]),
    'logiciel-controle-interne-comptable': (
        ('cloture', "Sécuriser la clôture", """
<p>La clôture concentre les risques : écritures d'inventaire, provisions, régularisations, écritures manuelles
passées sous la pression des délais. Lancés juste après la clôture, les tests repèrent les écritures passées
après la date de clôture, celles de fin de période contre-passées au début de la période suivante et les
écritures manuelles sur les comptes sensibles. Le responsable comptable explique chaque anomalie avant la revue
du commissaire aux comptes.</p>
<p>D'une clôture à l'autre, la comparaison montre si les anomalies diminuent : un indicateur simple de la maturité
du contrôle interne comptable.</p>"""),
        [("Combien de temps prend l'analyse d'un grand livre ?", "Quelques minutes après l'import, même pour des centaines "
                                                                 "de milliers d'écritures."),
         ("Peut-on choisir les comptes sensibles ?", "Oui, la liste des comptes sensibles se règle dans les paramètres du test.")]),
    'logiciel-controle-de-caisse': (
        ('frequence', "Fréquence et méthode d'un bon contrôle de caisse", """
<p>Un contrôle de caisse efficace est inopiné, réalisé par une personne indépendante du caissier, en présence de
celui-ci, et documenté : billetage, solde théorique issu du système, écart, explication, signatures. La fréquence
dépend du risque : chaque mois pour les caisses importantes, chaque trimestre pour les autres, et plus souvent
après un incident.</p>
<p>Avec les relevés terrain, cette méthode est appliquée de la même façon dans toutes les agences, et le siège
voit en temps réel la couverture des contrôles : quelles caisses ont été contrôlées ce mois-ci, lesquelles ne
l'ont pas été.</p>"""),
        [("Qui doit faire le contrôle ?", "Une personne indépendante du caissier : contrôleur interne, responsable "
                                          "d'agence ou auditeur, selon votre organisation."),
         ("Un écart est-il toujours une fraude ?", "Non ; il doit être expliqué, mais sa répétition dans une même "
                                                   "caisse est un signal d'alerte.")]),
    'logiciel-controle-permanent': (
        ('plan', "Construire le plan de contrôle permanent", """
<p>Le plan part des risques : les risques majeurs de la cartographie appellent des contrôles de 2e niveau plus
fréquents et plus larges. Pour chaque contrôle, on fixe l'objectif, la méthode (revue documentaire, test sur
échantillon, rapprochement, visite), la taille d'échantillon et le périmètre. Le plan annuel répartit ensuite les
contrôles entre contrôleurs et entre périodes.</p>
<p>Les résultats sont consolidés par entité et par risque : la direction voit où les autocontrôles ne
fonctionnent pas, et le contrôle permanent ajuste son plan l'année suivante en conséquence.</p>"""),
        [("Le contrôle permanent peut-il s'appuyer sur l'analyse de données ?", "Oui, les tests programmés servent de "
                                                                                 "contrôles automatiques de 2e niveau."),
         ("Quelle différence avec l'audit interne ?", "Le contrôle permanent vérifie en continu ; l'audit interne évalue "
                                                      "périodiquement l'ensemble du dispositif, y compris le contrôle permanent.")]),
    'logiciel-planification-audit': (
        ('justifier', "Justifier le plan devant le comité", """
<p>Le comité d'audit veut comprendre pourquoi le plan retient certaines missions et en écarte d'autres. Egalyx
présente pour chaque entité les éléments de la décision : niveau de risque, date du dernier audit, incidents
récents, demandes de la direction, couverture par les autres fonctions de contrôle. Les entités non retenues
cette année restent visibles, avec la date prévue de leur prochain audit.</p>
<p>En cours d'année, les écarts au plan sont expliqués : mission reportée faute de ressources, mission spéciale
demandée par la direction générale. Le comité valide les ajustements en connaissance de cause.</p>"""),
        [("Comment tenir compte des ressources de l'équipe ?", "La charge prévue de chaque mission est comparée aux jours "
                                                               "disponibles de chaque auditeur."),
         ("Le plan peut-il couvrir plusieurs filiales ?", "Oui, l'univers d'audit inclut les filiales, avec une vue groupe "
                                                          "et une vue par entité.")]),
    'logiciel-criblage-sanctions': (
        ('homonymes', "Gérer les homonymes sans y passer ses journées", """
<p>Le principal coût du criblage tient aux fausses correspondances : un nom fréquent peut ressembler à celui
d'une personne sanctionnée. Egalyx présente chaque correspondance avec son degré de ressemblance et les
informations de la liste, pour que l'analyste compare avec le dossier du tiers et tranche vite.</p>
<p>Les décisions sont conservées : en cas de contrôle de l'autorité, vous montrez qui a examiné quoi, quand, et sur
quelle base.</p>"""),
        [("Faut-il cribler les fournisseurs ?", "Oui, les mesures de gel des avoirs interdisent de mettre des fonds à la "
                                                "disposition d'une personne visée, client comme fournisseur."),
         ("Le criblage remplace-t-il la connaissance du client ?", "Non, il en fait partie, avec l'identification, la "
                                                                   "vérification et l'évaluation du risque.")]),
    'logiciel-revue-des-habilitations': (
        ('campagne', "Organiser une campagne de revue des accès", """
<p>Une revue efficace se prépare : liste des applications critiques, export des comptes et des droits de chaque
application, fichier du personnel à jour, matrice des droits incompatibles. Les tests produisent la liste des
anomalies ; chaque responsable d'application confirme les suppressions à faire ou justifie les exceptions.</p>
<p>Au-delà des anomalies, la revue demande aux responsables hiérarchiques de confirmer que les droits de leurs
collaborateurs restent nécessaires. Les confirmations et les suppressions sont tracées : c'est la preuve attendue
par l'auditeur externe et par le régulateur.</p>"""),
        [("Faut-il revoir toutes les applications ?", "Commencez par les plus sensibles : comptabilité, paiements, "
                                                      "système bancaire ou de gestion, paie, administration des systèmes."),
         ("Les comptes de prestataires sont-ils couverts ?", "Oui, s'ils figurent dans l'export ; ils doivent avoir un "
                                                             "titulaire nommé et une date de fin.")]),
    'logiciel-quantification-des-risques': (
        ('exemple', "Un exemple chiffré", """
<p>Fraude aux paiements fournisseurs : on estime un cas tous les deux ans, un cas habituel à 8 millions de FCFA,
un cas extrême à 60 millions. La simulation donne une perte moyenne d'environ 6 millions par an, mais une année
sur vingt peut coûter plus de 40 millions. Une action combinant contre-appel systématique et double validation
divise la fréquence par quatre : la perte d'une année sur vingt tombe nettement, pour un coût de mise en œuvre
modeste.</p>
<p>Présentés ainsi, les arbitrages deviennent concrets pour la direction financière : quel risque réduire en
premier, combien investir, quel risque accepter.</p>"""),
        [("Les résultats sont-ils exacts ?", "Ce sont des ordres de grandeur, aussi bons que les estimations de départ ; "
                                             "ils servent à comparer et décider, pas à comptabiliser."),
         ("Peut-on additionner les risques ?", "Les pertes moyennes s'additionnent ; les pertes extrêmes ne s'additionnent "
                                               "pas simplement, car les risques ne surviennent pas tous la même année.")]),
    'logiciel-risque-operationnel': (
        ('collecte', "Réussir la collecte des incidents", """
<p>La base d'incidents ne vaut que si les incidents y sont déclarés. Trois conditions aident : une déclaration
simple et rapide, un seuil clair (tout incident au-delà d'un montant, et tout incident de sécurité ou de
conformité quel qu'en soit le coût), et un retour visible aux déclarants sur les actions décidées. Egalyx permet la
déclaration par les métiers et le signalement par tout collaborateur, avec un tri par la fonction risques.</p>
<p>Avec un an d'historique, les incidents confirment ou corrigent la cotation des risques : un risque coté
« rare » qui produit trois incidents dans l'année doit être réévalué.</p>"""),
        [("Faut-il déclarer les quasi-incidents ?", "C'est recommandé : un incident évité de justesse révèle la même "
                                                    "faiblesse qu'un incident réel, sans la perte."),
         ("Les banques ont-elles des exigences particulières ?", "Oui, les régulateurs demandent une collecte des pertes "
                                                                 "opérationnelles et un suivi du risque opérationnel par la fonction risques.")]),
    'logiciel-conformite': (
        ('organiser', "Organiser la fonction conformité", """
<p>Une fonction conformité, même réduite à une personne, gagne à structurer son année : cartographie des risques
de non-conformité mise à jour, plan de contrôle de conformité, programme de formation, revue des dispositifs
LCB-FT et d'alerte, rapport annuel à la direction et au conseil. Egalyx fournit un espace pour chacune de ces
activités, relié aux risques de l'organisation.</p>
<p>Le rapport de conformité se nourrit des chiffres de l'année : contrôles réalisés et leurs résultats, formations
suivies, alertes reçues et traitées, tiers évalués, textes nouveaux et leur mise en œuvre.</p>"""),
        [("La conformité et le contrôle interne doivent-ils être séparés ?", "Ce sont deux fonctions de 2e ligne qui "
                                                                              "peuvent être réunies dans une petite structure ; Egalyx gère les deux."),
         ("Peut-on suivre plusieurs pays ?", "Oui, chaque entité garde ses obligations et ses références locales.")]),
    'logiciel-detection-fraude': (
        ('demarrer', "Par où commencer", """
<p>Les premiers tests à lancer sont souvent ceux des paiements et des fournisseurs, parce qu'ils touchent
directement la trésorerie : paiements en double, RIB modifié peu avant un paiement, fournisseur lié à un salarié,
RIB partagé entre fournisseurs. Il suffit de l'export des paiements de l'année et du fichier fournisseurs. Viennent
ensuite la paie et les écritures comptables sensibles.</p>
<p>Les premiers résultats contiennent toujours des faux positifs ; les paramètres (seuils, tolérances, comptes
exclus) s'ajustent pour que les analyses suivantes soient plus précises.</p>"""),
        [("Quelle période analyser ?", "Une année complète pour une première analyse, puis chaque mois ou chaque trimestre "
                                       "en audit continu."),
         ("Les tests conviennent-ils au secteur public ?", "Oui, avec en plus le module de contrôle de l'exécution "
                                                           "budgétaire et ses 12 tests sur la chaîne de la dépense.")]),
    'logiciel-matrice-des-risques': (
        ('coter', "Coter de la même façon d'une direction à l'autre", """
<p>Une matrice n'est utile que si tout le monde cote de la même façon. Les échelles d'impact sont décrites par
type de conséquence : par exemple, un impact « important » correspond à une perte entre deux montants, à une
sanction du régulateur ou à un arrêt d'activité de plus d'une journée. Les probabilités sont décrites par
fréquence (« une fois tous les cinq ans », « plusieurs fois par an »).</p>
<p>Lors des ateliers de cotation, ces repères évitent les débats sans fin et rendent les résultats comparables
entre directions et entre années.</p>"""),
        [("Faut-il coter impact et probabilité séparément ?", "Oui, c'est ce qui permet de distinguer un risque fréquent "
                                                              "mais peu grave d'un risque rare mais catastrophique."),
         ("Quels sont les seuils des niveaux ?", "Faible de 1 à 4, moyen de 5 à 10, élevé de 11 à 16 et critique de 17 à 25, "
                                                "selon la pratique courante ; l'appétence au risque fixée par la direction dit lesquels sont acceptables.")]),
    'logiciel-grc': (
        ('deployer', "Déployer un logiciel GRC sans projet lourd", """
<p>Un déploiement réussi commence petit : une fonction pilote (souvent la gestion des risques ou l'audit), un
périmètre clair et des données existantes importées depuis Excel. Les premiers résultats visibles — une
cartographie à jour, un registre des recommandations suivi — convainquent les autres fonctions de rejoindre
l'outil.</p>
<p>Les modules s'activent ensuite un par un, sur la même base de risques. Le paramétrage du pays, des entités et
des droits d'accès se fait une fois ; les formations sont courtes, parce que chaque fonction n'utilise que ses écrans.</p>"""),
        [("Peut-on importer notre cartographie Excel ?", "Oui, risques, contrôles et plans d'action s'importent depuis un fichier Excel."),
         ("Egalyx fonctionne-t-il sur mobile ?", "Oui, dans le navigateur du téléphone ; les relevés terrain fonctionnent même hors ligne.")]),
    'logiciel-controle-interne': (
        ('demarrer', "Démarrer un dispositif de contrôle interne", """
<p>Pour une organisation qui part de zéro, l'ordre conseillé est simple : identifier les processus clés et leurs
risques majeurs, décrire les contrôles qui existent déjà (il y en a toujours plus qu'on ne le pense), repérer les
risques sans contrôle, puis tester les contrôles des risques les plus graves. Les bibliothèques sectorielles et le
diagnostic express accélèrent les premières étapes.</p>
<p>La première année, l'objectif est un référentiel fiable et une première campagne de tests sur les processus
critiques ; la deuxième, l'élargissement et l'autoévaluation ; ensuite, l'amélioration continue.</p>"""),
        [("Quel référentiel suivre ?", "Le COSO 2013 est le plus utilisé ; les textes de votre régulateur (UMOA, COBAC, "
                                       "CIMA) précisent les attentes pour les secteurs financiers."),
         ("Combien de contrôles clés prévoir ?", "Quelques dizaines bien choisis valent mieux que des centaines jamais testés.")]),
}

# Section « Pour qui ? » propre à chaque page, pour les pages les plus courtes
POUR_QUI = {
    'logiciel-audit-interne-ong': """
<p>Ce dispositif convient aux ONG internationales et nationales, aux associations qui gèrent des fonds publics ou
privés, aux unités de gestion de projets financés par la Banque mondiale, l'Union européenne, l'AFD ou d'autres
bailleurs, et aux fondations. Le responsable administratif et financier y suit les contrôles ; l'auditeur interne
ou le contrôleur de gestion y conduit ses revues ; la direction y trouve une vue claire de l'exposition de chaque
projet. Une petite structure peut commencer par les partenaires, les achats et le dispositif d'alerte.</p>""",
    'logiciel-anticorruption': """
<p>Le programme s'adresse d'abord aux entreprises soumises à la loi Sapin II en France, aux filiales de groupes
internationaux qui doivent appliquer le programme de leur maison mère, aux entreprises qui répondent à des appels
d'offres de bailleurs ou de grands donneurs d'ordre, et aux entreprises publiques soumises aux règles de bonne
gouvernance. Le responsable conformité pilote le dispositif ; les achats, le commercial et la finance y
réalisent leurs contrôles ; l'audit interne en évalue l'efficacité.</p>""",
    'logiciel-audit-qualite': """
<p>Les audits qualité concernent les organisations engagées dans une démarche qualité (industrie, laboratoires,
services, administrations) qui veulent relier leurs écarts aux risques et aux plans d'action de l'organisation.
L'évaluation de la qualité de la fonction d'audit concerne tout responsable d'audit interne qui souhaite se
conformer aux Normes mondiales, préparer une évaluation externe ou simplement démontrer au comité d'audit la
valeur de son équipe.</p>""",
    'logiciel-pilotage-strategique-risques': """
<p>Le module sert le directeur général et son comité de direction, le directeur de la stratégie ou du contrôle de
gestion qui suit le plan, et le risk manager qui relie la cartographie aux objectifs. Les administrateurs y
trouvent une vue synthétique, à jour, de l'avancement du plan stratégique et des risques qui pèsent sur lui, sans
dépendre de présentations préparées pour l'occasion.</p>""",
    'logiciel-grc-cemac': """
<p>Egalyx s'adresse en Afrique centrale aux banques et établissements de microfinance soumis à la COBAC, aux
compagnies d'assurance régies par le code CIMA, aux entreprises publiques et parapubliques, aux sociétés minières,
pétrolières et forestières, aux opérateurs télécoms et aux groupes régionaux. Les fonctions de gestion des
risques, de contrôle permanent, de conformité et d'audit interne y partagent un même référentiel.</p>""",
    'logiciel-autoevaluation-controle-interne': """
<p>L'autoévaluation convient aux organisations qui ont beaucoup d'entités (agences, filiales, sites, directions
régionales) et une petite équipe de contrôle interne : elle permet de couvrir tout le périmètre chaque année et de
concentrer les tests là où les réponses sont fragiles. Elle est aussi un bon moyen de diffuser la culture du
contrôle auprès des managers, qui deviennent responsables de leurs propres contrôles.</p>""",
    'logiciel-reporting-comite-audit': """
<p>Le rapport sert le responsable de l'audit interne, le directeur des risques et le secrétaire du conseil, qui
préparent les réunions, ainsi que les présidents et membres des comités d'audit et des risques, qui ont besoin
d'une information fiable, synthétique et comparable d'une séance à l'autre. Les groupes présentent une vue
consolidée puis le détail par filiale.</p>""",
    'logiciel-veille-reglementaire': """
<p>La veille outillée sert les responsables conformité des banques, institutions de microfinance, assurances et
établissements de paiement, très exposés aux évolutions réglementaires, mais aussi les directions juridiques et
les responsables qualité ou RSE des entreprises industrielles et commerciales. Dans un groupe, chaque filiale suit
ses textes nationaux, et le siège voit l'état de la mise en conformité partout.</p>""",
    'logiciel-grc-mines-energie': """
<p>Le dispositif s'adresse aux sociétés minières en exploration ou en production, aux producteurs et
distributeurs d'électricité, aux sociétés pétrolières et gazières et à leurs sous-traitants. Le directeur des
risques, le responsable HSE, le contrôleur interne et l'auditeur interne travaillent sur la même cartographie,
chacun avec ses contrôles et ses indicateurs.</p>""",
    'logiciel-grc-telecoms': """
<p>Le dispositif s'adresse aux opérateurs de téléphonie mobile et fixe, aux fournisseurs d'accès internet, aux
émetteurs de monnaie électronique et aux agrégateurs de paiement. Les équipes de revenue assurance, de lutte
contre la fraude, de conformité, de sécurité des systèmes et d'audit interne y partagent leurs risques, leurs
indicateurs et leurs plans d'action.</p>""",
    'logiciel-rapport-controle-interne-reglementaire': """
<p>Le rapport pré-rempli s'adresse aux banques et aux systèmes financiers décentralisés de l'UMOA, aux
établissements de crédit et de microfinance de la CEMAC et aux entreprises d'assurance de la zone CIMA. Il est
préparé par le responsable du contrôle interne ou de la conformité, relu par la direction générale, puis validé
par le conseil avant transmission.</p>""",
    'logiciel-grc-industrie-distribution': """
<p>Le dispositif s'adresse aux industriels (agroalimentaire, matériaux, chimie, emballage), aux distributeurs et
grossistes, aux réseaux de magasins et aux importateurs. Le directeur administratif et financier, le contrôleur de
gestion, le responsable qualité et l'auditeur interne y retrouvent leurs risques, leurs contrôles et leurs
indicateurs, sur tous les sites.</p>""",
}
