"""Lot 4 — conformité et finances publiques en Côte d'Ivoire et en Afrique de l'Ouest."""

ARTICLES = [
dict(
    slug='criblage-listes-sanctions-tiers',
    titre="Criblage des listes de sanctions : méthode et preuves",
    description="Clients, fournisseurs, partenaires : cribler ses tiers contre les listes de sanctions, traiter les correspondances et garder la preuve.",
    h1="Criblage des tiers contre les listes de sanctions : méthode, traitement des alertes et preuves",
    chapo="Le criblage consiste à vérifier qu'un client, un fournisseur ou un bénéficiaire ne figure pas sur une liste de sanctions. Simple en apparence, il pose trois difficultés : les homonymies, la mise à jour des listes et la conservation des preuves.",
    categorie='conformite', cible='afrique',
    mots="criblage listes de sanctions, screening sanctions, gel des avoirs vérification tiers, criblage clients fournisseurs LCB-FT",
    corps="""
## Pourquoi cribler

Les sanctions financières ciblées (gel des avoirs, interdiction de mettre des fonds à disposition) s'appliquent aux personnes et entités désignées par le Conseil de sécurité des Nations unies et, selon les pays, par des autorités régionales ou nationales. Les lois de lutte contre le blanchiment et le financement du terrorisme, comme l'ordonnance ivoirienne n° 2023-875, obligent les assujettis à les mettre en œuvre. Au-delà des assujettis, toute entreprise qui travaille avec des partenaires internationaux a intérêt à vérifier ses tiers : banques correspondantes et grands clients le demandent de plus en plus.

## Qui cribler

- les clients, à l'entrée en relation puis périodiquement ;
- les bénéficiaires effectifs des personnes morales ;
- les fournisseurs et sous-traitants, surtout à l'international ;
- les bénéficiaires de paiements et de transferts ;
- les partenaires (agents, distributeurs, intermédiaires).

## Quelles listes

Au minimum la liste consolidée du Conseil de sécurité des Nations unies et les listes nationales de votre pays. Selon vos activités et vos partenaires, d'autres listes peuvent être pertinentes (Union européenne, autorités françaises, OFAC américain). Documentez votre choix et sa justification dans votre procédure.

## La méthode de traitement

### 1. Le criblage

Comparaison des noms (et si possible dates de naissance, nationalités, numéros d'identification) avec les listes. Une recherche tolérante aux variations orthographiques est indispensable : translittérations, inversions prénom-nom, noms composés.

### 2. L'analyse des correspondances

Chaque correspondance potentielle est examinée : s'agit-il de la même personne ? Comparez les éléments d'identification disponibles.

### 3. La décision documentée

| Résultat | Action |
|---|---|
| faux positif (homonyme) | clôture motivée, conservée |
| correspondance avérée | gel, information des autorités compétentes selon la loi, escalade à la direction |
| doute | demande d'informations complémentaires, escalade au responsable LCB-FT |

### 4. La mise à jour

Les listes changent souvent. Recriblez votre base de tiers à chaque mise à jour significative, ou à une fréquence définie dans la procédure.

## Les preuves à conserver

Date du criblage, listes utilisées et leur version, résultat, analyse des correspondances, décision et auteur. C'est ce que demandera un superviseur ou un auditeur.

## Les erreurs à éviter

- cribler seulement à l'entrée en relation, jamais ensuite ;
- clôturer les correspondances sans motivation écrite ;
- oublier les bénéficiaires effectifs ;
- ne pas cribler les fournisseurs et les bénéficiaires de paiements.

## Organiser le criblage dans l'outil de conformité

Le criblage prend tout son sens lorsqu'il est relié à la fiche du tiers (niveau de vigilance, documents, historique) et au contrôle interne (contrôle de deuxième niveau sur la qualité des clôtures de faux positifs).
""",
    faq=[
        ("Faut-il cribler les fournisseurs locaux ?", "La procédure doit le prévoir selon le risque. Cribler l'ensemble des tiers reste la pratique la plus sûre."),
        ("Que faire en cas de correspondance avérée ?", "Appliquer la procédure prévue par la loi applicable (gel des avoirs, information des autorités compétentes) et informer immédiatement le responsable LCB-FT et la direction."),
    ],
    modules=['lcbft', 'conformite', 'controle_interne'],
    liens=['lbc-ft-cote-divoire-ordonnance-2023-875', 'approche-par-les-risques-lbc-ft', 'evaluation-risques-fournisseurs-tiers'],
),
dict(
    slug='kyc-connaissance-client-microfinance',
    titre="Connaissance client (KYC) en microfinance : guide pratique",
    description="Identifier les clients, comprendre leur activité, classer leur risque, mettre à jour les dossiers : un dispositif KYC réaliste en microfinance.",
    h1="Connaissance du client en microfinance : un dispositif KYC réaliste",
    chapo="Les institutions de microfinance servent souvent des clients peu documentés, dans des zones où les justificatifs sont rares. La connaissance du client reste obligatoire : voici comment la rendre praticable sans exclure la clientèle.",
    categorie='conformite', cible='afrique',
    mots="KYC microfinance, connaissance client SFD, identification client microfinance, vigilance clientèle microfinance",
    corps="""
## Concilier inclusion financière et vigilance

La microfinance a pour mission de servir des personnes que les banques ne servent pas, souvent dans l'économie informelle. Les obligations de lutte contre le blanchiment s'appliquent pourtant aux systèmes financiers décentralisés comme aux banques. L'approche par les risques permet de concilier les deux : une vigilance proportionnée, simplifiée là où la loi le permet et où le risque est faible, renforcée là où il est élevé.

## Les quatre piliers

### 1. Identifier

Recueillir et vérifier l'identité du client avec un document officiel. Pour les personnes morales et les groupements, identifier aussi les représentants et les bénéficiaires effectifs.

### 2. Comprendre

Activité, source des revenus, usage attendu du compte ou du crédit. Une fiche simple, renseignée par l'agent à l'ouverture, suffit dans la majorité des cas.

### 3. Classer

Attribuer un niveau de risque à chaque client selon des critères écrits : activité, montants, localisation, statut de personne politiquement exposée.

### 4. Surveiller

Repérer les opérations incohérentes avec le profil : versements importants en espèces d'un client aux revenus modestes, remboursements anticipés inexpliqués, multiples comptes, mouvements fractionnés.

## Une grille de classification simple

| Critère | Risque faible | Risque élevé |
|---|---|---|
| activité | salariée ou agricole connue | change, négoce de métaux, activité à forte intensité d'espèces |
| montants | conformes au profil | sans rapport avec les revenus déclarés |
| statut | particulier | personne politiquement exposée ou proche |
| localisation | zone d'activité habituelle | zone frontalière sensible, client éloigné sans raison |

## La mise à jour des dossiers

Fixez une fréquence selon le niveau de risque : par exemple tous les ans pour les clients à risque élevé, tous les trois ans pour les autres, et à chaque événement significatif (nouveau crédit important, changement d'activité).

## Les contrôles à prévoir

- **premier niveau** : le chef d'agence vérifie la complétude des dossiers ouverts dans la semaine ;
- **deuxième niveau** : la conformité contrôle un échantillon de dossiers par agence ;
- **audit** : l'audit interne évalue le dispositif lors de ses missions en agence.

## Les faiblesses fréquentes

- dossiers incomplets ouverts « en attendant les pièces » ;
- aucune classification des clients, ou une classification non documentée ;
- absence de criblage des listes de sanctions ;
- personnel d'agence jamais formé à la détection des opérations atypiques.

## Former les agents de terrain

La qualité du KYC se joue au guichet. Une formation courte, régulière, avec des cas concrets tirés de votre activité, et un quiz de validation, fait plus que de longues procédures écrites.
""",
    faq=[
        ("Un client sans pièce d'identité peut-il ouvrir un compte ?", "La loi exige une identification par document probant ; certains textes prévoient des mesures simplifiées pour les risques faibles. Vérifiez les dispositions applicables dans votre pays."),
        ("Le KYC s'applique-t-il aux membres d'une coopérative d'épargne et de crédit ?", "Oui, les membres sont des clients au sens des obligations de vigilance."),
    ],
    modules=['lcbft', 'controle_interne', 'elearning', 'kri'],
    liens=['logiciel-grc-microfinance-sfd', 'approche-par-les-risques-lbc-ft', 'controle-interne-microfinance-sfd-umoa'],
),
dict(
    slug='declaration-soupcon-centif-procedure-interne',
    titre="Déclaration de soupçon à la CENTIF : la procédure interne",
    description="Détecter, analyser, escalader et déclarer une opération suspecte à la CENTIF : la procédure interne à mettre en place et les erreurs à ne pas commettre.",
    h1="Déclaration de soupçon à la CENTIF : organiser la procédure interne",
    chapo="La déclaration de soupçon est l'aboutissement du dispositif de lutte contre le blanchiment. Pour qu'elle fonctionne, il faut une chaîne interne claire, de la détection à la transmission, avec une confidentialité absolue.",
    categorie='conformite', cible='afrique',
    mots="déclaration de soupçon CENTIF, procédure déclaration soupçon, opération suspecte blanchiment, CENTIF Côte d'Ivoire Sénégal",
    corps="""
## Le rôle de la CENTIF

Dans chaque État de l'UEMOA, la Cellule nationale de traitement des informations financières (CENTIF) reçoit et analyse les déclarations de soupçon des assujettis, puis transmet le cas échéant au procureur. En Côte d'Ivoire, la CENTIF a été instituée par la loi de 2016, aujourd'hui remplacée par l'ordonnance n° 2023-875 du 23 novembre 2023.

## Les étapes de la procédure interne

### 1. La détection

Par un collaborateur au contact du client (guichet, chargé de clientèle, gestionnaire de sinistres) ou par un outil de surveillance des opérations. Chaque collaborateur doit savoir à qui signaler un doute, sans en parler au client.

### 2. Le signalement interne

Une fiche simple transmise au responsable LCB-FT : client, opérations concernées, motif du doute. Le canal doit être confidentiel.

### 3. L'analyse

Le responsable LCB-FT examine le dossier : profil du client, historique, cohérence des opérations, informations complémentaires. Il documente son analyse.

### 4. La décision

Déclarer, ne pas déclarer (avec motivation écrite), ou placer le client sous surveillance renforcée. La décision appartient à la personne désignée dans la procédure.

### 5. La transmission

Selon les modalités prévues par la CENTIF, dans les délais requis par la loi.

### 6. Le suivi

Surveillance renforcée de la relation, éventuelle fin de relation, conservation des documents pendant la durée légale.

## Les principes à respecter

| Principe | Traduction |
|---|---|
| confidentialité | interdiction d'informer le client ; accès restreint au registre des signalements |
| traçabilité | chaque signalement, analyse et décision est daté et conservé |
| indépendance | le responsable LCB-FT décide sans pression commerciale |
| réactivité | délais internes courts entre détection et décision |
| protection | les déclarants de bonne foi sont protégés par la loi |

## Les erreurs à éviter

- laisser un chargé de clientèle « régler » un doute avec le client ;
- ne pas documenter les décisions de non-déclaration ;
- un registre des signalements accessible à trop de personnes ;
- un responsable LCB-FT sans suppléant pendant ses absences.

## Mesurer l'efficacité du dispositif

Nombre de signalements internes par agence, délai moyen d'analyse, proportion de signalements transmis, retour de la CENTIF : ces indicateurs, suivis dans le temps, montrent au conseil d'administration et au superviseur que le dispositif vit.

## Le rôle de la formation

La plupart des déclarations naissent d'une observation au guichet. Une formation annuelle avec des exemples concrets de typologies (fractionnement des dépôts, prête-noms, opérations sans justification économique) augmente sensiblement la qualité des signalements internes.
""",
    faq=[
        ("Peut-on informer le client qu'une déclaration a été faite ?", "Non : la loi interdit de porter à la connaissance du client l'existence d'une déclaration de soupçon."),
        ("Les signalements internes doivent-ils figurer dans l'outil de conformité ?", "Le registre des signalements doit être confidentiel et à accès très restreint ; s'il est tenu dans un outil, les droits d'accès doivent le garantir."),
    ],
    modules=['lcbft', 'conformite', 'elearning', 'kri'],
    liens=['lbc-ft-cote-divoire-ordonnance-2023-875', 'approche-par-les-risques-lbc-ft', 'kyc-connaissance-client-microfinance'],
),
dict(
    slug='artci-loi-2013-450-conformite-entreprise',
    titre="Loi 2013-450 et ARTCI : la conformité des entreprises",
    description="Données personnelles en Côte d'Ivoire : ce que la loi n° 2013-450 et l'ARTCI attendent des entreprises, et un plan de mise en conformité en six étapes.",
    h1="Données personnelles en Côte d'Ivoire : se mettre en conformité avec la loi n° 2013-450",
    chapo="La loi n° 2013-450 du 19 juin 2013 encadre le traitement des données personnelles en Côte d'Ivoire et confie à l'ARTCI le rôle d'autorité de protection. Les contrôles se sont multipliés : voici comment s'organiser.",
    categorie='conformite', cible='ci',
    mots="loi 2013-450 Côte d'Ivoire, ARTCI données personnelles, conformité données personnelles Côte d'Ivoire, déclaration ARTCI traitement",
    corps="""
## Le cadre

La loi n° 2013-450 du 19 juin 2013 relative à la protection des données à caractère personnel s'applique aux traitements réalisés en Côte d'Ivoire. Une particularité : l'autorité de protection n'a pas été créée de toutes pièces, ses missions ont été confiées par la loi à l'Autorité de régulation des télécommunications/TIC de Côte d'Ivoire (ARTCI). L'ARTCI a progressivement sensibilisé, puis contrôlé : en 2022, elle a annoncé une opération de contrôle visant quatorze entreprises.

## Les principales obligations

### Les formalités préalables

L'article 5 de la loi soumet le traitement des données à caractère personnel à une déclaration préalable auprès de l'autorité de protection ; certains traitements sensibles relèvent d'un régime d'autorisation. Recensez vos traitements et vérifiez leur situation.

### Les principes de traitement

Finalité déterminée et légitime, données pertinentes et limitées, exactitude, durée de conservation limitée, sécurité et confidentialité.

### Les droits des personnes

Information, accès, rectification, opposition : vous devez pouvoir y répondre.

### La sécurité

Mesures techniques et organisationnelles pour protéger les données contre la perte, l'accès non autorisé ou la divulgation.

### Les transferts hors de Côte d'Ivoire

Ils sont encadrés : vérifiez les conditions avant d'héberger des données ou de les partager à l'étranger.

## Un plan de mise en conformité en six étapes

1. **Recenser les traitements** : ressources humaines, clients, fournisseurs, vidéosurveillance, site web, applications mobiles.
2. **Vérifier les formalités** auprès de l'ARTCI pour chacun.
3. **Analyser les risques** : quelles données sensibles, quels accès, quels prestataires, quels transferts.
4. **Corriger les écarts** : clauses avec les sous-traitants, durées de conservation, mentions d'information, habilitations.
5. **Former** les équipes qui manipulent des données personnelles.
6. **Contrôler** régulièrement l'application des règles.

## Les points de contrôle utiles

| Domaine | Contrôle |
|---|---|
| habilitations | revue trimestrielle des accès aux données clients et RH |
| prestataires | clauses de confidentialité et de sécurité dans les contrats |
| conservation | purge des données au-delà des durées définies |
| droits | registre des demandes et délais de réponse |
| sécurité | sauvegardes, chiffrement des postes nomades |

## Relier données personnelles et gestion des risques

Le risque de non-conformité à la loi n° 2013-450 et le risque de fuite de données doivent figurer dans votre cartographie des risques, avec leurs contrôles et leurs plans d'action. C'est aussi ce qui permettra à l'audit interne d'évaluer le dispositif.
""",
    faq=[
        ("Toutes les entreprises sont-elles concernées ?", "Toute organisation qui traite des données personnelles en Côte d'Ivoire l'est : fichiers du personnel, des clients, des fournisseurs, vidéosurveillance."),
        ("Egalyx tient-il le registre des traitements ?", "Egalyx aide à piloter la conformité : risques sur les données dans la cartographie, contrôles des habilitations et des prestataires, questionnaires et plans d'action. Les formalités auprès de l'ARTCI restent à accomplir par l'organisation."),
    ],
    modules=['rgpd', 'cartographie', 'controle_interne', 'plans', 'elearning'],
    liens=['registre-traitements-donnees-cote-divoire', 'conformite-rgpd-logiciel', 'cote-divoire', 'revue-des-habilitations-acces'],
),
dict(
    slug='registre-traitements-donnees-cote-divoire',
    titre="Recenser ses traitements de données en Côte d'Ivoire",
    description="Inventorier les traitements de données personnelles d'une organisation ivoirienne : méthode, fiche type par traitement et points de vigilance avant l'ARTCI.",
    h1="Recenser ses traitements de données personnelles : méthode pour une organisation ivoirienne",
    chapo="Avant toute formalité auprès de l'ARTCI, il faut savoir quels traitements de données personnelles existent dans l'organisation. Cet inventaire est la base de toute démarche de conformité à la loi n° 2013-450.",
    categorie='conformite', cible='ci',
    mots="inventaire traitements données personnelles, registre traitements Côte d'Ivoire, cartographie données personnelles, conformité ARTCI méthode",
    corps="""
## Pourquoi commencer par l'inventaire

On ne protège que ce que l'on connaît. Dans la plupart des organisations, les données personnelles sont dispersées : logiciel de paie, fichiers Excel des commerciaux, application de gestion des clients, vidéosurveillance, formulaires du site web, groupes de messagerie. L'inventaire révèle souvent des traitements que personne n'avait identifiés.

## La méthode en quatre temps

### 1. Interroger chaque direction

Ressources humaines, commerciale, finance, informatique, services généraux, communication. Une question simple : « quelles informations sur des personnes collectez-vous, pourquoi, et où les conservez-vous ? »

### 2. Décrire chaque traitement

Une fiche par traitement, toujours la même.

| Rubrique | Exemple (gestion de la paie) |
|---|---|
| finalité | calcul et versement des salaires, déclarations sociales |
| personnes concernées | salariés |
| données | identité, coordonnées, données bancaires, rémunération |
| données sensibles | éventuellement données de santé (arrêts maladie) |
| destinataires | service RH, comptabilité, organismes sociaux, banque |
| prestataires | éditeur du logiciel de paie, hébergeur |
| transferts hors du pays | à préciser |
| durée de conservation | selon les obligations légales |
| mesures de sécurité | accès restreint, sauvegardes |
| responsable | directeur des ressources humaines |

### 3. Identifier les écarts

Pour chaque traitement : la formalité est-elle accomplie ? Les personnes sont-elles informées ? Les accès sont-ils limités ? Les prestataires sont-ils encadrés par contrat ? La durée de conservation est-elle respectée ?

### 4. Prioriser

Commencez par les traitements les plus sensibles : données de santé, données bancaires, données de mineurs, biométrie, vidéosurveillance, transferts à l'étranger.

## Les traitements souvent oubliés

- la vidéosurveillance des locaux ;
- les badges d'accès et la biométrie ;
- les listes de diffusion et les groupes de messagerie professionnels ;
- les candidatures reçues par courriel ;
- les données des visiteurs ;
- les applications mobiles de la force de vente.

## Tenir l'inventaire à jour

Un traitement naît à chaque nouveau projet : nouvelle application, nouveau prestataire, nouvelle campagne commerciale. Intégrez une question « données personnelles » dans la validation des projets et des contrats, et faites une revue annuelle.

## Le lien avec le contrôle interne

Une fois l'inventaire fait, les contrôles suivent naturellement : revue des habilitations sur les traitements sensibles, vérification des clauses des prestataires, purge des données anciennes. Rattachés à la cartographie des risques, ils deviennent démontrables.
""",
    faq=[
        ("Faut-il désigner un correspondant à la protection des données ?", "La loi et les pratiques de l'ARTCI prévoient la possibilité de désigner un correspondant ; vérifiez les exigences applicables à votre situation."),
        ("L'inventaire doit-il couvrir les filiales à l'étranger ?", "Les traitements réalisés en Côte d'Ivoire relèvent de la loi ivoirienne ; vos filiales relèvent de la loi de leur pays. Un inventaire de groupe reste utile pour piloter."),
    ],
    modules=['rgpd', 'cartographie', 'controle_interne', 'plans'],
    liens=['artci-loi-2013-450-conformite-entreprise', 'conformite-rgpd-logiciel', 'revue-des-habilitations-acces'],
),
dict(
    slug='protection-donnees-senegal-cdp-entreprises',
    titre="Données personnelles au Sénégal : obligations et CDP",
    description="Loi n° 2008-12 et Commission de protection des données personnelles : ce que les entreprises au Sénégal doivent faire et comment se préparer à la réforme.",
    h1="Protection des données personnelles au Sénégal : ce que la loi et la CDP attendent des entreprises",
    chapo="Pionnier en Afrique, le Sénégal s'est doté dès 2008 d'une loi sur les données personnelles et d'une autorité indépendante, la CDP. Une réforme est en préparation depuis plusieurs années : autant structurer son dispositif dès maintenant.",
    categorie='conformite', cible='afrique',
    mots="loi 2008-12 Sénégal, CDP Sénégal données personnelles, protection des données Sénégal entreprise, conformité données personnelles Dakar",
    corps="""
## Le cadre en vigueur

La loi n° 2008-12 du 25 janvier 2008 sur la protection des données à caractère personnel, complétée par le décret n° 2008-721 du 30 juin 2008, encadre les traitements réalisés au Sénégal. Elle a institué la Commission de protection des données personnelles (CDP), autorité administrative indépendante chargée de veiller au respect de la loi. La CDP publie régulièrement des avis trimestriels sur la situation de la protection des données dans le pays.

## Une réforme annoncée

Depuis 2017, la révision de la loi est en discussion pour l'adapter aux enjeux actuels : biométrie, mégadonnées, intelligence artificielle, informatique en nuage, géolocalisation. Un projet de loi a été mis à niveau en 2024, et des experts appelaient encore en 2026 à moderniser le texte. Tant que la nouvelle loi n'est pas adoptée, la loi de 2008 s'applique.

## Les obligations essentielles

### Les formalités auprès de la CDP

Selon la nature du traitement, déclaration ou demande d'autorisation (notamment pour certaines données sensibles ou biométriques).

### Les principes

Licéité, finalité déterminée, proportionnalité, exactitude, durée de conservation limitée, sécurité, confidentialité.

### Les droits des personnes

Information, accès, opposition, rectification et suppression.

### Les transferts vers l'étranger

Encadrés par la loi : vérifiez les conditions avant d'héberger ou de partager des données hors du Sénégal.

## Un dispositif qui résistera à la réforme

Les réformes de ce type renforcent généralement les exigences de documentation et de responsabilité. En structurant dès aujourd'hui votre dispositif autour de quelques éléments solides, vous serez prêt :

1. un inventaire des traitements, avec leur finalité, leurs données et leurs destinataires ;
2. une analyse des risques pour les traitements sensibles ;
3. des contrôles réguliers : habilitations, durées de conservation, clauses des prestataires ;
4. une procédure de gestion des incidents de données ;
5. une formation des équipes ;
6. un suivi des plans d'action.

## Pour les groupes présents dans plusieurs pays

Un groupe présent au Sénégal, en Côte d'Ivoire et au Mali, par exemple, doit respecter la loi de chaque pays. Un dispositif commun (inventaire, contrôles, plans d'action) avec des références réglementaires propres à chaque filiale évite de multiplier les méthodes.

## Les secteurs les plus exposés

Banques et microfinance, télécommunications et monnaie électronique, santé, assurances, enseignement, et toutes les entreprises qui collectent massivement des données via des applications mobiles.
""",
    faq=[
        ("La loi de 2008 est-elle toujours en vigueur ?", "Oui, tant qu'une nouvelle loi n'a pas été adoptée et publiée. Surveillez l'avancement de la réforme."),
        ("Un groupe ivoirien avec une filiale à Dakar doit-il suivre deux lois ?", "Oui : les traitements de la filiale sénégalaise relèvent de la loi sénégalaise et de la CDP, ceux réalisés en Côte d'Ivoire de la loi n° 2013-450 et de l'ARTCI."),
    ],
    modules=['rgpd', 'cartographie', 'controle_interne', 'plans', 'multi'],
    liens=['artci-loi-2013-450-conformite-entreprise', 'registre-traitements-donnees-cote-divoire', 'gestion-risques-entreprise-senegal'],
),
dict(
    slug='ohada-comite-audit-societe-anonyme',
    titre="Comité d'audit OHADA : obligations des SA (AUSCGIE)",
    description="Depuis la révision de l'Acte uniforme de 2014, certaines SA OHADA doivent avoir un comité d'audit : qui est concerné, missions, outils.",
    h1="Le comité d'audit dans les sociétés anonymes OHADA : obligations et bonnes pratiques",
    chapo="L'Acte uniforme révisé relatif au droit des sociétés commerciales et du GIE, adopté le 30 janvier 2014 et entré en vigueur le 5 mai 2014, impose un comité d'audit aux sociétés anonymes faisant appel public à l'épargne. Beaucoup d'autres sociétés s'en dotent volontairement.",
    categorie='gouvernance-rse', cible='afrique',
    mots="comité d'audit OHADA, AUSCGIE comité d'audit, article 829 AUSCGIE, gouvernance société anonyme OHADA",
    corps="""
## Qui est concerné

Selon l'article 829 de l'Acte uniforme révisé, le conseil d'administration des sociétés anonymes faisant appel public à l'épargne (sociétés dont les titres sont placés auprès du public ou inscrits à une bourse des valeurs d'un État partie) est obligatoirement doté d'un comité d'audit. L'article 829-1 en précise la composition et les missions. Les entreprises publiques, les filiales de groupes et les sociétés familiales en croissance s'en dotent aussi souvent de manière volontaire, pour rassurer actionnaires, banques et bailleurs.

## Les missions essentielles

L'article 829-1 confie au comité d'audit des missions centrées sur l'information financière et le contrôle, notamment :

- le suivi du processus d'élaboration de l'information financière ;
- le suivi de l'efficacité des systèmes de contrôle interne et de gestion des risques ;
- le suivi du contrôle légal des comptes par les commissaires aux comptes ;
- l'examen de l'indépendance des commissaires aux comptes.

Le conseil d'administration s'assure de la compétence des administrateurs qu'il nomme au comité.

## Faire fonctionner le comité

### Une charte

Composition, missions, fréquence des réunions, relations avec l'audit interne et les commissaires aux comptes, compte rendu au conseil.

### Un calendrier annuel

| Séance | Ordre du jour type |
|---|---|
| T1 | arrêté des comptes, rapport des commissaires aux comptes |
| T2 | plan d'audit, cartographie des risques |
| T3 | résultats semestriels, suivi des recommandations |
| T4 | bilan du contrôle interne, budget de l'audit, plan de l'année suivante |

### Une information de qualité

Le comité doit recevoir des documents synthétiques, envoyés à l'avance, et toujours structurés de la même façon : risques majeurs, résultats des audits, recommandations en retard, incidents significatifs, points d'attention des commissaires aux comptes.

### Un accès direct aux fonctions de contrôle

Le comité entend le responsable de l'audit interne et les commissaires aux comptes, y compris hors de la présence de la direction générale.

## Les faiblesses fréquentes

- un comité qui se réunit seulement pour l'arrêté des comptes ;
- des dossiers trop volumineux, envoyés la veille ;
- aucune vision du suivi des recommandations ;
- un audit interne qui rend compte uniquement à la direction générale.

## Outiller le comité d'audit

Un rapport au comité produit automatiquement à partir des données de l'audit interne, du contrôle interne et de la gestion des risques garantit une information homogène d'une séance à l'autre et fait gagner des jours de préparation. Les administrateurs voient l'évolution dans le temps, pas seulement une photographie.
""",
    faq=[
        ("Une SARL peut-elle avoir un comité d'audit ?", "Rien ne l'interdit ; l'obligation légale vise les sociétés anonymes faisant appel public à l'épargne, mais toute société peut en créer un volontairement."),
        ("Le comité d'audit peut-il comprendre des dirigeants ?", "Les dispositions de l'article 829-1 encadrent sa composition ; reportez-vous au texte pour les incompatibilités exactes."),
    ],
    modules=['pilotage', 'audit', 'recommandations', 'cartographie', 'controle_interne'],
    liens=['tableau-de-bord-comite-audit-indicateurs', 'gouvernance-conseil-administration-risques', 'conformite-ohada-logiciel', 'charte-audit-interne-modele'],
),
dict(
    slug='syscohada-revise-controle-interne-comptable',
    titre="SYSCOHADA révisé : renforcer le contrôle interne comptable",
    description="Comptes sensibles, écritures manuelles, comptes d'attente, rapprochements : les contrôles comptables clés sous SYSCOHADA révisé.",
    h1="Contrôle interne comptable sous SYSCOHADA révisé : les contrôles clés et leurs tests",
    chapo="Le SYSCOHADA révisé, applicable aux comptes personnels depuis 2018 et aux comptes consolidés depuis 2019, a renforcé les exigences d'information financière. Un contrôle interne comptable solide en est la condition.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne comptable SYSCOHADA, SYSCOHADA révisé contrôles, tests comptables audit, écritures manuelles comptes d'attente",
    corps="""
## Pourquoi le contrôle interne comptable

Les comptes ne sont fiables que si les opérations sont enregistrées complètement, exactement, à la bonne date et dans les bons comptes. Les commissaires aux comptes s'appuient sur le contrôle interne pour calibrer leurs travaux ; les banques et les bailleurs, sur les comptes pour décider. Les faiblesses comptables sont aussi un terrain favorable à la fraude.

## Les contrôles clés

| Domaine | Contrôle clé | Preuve |
|---|---|---|
| trésorerie | rapprochements bancaires mensuels, revus et signés | état de rapprochement, écarts justifiés |
| caisse | arrêtés et comptages inopinés | procès-verbaux signés |
| achats | rapprochement commande, réception, facture | dossier de pièces |
| ventes | facturation de toutes les livraisons, séquence continue des factures | contrôle de séquence |
| immobilisations | inventaire physique périodique | procès-verbal, écarts |
| stocks | inventaire annuel, comptages tournants | états d'inventaire |
| écritures manuelles | validation par un second niveau | journal des validations |
| comptes d'attente | apurement régulier | balance âgée des comptes d'attente |
| clôture | revue analytique des variations | note de revue |

## Les tests d'analyse de données utiles

Avec l'export du grand livre, des tests simples révèlent les anomalies :

- **écritures passées hors jours ouvrés** ou à des heures inhabituelles ;
- **écritures manuelles de montant rond** ou juste sous un seuil d'autorisation ;
- **comptes d'attente** (classe 47 du plan SYSCOHADA) non soldés depuis longtemps ;
- **doublons de factures fournisseurs** : même fournisseur, même montant, dates proches ;
- **écritures saisies par un utilisateur inhabituel** sur des comptes sensibles ;
- **écritures de fin de période extournées** au début de la période suivante.

Ces tests ne prouvent pas une fraude : ils désignent des écritures à examiner.

## Organiser le contrôle

1. Lister les contrôles clés par cycle (trésorerie, achats, ventes, paie, immobilisations, stocks, clôture).
2. Désigner un responsable et une fréquence pour chacun.
3. Définir la preuve attendue.
4. Organiser un contrôle de deuxième niveau sur un échantillon.
5. Lancer périodiquement les tests d'analyse de données sur le grand livre.
6. Suivre les anomalies jusqu'à leur régularisation.

## Les faiblesses les plus fréquentes

- rapprochements bancaires faits mais jamais revus ;
- comptes d'attente qui gonflent d'année en année ;
- droits de saisie trop larges dans le logiciel comptable ;
- absence de séparation entre saisie, validation et paiement.

## Le lien avec l'audit des comptes

Un contrôle interne comptable documenté facilite le travail des commissaires aux comptes, réduit les questions de fin d'exercice et limite le risque de réserves. C'est aussi un argument de crédibilité auprès des banques.
""",
    faq=[
        ("Quels tests lancer en priorité sur le grand livre ?", "Les écritures manuelles sur comptes sensibles, les comptes d'attente non soldés et les doublons de factures fournisseurs donnent souvent les résultats les plus utiles."),
        ("Faut-il un logiciel d'audit pour ces tests ?", "Un tableur suffit pour quelques tests ponctuels ; un outil d'analyse de données permet de les relancer à chaque période et d'en garder la trace."),
    ],
    modules=['analyse', 'controle_interne', 'processus', 'plans'],
    liens=['detection-fraude-analyse-donnees', 'controle-caisse-tresorerie', 'separation-des-taches-matrice', 'tests-de-controle-echantillonnage'],
),
dict(
    slug='lolf-cote-divoire-budget-programme-controle',
    titre="LOLF ivoirienne et budget-programme : le rôle du contrôle",
    description="Loi organique n° 2014-336 : budget programme, responsables de programme, performance. Pourquoi le contrôle interne devient indispensable.",
    h1="Budget-programme en Côte d'Ivoire : pourquoi le contrôle interne devient indispensable",
    chapo="Avec la loi organique n° 2014-336 du 5 juin 2014 relative aux lois de finances, la Côte d'Ivoire est passée d'un budget de moyens à un budget de résultats. Les responsables de programme répondent désormais de leur performance.",
    categorie='audit-interne', cible='ci',
    mots="LOLF Côte d'Ivoire, loi organique 2014-336, budget programme Côte d'Ivoire, responsable de programme contrôle interne",
    corps="""
## Ce qui a changé

La loi organique n° 2014-336 transpose la directive de l'UEMOA de 2009 relative aux lois de finances. Elle impose une budgétisation par programmes, un cadrage pluriannuel des dépenses et une logique de performance. La loi organique n° 2014-337 du même jour porte Code de transparence dans la gestion des finances publiques. Les décrets du 9 juillet 2014 ont complété le dispositif : règlement général sur la comptabilité publique (n° 2014-416), nomenclature budgétaire (n° 2014-417), plan comptable de l'État (n° 2014-418).

Chaque programme a un responsable, des objectifs et des indicateurs de performance. Les rapports annuels de performance rendent compte des résultats. La loi de règlement arrête chaque année les comptes de l'exercice.

## Pourquoi le contrôle interne devient central

Un responsable de programme qui doit atteindre des résultats a besoin de savoir :

- **ce qui peut l'en empêcher** : retards de passation des marchés, ruptures d'approvisionnement, défaillance de prestataires, fraude, insuffisance de personnel ;
- **comment il s'en protège** : procédures, contrôles, délégations ;
- **si cela fonctionne** : résultats des contrôles, incidents, audits.

C'est exactement l'objet d'un dispositif de contrôle interne et de gestion des risques.

## Les acteurs de l'exécution budgétaire

Le règlement général sur la comptabilité publique répartit l'exécution entre l'ordonnateur, le contrôleur financier ou budgétaire et le comptable public, dont les fonctions sont incompatibles. Le décret n° 2019-222 du 13 mars 2019 précise les modalités des contrôles financier et budgétaire. Depuis 2024, les procédures et circuits d'exécution du budget de l'État s'appuient sur le système intégré SIGOBE.

## Construire le dispositif d'un programme

1. **Cartographier les risques** qui menacent les objectifs du programme.
2. **Recenser les contrôles existants** et les rattacher aux risques.
3. **Suivre l'exécution** : taux d'engagement, de liquidation, de paiement, délais, anomalies.
4. **Définir des indicateurs de risque** à côté des indicateurs de performance.
5. **Faire auditer** le programme par l'inspection générale ou l'audit interne du ministère.
6. **Suivre les recommandations** jusqu'à leur mise en œuvre.

## Les difficultés rencontrées

| Difficulté | Piste |
|---|---|
| culture de conformité plus que de performance | relier chaque contrôle à un objectif du programme |
| information dispersée entre systèmes | analyser régulièrement les exports de la chaîne de la dépense |
| recommandations d'audit peu suivies | suivi centralisé avec relances et tableau de bord |
| responsables de programme peu outillés | tableau de bord simple par programme |

## Ce qu'un outil apporte

Cartographie des risques par programme, contrôle de l'exécution budgétaire à partir des exports, audit interne et suivi des recommandations dans un même outil : le responsable de programme et sa hiérarchie disposent d'une vision consolidée, et les rapports de performance s'appuient sur des données traçables.
""",
    faq=[
        ("Le budget-programme concerne-t-il les établissements publics ?", "Les établissements publics nationaux sont liés au budget de l'État par leurs subventions et appliquent leurs propres règles budgétaires ; la logique de performance s'y diffuse également."),
        ("Le contrôle interne remplace-t-il le contrôle financier ?", "Non : le contrôle financier est une fonction prévue par les textes ; le contrôle interne de chaque ministère et programme le complète en amont."),
    ],
    modules=['budget', 'cartographie', 'audit', 'recommandations', 'pilotage'],
    liens=['controle-financier-controle-budgetaire-cote-divoire', 'controle-execution-budgetaire-tests-anomalies', 'logiciel-grc-secteur-public-afrique', 'directives-uemoa-finances-publiques-2009'],
),
dict(
    slug='controle-financier-controle-budgetaire-cote-divoire',
    titre="Contrôle financier et contrôle budgétaire en Côte d'Ivoire",
    description="Ordonnateur, contrôleur financier, comptable public : comment s'articulent les contrôles de la dépense publique en Côte d'Ivoire et où se situent les risques.",
    h1="Contrôle financier et contrôle budgétaire en Côte d'Ivoire : rôles, circuits et risques",
    chapo="Dans la chaîne de la dépense publique ivoirienne, plusieurs acteurs contrôlent successivement chaque opération. Comprendre leurs rôles permet de voir où les risques subsistent et comment les réduire.",
    categorie='controle-interne', cible='ci',
    mots="contrôle financier Côte d'Ivoire, contrôle budgétaire Côte d'Ivoire, chaîne de la dépense publique, ordonnateur comptable public contrôleur financier",
    corps="""
## Les trois acteurs de l'exécution

Selon le règlement général sur la comptabilité publique (décret n° 2014-416 du 9 juillet 2014), l'exécution de la loi de finances relève exclusivement de l'ordonnateur, du contrôleur financier ou budgétaire et du comptable public. Ces fonctions sont incompatibles : la même personne ne peut les cumuler.

| Acteur | Rôle principal |
|---|---|
| ordonnateur | engage, liquide et ordonnance la dépense |
| contrôleur financier ou budgétaire | vérifie la régularité budgétaire et appose son visa |
| comptable public | contrôle la régularité de la dépense et paie |

Le décret n° 2019-222 du 13 mars 2019 précise les modalités de mise en œuvre des contrôles financier et budgétaire des institutions, administrations publiques, établissements publics nationaux et collectivités territoriales.

## Les étapes de la dépense

1. **Engagement** : l'ordonnateur crée l'obligation ; le contrôle vérifie la disponibilité des crédits et l'imputation.
2. **Liquidation** : constatation du service fait et calcul du montant dû.
3. **Ordonnancement** : ordre donné au comptable de payer.
4. **Paiement** : le comptable vérifie notamment la régularité des pièces, la qualité de la personne qui certifie le service fait, le visa du contrôleur financier, l'absence d'opposition, puis paie.

## L'évolution du rôle du contrôle financier

La réforme budgétaire a confié de nouvelles missions au contrôle financier : appui à la préparation budgétaire, évaluation de la performance, contrôle interne, contrôle de gestion. Le contrôle financier ivoirien a placé ses travaux de 2026 sous le thème de la maîtrise des risques et de l'efficacité de la dépense publique.

## Où se situent les risques

Malgré ces contrôles successifs, des risques subsistent :

- **service fait certifié sans vérification réelle** ;
- **fractionnement des commandes** pour rester sous les seuils de mise en concurrence ;
- **doubles paiements** d'une même facture ;
- **dépassements de crédits** ou engagements hors programme ;
- **arriérés** : dépenses liquidées non payées qui s'accumulent ;
- **délais de paiement** excessifs qui pénalisent les fournisseurs.

## Le contrôle a posteriori par les données

Les contrôles a priori portent sur chaque dossier pris isolément. Les anomalies qui ne se voient qu'en rapprochant plusieurs opérations (doublons, fractionnement, accumulation d'arriérés) se détectent mieux par l'analyse des exports de la chaîne de la dépense. Ces tests complètent les visas sans les remplacer : ils désignent les cas à vérifier sur pièces.

## Les bonnes pratiques pour un ministère

1. Analyser chaque mois ou chaque trimestre l'export de l'exécution budgétaire.
2. Suivre les taux d'engagement, de liquidation et de paiement par programme et par direction.
3. Transmettre les anomalies aux responsables concernés avec un délai de réponse.
4. Faire remonter les cas significatifs à l'inspection générale.
5. Présenter un tableau de bord au cabinet et aux responsables de programme.
""",
    faq=[
        ("Les tests d'analyse de données remplacent-ils le visa du contrôleur financier ?", "Non : ils interviennent a posteriori sur l'ensemble des opérations et désignent des cas à vérifier ; le visa reste un contrôle a priori prévu par les textes."),
        ("Quelles données faut-il pour analyser l'exécution ?", "Un export des opérations de la chaîne de la dépense (engagements, liquidations, ordonnancements, paiements) avec programme, direction, bénéficiaire, montants et dates."),
    ],
    modules=['budget', 'analyse', 'audit', 'pilotage'],
    liens=['lolf-cote-divoire-budget-programme-controle', 'controle-execution-budgetaire-tests-anomalies', 'doubles-paiements-detection', 'fractionnement-commandes-publiques-detection'],
),
]
