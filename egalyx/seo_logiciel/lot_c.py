"""Pages « logiciel » — lot C : méthodes avancées, rapports réglementaires, régions et secteurs."""
MAJ = '2026-12-09'
PAGES = {}


def page(slug, **k):
    k.setdefault('maj', MAJ)
    k['sections'] = [dict(id=i, h2=h, html=t) for i, h, t in k['sections']]
    PAGES[slug] = k


def _risques(liste):
    return '<ul>' + ''.join(f'<li>{r}</li>' for r in liste) + '</ul>'


# ---------------------------------------------------------------------------------------------------------------
page('logiciel-quantification-des-risques',
     titre="Logiciel de quantification des risques | Egalyx",
     description="Chiffrez vos risques en FCFA ou en euros : perte moyenne, perte d'une année sur 20 et sur 100, comparaison à l'appétence et effet des actions.",
     court="Quantification des risques",
     resume="Pertes possibles en FCFA ou en euros par simulation, comparées à votre appétence.",
     h1="Chiffrer vos risques en francs CFA ou en euros, pas seulement en couleurs",
     chapo="Un risque « rouge » ne dit pas combien il peut coûter. Le module de chiffrage d'Egalyx estime, pour "
           "chaque risque, la perte moyenne par an et la perte d'une mauvaise année, à partir de quelques "
           "estimations simples, et montre ce que rapporte une action de réduction.",
     points=[("Trois chiffres parlants", "Perte moyenne annuelle, perte d'une année sur 20, perte d'une année sur 100."),
             ("Des entrées simples", "Combien de fois par an ? Combien coûte un cas habituel ? Et un cas extrême ?"),
             ("Et si… ?", "Comparez avant et après une action pour décider où investir.")],
     sections=[
         ('pourquoi', "Pourquoi quantifier", """
<p>La <a href="/logiciel-matrice-des-risques">matrice</a> classe les risques ; le chiffrage permet de les comparer à
un budget, à des fonds propres ou au coût d'une mesure de maîtrise. C'est le langage de la direction financière et
du conseil : « ce risque peut nous coûter 180 millions de FCFA une année sur vingt ; l'action proposée coûte
15 millions et divise ce montant par trois ».</p>"""),
         ('methode', "La méthode, sans jargon", """
<p>Pour chaque risque, vous estimez une fréquence annuelle et deux montants : un cas habituel et un cas extrême
(celui qui n'est dépassé qu'une fois sur vingt). Egalyx simule des milliers d'années possibles (méthode de
Monte-Carlo, fréquence de Poisson et montants log-normaux) et en tire la distribution des pertes, présentée sous
forme d'histogramme et de trois chiffres. Les estimations peuvent s'appuyer sur la <a
href="/logiciel-risque-operationnel">base des incidents</a>.</p>"""),
         ('decider', "Décider avec les chiffres", """
<p>Les pertes possibles se comparent à l'appétence au risque fixée par la direction. La simulation « et si »
montre l'effet d'une action (moins de fréquence, moins de gravité) : le gain attendu se compare à son coût. Les
résultats rejoignent la fiche du risque et le <a href="/logiciel-reporting-comite-audit">rapport au comité</a>.</p>"""),
     ],
     faq=[("Faut-il beaucoup de données historiques ?", "Non : des estimations d'experts suffisent pour démarrer, "
                                                        "puis les incidents réels les affinent."),
          ("Dans quelle monnaie ?", "Celle de votre organisation : franc CFA, euro ou autre."),
          ("Est-ce une obligation réglementaire ?", "Pas pour la plupart des organisations ; c'est un outil de décision. "
                                                    "Les banques ont par ailleurs leurs propres exigences de fonds propres.")],
     liens=['logiciel-matrice-des-risques', 'logiciel-risque-operationnel', 'logiciel-gestion-des-risques', 'logiciel-pilotage-strategique-risques'],
     blog=['appetence-au-risque-definir', 'base-incidents-collecte-pertes', 'risque-brut-risque-net-calcul'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-trois-lignes-de-maitrise',
     titre="Trois lignes de maîtrise et assurance combinée | Egalyx",
     description="Assurance combinée : qui contrôle quoi entre opérationnels, risques, conformité et audit. Trous de couverture et doublons repérés sur vos risques majeurs.",
     court="Trois lignes et assurance combinée",
     resume="Qui contrôle quoi : trous de couverture et doublons entre les trois lignes.",
     h1="Trois lignes de maîtrise : voir qui couvre quoi, et où sont les trous",
     chapo="Opérationnels, contrôle permanent, conformité, gestion des risques, audit interne, auditeurs externes : "
           "chacun contrôle quelque chose, mais personne ne voit l'ensemble. La vue d'assurance combinée d'Egalyx "
           "montre, risque par risque, qui apporte une assurance et où elle manque.",
     points=[("Une carte de couverture", "Pour chaque risque majeur, les contrôles et missions de chaque ligne."),
             ("Les trous", "Les risques importants que personne ne couvre ressortent en premier."),
             ("Les doublons", "Les risques contrôlés plusieurs fois sans coordination aussi.")],
     sections=[
         ('modele', "Le modèle des trois lignes", """
<p>Le modèle de l'IIA (2020) distingue la 1re ligne (les opérationnels qui gèrent les risques au quotidien), la
2e ligne (gestion des risques, conformité, contrôle permanent) et la 3e ligne (audit interne, qui donne une
assurance indépendante). Les auditeurs externes et les régulateurs apportent une assurance complémentaire.</p>"""),
         ('vue', "La vue d'assurance combinée", """
<p>Egalyx rassemble pour chaque risque ce que chaque ligne a fait : autocontrôles, <a
href="/logiciel-controle-permanent">contrôles de 2e niveau</a>, revues de conformité, missions d'audit et leurs
dates. Le tableau fait ressortir les risques majeurs sans assurance récente et ceux qui sont examinés plusieurs
fois. C'est une base solide pour coordonner les plans de contrôle et le <a href="/logiciel-planification-audit">plan
d'audit</a>.</p>"""),
     ],
     faq=[("L'assurance combinée est-elle obligatoire ?", "Non, mais les comités d'audit la demandent de plus en plus "
                                                          "pour vérifier que les risques majeurs sont couverts."),
          ("Faut-il que toutes les fonctions utilisent Egalyx ?", "C'est l'idéal ; à défaut, les travaux des autres "
                                                                  "fonctions peuvent être saisis ou importés."),
          ("Qui pilote cette vue ?", "Souvent l'audit interne ou la direction des risques, pour le comité d'audit.")],
     liens=['logiciel-grc', 'logiciel-controle-permanent', 'logiciel-planification-audit', 'logiciel-reporting-comite-audit'],
     blog=['trois-lignes-modele-iia', 'controle-premier-deuxieme-niveau', 'comite-des-risques-role'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-rapport-controle-interne-reglementaire',
     titre="Rapport de contrôle interne UMOA, COBAC, CIMA | Egalyx",
     description="Rapport annuel sur le contrôle interne pré-rempli depuis votre dispositif : Commission bancaire UMOA, COBAC, CIMA. Sections, chiffres et export Word.",
     court="Rapport réglementaire de contrôle interne",
     resume="Rapport annuel UMOA, COBAC ou CIMA pré-rempli depuis le dispositif, export Word.",
     h1="Le rapport annuel de contrôle interne pré-rempli à partir de votre dispositif",
     chapo="Chaque année, banques, institutions de microfinance et assureurs rédigent un rapport sur leur contrôle "
           "interne pour leur régulateur. Egalyx pré-remplit les sections à partir des données déjà présentes "
           "(risques, contrôles, audits, recommandations, incidents) ; vous complétez et exportez en Word.",
     points=[("Trois modèles", "Commission bancaire de l'UMOA, COBAC et CIMA."),
             ("Chiffres repris", "Missions réalisées, recommandations closes, plans d'action terminés, incidents."),
             ("Export Word", "Un document propre, à relire, compléter et signer.")],
     sections=[
         ('modeles', "Les rapports couverts", """
<ul><li><strong>UMOA</strong> : rapport annuel sur le contrôle interne des établissements de crédit et des SFD,
dans l'esprit des circulaires de 2017 de la Commission bancaire ;</li>
<li><strong>COBAC</strong> : rapport sur le contrôle interne des établissements assujettis en zone CEMAC
(règlement COBAC R-2016/04) ;</li>
<li><strong>CIMA</strong> : rapport du conseil d'administration sur le contrôle interne des entreprises d'assurance.</li></ul>"""),
         ('preremplissage', "Ce qui est pré-rempli", """
<p>Organisation du dispositif, cartographie et risques majeurs, contrôles de 1er et 2e niveau, missions d'audit de
l'année, recommandations émises et closes, plans d'action, incidents significatifs : chaque section reçoit un
texte de départ et les chiffres correspondants. Les parties qui demandent votre jugement restent à rédiger ; elles
sont signalées.</p>"""),
     ],
     faq=[("Le rapport est-il conforme au format exigé ?", "Il suit la structure attendue par chaque régulateur ; "
                                                           "relisez-le et adaptez-le aux instructions les plus récentes de votre autorité."),
          ("Peut-on imprimer ou exporter ?", "Oui, en Word ou en version imprimable."),
          ("Faut-il que tout le dispositif soit dans Egalyx ?", "Plus il l'est, plus le rapport est pré-rempli ; les "
                                                                "parties manquantes se complètent à la main.")],
     liens=['logiciel-controle-permanent', 'logiciel-grc-cemac', 'logiciel-controle-interne', 'logiciel-reporting-comite-audit'],
     blog=['rapport-annuel-controle-interne-banque-umoa', 'rapport-annuel-controle-interne-assurance-cima',
           'reglement-cobac-r-2016-04-controle-interne', 'circulaire-03-2017-cb-c-controle-interne-banques-umoa'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-grc-cemac',
     titre="Logiciel GRC pour l'Afrique centrale (CEMAC) | Egalyx",
     description="Logiciel GRC pour le Cameroun, le Gabon, le Congo et la CEMAC : COBAC, règlement LBC/FT CEMAC, CIMA, SYSCOHADA, franc CFA (XAF). En français.",
     court="GRC en Afrique centrale",
     resume="COBAC, LBC/FT CEMAC, CIMA et SYSCOHADA : Egalyx réglé pour l'Afrique centrale.",
     h1="Un logiciel GRC réglé pour l'Afrique centrale et la CEMAC",
     chapo="Cameroun, Gabon, Congo, Tchad, Centrafrique, Guinée équatoriale : les organisations de la CEMAC "
           "partagent un cadre commun (COBAC, règlement LBC/FT, CIMA, SYSCOHADA, franc CFA d'Afrique centrale). "
           "Egalyx s'y adapte et reste disponible à distance, en français.",
     points=[("Références CEMAC", "COBAC pour les banques et la microfinance, règlement CEMAC pour la LBC/FT."),
             ("Comptabilité OHADA", "SYSCOHADA révisé et franc CFA (XAF) pour les tests et les montants."),
             ("À distance", "Démonstration, mise en route et accompagnement en ligne.")],
     sections=[
         ('cadre', "Le cadre réglementaire de la CEMAC", """
<p>Les établissements de crédit et de microfinance relèvent de la Commission bancaire de l'Afrique centrale
(COBAC), dont le règlement R-2016/04 fixe les exigences de contrôle interne. La lutte contre le blanchiment
s'appuie sur le règlement CEMAC et les agences nationales d'investigation financière. Les assureurs relèvent du
code CIMA, et la comptabilité suit le SYSCOHADA révisé.</p>"""),
         ('egalyx', "Ce qu'Egalyx apporte", """
<ul><li><a href="/logiciel-cartographie-des-risques">cartographie des risques</a> avec bibliothèques sectorielles (banque, microfinance, assurance, mines et énergie, télécoms) ;</li>
<li><a href="/logiciel-controle-permanent">contrôle permanent</a> et <a href="/logiciel-rapport-controle-interne-reglementaire">rapport COBAC pré-rempli</a> ;</li>
<li><a href="/logiciel-criblage-sanctions">LCB-FT</a> : vigilance, criblage, tests sur les opérations ;</li>
<li><a href="/logiciel-audit-interne">audit interne</a> et <a href="/logiciel-detection-fraude">analyse de données</a> en XAF.</li></ul>"""),
     ],
     faq=[("Egalyx est-il disponible au Cameroun et au Gabon ?", "Oui, il s'utilise en ligne depuis tout pays, avec "
                                                                 "des références et une monnaie adaptées à la CEMAC."),
          ("La monnaie peut-elle être le franc CFA d'Afrique centrale ?", "Oui, les montants et seuils s'expriment en XAF."),
          ("Quelle différence avec l'UEMOA ?", "Les régulateurs et certains textes diffèrent (COBAC au lieu de la "
                                               "Commission bancaire de l'UMOA) ; le SYSCOHADA et la CIMA sont communs.")],
     liens=['logiciel-grc', 'logiciel-rapport-controle-interne-reglementaire', 'conformite-ohada-logiciel', 'cote-divoire'],
     blog=['afrique-centrale-cemac-gestion-risques', 'reglement-cobac-r-2016-04-controle-interne', 'gestion-risques-entreprise-cameroun',
           'gestion-risques-entreprise-gabon'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-audit-interne-ong',
     titre="Logiciel d'audit et de contrôle interne pour ONG | Egalyx",
     description="ONG et projets financés par des bailleurs : contrôle interne, audit, suivi des dépenses, criblage des partenaires, alerte et preuves pour les bailleurs.",
     court="ONG et projets de bailleurs",
     resume="Contrôle interne, audit et preuves pour les ONG et les projets financés par des bailleurs.",
     h1="Contrôle interne et audit pour les ONG et les projets financés par des bailleurs",
     chapo="Les bailleurs demandent des preuves : que les fonds vont où ils doivent, que les partenaires sont "
           "vérifiés, que les achats respectent les règles, que les alertes sont traitées. Egalyx aide les ONG et "
           "les unités de gestion de projet à tenir ce dispositif sans y passer leurs semaines.",
     points=[("Partenaires vérifiés", "Évaluation et criblage des partenaires et fournisseurs contre les listes de sanctions."),
             ("Dépenses testées", "Achats fractionnés, paiements en double, factures sans bon de commande repérés."),
             ("Preuves prêtes", "Contrôles, audits, alertes et actions documentés pour les rapports aux bailleurs.")],
     sections=[
         ('risques', "Les risques propres aux projets financés", """
<p>Détournement de fonds, achats non conformes aux procédures du bailleur, partenaires de mise en œuvre fragiles,
dépenses inéligibles, sanctions internationales, exploitation et abus : les bailleurs attendent une cartographie de
ces risques et des contrôles proportionnés, revus régulièrement.</p>"""),
         ('outils', "Ce qu'Egalyx met en place", """
<ul><li><a href="/logiciel-gestion-des-tiers">évaluation des partenaires</a> par un questionnaire qu'ils remplissent eux-mêmes ;</li>
<li><a href="/logiciel-criblage-sanctions">criblage</a> des partenaires, fournisseurs et bénéficiaires ;</li>
<li><a href="/logiciel-detection-fraude">tests sur les achats et les paiements</a> ;</li>
<li><a href="/logiciel-dispositif-alerte">dispositif d'alerte</a> confidentiel ;</li>
<li>missions d'audit interne et suivi des recommandations des auditeurs du bailleur.</li></ul>"""),
     ],
     faq=[("Egalyx convient-il à une petite ONG ?", "Oui, en n'activant que les modules utiles ; le diagnostic express "
                                                    "aide à poser une première cartographie."),
          ("Peut-on suivre plusieurs projets ou bailleurs ?", "Oui, chaque projet peut être une entité avec ses risques et contrôles."),
          ("Les recommandations des auditeurs externes sont-elles suivies ?", "Oui, dans le même registre que celles de l'audit interne.")],
     liens=['logiciel-gestion-des-tiers', 'logiciel-criblage-sanctions', 'logiciel-dispositif-alerte', 'logiciel-audit-interne'],
     blog=['controle-interne-ong-associations', 'projets-finances-bailleurs-controle-interne', 'risques-achats-fraude-fournisseurs'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-grc-mines-energie',
     titre="Logiciel GRC mines, pétrole et énergie | Egalyx",
     description="Gestion des risques pour les mines, le pétrole et l'énergie : sécurité, environnement, communautés, permis, corruption, vols de carburant, contenu local.",
     court="Mines et énergie",
     resume="Risques miniers et énergétiques : sécurité, environnement, permis, corruption, vols, contenu local.",
     h1="Gestion des risques et contrôle interne pour les mines, le pétrole et l'énergie",
     chapo="Dans les mines et l'énergie, un seul événement peut arrêter un site, coûter un permis ou détruire une "
           "réputation. Egalyx propose une bibliothèque de risques propre au secteur, des contrôles types et un "
           "suivi des incidents et des indicateurs, sur site comme au siège.",
     points=[("Bibliothèque sectorielle", "Les risques majeurs du secteur prêts à importer et à adapter."),
             ("Terrain", "Constats et visites de site saisis sur téléphone, même sans réseau."),
             ("Conformité", "Permis, contenu local, anticorruption et environnement suivis comme des obligations.")],
     sections=[
         ('risques', "Les risques majeurs du secteur", _risques([
             "accident majeur sur site (effondrement, explosion) ;", "pollution environnementale (rejets, déversement) ;",
             "conflit avec les communautés riveraines ;", "retrait ou suspension du permis d'exploitation ;",
             "corruption dans l'obtention des titres et autorisations ;", "vol de production ou de carburant ;",
             "volatilité des cours des matières premières ;", "rupture d'approvisionnement (pièces, carburant) ;",
             "insécurité sur les sites et convois ;", "non-respect du contenu local."])),
         ('dispositif', "Le dispositif outillé", """
<p>Ces risques s'importent dans votre <a href="/logiciel-cartographie-des-risques">cartographie</a> avec leurs
contrôles types, puis s'ajustent à vos sites. Les <a href="/logiciel-controle-de-caisse">relevés terrain</a> hors
ligne servent aux visites de site et aux constats, les <a href="/indicateurs-risques-kri">indicateurs</a> suivent
par exemple la consommation de carburant ou les incidents de sécurité, et les <a
href="/logiciel-anticorruption">contrôles anticorruption</a> couvrent les relations avec les administrations.</p>"""),
     ],
     faq=[("Egalyx fonctionne-t-il sur des sites isolés ?", "Les relevés terrain se saisissent sans réseau et partent "
                                                            "au retour de la connexion ; le reste de l'outil demande une connexion."),
          ("Peut-on gérer plusieurs sites ou filiales ?", "Oui, chaque site peut être une entité, avec une vue consolidée."),
          ("Les risques environnementaux et sociaux sont-ils couverts ?", "Oui, ils font partie de la bibliothèque du secteur.")],
     liens=['logiciel-gestion-des-risques', 'logiciel-anticorruption', 'logiciel-controle-de-caisse', 'logiciel-grc-industrie-distribution'],
     blog=['gestion-risques-secteur-minier-afrique', 'gestion-risques-energie-electricite-afrique', 'cartographie-risques-climat-esg'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-grc-industrie-distribution',
     titre="Logiciel GRC pour l'industrie et la distribution | Egalyx",
     description="Gestion des risques pour l'industrie et la distribution : stocks et démarque, approvisionnement, qualité produit, impayés, fraude douanière, incendie.",
     court="Industrie et distribution",
     resume="Stocks, approvisionnement, qualité, impayés, douane : les risques de l'industrie et du commerce.",
     h1="Gestion des risques et contrôle interne pour l'industrie et la distribution",
     chapo="Usines, entrepôts, réseaux de distribution : les risques se cachent dans les stocks, les achats, les "
           "ventes à crédit et la chaîne d'approvisionnement. Egalyx combine une bibliothèque de risques du secteur "
           "et des tests sur vos données d'achats, de ventes et de paiements.",
     points=[("Risques du secteur", "Approvisionnement, démarque, qualité, impayés, douane, incendie, dépendance client."),
             ("Données testées", "Achats fractionnés, remises hors politique, ventes à des clients bloqués…"),
             ("Terrain", "Inventaires et constats en entrepôt saisis sur téléphone.")],
     sections=[
         ('risques', "Les risques majeurs du secteur", _risques([
             "rupture d'approvisionnement en matières premières ;", "écarts d'inventaire et démarque inconnue ;",
             "non-conformité qualité d'un produit ;", "créances clients impayées ;", "pratiques anticoncurrentielles ;",
             "panne d'un équipement de production critique ;", "fraude douanière et fiscale ;",
             "contrefaçon des produits de la marque ;", "incendie sur un site de production ou un entrepôt ;",
             "dépendance à un grand client."])),
         ('tests', "Des tests sur vos achats et vos ventes", """
<p>L'<a href="/logiciel-detection-fraude">analyse de données</a> repère les achats fractionnés sous le seuil, les
écarts de prix pour un même article, les remises hors politique commerciale, les dépassements de limite de
crédit, les ventes à des clients bloqués et les avoirs sans facture d'origine. Les audits qualité et les plans
d'action complètent le dispositif.</p>"""),
     ],
     faq=[("Egalyx gère-t-il les stocks ?", "Non, ce n'est pas un logiciel de gestion de stock ; il contrôle les "
                                            "risques liés aux stocks à partir de vos données et de vos inventaires."),
          ("Peut-on tester nos données de ventes ?", "Oui, huit tests portent sur les ventes et les encaissements."),
          ("Convient-il à une PME industrielle ?", "Oui, le diagnostic express prépare une première cartographie en quelques minutes.")],
     liens=['logiciel-detection-fraude', 'logiciel-gestion-risques-pme', 'logiciel-audit-qualite', 'logiciel-grc-mines-energie'],
     blog=['gestion-risques-industrie-usines', 'gestion-risques-distribution-commerce', 'risque-credit-clients-impayes'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-grc-telecoms',
     titre="Logiciel GRC pour les télécoms et le mobile money | Egalyx",
     description="Gestion des risques télécoms et mobile money : fraude SIM box, pertes de revenus, LBC/FT, identification des abonnés, pannes, cybersécurité.",
     court="Télécoms et mobile money",
     resume="Fraude télécom, pertes de revenus, LBC/FT mobile money, abonnés, pannes et cybersécurité.",
     h1="Gestion des risques et conformité pour les télécoms et le mobile money",
     chapo="Opérateurs, fournisseurs d'accès et émetteurs de monnaie électronique cumulent des risques techniques, "
           "de fraude et de conformité. Egalyx relie la cartographie du secteur, les incidents, les indicateurs et "
           "les obligations envers l'autorité de régulation et la banque centrale.",
     points=[("Fraude", "SIM box, contournement, fraude interne dans la distribution, pertes de revenus."),
             ("Conformité", "Identification des abonnés, qualité de service, données personnelles, LBC/FT."),
             ("Continuité", "Pannes du réseau et cyberattaques suivies comme des scénarios de crise.")],
     sections=[
         ('risques', "Les risques majeurs du secteur", _risques([
             "panne majeure du réseau ;", "fraude télécom (SIM box, contournement, itinérance) ;",
             "fraude et blanchiment sur le mobile money ;", "non-respect des obligations de qualité de service ;",
             "fuite de données clients ;", "pertes de revenus (facturation incomplète) ;",
             "identification des abonnés non conforme ;", "cyberattaque sur le cœur de réseau ;",
             "dépendance à un équipementier ;", "fraude interne dans la distribution."])),
         ('outils', "Le dispositif outillé", """
<p>Les <a href="/indicateurs-risques-kri">indicateurs</a> suivent les taux de fraude, les écarts de facturation ou
la disponibilité du réseau, avec alertes. Les tests <a href="/logiciel-criblage-sanctions">LCB-FT</a> repèrent les
dépôts fractionnés et les fonds en transit rapide. Le module de continuité d'activité couvre les scénarios de
panne, et les <a href="/logiciel-revue-des-habilitations">revues d'habilitations</a> les accès aux plateformes sensibles.</p>"""),
     ],
     faq=[("Egalyx détecte-t-il la fraude SIM box en temps réel ?", "Non, ce n'est pas un système de détection réseau ; "
                                                                    "il pilote le risque, les contrôles, les indicateurs et les incidents."),
          ("Le mobile money est-il couvert ?", "Oui, avec les risques LBC/FT et les tests sur les opérations."),
          ("Peut-on suivre les obligations envers le régulateur ?", "Oui, via la veille réglementaire et le plan de contrôle de conformité.")],
     liens=['logiciel-risque-operationnel', 'logiciel-criblage-sanctions', 'logiciel-revue-des-habilitations', 'indicateurs-risques-kri'],
     blog=['gestion-risques-telecoms-mobile-money', 'gestion-risques-fintech-afrique', 'cartographie-risques-cyber'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-gestion-risques-pme',
     titre="Logiciel de gestion des risques pour PME | Egalyx",
     description="Gestion des risques pour PME : diagnostic express en 10 minutes, cartographie, contrôles, plan d'action et indicateurs préparés automatiquement.",
     court="Gestion des risques PME",
     resume="Un diagnostic express prépare cartographie, contrôles, plan d'action et indicateurs.",
     h1="La gestion des risques d'une PME, prête en quelques minutes",
     chapo="Une PME n'a souvent ni risk manager ni contrôleur interne. Le diagnostic express d'Egalyx pose une "
           "trentaine de questions simples et prépare automatiquement une cartographie des risques, les contrôles "
           "à mettre en place, un plan d'action et des indicateurs, avec un responsable proposé pour chaque risque.",
     points=[("27 questions simples", "Espèces, paiements, clients, fournisseurs, informatique, assurances, échéances…"),
             ("Un plan prêt", "Les cinq actions prioritaires avec responsable et échéance."),
             ("Des progrès mesurés", "Refaites le diagnostic dans un an : la synthèse montre ce qui s'est amélioré.")],
     sections=[
         ('diagnostic', "Le diagnostic express", """
<p>Les questions portent sur ce que vous connaissez déjà : votre pays, votre activité, votre taille, vos paiements,
vos clients et fournisseurs, vos sauvegardes, vos assurances. Les réponses donnent les risques pertinents, cotés
selon votre situation (une petite structure encaisse moins bien un choc financier), avec les textes de votre pays
cités (Côte d'Ivoire, UEMOA, CEMAC, France).</p>"""),
         ('ensuite', "Après le diagnostic", """
<p>Une nouvelle <a href="/logiciel-cartographie-des-risques">cartographie</a> est créée avec les contrôles types,
le <a href="/plan-action-correctif-logiciel">plan d'action</a> et les <a href="/indicateurs-risques-kri">indicateurs</a>.
La synthèse d'une page est faite pour le dirigeant : risques prioritaires, actions du trimestre, et « qui s'occupe
de quoi ». Vous pouvez enregistrer vos réponses et finir plus tard.</p>"""),
         ('grandir', "Grandir sans changer d'outil", """
<p>Quand l'entreprise grandit, d'autres modules s'ajoutent : <a href="/logiciel-detection-fraude">tests sur les
données</a>, <a href="/logiciel-controle-interne">campagnes de contrôle</a>, <a href="/logiciel-gestion-des-tiers">évaluation
des fournisseurs</a>. Les données du diagnostic restent la base.</p>"""),
     ],
     faq=[("Combien de temps prend le diagnostic ?", "Une dizaine de minutes."),
          ("Faut-il être expert en gestion des risques ?", "Non, les questions sont écrites pour un dirigeant, avec une aide pour chacune."),
          ("Le diagnostic modifie-t-il nos données existantes ?", "Non, il crée une nouvelle cartographie ; rien n'est modifié ailleurs.")],
     liens=['controle-interne-logiciel-pme', 'logiciel-gestion-des-risques', 'logiciel-cartographie-des-risques', 'logiciel-grc-industrie-distribution'],
     blog=['gestion-risques-pme-cote-divoire', 'controle-interne-pme-sans-equipe-dediee', 'logiciel-grc-pme-eti-france'])

# ---------------------------------------------------------------------------------------------------------------
page('logiciel-pilotage-strategique-risques',
     titre="Logiciel de pilotage stratégique et des risques | Egalyx",
     description="Pilotage de la direction : objectifs stratégiques, avancement, risques qui les menacent, indicateurs et rapport au conseil, sur un même tableau de bord.",
     court="Pilotage stratégique",
     resume="Objectifs, avancement, risques qui les menacent et tableau de bord de la direction.",
     h1="Relier les objectifs de la direction aux risques qui les menacent",
     chapo="La gestion des risques prend tout son sens quand elle sert la stratégie. Egalyx relie les objectifs du "
           "plan de la direction à leur avancement, aux risques qui peuvent les compromettre et aux indicateurs qui "
           "préviennent, sur un tableau de bord fait pour le comité de direction et le conseil.",
     points=[("Objectifs suivis", "Cible, échéance, responsable et avancement de chaque objectif."),
             ("Risques reliés", "Les risques de la cartographie qui menacent chaque objectif."),
             ("Une vue pour le conseil", "Tableau de bord stratégique et rapport au comité.")],
     sections=[
         ('objectifs', "Des objectifs aux risques", """
<p>Chaque objectif stratégique (croissance, nouveau marché, transformation, conformité) est décrit avec sa cible
et son échéance, puis relié aux risques qui peuvent l'empêcher. Un objectif en retard dont les risques montent
devient une alerte pour la direction, avant d'être un échec constaté.</p>"""),
         ('tableau', "Le tableau de bord de la direction", """
<p>Le tableau de bord rassemble l'avancement des objectifs, les risques majeurs et leur tendance, les <a
href="/indicateurs-risques-kri">indicateurs</a> en alerte et les actions en retard. La synthèse alimente le <a
href="/logiciel-reporting-comite-audit">rapport au comité</a> et les échanges avec le conseil d'administration.</p>"""),
     ],
     faq=[("Egalyx remplace-t-il un outil de gestion de projet ?", "Non, il suit les objectifs et leurs risques au niveau "
                                                                    "de la direction, pas les tâches détaillées."),
          ("Qui met à jour l'avancement ?", "Le responsable de chaque objectif, au fil de l'eau."),
          ("Le conseil peut-il y accéder ?", "Les administrateurs peuvent recevoir le rapport ou un accès en lecture.")],
     liens=['gouvernance-entreprise-logiciel', 'logiciel-reporting-comite-audit', 'logiciel-quantification-des-risques', 'logiciel-grc'],
     blog=['risques-strategiques-pilotage', 'gouvernance-conseil-administration-risques', 'appetence-au-risque-definir'])
