"""Lot 18 — pays d'Afrique francophone et Maghreb."""

ARTICLES = [
dict(
    slug='gestion-risques-entreprise-burkina-faso',
    titre="Gestion des risques et contrôle interne au Burkina Faso",
    description="Cadre UEMOA et OHADA, banques, SFD, mines, secteur public, contexte sécuritaire : les repères pour la gestion des risques des organisations au Burkina Faso.",
    h1="Gestion des risques et contrôle interne au Burkina Faso : les repères",
    chapo="Le Burkina Faso partage le socle réglementaire de l'UEMOA et de l'OHADA. Le contexte sécuritaire, l'importance du secteur minier et le poids de la microfinance donnent à la gestion des risques des organisations burkinabè des priorités particulières.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Burkina Faso, contrôle interne Ouagadougou, audit interne Burkina, conformité Burkina Faso",
    corps="""
## Le socle réglementaire

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques | circulaires de la Commission bancaire de l'UMOA (2017) |
| microfinance | réglementation des SFD de l'UMOA |
| assurances | Code CIMA |
| finances publiques | directives de l'UEMOA, budget programme |
| LBC/FT | loi uniforme de l'UEMOA transposée, CENTIF |

## Les risques marquants

- **sécurité** : protection du personnel, des sites et des déplacements ; continuité dans les zones affectées ;
- **mines** : environnement, communautés, conformité au code minier, transparence ;
- **microfinance** : contrôle des caisses et des agences éloignées, qualité du portefeuille ;
- **secteur public** : exécution budgétaire, marchés publics, redevabilité ;
- **climat** : impact sur l'agriculture et les revenus des ménages.

## La continuité d'activité

Dans un contexte sécuritaire difficile, le plan de continuité prend une dimension concrète : travail à distance, sites de repli, procédures d'évacuation, communication de crise, sécurité des déplacements. Les organisations doivent le tester et le mettre à jour régulièrement.

## Les priorités

1. Une cartographie intégrant les risques sécuritaires et leurs impacts sur les activités.
2. Un plan de continuité réaliste et testé.
3. Un contrôle à distance des sites et agences éloignés.
4. Une conformité organisée (LBC/FT, anticorruption, données personnelles).
5. Un suivi rigoureux des recommandations des contrôles.

## Un outil en ligne

Un outil accessible en ligne permet aux sites et agences de déclarer leurs incidents, d'exécuter leurs contrôles et de suivre leurs actions, et au siège de piloter à distance. Egalyx est utilisable depuis n'importe quel navigateur.
""",
    faq=[
        ("Les banques burkinabè appliquent-elles les circulaires de 2017 ?", "Oui, comme l'ensemble des établissements de crédit de l'UMOA."),
        ("Comment intégrer le risque sécuritaire à la cartographie ?", "Comme un risque à part entière, avec ses impacts sur les personnes et les activités, et des mesures de continuité adaptées."),
    ],
    modules=['cartographie', 'pca', 'incidents', 'controle_interne', 'multi'],
    liens=['gestion-risques-banques-afrique-ouest', 'controle-interne-microfinance-sfd-umoa', 'plan-continuite-activite-pca', 'gestion-risques-secteur-minier-afrique'],
),
dict(
    slug='gestion-risques-entreprise-mali',
    titre="Gestion des risques et contrôle interne au Mali",
    description="Cadre UEMOA et OHADA, banques, SFD, mines d'or, secteur public, sécurité et continuité : les repères pour la gestion des risques des organisations au Mali.",
    h1="Gestion des risques et contrôle interne au Mali : les repères",
    chapo="Au Mali, les organisations évoluent dans un cadre réglementaire régional (UEMOA, OHADA) et un environnement marqué par les enjeux sécuritaires. L'or, la microfinance et le secteur public sont des terrains où la maîtrise des risques est déterminante.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Mali, contrôle interne Bamako, audit interne Mali, conformité entreprise Mali",
    corps="""
## Le socle réglementaire

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques | circulaires de la Commission bancaire de l'UMOA |
| microfinance | réglementation des SFD de l'UMOA |
| assurances | Code CIMA |
| finances publiques | directives de l'UEMOA |
| LBC/FT | législation uniforme de l'UEMOA, CENTIF |

Le Mali dispose également d'une loi sur la protection des données à caractère personnel (loi n° 2013-015) et d'une autorité de contrôle.

## Les risques marquants

- sécurité des personnes et des sites, continuité ;
- secteur aurifère : conformité au code minier, environnement, communautés, transparence ;
- microfinance : qualité du portefeuille, contrôle des agences ;
- secteur public : exécution du budget, marchés publics, arriérés ;
- logistique d'un pays enclavé : corridors, délais, coûts.

## Le contrôle dans un environnement difficile

Lorsque les déplacements sont contraints, le contrôle doit s'appuyer sur :

- des contrôles exécutés localement et documentés avec preuves ;
- des indicateurs remontés régulièrement au siège ;
- l'analyse de données centralisée ;
- des visites ciblées sur les sites à risque.

## Les priorités

1. Une cartographie à jour intégrant les risques sécuritaires et logistiques.
2. Un plan de continuité testé.
3. Un contrôle interne documenté et pilotable à distance.
4. Une conformité organisée (LBC/FT, données, anticorruption).
5. Un audit interne qui cible les zones à risque.

## Un outil pour piloter à distance

Un outil en ligne permet de collecter contrôles, incidents et indicateurs depuis tous les sites, et de consolider la vision au siège. Egalyx est conçu pour les organisations multi-sites d'Afrique francophone.
""",
    faq=[
        ("Les SFD maliens sont-ils soumis à la réglementation de l'UMOA ?", "Oui, les SFD relèvent de la réglementation commune des SFD de l'UMOA, transposée au niveau national."),
        ("Comment contrôler des agences difficiles d'accès ?", "Par des contrôles locaux documentés, des indicateurs remontés au siège, l'analyse de données et des visites ciblées."),
    ],
    modules=['cartographie', 'pca', 'controle_interne', 'kri', 'multi'],
    liens=['controle-interne-microfinance-sfd-umoa', 'gestion-risques-secteur-minier-afrique', 'plan-continuite-activite-pca'],
),
dict(
    slug='gestion-risques-entreprise-benin',
    titre="Gestion des risques et contrôle interne au Bénin",
    description="UEMOA, OHADA, code du numérique, port de Cotonou, secteur public : les repères de la gestion des risques et du contrôle interne au Bénin.",
    h1="Gestion des risques et contrôle interne au Bénin : les repères",
    chapo="Le Bénin a engagé d'importantes réformes de modernisation de l'administration et du numérique. Son code du numérique, son port et son secteur financier font de la conformité et du contrôle interne des sujets d'actualité pour les organisations.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Bénin, contrôle interne Cotonou, audit interne Bénin, conformité code du numérique Bénin",
    corps="""
## Le socle réglementaire

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques | circulaires de la Commission bancaire de l'UMOA |
| microfinance | réglementation des SFD de l'UMOA |
| assurances | Code CIMA |
| finances publiques | directives de l'UEMOA, budget programme |
| numérique et données | code du numérique (loi n° 2017-20) |
| LBC/FT | législation uniforme de l'UEMOA, CENTIF |

## Le code du numérique

Le code du numérique du Bénin regroupe notamment les règles sur la protection des données personnelles, la cybersécurité et les transactions électroniques. La protection des données relève de l'Autorité de protection des données personnelles (APDP). Les organisations qui traitent des données de clients, de patients ou de salariés doivent en tenir compte.

## Les secteurs et leurs risques

- **port et logistique** : sûreté, douane, corruption, délais ;
- **coton et agro-industrie** : approvisionnement, prix, qualité ;
- **banque et microfinance** : crédit, LBC/FT, contrôle des agences ;
- **secteur public** : performance des programmes, marchés publics, redevabilité.

## Les priorités

1. Une cartographie des risques intégrant les obligations du code du numérique.
2. Un dispositif de protection des données (registre, sécurité, droits des personnes).
3. Un contrôle interne documenté sur les processus sensibles.
4. Une conformité LBC/FT pour les assujettis.
5. Un audit interne et un suivi des recommandations.

## Un outil adapté

Egalyx permet de gérer ensemble la cartographie des risques, les contrôles, la conformité et l'audit, en français et avec les référentiels de l'UEMOA. Les modules sont activés selon les besoins de chaque organisation.
""",
    faq=[
        ("Quelle autorité contrôle les données personnelles au Bénin ?", "L'Autorité de protection des données personnelles (APDP), en application du code du numérique."),
        ("Les banques béninoises appliquent-elles les circulaires UMOA de 2017 ?", "Oui, comme toutes les banques de l'Union."),
    ],
    modules=['cartographie', 'rgpd', 'controle_interne', 'lcbft', 'audit'],
    liens=['gestion-risques-ports-logistique', 'gestion-risques-banques-afrique-ouest', 'logiciel-grc-afrique-francophone'],
),
dict(
    slug='gestion-risques-entreprise-togo',
    titre="Gestion des risques et contrôle interne au Togo",
    description="UEMOA, OHADA, protection des données, port de Lomé, groupes régionaux : les repères de la gestion des risques et du contrôle interne au Togo.",
    h1="Gestion des risques et contrôle interne au Togo : les repères",
    chapo="Avec le port de Lomé et la présence de sièges d'institutions financières régionales, le Togo occupe une place particulière en Afrique de l'Ouest. Les organisations y conjuguent exigences régionales et obligations nationales.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Togo, contrôle interne Lomé, audit interne Togo, conformité entreprise Togo",
    corps="""
## Le socle réglementaire

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques | circulaires de la Commission bancaire de l'UMOA |
| microfinance | réglementation des SFD de l'UMOA |
| assurances | Code CIMA |
| finances publiques | directives de l'UEMOA |
| données personnelles | loi n° 2019-014 relative à la protection des données à caractère personnel |
| LBC/FT | législation uniforme de l'UEMOA, CENTIF |

## Les secteurs et leurs risques

- **logistique et port** : sûreté, douane, transit vers les pays de l'hinterland ;
- **banque** : présence de groupes bancaires régionaux, gouvernance de groupe, risques transfrontaliers ;
- **secteur public** : réformes budgétaires, marchés publics, redevabilité ;
- **PME** : trésorerie, dépendance à quelques clients, formalisation.

## Les groupes régionaux

Pour un groupe dont le siège est au Togo et les filiales dans plusieurs pays, l'enjeu est d'harmoniser le contrôle interne et la gestion des risques tout en respectant les obligations de chaque pays. Un référentiel commun, une cartographie consolidée et un audit interne de groupe sont les piliers du dispositif.

## Les priorités

1. Une cartographie intégrant les risques régionaux et transfrontaliers.
2. Un dispositif de protection des données conforme à la loi de 2019.
3. Un contrôle interne homogène entre entités.
4. Une conformité LBC/FT et sanctions.
5. Un suivi des recommandations de toutes origines.

## Un outil multi-entités

Egalyx fonctionne en multi-entités : chaque filiale gère son dispositif, le groupe consolide. Une démonstration permet de vérifier l'adéquation à votre organisation.
""",
    faq=[
        ("Le Togo a-t-il une loi sur les données personnelles ?", "Oui, la loi n° 2019-014 relative à la protection des données à caractère personnel."),
        ("Comment un groupe régional peut-il harmoniser son contrôle interne ?", "Par un référentiel commun, des contrôles clés identiques, un reporting homogène et un audit interne de groupe."),
    ],
    modules=['cartographie', 'multi', 'controle_interne', 'rgpd', 'lcbft'],
    liens=['logiciel-grc-groupe-multi-filiales', 'gestion-risques-ports-logistique', 'gestion-risques-banques-afrique-ouest'],
),
dict(
    slug='gestion-risques-entreprise-niger',
    titre="Gestion des risques et contrôle interne au Niger",
    description="UEMOA, OHADA, ressources extractives, microfinance, projets financés, sécurité : les repères de la gestion des risques au Niger.",
    h1="Gestion des risques et contrôle interne au Niger : les repères",
    chapo="Au Niger, les organisations font face à des défis particuliers : vaste territoire, contexte sécuritaire, dépendance aux ressources extractives et aux financements extérieurs. Un dispositif de gestion des risques réaliste et pilotable à distance est une nécessité.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Niger, contrôle interne Niamey, audit interne Niger, conformité Niger",
    corps="""
## Le socle réglementaire

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques | circulaires de la Commission bancaire de l'UMOA |
| microfinance | réglementation des SFD de l'UMOA |
| assurances | Code CIMA |
| finances publiques | directives de l'UEMOA |
| LBC/FT | législation uniforme de l'UEMOA, CENTIF |

## Les risques marquants

- sécurité des personnes, des sites et des déplacements ;
- ressources extractives (uranium, pétrole) : environnement, transparence, dépendance ;
- projets financés par des bailleurs : gestion fiduciaire, passation des marchés ;
- microfinance : contrôle des agences, qualité du portefeuille ;
- climat : sécheresses, sécurité alimentaire.

## Les projets financés

Une part importante de l'investissement public passe par des projets financés par des partenaires techniques et financiers. Les unités de gestion de ces projets doivent démontrer une gestion fiduciaire rigoureuse : manuel de procédures, passation conforme, suivi des audits et des recommandations.

## Le contrôle à distance

- contrôles locaux documentés avec preuves ;
- indicateurs remontés régulièrement ;
- analyse de données centralisée ;
- missions ciblées.

## Les priorités

1. Une cartographie intégrant les risques sécuritaires et climatiques.
2. Un plan de continuité testé.
3. Une gestion fiduciaire robuste pour les projets financés.
4. Une conformité LBC/FT organisée.
5. Un suivi des recommandations des contrôles et des bailleurs.

## Un outil en ligne

Egalyx permet de collecter et suivre contrôles, incidents, audits et recommandations depuis tous les sites, et de rendre compte aux organes et aux partenaires.
""",
    faq=[
        ("Les projets financés par les bailleurs ont-ils des exigences spécifiques ?", "Oui : manuel de procédures, règles de passation, rapports financiers et audits annuels selon les règles de chaque bailleur."),
        ("Comment gérer le risque sécuritaire ?", "En l'intégrant à la cartographie, avec des mesures de protection et un plan de continuité testé."),
    ],
    modules=['cartographie', 'pca', 'audit', 'recommandations', 'multi'],
    liens=['projets-finances-bailleurs-controle-interne', 'plan-continuite-activite-pca', 'controle-interne-microfinance-sfd-umoa'],
),
dict(
    slug='gestion-risques-entreprise-guinee',
    titre="Gestion des risques et contrôle interne en Guinée",
    description="OHADA, BCRG, secteur minier, entreprises publiques, LBC/FT : les repères de la gestion des risques et du contrôle interne en Guinée.",
    h1="Gestion des risques et contrôle interne en Guinée : les repères",
    chapo="La Guinée est membre de l'OHADA mais n'appartient pas à l'UEMOA : elle dispose de sa propre monnaie et de sa propre banque centrale. Le secteur minier y occupe une place majeure, avec de grands projets et des exigences fortes de la part des partenaires internationaux.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Guinée, contrôle interne Conakry, audit interne Guinée, secteur minier Guinée risques",
    corps="""
## Le cadre applicable

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA |
| comptabilité | SYSCOHADA révisé |
| banques | réglementation de la Banque centrale de la République de Guinée (BCRG) |
| monnaie | franc guinéen |
| mines | code minier national |
| LBC/FT | législation nationale, cellule de renseignement financier |

## Les risques marquants

- **mines** : environnement, réinstallation des populations, sécurité, conformité au code minier, transparence des paiements, infrastructures associées ;
- **change** : franc guinéen, opérations en devises ;
- **secteur public** : gouvernance des entreprises publiques, marchés publics ;
- **corruption** : autorisations, douanes, sous-traitance ;
- **infrastructures** : énergie, transport.

## Les grands projets

Les grands projets miniers et d'infrastructures mobilisent des financements internationaux exigeants : normes environnementales et sociales, anticorruption, gestion des sous-traitants, transparence. Les entreprises guinéennes qui y participent comme sous-traitants ou partenaires doivent pouvoir démontrer leur maîtrise des risques.

## Les priorités

1. Une cartographie intégrant les risques de change et de contrepartie.
2. Un programme de conformité anticorruption, exigé par les donneurs d'ordre.
3. Un contrôle interne documenté sur les achats, la trésorerie et la paie.
4. Un audit interne indépendant pour les organisations de taille significative.
5. Un suivi des recommandations des contrôles et des partenaires.

## Un outil en français

Egalyx propose un outil en ligne, en français, qui intègre les référentiels de l'OHADA et peut être paramétré pour les spécificités nationales.
""",
    faq=[
        ("La Guinée applique-t-elle les circulaires de la Commission bancaire de l'UMOA ?", "Non, la Guinée n'est pas membre de l'UMOA ; ses banques relèvent de la BCRG."),
        ("La Guinée est-elle membre de l'OHADA ?", "Oui, les Actes uniformes OHADA et le SYSCOHADA s'y appliquent."),
    ],
    modules=['cartographie', 'conformite', 'controle_interne', 'audit'],
    liens=['gestion-risques-secteur-minier-afrique', 'programme-conformite-anticorruption-afrique', 'evaluation-risques-fournisseurs-tiers'],
),
dict(
    slug='gestion-risques-entreprise-rdc',
    titre="Gestion des risques et contrôle interne en RDC",
    description="OHADA, BCC, ARCA, mines, dollarisation, entreprises publiques, LBC/FT : les repères de la gestion des risques en RD Congo.",
    h1="Gestion des risques et contrôle interne en République démocratique du Congo",
    chapo="La RDC est le plus grand pays francophone d'Afrique et un acteur minier mondial (cuivre, cobalt). Membre de l'OHADA depuis 2012, elle dispose de ses propres autorités monétaires et de supervision. Les enjeux de gouvernance et de conformité y sont considérables.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques RDC, contrôle interne Kinshasa, audit interne RDC, conformité RDC, risques miniers RDC",
    corps="""
## Le cadre applicable

| Domaine | Cadre |
|---|---|
| droit des sociétés | Actes uniformes OHADA (membre depuis 2012) |
| comptabilité | SYSCOHADA révisé |
| banques | réglementation de la Banque centrale du Congo (BCC) |
| assurances | Autorité de régulation et de contrôle des assurances (ARCA) |
| mines | code minier national |
| LBC/FT | législation nationale, cellule nationale des renseignements financiers |

## Les risques marquants

- **mines** : traçabilité des minerais, devoir de diligence sur la chaîne d'approvisionnement, conditions de travail, environnement, communautés ;
- **dollarisation** : opérations en dollars et en francs congolais, risque de change ;
- **gouvernance** : entreprises publiques, marchés publics, corruption ;
- **logistique** : immensité du territoire, infrastructures ;
- **sécurité** : situation dans certaines provinces.

## Le devoir de diligence minier

Les acheteurs internationaux de cuivre, de cobalt et d'autres minerais exigent un devoir de diligence sur la chaîne d'approvisionnement, notamment sur les risques liés aux conflits et aux droits humains, en s'appuyant sur les guides de l'OCDE. Les fournisseurs doivent documenter leurs risques et leurs mesures.

## Les priorités

1. Une cartographie intégrant les risques de chaîne d'approvisionnement et de droits humains.
2. Un programme de conformité anticorruption et LBC/FT.
3. Un contrôle interne documenté, y compris sur les opérations en devises.
4. Un audit interne indépendant.
5. Un suivi rigoureux des recommandations.

## Un outil pour un grand territoire

Un outil en ligne, multi-sites, permet de collecter les données des provinces et de consolider la vision au siège. Egalyx est disponible en français et utilisable depuis n'importe quel navigateur.
""",
    faq=[
        ("Depuis quand la RDC est-elle membre de l'OHADA ?", "Depuis 2012 ; les Actes uniformes y sont applicables."),
        ("Qui régule les assurances en RDC ?", "L'Autorité de régulation et de contrôle des assurances (ARCA)."),
    ],
    modules=['cartographie', 'conformite', 'lcbft', 'controle_interne', 'multi'],
    liens=['gestion-risques-secteur-minier-afrique', 'devoir-de-vigilance-cartographie-risques', 'programme-conformite-anticorruption-afrique'],
),
dict(
    slug='gestion-risques-entreprise-madagascar',
    titre="Gestion des risques et contrôle interne à Madagascar",
    description="Banque centrale, CSBF, données personnelles, mines, agriculture, cyclones : les repères de la gestion des risques à Madagascar.",
    h1="Gestion des risques et contrôle interne à Madagascar : les repères",
    chapo="Madagascar n'appartient ni à l'UEMOA, ni à la CEMAC, ni à l'OHADA : son cadre juridique et financier est national. Les risques climatiques, l'importance de l'agriculture d'exportation et des ressources minières marquent les priorités des organisations.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Madagascar, contrôle interne Antananarivo, audit interne Madagascar, conformité Madagascar",
    corps="""
## Le cadre applicable

| Domaine | Cadre |
|---|---|
| droit des sociétés | droit national (Madagascar n'est pas membre de l'OHADA) |
| comptabilité | plan comptable général national |
| banques | Banque centrale de Madagascar, Commission de supervision bancaire et financière (CSBF) |
| monnaie | ariary |
| données personnelles | loi n° 2014-038 sur la protection des données à caractère personnel |
| LBC/FT | législation nationale, service de renseignement financier |

## Les risques marquants

- **climat** : cyclones, sécheresses dans le Sud, inondations ; continuité des activités et des approvisionnements ;
- **agriculture d'exportation** (vanille, girofle, litchi) : qualité, traçabilité, prix, fraude ;
- **mines** : environnement, communautés, conformité ;
- **change** : ariary et devises ;
- **gouvernance** : entreprises publiques, marchés publics.

## La continuité face aux cyclones

Pour les organisations exposées, le plan de continuité doit prévoir les cyclones : alerte précoce, protection des sites et des stocks, communication avec le personnel, sauvegarde des données, reprise après l'événement. Un retour d'expérience après chaque saison cyclonique améliore le dispositif.

## Les priorités

1. Une cartographie intégrant les risques climatiques et de change.
2. Un plan de continuité adapté aux aléas naturels.
3. Un contrôle interne documenté sur les processus financiers.
4. Une conformité LBC/FT et données personnelles.
5. Un audit interne et un suivi des recommandations.

## Un outil en français

Egalyx est un outil en ligne, en français, paramétrable pour un cadre national comme celui de Madagascar : les référentiels de risques et de conformité sont adaptables.
""",
    faq=[
        ("Madagascar applique-t-il le SYSCOHADA ?", "Non, Madagascar n'est pas membre de l'OHADA et applique son propre plan comptable."),
        ("Qui supervise les banques à Madagascar ?", "La Commission de supervision bancaire et financière (CSBF), auprès de la Banque centrale de Madagascar."),
    ],
    modules=['cartographie', 'pca', 'controle_interne', 'lcbft'],
    liens=['plan-continuite-activite-pca', 'cartographie-risques-climat-esg', 'logiciel-grc-afrique-francophone'],
),
dict(
    slug='gestion-risques-entreprise-tunisie',
    titre="Gestion des risques et contrôle interne en Tunisie",
    description="BCT, loi bancaire 2016-48, CMF, protection des données (INPDP), LBC/FT (CTAF) : les repères de la gestion des risques et du contrôle interne en Tunisie.",
    h1="Gestion des risques et contrôle interne en Tunisie : les repères",
    chapo="La Tunisie dispose d'un secteur financier structuré, avec une banque centrale et des autorités de marché exigeantes en matière de gouvernance, de contrôle interne et de conformité. Les organisations tunisiennes recherchent des outils francophones capables de couvrir ces exigences.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Tunisie, contrôle interne Tunisie, audit interne Tunis, solution GRC Tunisie, conformité BCT",
    corps="""
## Le cadre applicable

| Domaine | Cadre |
|---|---|
| banques | loi n° 2016-48 relative aux banques et aux établissements financiers ; circulaires de la Banque centrale de Tunisie (BCT) |
| marché financier | Conseil du marché financier (CMF) |
| assurances | Comité général des assurances |
| données personnelles | loi organique n° 2004-63, Instance nationale de protection des données personnelles (INPDP) |
| LBC/FT | législation nationale, Commission tunisienne des analyses financières (CTAF) |

## Les attentes en matière de contrôle interne

Les établissements de crédit sont soumis aux exigences de la BCT sur la gouvernance, le contrôle interne, la gestion des risques et la conformité. Les infrastructures de marché et les intermédiaires relèvent des règles du CMF. Les attentes portent sur :

- une gouvernance avec des comités spécialisés (audit, risques) ;
- des fonctions de contrôle indépendantes (audit interne, gestion des risques, conformité) ;
- une cartographie des risques, dont les risques opérationnels ;
- un dispositif LBC/FT ;
- un plan de continuité d'activité ;
- un reporting régulier aux autorités.

## Les besoins des organisations

Banques, établissements financiers, infrastructures de marché, assurances et grandes entreprises recherchent des solutions couvrant l'ensemble du champ GRC : cartographie, incidents, KRI, contrôle permanent, audit interne, conformité, continuité, avec une interface en français et des possibilités d'installation sur site lorsque les politiques de sécurité l'exigent.

## Les priorités

1. Un référentiel unique des risques et des contrôles, partagé par les trois lignes.
2. La collecte des incidents et le suivi des KRI.
3. Un audit interne outillé et un suivi des recommandations des autorités.
4. Une conformité organisée, y compris pour la protection des données.
5. Un plan de continuité documenté et testé.

## Egalyx en Tunisie

Egalyx propose une solution GRC complète en français, disponible en ligne, avec une installation sur site étudiée sur demande lorsque la politique de sécurité de l'organisation l'exige. Une démonstration permet de vérifier l'adéquation au cadre tunisien.
""",
    faq=[
        ("Quelle loi encadre les banques en Tunisie ?", "La loi n° 2016-48 du 11 juillet 2016 relative aux banques et aux établissements financiers, complétée par les circulaires de la BCT."),
        ("Une solution GRC peut-elle être installée sur site ?", "Certaines solutions le permettent ; pour Egalyx, une installation sur site s'étudie sur demande, selon les exigences de sécurité de l'organisation."),
    ],
    modules=['cartographie', 'incidents', 'kri', 'controle_interne', 'audit', 'conformite', 'pca'],
    liens=['logiciel-grc-cloud-ou-installation-locale', 'cahier-des-charges-logiciel-grc', 'appel-offres-logiciel-audit-interne'],
),
dict(
    slug='gestion-risques-entreprise-maroc',
    titre="Gestion des risques et contrôle interne au Maroc",
    description="Bank Al-Maghrib, AMMC, ACAPS, loi 09-08 (CNDP), LBC/FT, établissements publics : les repères de la gestion des risques et du contrôle interne au Maroc.",
    h1="Gestion des risques et contrôle interne au Maroc : les repères",
    chapo="Le Maroc dispose d'un secteur financier développé et d'autorités de supervision exigeantes. Les établissements et entreprises publics, les groupes privés et leurs filiales en Afrique subsaharienne ont des besoins importants en gestion des risques et en conformité.",
    categorie='gestion-des-risques', cible='afrique',
    mots="gestion des risques Maroc, contrôle interne Maroc, audit interne Casablanca, conformité Bank Al-Maghrib, loi 09-08",
    corps="""
## Le cadre applicable

| Domaine | Autorité ou texte |
|---|---|
| banques | Bank Al-Maghrib (directives sur le contrôle interne, la gouvernance, la gestion des risques) |
| marché des capitaux | Autorité marocaine du marché des capitaux (AMMC) |
| assurances et prévoyance sociale | Autorité de contrôle des assurances et de la prévoyance sociale (ACAPS) |
| données personnelles | loi n° 09-08, Commission nationale de contrôle de la protection des données (CNDP) |
| LBC/FT | législation nationale, autorité nationale du renseignement financier |

## Les attentes

Les autorités attendent des établissements financiers une gouvernance structurée, des fonctions de contrôle indépendantes, une cartographie des risques, des dispositifs de conformité et de continuité, et un reporting régulier. Les établissements et entreprises publics sont également engagés dans le renforcement de leur gouvernance, de leur audit interne et de leur gestion des risques.

## Les groupes présents en Afrique

De nombreux groupes marocains (banques, assurances, télécoms, BTP, industrie) ont des filiales en Afrique de l'Ouest et centrale. Ils doivent concilier un référentiel de groupe et les exigences de chaque pays (UMOA, CEMAC, CIMA, OHADA). Un outil multi-entités, capable de gérer des référentiels communs et des spécificités locales, répond à ce besoin.

## Les priorités

1. Un référentiel de risques et de contrôles commun au groupe, décliné par filiale.
2. Une conformité organisée : LBC/FT, protection des données (loi 09-08), sanctions.
3. Un audit interne de groupe outillé, avec suivi consolidé des recommandations.
4. La collecte des incidents et le suivi des KRI.
5. Un plan de continuité pour les activités critiques.

## Egalyx pour les groupes francophones

Egalyx est un outil en français, multi-entités, intégrant les référentiels d'Afrique francophone. Il permet à un groupe de piloter ses filiales tout en respectant les spécificités réglementaires de chaque pays.
""",
    faq=[
        ("Quelle loi protège les données personnelles au Maroc ?", "La loi n° 09-08, sous le contrôle de la CNDP."),
        ("Un groupe marocain peut-il gérer ses filiales africaines dans un même outil ?", "Oui, avec un outil multi-entités qui gère un référentiel commun et les spécificités de chaque pays."),
    ],
    modules=['multi', 'cartographie', 'conformite', 'audit', 'recommandations', 'rgpd'],
    liens=['logiciel-grc-groupe-multi-filiales', 'logiciel-grc-afrique-francophone', 'gestion-risques-banques-afrique-ouest'],
),
]
