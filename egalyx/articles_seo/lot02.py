"""Lot 2 — choisir un logiciel GRC selon son organisation (intention d'achat)."""

ARTICLES = [
dict(
    slug='convaincre-direction-generale-logiciel-grc',
    titre="Convaincre sa direction d'investir dans un logiciel GRC",
    description="Responsable des risques, de l'audit ou du contrôle interne : comment construire un argumentaire solide pour obtenir le budget d'un logiciel GRC.",
    h1="Convaincre sa direction générale d'investir dans un logiciel GRC",
    chapo="Vous savez que vos fichiers Excel ne suffisent plus. Votre direction, elle, voit d'abord une dépense. Voici comment présenter le projet dans ses termes : risques maîtrisés, temps libéré, exigences externes satisfaites.",
    categorie='choisir-un-logiciel', cible='tous',
    mots="justifier logiciel GRC, business case gestion des risques, convaincre direction audit interne logiciel, budget logiciel contrôle interne",
    corps="""
## Partir des préoccupations de la direction

Une direction générale ne s'intéresse pas à un « module de cotation des risques ». Elle s'intéresse à ce qui peut l'empêcher d'atteindre ses objectifs, à ce que lui demandent son conseil d'administration, ses superviseurs, ses bailleurs ou ses clients, et à la façon dont ses équipes passent leur temps. Votre argumentaire doit partir de là.

## Les quatre arguments qui portent

### 1. Les exigences externes se durcissent

Listez ce qui vous est demandé, avec les références exactes : rapport annuel sur le contrôle interne au titre des circulaires de la Commission bancaire de l'UMOA ou du Code CIMA, programme anticorruption de la loi Sapin II, dispositif d'alerte, obligations de vigilance contre le blanchiment, questionnaires des bailleurs ou des grands clients. Montrez ensuite comment ces demandes sont traitées aujourd'hui : avec quel effort, quel délai, quel niveau de preuve.

### 2. Le temps de vos équipes est mal employé

Estimez avec vos collègues, honnêtement, le temps passé chaque trimestre à consolider des fichiers, relancer par courriel, reconstituer des preuves avant une inspection. Ce temps n'est pas consacré à l'analyse des risques ni à l'amélioration des contrôles.

### 3. Des incidents récents auraient pu être évités ou limités

Sans dramatiser, citez un ou deux événements récents : une fraude détectée tard, une recommandation d'audit restée sans suite qui a produit le problème qu'elle annonçait, une sanction ou une observation d'un superviseur. Montrez ce qu'un dispositif outillé aurait changé.

### 4. La direction gagne une vision claire

Un tableau de bord à jour des risques majeurs, des contrôles défaillants et des actions en retard, disponible sans délai pour le comité de direction et le conseil d'administration : c'est souvent l'argument décisif.

## Structurer la note de décision

| Rubrique | Contenu |
|---|---|
| Constat | dispositif actuel, ses limites, exemples concrets |
| Enjeux | exigences externes, incidents, temps perdu |
| Solution | périmètre fonctionnel, démarrage progressif |
| Coût | coût complet sur trois ans, tous postes |
| Bénéfices | qualitatifs et quantifiés avec prudence |
| Calendrier | premiers résultats à un mois, déploiement par vagues |
| Risques du projet | et la façon de les limiter |

## Les erreurs qui font échouer la demande

- présenter un projet informatique plutôt qu'un projet de pilotage ;
- annoncer des gains chiffrés impossibles à justifier ;
- proposer un projet de dix-huit mois sans résultat intermédiaire ;
- oublier d'associer la direction financière et la DSI en amont.

## Proposer un démarrage maîtrisé

Les directions acceptent plus facilement un engagement limité : un premier périmètre (cartographie et plans d'action, ou suivi des recommandations), un résultat présenté au bout d'un mois, puis une décision d'extension. Demandez à l'éditeur une démonstration à laquelle assiste un membre de la direction : voir un tableau de bord rempli de vos propres données convainc mieux qu'une note.

## Préparer la suite

Une fois l'accord obtenu, faites du premier comité de direction après le démarrage un rendez-vous : présentez-y le premier tableau de bord. C'est ce moment qui transforme un achat en outil de pilotage.
""",
    faq=[
        ("Quels chiffres présenter sans risquer d'être contredit ?", "Ceux que vous pouvez sourcer : temps de consolidation mesuré avec vos équipes, nombre de recommandations ouvertes et leur ancienneté, coût d'incidents récents. Évitez les gains forfaitaires repris de brochures."),
        ("Qui doit porter le projet ?", "Un sponsor à la direction générale et un responsable opérationnel (risques, audit ou contrôle interne). Sans sponsor visible, les directions répondent peu."),
        ("Faut-il associer la DSI ?", "Oui, dès le départ, pour la sécurité, l'authentification et l'hébergement. Une DSI associée devient un allié ; une DSI mise devant le fait accompli devient un frein."),
    ],
    modules=['pilotage', 'cartographie', 'plans', 'recommandations', 'controle_interne'],
    liens=['budget-projet-grc-chiffrer', 'deployer-logiciel-grc-30-jours', 'grc-excel-ou-logiciel-quand-changer', 'tableau-de-bord-comite-audit-indicateurs'],
),
dict(
    slug='logiciel-grc-groupe-multi-filiales',
    titre="Logiciel GRC pour un groupe multi-filiales et multi-pays",
    description="Groupes présents dans plusieurs pays : comment un logiciel GRC gère filiales, cloisonnement des accès, référentiels communs et consolidation pour la holding.",
    h1="Logiciel GRC pour un groupe : filiales, pays et consolidation",
    chapo="Piloter les risques d'un groupe présent dans plusieurs pays pose des questions que les petites structures n'ont pas : référentiel commun ou local, confidentialité entre filiales, consolidation pour la holding. Voici comment un logiciel GRC y répond.",
    categorie='choisir-un-logiciel', cible='afrique',
    mots="logiciel GRC groupe, gestion des risques multi-filiales, consolidation risques groupe, logiciel audit interne holding Afrique",
    corps="""
## Le défi des groupes

Une holding ivoirienne avec des filiales au Sénégal, au Burkina Faso et au Cameroun, un groupe bancaire présent dans plusieurs pays de l'UMOA et de la CEMAC, un groupe industriel français avec des usines en Afrique : tous rencontrent les mêmes difficultés. Chaque filiale a sa cartographie, ses formats, son rythme. La holding reçoit des fichiers hétérogènes, consolidés à la main, souvent en retard.

## Ce que doit permettre l'outil

### Une organisation à plusieurs niveaux

Groupe, pays, filiales, pôles, directions, sites : l'outil doit refléter votre organisation réelle, y compris ses évolutions (cession, création d'une filiale, réorganisation).

### Des droits d'accès cloisonnés

Le directeur des risques d'une filiale voit sa filiale. Le directeur des risques groupe voit tout. Un auditeur en mission voit le périmètre de sa mission. Ce cloisonnement est une exigence de confidentialité, parfois de réglementation, et une condition de confiance des filiales.

### Un référentiel commun, adaptable localement

La holding définit des catégories de risques, des échelles de cotation et des contrôles clés communs ; chaque filiale les complète selon son activité et sa réglementation (circulaires de la Commission bancaire de l'UMOA d'un côté, règlement COBAC R-2016/04 de l'autre, par exemple).

### Une consolidation automatique

Les risques majeurs du groupe, le taux de réalisation des contrôles par filiale, les recommandations d'audit en retard par pays : la holding doit les obtenir sans demander de fichiers.

## Les choix d'organisation à faire avant le déploiement

| Question | Options |
|---|---|
| Échelles de cotation | communes au groupe (recommandé) ou propres à chaque filiale |
| Bibliothèque de risques | commune avec ajouts locaux, ou entièrement locale |
| Audit interne | équipe groupe qui audite les filiales, équipes locales, ou mixte |
| Langue et monnaie | français partout ; monnaie de chaque filiale avec conversion pour le groupe |
| Administration | centrale, avec un correspondant par filiale |

## Les pièges classiques

- imposer un référentiel groupe sans laisser de place aux spécificités locales : les filiales décrochent ;
- laisser chaque filiale inventer ses échelles : la consolidation devient impossible ;
- oublier les exigences de confidentialité entre filiales concurrentes sur certains marchés ;
- déployer partout en même temps sans pilote.

## Une démarche de déploiement éprouvée

1. Définir le socle commun avec deux filiales pilotes.
2. Déployer ces deux filiales et ajuster.
3. Étendre par vagues, pays par pays.
4. Construire le tableau de bord consolidé dès la première vague, pour que la holding voie l'intérêt.

## Le rôle de l'audit interne groupe

Avec un outil commun, l'audit groupe prépare ses missions en filiale à partir de données à jour : risques cotés localement, contrôles réalisés, incidents déclarés, recommandations antérieures. Les missions sont plus ciblées, et le suivi des recommandations se fait au même endroit pour toutes les entités.
""",
    faq=[
        ("Une filiale peut-elle voir les données d'une autre ?", "Non, sauf si vous le décidez : les droits sont donnés par périmètre. La holding peut voir l'ensemble."),
        ("Comment gérer des filiales soumises à des réglementations différentes ?", "Le socle commun (catégories, échelles) reste identique ; chaque filiale rattache ses risques et contrôles aux exigences de ses propres textes."),
        ("Peut-on ajouter une filiale en cours d'année ?", "Oui : on crée l'entité, on lui applique le référentiel commun et on lui donne ses accès."),
    ],
    modules=['multi', 'cartographie', 'controle_interne', 'audit', 'recommandations', 'pilotage'],
    liens=['logiciel-grc-afrique-francophone', 'gouvernance-entreprise-logiciel', 'controle-interne-groupe-familial-afrique'],
),
dict(
    slug='logiciel-conformite-reglementaire-choisir',
    titre="Logiciel de conformité réglementaire : comment le choisir",
    description="Veille, obligations, contrôles de conformité, alerte, LCB-FT : ce qu'un logiciel de conformité doit couvrir et comment l'articuler avec la gestion des risques.",
    h1="Logiciel de conformité réglementaire : ce qu'il doit couvrir et comment le choisir",
    chapo="Le responsable de la conformité doit savoir quelles règles s'appliquent, qui les met en œuvre, et prouver qu'elles sont respectées. Un logiciel de conformité sert à tenir ces trois fils ensemble.",
    categorie='conformite', cible='tous',
    mots="logiciel conformité réglementaire, outil compliance, logiciel veille réglementaire, logiciel gestion de la conformité",
    corps="""
## Les trois questions de la conformité

1. **Quelles obligations nous concernent ?** Lois, règlements, circulaires des superviseurs, normes professionnelles, engagements contractuels.
2. **Qui fait quoi pour les respecter ?** Procédures, contrôles, responsables.
3. **Pouvons-nous le prouver ?** Contrôles réalisés, preuves conservées, écarts corrigés.

Un logiciel de conformité doit répondre aux trois, et non seulement à la première comme le ferait une simple base documentaire.

## Les fonctions indispensables

### La veille réglementaire

Recenser les textes nouveaux ou modifiés, les analyser, décider s'ils vous concernent, et transformer chaque texte applicable en obligations et en actions. Par exemple, la réécriture de l'article 331-15 du Code CIMA en décembre 2024 ou l'ordonnance ivoirienne n° 2023-875 relative à la LBC/FT/FP ont imposé des revues de dispositif.

### Le registre des obligations

Chaque obligation rattachée à son texte, à son responsable, aux processus concernés et aux contrôles qui la vérifient.

### Le plan de contrôle de conformité

Des contrôles périodiques planifiés, réalisés, documentés, avec leurs résultats et les écarts constatés.

### Le suivi des non-conformités

Chaque écart devient une action corrective suivie jusqu'à sa clôture, avec relances.

### Les dispositifs spécifiques

Selon votre secteur : dispositif d'alerte interne, connaissance des clients et des tiers, criblage des listes de sanctions, registre des traitements de données personnelles, formation obligatoire des collaborateurs.

## Pourquoi relier conformité et gestion des risques

Le risque de non-conformité est un risque comme les autres : il doit figurer dans la cartographie, avec sa cotation et ses dispositifs de maîtrise. Quand conformité et risques sont dans deux outils séparés, la direction n'a jamais de vision d'ensemble, et les contrôles sont parfois réalisés deux fois. Un outil commun permet aussi à l'audit interne d'évaluer la fonction conformité sur des données fiables.

## Les critères de choix

| Critère | Ce qu'il faut vérifier |
|---|---|
| Couverture | veille, obligations, contrôles, non-conformités, alerte, tiers |
| Lien avec les risques | le risque de non-conformité apparaît-il dans la cartographie ? |
| Preuves | pièces jointes, historique, horodatage |
| Formation | campagnes de formation obligatoires et attestations |
| Rapports | rapport annuel de conformité, tableau de bord du comité |
| Langue et contexte | textes français, africains, européens selon vos activités |

## Pour les établissements financiers de l'UMOA

La circulaire n° 05-2017/CB/C de la Commission bancaire impose une fonction conformité indépendante, une cartographie des risques de non-conformité et un reporting aux organes de gouvernance. Un outil structuré facilite chacune de ces exigences et la préparation des missions de supervision.

## Pour les entreprises françaises

Programme anticorruption de la loi Sapin II, dispositif d'alerte, RGPD, devoir de vigilance pour les plus grandes : la conformité couvre désormais plusieurs régimes qui gagnent à être suivis dans le même outil.
""",
    faq=[
        ("Un logiciel de conformité remplace-t-il le juriste ?", "Non. Il organise le travail : le juriste ou le responsable conformité analyse les textes ; l'outil assure que chaque obligation a un responsable, un contrôle et une preuve."),
        ("Faut-il un outil séparé pour le dispositif d'alerte ?", "Pas nécessairement : il peut faire partie de l'outil de conformité, à condition de garantir la confidentialité de l'auteur du signalement et des personnes visées."),
    ],
    modules=['conformite', 'lcbft', 'alerte', 'rgpd', 'elearning', 'cartographie', 'plans'],
    liens=['circulaire-05-2017-cb-c-conformite-banques-umoa', 'veille-reglementaire-organiser', 'conformite-ohada-logiciel', 'dispositif-alerte-interne-entreprise-50-salaries'],
),
dict(
    slug='securite-donnees-logiciel-grc',
    titre="Sécurité des données d'un logiciel GRC : les 10 vérifications",
    description="Risques, fraudes, signalements : un logiciel GRC contient des données sensibles. Les dix points de sécurité à vérifier avant de choisir un éditeur.",
    h1="Sécurité des données dans un logiciel GRC : les 10 points à vérifier",
    chapo="Un logiciel de gestion des risques concentre ce que l'organisation a de plus sensible : ses faiblesses, ses fraudes, ses signalements. Avant de choisir, la question de la sécurité mérite plus qu'une case cochée.",
    categorie='cybersecurite', cible='tous',
    mots="sécurité logiciel GRC, sécurité données gestion des risques, hébergement sécurisé logiciel audit, confidentialité logiciel conformité",
    corps="""
## Pourquoi c'est un sujet à part

La cartographie des risques révèle les vulnérabilités de l'organisation. Le registre des incidents décrit les fraudes et les pertes. Les rapports d'audit nomment les dysfonctionnements. Le dispositif d'alerte contient l'identité de lanceurs d'alerte que la loi protège. Une fuite de ces données serait plus grave que celle de beaucoup d'autres applications.

## Les 10 vérifications

### 1. Le chiffrement des échanges

Toutes les connexions doivent passer par HTTPS, avec des protocoles à jour. C'est le minimum.

### 2. L'authentification

Mots de passe robustes, verrouillage après plusieurs échecs, et surtout possibilité d'une authentification à deux facteurs pour les comptes sensibles (administrateurs, audit, conformité).

### 3. Le cloisonnement entre clients

Si l'outil est partagé entre plusieurs organisations, chaque requête doit être limitée aux données de votre organisation. Demandez comment c'est garanti et testé.

### 4. Le cloisonnement interne

À l'intérieur de votre organisation, chacun ne doit voir que son périmètre : une filiale, une direction, une mission. Les signalements d'alerte ne doivent être visibles que des personnes habilitées.

### 5. La journalisation

Qui s'est connecté, qui a consulté ou modifié quoi, quand : ces traces sont indispensables pour enquêter sur un incident et pour démontrer la maîtrise de l'outil.

### 6. Les sauvegardes et la restauration

Fréquence des sauvegardes, durée de conservation, lieu de stockage, et surtout tests de restauration réguliers.

### 7. L'hébergement

Pays d'hébergement, prestataire, certifications du centre de données, sous-traitants éventuels. Vérifiez la compatibilité avec vos obligations (par exemple la loi ivoirienne n° 2013-450 sur les données personnelles ou le RGPD en Europe).

### 8. Les mises à jour de sécurité

À quel rythme l'éditeur corrige-t-il les vulnérabilités ? Comment est-il informé des failles dans les composants qu'il utilise ?

### 9. La gestion des incidents de sécurité

Que fait l'éditeur en cas d'incident ? Dans quel délai êtes-vous prévenu ? Le contrat le prévoit-il ?

### 10. La réversibilité et la suppression

Récupérer toutes vos données en fin de contrat, puis obtenir leur suppression effective chez l'éditeur.

## Les documents à demander

| Document | Ce qu'il apporte |
|---|---|
| Politique de sécurité de l'éditeur | engagements formalisés |
| Description de l'hébergement | localisation, prestataire, redondance |
| Clauses contractuelles de sécurité et de confidentialité | engagements opposables |
| Accord de sous-traitance des données personnelles | conformité aux lois de protection des données |
| Résultats de tests d'intrusion récents (synthèse) | preuve de vérification indépendante |

## Votre part de responsabilité

La meilleure application ne protège pas des mauvaises pratiques : comptes partagés, mots de passe faibles, anciens collaborateurs jamais désactivés. Prévoyez une revue périodique des comptes et des droits, et faites de l'authentification à deux facteurs la règle pour les profils sensibles.
""",
    faq=[
        ("Les données de notre cartographie peuvent-elles être vues par l'éditeur ?", "L'éditeur peut techniquement y accéder pour l'exploitation et le support ; le contrat doit encadrer cet accès (confidentialité, finalité, traçabilité)."),
        ("L'authentification à deux facteurs est-elle disponible dans Egalyx ?", "Oui : chaque utilisateur peut activer la double authentification depuis son espace sécurité, et elle est obligatoire par défaut pour les administrateurs."),
    ],
    modules=['multi', 'alerte', 'pilotage'],
    liens=['logiciel-grc-cloud-ou-installation-locale', 'cartographie-risques-cyber', 'artci-loi-2013-450-conformite-entreprise'],
),
dict(
    slug='migrer-cartographie-risques-excel-logiciel',
    titre="Migrer sa cartographie des risques d'Excel vers un logiciel",
    description="Nettoyer, structurer, importer, vérifier : la méthode pas à pas pour reprendre une cartographie des risques Excel dans un logiciel sans perdre d'information.",
    h1="Migrer une cartographie des risques d'Excel vers un logiciel : la méthode",
    chapo="La reprise de l'existant fait peur, à tort. Avec une méthode simple, une cartographie Excel de quelques centaines de risques passe dans un logiciel en quelques jours, et en ressort plus propre.",
    categorie='gestion-des-risques', cible='tous',
    mots="migrer cartographie des risques, importer cartographie Excel, reprise de données gestion des risques, cartographie des risques logiciel import",
    corps="""
## Profiter de la migration pour faire le ménage

Les cartographies tenues sous Excel accumulent les défauts au fil des années : risques en double formulés différemment, échelles modifiées en cours de route, colonnes ajoutées par une direction et pas par les autres, responsables partis depuis longtemps. Importer tel quel, c'est transférer ces défauts dans le nouvel outil. La migration est l'occasion idéale de remettre à plat.

## Étape 1 : inventorier ce que vous avez

Rassemblez tous les fichiers : cartographie consolidée, cartographies par direction, plans d'action, éventuels registres d'incidents. Notez pour chacun la date, l'auteur et le niveau de fiabilité.

## Étape 2 : harmoniser la structure

Définissez les colonnes cibles. Au minimum :

| Champ | Exemple |
|---|---|
| Référence | R-ACH-012 |
| Intitulé du risque | Paiement d'une facture fictive |
| Catégorie | Fraude externe |
| Processus | Achats |
| Entité ou direction | Direction des achats |
| Responsable | nom ou fonction |
| Probabilité brute / impact brut | 3 / 4 |
| Dispositifs de maîtrise existants | séparation commande / paiement |
| Probabilité nette / impact net | 2 / 4 |

## Étape 3 : nettoyer

- fusionner les doublons (« fraude fournisseur » et « faux fournisseur » sont souvent le même risque) ;
- formuler chaque risque comme un événement : « paiement d'une facture fictive » plutôt que « achats » ;
- convertir les anciennes échelles dans l'échelle retenue ;
- remplacer les noms de personnes parties par des fonctions ;
- compléter les champs vides ou marquer clairement « à compléter ».

## Étape 4 : importer par lots

Commencez par un petit lot (une direction) pour vérifier que l'import se comporte comme prévu, puis importez le reste. Importez ensuite les plans d'action en les rattachant aux risques.

## Étape 5 : faire valider par les propriétaires

Chaque direction relit ses risques dans l'outil et valide ou corrige. Cette étape a un double intérêt : elle fiabilise les données et elle fait découvrir l'outil aux utilisateurs.

## Étape 6 : archiver l'ancien fichier

Conservez-le en lecture seule, avec une mention claire : « remplacé par l'outil à compter du … ». Sans cela, deux référentiels coexisteront.

## Combien de temps prévoir

| Taille de la cartographie | Nettoyage | Import et vérification |
|---|---|---|
| Moins de 100 risques | 2 à 3 jours | 1 jour |
| 100 à 500 risques | 1 à 2 semaines | 2 à 3 jours |
| Plus de 500 risques, plusieurs entités | 3 à 4 semaines | 1 semaine |

## Les erreurs à éviter

- importer sans nettoyer, puis découvrir les doublons dans les rapports ;
- laisser l'ancien fichier vivre en parallèle ;
- reprendre des centaines de risques mineurs qui noient l'essentiel : concentrez-vous sur ceux qui comptent.
""",
    faq=[
        ("Peut-on reprendre l'historique des cotations ?", "Oui, si vous disposez des cotations passées et de leur date ; sinon, l'historique démarre à la date de migration et l'ancien fichier reste archivé."),
        ("Qui doit faire le nettoyage ?", "Le gestionnaire des risques, avec l'appui des directions pour leurs propres risques. L'éditeur peut aider à l'import, mais pas décider à votre place quels risques fusionner."),
    ],
    modules=['cartographie', 'plans', 'incidents'],
    liens=['grc-excel-ou-logiciel-quand-changer', 'deployer-logiciel-grc-30-jours', 'mise-en-place-cartographie-risques', 'bibliotheque-risques-par-processus'],
),
dict(
    slug='logiciel-audit-cabinet-conseil-consultants',
    titre="Logiciel d'audit pour cabinets et consultants en GRC",
    description="Cabinets d'audit, de conseil et consultants indépendants : comment un logiciel d'audit et de gestion des risques structure vos missions chez plusieurs clients.",
    h1="Logiciel d'audit et de gestion des risques pour cabinets et consultants",
    chapo="Les cabinets qui réalisent des missions d'audit interne externalisé, de cartographie des risques ou de mise en conformité pour plusieurs clients ont besoin d'un outil qui sépare strictement les dossiers tout en capitalisant sur leurs méthodes.",
    categorie='audit-interne', cible='afrique',
    mots="logiciel audit cabinet, logiciel cabinet conseil gestion des risques, outil audit interne externalisé, logiciel consultant GRC",
    corps="""
## Les besoins propres aux cabinets

Un cabinet qui accompagne plusieurs clients (audit interne externalisé ou en co-traitance, cartographie des risques, revue du contrôle interne, mise en conformité) a trois exigences que n'ont pas les équipes internes :

- **séparer strictement les clients** : aucune donnée d'un client ne doit être visible d'un autre ;
- **réutiliser ses méthodes** : programmes de travail, bibliothèques de risques, questionnaires, modèles de rapport ;
- **livrer à chaque client un résultat qu'il peut reprendre** : rapport, cartographie, plan d'action.

## Ce que change un outil commun

### Des missions plus rapides à lancer

Le programme de travail type d'une revue des achats, la bibliothèque de risques d'une institution de microfinance, le questionnaire d'autoévaluation du contrôle interne : réutilisés d'un client à l'autre, adaptés en quelques minutes.

### Des feuilles de travail homogènes

Chaque consultant documente ses tests de la même façon : objectif, population, échantillon, résultat, conclusion, preuves jointes. La revue par le manager devient plus simple, et la qualité plus constante.

### Un livrable vivant pour le client

Plutôt qu'un rapport PDF rangé dans un tiroir, le client peut disposer de sa cartographie et de ses recommandations dans l'outil, et suivre lui-même leur mise en œuvre. C'est aussi une base pour une mission de suivi l'année suivante.

## Deux modèles d'organisation

| Modèle | Fonctionnement | Intérêt |
|---|---|---|
| Espace par client, géré par le cabinet | le cabinet administre un espace séparé pour chaque client | maîtrise complète, confidentialité garantie |
| Client équipé, cabinet invité | le client dispose de son propre abonnement ; le cabinet y intervient avec des accès limités | continuité après la mission |

## Les points de vigilance

- **confidentialité** : contrats, droits d'accès, et départ des consultants (désactivation des comptes) ;
- **propriété des données** : préciser dans la lettre de mission ce qui revient au client ;
- **indépendance** : pour l'audit, documenter la séparation entre conseil et assurance chez un même client.

## Pour les cabinets en Afrique francophone

La demande d'audit interne externalisé et de cartographie des risques progresse auprès des entreprises publiques, des institutions de microfinance, des projets financés par les bailleurs et des PME en croissance. Les Normes mondiales d'audit interne de l'IIA, en vigueur depuis le 9 janvier 2025, s'appliquent aussi aux prestataires qui exercent la fonction d'audit pour un client : un outil qui structure la documentation des missions aide à démontrer la conformité aux normes.

## Comment démarrer

Commencez avec deux ou trois clients et vos méthodes les plus utilisées. Construisez votre bibliothèque au fil des missions : au bout de quelques mois, elle devient un actif du cabinet.
""",
    faq=[
        ("Un client peut-il continuer à utiliser l'outil après la mission ?", "Oui, s'il souscrit son propre abonnement ; ses données peuvent lui être transférées."),
        ("Les consultants peuvent-ils travailler hors connexion chez le client ?", "L'outil est une application web : une connexion est nécessaire, y compris par partage de connexion mobile."),
    ],
    modules=['audit', 'cartographie', 'controle_interne', 'recommandations', 'multi'],
    liens=['externaliser-audit-interne-cosourcing', 'logiciel-audit-interne-ia', 'feuille-de-travail-audit-documenter'],
),
dict(
    slug='logiciel-controle-interne-banque-umoa',
    titre="Logiciel de contrôle interne pour banques de l'UMOA",
    description="Banques et établissements financiers de l'UMOA : outiller le contrôle permanent, la gestion des risques et la conformité exigés par les circulaires de 2017.",
    h1="Logiciel de contrôle interne pour les banques de l'UMOA",
    chapo="Depuis l'entrée en vigueur des circulaires de 2017 de la Commission bancaire de l'UMOA, les banques doivent démontrer un dispositif de contrôle interne, de gestion des risques et de conformité structuré. Voici ce qu'un logiciel doit apporter.",
    categorie='controle-interne', cible='afrique',
    mots="logiciel contrôle interne banque UMOA, circulaire 03-2017 contrôle interne, logiciel conformité banque Côte d'Ivoire, contrôle permanent banque logiciel",
    corps="""
## Le cadre : cinq circulaires de 2017

Le 27 septembre 2017, la Commission bancaire de l'UMOA a adopté cinq circulaires qui structurent la gouvernance des établissements de crédit et des compagnies financières :

| Circulaire | Objet |
|---|---|
| n° 01-2017/CB/C | gouvernance |
| n° 02-2017/CB/C | conditions d'exercice des fonctions d'administrateurs et de dirigeants |
| n° 03-2017/CB/C | contrôle interne |
| n° 04-2017/CB/C | gestion des risques |
| n° 05-2017/CB/C | gestion de la conformité aux normes en vigueur |

Elles demandent notamment un dispositif de contrôle permanent et périodique, une fonction de gestion des risques et une fonction conformité, avec des rapports réguliers aux organes de gouvernance et à la Commission bancaire.

## Les difficultés concrètes des banques

- des centaines de contrôles de premier niveau en agence, documentés sur papier ou dans des fichiers épars ;
- un contrôle permanent de deuxième niveau qui consolide à la main ;
- des incidents opérationnels déclarés irrégulièrement ;
- un suivi des recommandations de l'inspection, de l'audit et de la Commission bancaire dispersé ;
- un rapport annuel sur le contrôle interne long à produire.

## Ce qu'un logiciel doit apporter

### Un référentiel de contrôles relié aux risques

Chaque contrôle est rattaché au risque qu'il couvre, au processus et à l'entité (agence, direction), avec sa fréquence et son responsable.

### Le contrôle de premier niveau tracé

Les agences réalisent et documentent leurs contrôles (caisse, comptes inactifs, découverts non autorisés, dossiers de crédit), preuves jointes.

### Le contrôle de deuxième niveau

La direction du contrôle permanent teste les contrôles de premier niveau par échantillonnage, constate les anomalies et suit les actions correctives.

### Les incidents et pertes opérationnelles

Collecte homogène des incidents, coût, causes, rattachement au risque : une base indispensable pour la gestion du risque opérationnel.

### La conformité et la LCB-FT

Connaissance des clients et des tiers, criblage des listes de sanctions, contrôles de conformité, en cohérence avec la circulaire n° 05-2017/CB/C et la législation nationale de lutte contre le blanchiment (en Côte d'Ivoire, l'ordonnance n° 2023-875 du 23 novembre 2023).

### Les recommandations de toutes origines

Inspection générale, audit interne, commissaires aux comptes, Commission bancaire : un suivi unique, avec responsables, échéances et relances.

### Le reporting

Tableaux de bord pour la direction générale, le comité des risques et le comité d'audit, et matière première du rapport annuel sur le contrôle interne.

## Démarrer par ce qui pèse le plus

Pour beaucoup de banques, le premier gain vient du contrôle permanent : passer du papier à un outil partagé entre agences et direction du contrôle. Le suivi des recommandations, qui alimente directement les échanges avec le superviseur, vient ensuite naturellement.
""",
    faq=[
        ("L'outil produit-il le rapport annuel destiné à la Commission bancaire ?", "Il fournit les données et les tableaux qui le composent (contrôles réalisés, anomalies, incidents, recommandations). La rédaction finale reste celle de l'établissement, selon le canevas attendu."),
        ("Peut-on gérer plusieurs agences et plusieurs pays ?", "Oui, avec un cloisonnement des accès par agence, direction ou filiale, et une consolidation pour le siège."),
        ("Les contrôles de premier niveau peuvent-ils être saisis en agence ?", "Oui, depuis un navigateur, avec les preuves jointes ; le deuxième niveau les revoit ensuite."),
    ],
    modules=['controle_interne', 'cartographie', 'incidents', 'lcbft', 'recommandations', 'pilotage', 'multi'],
    liens=['circulaire-03-2017-cb-c-controle-interne-banques-umoa', 'circulaire-04-2017-cb-c-gestion-risques-umoa', 'controle-premier-deuxieme-niveau', 'gestion-risques-banques-afrique-ouest'],
),
dict(
    slug='logiciel-grc-microfinance-sfd',
    titre="Logiciel de gestion des risques pour la microfinance (SFD)",
    description="Institutions de microfinance et SFD : outiller le contrôle des agences, le risque de crédit, la fraude et la conformité avec un logiciel simple et adapté.",
    h1="Gestion des risques et contrôle interne pour la microfinance : quel logiciel ?",
    chapo="Réseau d'agences étendu, opérations en espèces, crédits de petits montants en grand nombre : les institutions de microfinance cumulent les risques opérationnels. Un logiciel adapté aide à les tenir sans alourdir le travail des agences.",
    categorie='gestion-des-risques', cible='afrique',
    mots="logiciel microfinance gestion des risques, contrôle interne SFD, logiciel audit microfinance, risques institution de microfinance",
    corps="""
## Des risques spécifiques

Les systèmes financiers décentralisés (SFD) de l'UMOA et les établissements de microfinance de la CEMAC partagent des vulnérabilités bien connues :

- **opérations en espèces** nombreuses, en agence et parfois hors agence (agents de terrain) ;
- **crédits de faibles montants** en grand volume, avec un suivi des impayés exigeant ;
- **fraudes internes** : crédits fictifs, détournements de remboursements, manipulations de caisse ;
- **dispersion géographique** : agences éloignées, contrôle à distance difficile ;
- **exigences de vigilance** contre le blanchiment, malgré des clients souvent peu documentés.

## Ce que le contrôle interne doit couvrir

| Domaine | Contrôles typiques |
|---|---|
| Caisse | arrêtés quotidiens, comptages inopinés, plafonds d'encaisse |
| Crédit | complétude des dossiers, visites de terrain, respect des délégations |
| Recouvrement | suivi des retards, restructurations, passages en perte |
| Épargne | comptes inactifs, mouvements inhabituels |
| Clientèle | identification, vigilance renforcée, criblage |
| Informatique | habilitations, sauvegardes, accès au système central |

## Ce qu'un logiciel doit apporter

### Des contrôles simples à réaliser en agence

Le chef d'agence doit pouvoir saisir un contrôle en quelques minutes depuis un navigateur, avec une photo ou un document en preuve.

### Un contrôle à distance pour le siège

La direction du contrôle voit, agence par agence, ce qui a été fait, ce qui ne l'a pas été, et les anomalies relevées.

### La remontée des incidents

Écart de caisse, fraude suspectée, plainte de client : une déclaration simple, qualifiée ensuite par le siège, rattachée au risque concerné.

### Des indicateurs de risque

Portefeuille à risque, taux de remboursement, écarts de caisse, nombre de dossiers incomplets : suivis avec des seuils d'alerte par agence.

### Le suivi des recommandations

Celles de l'audit interne, des commissaires aux comptes, de l'autorité de supervision et des bailleurs, au même endroit.

## Les erreurs à éviter

- un outil trop complexe pour les agences, qui ne l'utiliseront pas ;
- des centaines de contrôles prévus mais irréalistes : mieux vaut vingt contrôles clés réellement faits ;
- un outil séparé pour chaque fonction (audit, risques, conformité) qui oblige à ressaisir.

## Une mise en place progressive

1. Définir les contrôles clés d'agence et les déployer dans deux agences pilotes.
2. Étendre à tout le réseau en formant les chefs d'agence par séances courtes.
3. Ajouter les indicateurs de risque et la déclaration d'incidents.
4. Brancher l'audit interne sur ces données pour cibler ses missions.

## Le bénéfice pour la gouvernance

Le conseil d'administration et le comité d'audit disposent enfin d'une vision fiable de la situation des agences, sans attendre le passage de l'audit. Et lors d'une mission de supervision, les preuves sont disponibles immédiatement.
""",
    faq=[
        ("L'outil fonctionne-t-il avec une connexion internet faible ?", "C'est une application web sobre, utilisable avec un débit modeste ; testez-la depuis une agence éloignée pendant l'évaluation."),
        ("Remplace-t-il le système de gestion du portefeuille ?", "Non. Il complète votre système central : les données de portefeuille peuvent servir d'indicateurs et de base aux tests d'analyse de données."),
    ],
    modules=['controle_interne', 'incidents', 'kri', 'lcbft', 'recommandations', 'analyse', 'multi'],
    liens=['controle-interne-microfinance-sfd-umoa', 'kyc-connaissance-client-microfinance', 'kri-exemples-par-processus', 'controle-caisse-tresorerie'],
),
dict(
    slug='logiciel-grc-assurance-cima',
    titre="Logiciel de contrôle interne pour assureurs de la zone CIMA",
    description="Compagnies d'assurance de la zone CIMA : outiller le contrôle interne, la maîtrise des risques et le rapport annuel exigés par le Code des assurances.",
    h1="Logiciel de contrôle interne et de gestion des risques pour les assureurs de la CIMA",
    chapo="Le Code des assurances de la CIMA impose aux compagnies un dispositif permanent de contrôle interne et un rapport annuel approuvé par le conseil d'administration. La réforme de décembre 2024 a renforcé ces exigences.",
    categorie='controle-interne', cible='afrique',
    mots="contrôle interne assurance CIMA, article 331-15 code CIMA, logiciel gestion des risques assurance Afrique, rapport contrôle interne assurance",
    corps="""
## Ce que dit le Code des assurances

L'article 331-15 du Code des assurances de la CIMA impose à toute entreprise d'assurance d'un État membre un dispositif permanent de contrôle interne adapté à la nature, à l'importance et à la complexité de ses activités. L'article 331-16 prévoit un rapport sur le contrôle interne, approuvé au moins annuellement par le conseil d'administration et transmis au ministre en charge des assurances.

Le règlement n° 009/CIMA/PCMA/CE/SG/2024, adopté à Abidjan le 17 décembre 2024, a réécrit l'article 331-15 pour couvrir explicitement le contrôle interne, la surveillance et la maîtrise des risques. Les compagnies ont donc dû revoir leur dispositif, et doivent pouvoir le démontrer.

## Les risques propres aux assureurs

- **souscription** : tarification, sélection des risques, délégations ;
- **sinistres** : fraude à l'assurance, provisionnement, délais de règlement ;
- **commercial** : intermédiaires, encaissement des primes, respect de la domiciliation des risques ;
- **financier** : placements, liquidité, réassurance ;
- **opérationnel** : systèmes d'information, continuité d'activité ;
- **conformité** : lutte contre le blanchiment, protection des données, protection de la clientèle.

## Ce qu'un logiciel doit couvrir

### Une cartographie des risques par processus

Souscription, gestion des contrats, sinistres, réassurance, placements, comptabilité : chaque risque coté en brut et en net, avec ses dispositifs de maîtrise.

### Le contrôle permanent documenté

Contrôles de premier niveau dans les directions techniques et commerciales, contrôles de deuxième niveau par la fonction contrôle interne, preuves jointes.

### Les incidents

Fraudes détectées, erreurs de gestion, réclamations significatives, incidents informatiques.

### L'audit interne et le suivi des recommandations

Missions planifiées selon les risques, recommandations suivies jusqu'à leur mise en œuvre, y compris celles de la Commission régionale de contrôle des assurances (CRCA) et des commissaires aux comptes.

### Le rapport annuel

Les données du rapport sur le contrôle interne (contrôles réalisés, défaillances, incidents, actions engagées) doivent être disponibles sans consolidation manuelle.

## Un exemple de tableau de bord pour le conseil

| Indicateur | Pourquoi il intéresse le conseil |
|---|---|
| Risques majeurs et leur évolution | appétence au risque |
| Taux de réalisation des contrôles planifiés | effectivité du dispositif |
| Contrôles en défaillance | zones de faiblesse |
| Incidents significatifs du trimestre | pertes et causes |
| Recommandations en retard | réactivité de la direction |

## Les bonnes pratiques de mise en place

1. Partir des processus clés plutôt que d'une liste théorique de risques.
2. Limiter les contrôles à ceux qui couvrent réellement des risques importants.
3. Former les directions techniques à déclarer les incidents.
4. Préparer le rapport annuel à partir de l'outil dès la première année.
""",
    faq=[
        ("Le rapport sur le contrôle interne peut-il être produit depuis l'outil ?", "L'outil fournit les données et tableaux (contrôles, anomalies, incidents, actions) ; la compagnie rédige le rapport selon le format attendu et le fait approuver par son conseil."),
        ("L'outil couvre-t-il la lutte contre le blanchiment ?", "Oui : connaissance des tiers, criblage des listes de sanctions et contrôles de conformité, à rattacher aux exigences du règlement CIMA et de la loi nationale."),
    ],
    modules=['cartographie', 'controle_interne', 'incidents', 'audit', 'recommandations', 'lcbft', 'pilotage'],
    liens=['cima-article-331-15-controle-interne-assurances', 'rapport-annuel-controle-interne-assurance-cima', 'gestion-risques-assurance-afrique'],
),
dict(
    slug='logiciel-grc-secteur-public-afrique',
    titre="Logiciel d'audit et de contrôle pour le secteur public africain",
    description="Ministères, établissements publics, sociétés d'État : outiller l'audit interne, le contrôle interne et la gestion des risques dans le cadre du budget-programme.",
    h1="Audit, contrôle interne et risques dans le secteur public africain : quel outil ?",
    chapo="Avec le passage au budget-programme issu des directives de l'UEMOA, les administrations et entreprises publiques doivent rendre compte de leurs résultats. Le contrôle interne et l'audit interne deviennent des outils de pilotage, pas seulement de vérification.",
    categorie='audit-interne', cible='afrique',
    mots="logiciel audit secteur public Afrique, contrôle interne administration, gestion des risques établissement public, logiciel inspection générale",
    corps="""
## Un contexte qui a changé

Les directives de l'UEMOA de 2009 sur les finances publiques ont été transposées dans les États membres. En Côte d'Ivoire, la loi organique n° 2014-336 du 5 juin 2014 relative aux lois de finances et la loi organique n° 2014-337 portant Code de transparence dans la gestion des finances publiques ont installé le budget-programme. Les responsables de programme répondent désormais de résultats, mesurés par des indicateurs de performance.

Cette logique de résultats suppose de savoir ce qui peut empêcher de les atteindre (les risques), comment on s'en protège (le contrôle interne) et si cela fonctionne (l'audit interne).

## Les acteurs concernés

| Acteur | Besoin principal |
|---|---|
| Inspection générale, audit interne ministériel | planifier et documenter les missions, suivre les recommandations |
| Responsable de programme | maîtriser les risques de son programme |
| Contrôle financier, contrôle budgétaire | suivre l'exécution et ses anomalies |
| Établissement public, société d'État | contrôle interne, comité d'audit, conseil d'administration |
| Collectivité territoriale | sécuriser recettes et dépenses |

## Ce que doit permettre l'outil

### L'audit interne structuré

Univers d'audit (directions, programmes, projets, établissements sous tutelle), plan d'audit fondé sur les risques, missions documentées, rapports, et surtout suivi des recommandations jusqu'à leur mise en œuvre.

### La cartographie des risques par programme

Pour chaque programme budgétaire : les risques qui menacent l'atteinte des objectifs, leur cotation, les dispositifs de maîtrise et les actions.

### Le contrôle de l'exécution budgétaire

Analyse des exports de la chaîne de la dépense : dépassements de crédits, doubles paiements, fractionnement des commandes sous les seuils, arriérés, délais de paiement, suivis par programme et par direction.

### La redevabilité

Tableaux de bord pour les ministres, les conseils d'administration et les comités d'audit ; données fiables pour répondre à la Cour des comptes et aux partenaires techniques et financiers.

## Les spécificités à respecter

- un vocabulaire administratif : « inspection », « mission de vérification », « responsable de programme » plutôt que des termes d'entreprise ;
- un cloisonnement strict entre directions et entre établissements sous tutelle ;
- des procédures d'acquisition publiques, avec un dossier d'appel d'offres précis ;
- la possibilité d'un démarrage sur un périmètre pilote (un ministère, une inspection).

## Les écueils fréquents

- acheter un progiciel complexe sans capacité interne pour l'administrer ;
- documenter des procédures sans jamais vérifier leur application ;
- produire des rapports d'audit sans suivi des recommandations ;
- négliger la formation des inspecteurs à l'outil.

## Une feuille de route réaliste

1. Équiper l'inspection générale : plan d'audit, missions, recommandations.
2. Construire la cartographie des risques des programmes prioritaires.
3. Ajouter le contrôle de l'exécution budgétaire sur ces programmes.
4. Présenter un tableau de bord consolidé au cabinet du ministre.
""",
    faq=[
        ("Le vocabulaire peut-il être adapté à une administration ?", "Oui : Egalyx permet par exemple d'afficher « inspection » à la place d'« audit » pour une organisation donnée."),
        ("Les établissements sous tutelle peuvent-ils être suivis séparément ?", "Oui, chacun dans son périmètre, avec une vue consolidée pour la tutelle."),
    ],
    modules=['audit', 'recommandations', 'cartographie', 'budget', 'pilotage', 'multi'],
    liens=['lolf-cote-divoire-budget-programme-controle', 'controle-execution-budgetaire-tests-anomalies', 'inspection-generale-audit-interne-administration', 'appel-offres-logiciel-audit-interne'],
),
]
