"""Lot 8 — méthodes : risques, contrôles et planification de l'audit."""

ARTICLES = [
dict(
    slug='matrice-criticite-risques-5x5',
    titre="Matrice de criticité 5x5 : construire des échelles utiles",
    description="Probabilité, impact, niveaux de criticité : comment construire une matrice des risques 5x5 avec des échelles écrites qui donnent des cotations cohérentes.",
    h1="Matrice de criticité 5×5 : construire des échelles qui donnent des cotations cohérentes",
    chapo="La matrice de criticité est l'outil le plus connu de la gestion des risques. Elle n'est utile que si deux personnes cotant le même risque arrivent à peu près au même résultat. Tout se joue dans la rédaction des échelles.",
    categorie='gestion-des-risques', cible='tous',
    mots="matrice de criticité, matrice des risques 5x5, échelle probabilité impact, cotation des risques méthode",
    corps="""
## Le principe

Chaque risque est évalué selon deux dimensions : la **probabilité** (ou fréquence) qu'il survienne sur un horizon donné, et l'**impact** s'il survient. Le croisement des deux donne un niveau de criticité, lu dans une matrice. Une échelle à cinq niveaux est la plus répandue : assez fine pour distinguer les risques, assez simple pour être appliquée.

## Rédiger l'échelle de probabilité

Chaque niveau doit être défini par une fréquence ou une probabilité, sur un horizon fixé (par exemple trois ans).

| Niveau | Libellé | Définition |
|---|---|---|
| 1 | rare | ne s'est jamais produit ici ; moins d'une fois en dix ans |
| 2 | peu probable | s'est produit ailleurs dans le secteur ; une fois en cinq à dix ans |
| 3 | possible | s'est déjà produit ici ; une fois en deux à cinq ans |
| 4 | probable | se produit environ une fois par an |
| 5 | quasi certain | se produit plusieurs fois par an |

## Rédiger l'échelle d'impact

L'impact doit couvrir plusieurs axes : financier, opérationnel, réglementaire, réputation, humain. Pour chaque niveau, chaque axe est décrit ; le risque prend le niveau de l'axe le plus élevé.

| Niveau | Financier | Réglementaire | Réputation |
|---|---|---|---|
| 1 | inférieur à 0,1 % du résultat | aucune conséquence | aucune mention externe |
| 2 | 0,1 à 1 % | observation de l'autorité | mention locale ponctuelle |
| 3 | 1 à 5 % | injonction | presse nationale |
| 4 | 5 à 20 % | sanction financière | couverture durable, perte de clients |
| 5 | plus de 20 % | retrait d'agrément ou d'autorisation | crise de confiance majeure |

Les seuils financiers doivent être adaptés à la taille de l'organisation : exprimés en pourcentage du résultat, du budget ou en montant absolu en francs CFA ou en euros.

## Définir les niveaux de criticité

Le produit probabilité × impact (de 1 à 25) est réparti en niveaux, par exemple : faible (1 à 4), modéré (5 à 9), élevé (10 à 14), critique (15 à 25). Certaines organisations préfèrent une matrice non symétrique qui donne plus de poids à l'impact : un risque rare mais catastrophique mérite souvent plus d'attention qu'un risque fréquent mais bénin.

## Les erreurs à éviter

- des niveaux sans définition (« faible, moyen, fort ») : chacun les interprète à sa façon ;
- une seule dimension d'impact, souvent financière ;
- un horizon de temps non précisé pour la probabilité ;
- changer d'échelle chaque année : l'historique devient incomparable.

## Coter en atelier

Les cotations sont plus fiables lorsqu'elles sont discutées en atelier avec les responsables opérationnels, à partir de faits : incidents passés, résultats d'audit, indicateurs. Un outil qui applique automatiquement les échelles et affiche la matrice évite les erreurs de calcul et garde l'historique des cotations.
""",
    faq=[
        ("Faut-il une matrice 4x4 ou 5x5 ?", "Les deux fonctionnent ; une échelle à cinq niveaux est la plus courante. L'essentiel est que chaque niveau soit défini par écrit."),
        ("Peut-on modifier les échelles en cours de route ?", "C'est possible mais à éviter : cela rend les cotations incomparables dans le temps. Si un changement s'impose, recotez l'ensemble des risques."),
    ],
    modules=['cartographie', 'kri', 'pilotage'],
    liens=['risque-brut-risque-net-calcul', 'appetence-au-risque-definir', 'logiciel-cartographie-des-risques', 'cartographie-risques-entreprise-methode-2026'],
),
dict(
    slug='risque-brut-risque-net-calcul',
    titre="Risque brut et risque net : comment les évaluer correctement",
    description="Risque inhérent, efficacité des dispositifs de maîtrise, risque résiduel : la méthode pour passer du risque brut au risque net sans surestimer ses contrôles.",
    h1="Risque brut et risque net : évaluer correctement l'effet des dispositifs de maîtrise",
    chapo="Le risque brut mesure l'exposition avant toute mesure de maîtrise ; le risque net, l'exposition qui reste. L'écart entre les deux traduit la confiance que l'on accorde à ses contrôles. C'est là que se glissent les biais les plus coûteux.",
    categorie='gestion-des-risques', cible='tous',
    mots="risque brut risque net, risque inhérent résiduel, évaluation dispositifs de maîtrise, cotation risque net méthode",
    corps="""
## Les définitions

- **Risque brut (ou inhérent)** : probabilité et impact du risque en l'absence de dispositifs de maîtrise, ou en supposant qu'ils ne fonctionnent pas.
- **Dispositifs de maîtrise** : contrôles, procédures, organisation, assurances, qui réduisent la probabilité ou l'impact.
- **Risque net (ou résiduel)** : probabilité et impact qui subsistent compte tenu des dispositifs en place et de leur efficacité réelle.

## Pourquoi évaluer les deux

Le risque brut montre où se trouvent les expositions fortes, celles qui deviendraient critiques si un contrôle cessait de fonctionner. Le risque net montre où agir en priorité. Un risque brut élevé et un risque net faible désignent un contrôle clé, qui doit être testé régulièrement.

## La méthode

### 1. Coter le risque brut

Avec les échelles de probabilité et d'impact de l'organisation, en raisonnant « sans contrôle ».

### 2. Recenser les dispositifs de maîtrise

Pour chaque risque, lister les contrôles qui agissent sur la probabilité (prévention) ou sur l'impact (détection, atténuation).

### 3. Évaluer leur efficacité

Sur une échelle simple, fondée sur des éléments objectifs :

| Niveau | Critère |
|---|---|
| efficace | contrôle documenté, testé récemment sans anomalie significative |
| partiellement efficace | contrôle en place, anomalies relevées ou test ancien |
| inefficace | contrôle absent, non appliqué ou défaillant au dernier test |
| non évalué | jamais testé |

### 4. Coter le risque net

En réduisant probabilité et/ou impact selon l'efficacité démontrée des dispositifs. Un contrôle non évalué ne devrait pas réduire beaucoup le risque.

### 5. Décider

Comparer le risque net à l'appétence au risque : accepter, réduire (plan d'action), transférer ou éviter.

## Les biais à éviter

- **l'optimisme sur les contrôles** : considérer un contrôle efficace parce qu'il est écrit dans une procédure ;
- **la double réduction** : réduire à la fois la probabilité et l'impact avec un même contrôle qui n'agit que sur l'un ;
- **le risque brut sous-évalué** pour que le risque net paraisse acceptable ;
- **l'absence de mise à jour** après un incident ou un audit défavorable.

## Relier cotation et preuves

La cotation nette gagne en crédibilité lorsqu'elle s'appuie sur les résultats des tests de contrôle, les incidents survenus et les constats d'audit. Dans un outil intégré, un contrôle déclaré défaillant ou un incident sur le risque déclenche naturellement une révision de la cotation.
""",
    faq=[
        ("Faut-il toujours coter le risque brut ?", "C'est fortement recommandé : sans lui, on ne voit pas quels contrôles sont critiques."),
        ("Un contrôle peut-il ramener un risque critique à un niveau faible ?", "C'est possible si le contrôle est très efficace et testé ; mais un risque brut critique doit rester sous surveillance, car une défaillance du contrôle le ferait réapparaître."),
    ],
    modules=['cartographie', 'controle_interne', 'incidents', 'audit'],
    liens=['matrice-criticite-risques-5x5', 'evaluer-efficacite-des-controles', 'appetence-au-risque-definir'],
),
dict(
    slug='appetence-au-risque-definir',
    titre="Appétence au risque : la définir et la rendre opérationnelle",
    description="Déclaration d'appétence, tolérances, limites et indicateurs : comment formuler l'appétence au risque de façon mesurable et la suivre dans le temps.",
    h1="Appétence au risque : la définir et la rendre opérationnelle",
    chapo="L'appétence au risque exprime le niveau de risque qu'une organisation accepte de prendre pour atteindre ses objectifs. Formulée en termes vagues, elle ne sert à rien ; traduite en limites et en indicateurs, elle devient un outil de décision.",
    categorie='gestion-des-risques', cible='tous',
    mots="appétence au risque, risk appetite, tolérance au risque, déclaration d'appétence au risque",
    corps="""
## Trois notions à distinguer

- **Appétence** : le niveau de risque global que l'organisation est prête à accepter pour atteindre ses objectifs.
- **Tolérance** : l'écart acceptable autour de cette appétence, pour un objectif ou une catégorie de risque.
- **Limites** : les seuils opérationnels, mesurables, qui déclinent la tolérance (montants, ratios, nombres).

## Rédiger la déclaration d'appétence

Une déclaration utile tient en une à deux pages, approuvée par le conseil d'administration, et combine des énoncés qualitatifs et quantitatifs par catégorie de risque.

| Catégorie | Énoncé qualitatif | Indicateur et limite |
|---|---|---|
| conformité | aucune tolérance pour les manquements délibérés | zéro sanction d'une autorité pour manquement grave |
| crédit | appétence modérée, croissance maîtrisée | portefeuille à risque à 30 jours inférieur à 5 % |
| opérationnel | faible appétence pour les pertes évitables | pertes opérationnelles annuelles inférieures à un montant défini |
| liquidité | très faible appétence | ratio de liquidité supérieur au minimum réglementaire plus une marge |
| réputation | aucune tolérance pour les atteintes à l'éthique | délai de traitement des réclamations graves inférieur à 30 jours |
| cyber | faible appétence | indisponibilité des services critiques inférieure à 4 heures par incident |

## La rendre opérationnelle

### Des indicateurs avec seuils

Chaque limite est suivie par un indicateur, avec un seuil d'alerte (zone orange) et un seuil de limite (zone rouge).

### Une procédure d'escalade

Qui est informé, dans quel délai, et qui décide en cas de dépassement.

### Un lien avec la cartographie

Les risques dont la cotation nette dépasse l'appétence font l'objet d'un plan de traitement prioritaire.

### Un lien avec les décisions

Nouveaux produits, investissements, entrée dans un nouveau pays : chaque décision importante est examinée au regard de l'appétence.

## Les erreurs fréquentes

- une déclaration rédigée pour le régulateur, sans usage interne ;
- des énoncés uniquement qualitatifs ;
- des indicateurs sans seuils ni responsables ;
- une appétence jamais revue alors que la stratégie évolue.

## Pour une organisation qui débute

Commencez par trois à cinq catégories de risques majeures, avec un indicateur chacune. Présentez au conseil, chaque trimestre, la position par rapport aux limites. Élargissez ensuite. Un tableau de bord qui affiche automatiquement les indicateurs, leurs seuils et leur tendance fait vivre l'appétence au-delà du document.
""",
    faq=[
        ("Qui approuve l'appétence au risque ?", "L'organe d'administration (conseil d'administration ou de surveillance), sur proposition de la direction générale."),
        ("L'appétence est-elle obligatoire hors du secteur financier ?", "Pas légalement, mais elle aide toute organisation à arbitrer ses décisions et à prioriser ses actions."),
    ],
    modules=['cartographie', 'kri', 'pilotage', 'plans'],
    liens=['seuils-kri-alerte', 'matrice-criticite-risques-5x5', 'gouvernance-conseil-administration-risques', 'circulaire-04-2017-cb-c-gestion-risques-umoa'],
),
dict(
    slug='identifier-les-risques-ateliers',
    titre="Identifier les risques en atelier : guide d'animation",
    description="Préparer, animer et exploiter un atelier d'identification des risques avec les opérationnels : questions à poser, formulation des risques et pièges à éviter.",
    h1="Identifier les risques en atelier : préparer, animer et exploiter",
    chapo="Les meilleurs risques ne sortent pas d'un modèle : ils sortent de la bouche de ceux qui font le travail. Un atelier bien animé, en deux heures, produit une liste de risques concrets et partagés.",
    categorie='gestion-des-risques', cible='tous',
    mots="atelier identification des risques, animer atelier risques, identifier les risques méthode, brainstorming risques processus",
    corps="""
## Préparer l'atelier

### Choisir le périmètre

Un processus (achats, crédit, paie), une direction ou un projet. Un périmètre trop large produit des risques trop généraux.

### Inviter les bonnes personnes

Cinq à huit participants : le responsable du processus, des opérationnels expérimentés, un représentant d'une fonction support concernée (finance, informatique). Évitez qu'un supérieur hiérarchique domine la discussion.

### Préparer la matière

Description du processus en quelques étapes, objectifs du processus, incidents connus, constats d'audit récents, exemples de risques du secteur.

## Animer en quatre temps

### 1. Rappeler les objectifs (10 minutes)

Que doit permettre le processus ? Un risque est ce qui peut empêcher d'atteindre ces objectifs.

### 2. Parcourir le processus étape par étape (60 minutes)

À chaque étape, posez des questions concrètes :

- qu'est-ce qui pourrait mal se passer ici ?
- qu'est-ce qui s'est déjà mal passé ?
- qu'est-ce qui vous inquiète quand vous êtes absent ?
- comment quelqu'un pourrait-il contourner la règle ?
- de quoi ou de qui dépendez-vous ?

### 3. Formuler correctement (30 minutes)

Un risque se formule comme un événement, avec sa cause et sa conséquence : « paiement d'une facture fictive à cause de l'absence de rapprochement avec un bon de commande, entraînant une perte financière ». Évitez les intitulés vagues (« risque achats ») et les causes présentées comme des risques (« manque de personnel »).

### 4. Premières cotations et dispositifs existants (20 minutes)

Une cotation indicative en séance, à affiner ensuite, et la liste des contrôles existants cités par les participants.

## Les questions qui débloquent

| Thème | Question |
|---|---|
| fraude | si vous vouliez détourner de l'argent dans ce processus, comment feriez-vous ? |
| dépendance | que se passe-t-il si telle personne est absente un mois ? |
| système | que se passe-t-il si l'application est indisponible deux jours ? |
| tiers | quel fournisseur pourrait vous mettre en difficulté ? |
| conformité | quelle règle est la plus difficile à respecter au quotidien ? |

## Après l'atelier

Consolidez les risques dans la cartographie, éliminez les doublons, faites valider par le responsable du processus, et renvoyez aux participants la version finale : ils doivent reconnaître leurs contributions. Rattachez enfin chaque risque à ses contrôles et, si nécessaire, à un plan d'action.
""",
    faq=[
        ("Combien de risques un atelier doit-il produire ?", "Entre dix et trente risques pour un processus est un ordre de grandeur courant ; la qualité de la formulation compte plus que le nombre."),
        ("Peut-on animer l'atelier à distance ?", "Oui, avec un support partagé et des participants qui ont reçu la description du processus à l'avance."),
    ],
    modules=['cartographie', 'processus', 'controle_interne', 'plans'],
    liens=['bibliotheque-risques-par-processus', 'matrice-criticite-risques-5x5', 'cartographie-processus-sipoc', 'mise-en-place-cartographie-risques'],
),
dict(
    slug='bibliotheque-risques-par-processus',
    titre="Bibliothèque de risques par processus : exemples concrets",
    description="Achats, ventes, trésorerie, paie, stocks, informatique : une bibliothèque de risques types par processus pour démarrer ou compléter sa cartographie.",
    h1="Bibliothèque de risques par processus : des exemples pour démarrer sa cartographie",
    chapo="Partir d'une page blanche est difficile. Une bibliothèque de risques types par processus aide à démarrer, à condition de l'adapter à son organisation plutôt que de la recopier.",
    categorie='gestion-des-risques', cible='tous',
    mots="exemples de risques par processus, bibliothèque de risques, liste des risques entreprise, risques achats ventes paie",
    corps="""
## Comment utiliser une bibliothèque

Une bibliothèque sert de liste de vérification pendant les ateliers : « ce risque existe-t-il chez nous ? sous quelle forme ? ». Elle ne remplace pas l'analyse de votre organisation. Chaque risque retenu doit être reformulé avec vos mots et vos exemples.

## Achats et fournisseurs

- commande passée sans besoin validé ou au-delà de la délégation ;
- fractionnement des commandes pour éviter la mise en concurrence ;
- création d'un fournisseur fictif ou modification frauduleuse de ses coordonnées bancaires ;
- paiement d'une facture sans réception effective ;
- double paiement d'une même facture ;
- dépendance à un fournisseur unique pour un bien critique.

## Ventes et clients

- vente à un client insolvable sans garantie ;
- remises ou avoirs accordés sans autorisation ;
- livraison non facturée ;
- détournement d'encaissements clients ;
- non-respect des règles de connaissance du client.

## Trésorerie

- paiement frauduleux à la suite d'une usurpation d'identité (fraude au président, faux fournisseur) ;
- écart de caisse non détecté ;
- rapprochement bancaire non réalisé ou non revu ;
- placement de trésorerie non autorisé.

## Ressources humaines et paie

- salarié fictif ou maintenu en paie après son départ ;
- erreur de calcul de rémunération ou de cotisations ;
- départ d'une personne clé sans relève ;
- accident du travail grave ;
- recrutement sans vérification des diplômes ou antécédents pour un poste sensible.

## Stocks et logistique

- vol ou détournement de marchandises ;
- écart d'inventaire non expliqué ;
- rupture de stock d'un produit critique ;
- marchandises périmées ou obsolètes non dépréciées.

## Systèmes d'information

- indisponibilité prolongée d'une application critique ;
- accès non autorisé à des données sensibles ;
- rançongiciel ;
- perte de données faute de sauvegarde testée ;
- droits d'accès non retirés après un départ.

## Conformité et gouvernance

- manquement aux obligations de lutte contre le blanchiment ;
- traitement non conforme de données personnelles ;
- conflit d'intérêts non déclaré d'un décideur ;
- acte de corruption d'un collaborateur ou d'un intermédiaire.

## Adapter au secteur

Une banque ajoutera les risques de crédit, de liquidité et de taux ; un assureur, les risques de souscription et de provisionnement ; une administration, les risques budgétaires et de commande publique ; un industriel, les risques de sécurité des procédés et d'environnement. Dans un outil de gestion des risques, une bibliothèque commune accélère le travail des entités et harmonise les formulations, tout en laissant chacun ajouter ses risques propres.
""",
    faq=[
        ("Faut-il reprendre tous les risques de la bibliothèque ?", "Non : seulement ceux qui existent réellement dans votre organisation, reformulés avec vos exemples."),
        ("Une bibliothèque commune convient-elle à un groupe ?", "Oui, elle harmonise les formulations entre filiales ; chaque filiale y ajoute ses risques spécifiques."),
    ],
    modules=['cartographie', 'processus', 'controle_interne'],
    liens=['identifier-les-risques-ateliers', 'risques-achats-fraude-fournisseurs', 'risques-paie-fraude-controles', 'migrer-cartographie-risques-excel-logiciel'],
),
dict(
    slug='evaluer-efficacite-des-controles',
    titre="Évaluer l'efficacité d'un contrôle : conception et fonctionnement",
    description="Un contrôle peut être bien conçu mais mal appliqué, ou l'inverse. La méthode pour évaluer séparément la conception et le fonctionnement, avec des preuves.",
    h1="Évaluer l'efficacité d'un contrôle : conception, puis fonctionnement",
    chapo="Dire qu'un contrôle est « efficace » suppose deux vérifications distinctes : est-il bien conçu pour couvrir le risque ? fonctionne-t-il réellement comme prévu ? Confondre les deux conduit à surestimer la maîtrise des risques.",
    categorie='controle-interne', cible='tous',
    mots="efficacité des contrôles, évaluer un contrôle interne, test de conception test de fonctionnement, contrôle clé évaluation",
    corps="""
## Deux questions distinctes

### La conception

Le contrôle, s'il est appliqué comme prévu, permet-il de prévenir ou de détecter le risque qu'il est censé couvrir ? On l'évalue par l'analyse de la description du contrôle, des entretiens et un test de cheminement (suivre une opération de bout en bout).

### Le fonctionnement

Le contrôle a-t-il été appliqué comme prévu, de façon constante, sur la période ? On l'évalue par des tests sur un échantillon d'opérations.

## Les critères de bonne conception

| Critère | Question |
|---|---|
| objectif | quel risque le contrôle couvre-t-il précisément ? |
| responsable | qui le réalise ? a-t-il la compétence et l'indépendance ? |
| fréquence | est-elle adaptée au volume et au risque ? |
| précision | le contrôle détecterait-il une anomalie significative ? |
| traitement des anomalies | que fait-on quand le contrôle détecte un écart ? |
| preuve | quelle trace laisse-t-il ? |

Un contrôle de « revue » sans critère précis ni trace (« le directeur revoit les paiements ») est rarement bien conçu.

## Tester le fonctionnement

1. Définir la population (toutes les opérations soumises au contrôle sur la période).
2. Tirer un échantillon dont la taille dépend de la fréquence du contrôle.
3. Vérifier pour chaque élément la preuve de réalisation et le traitement des anomalies.
4. Conclure : aucune exception, exceptions isolées, ou défaillance.

## Une échelle de conclusion

| Conclusion | Signification |
|---|---|
| efficace | bien conçu, fonctionne sans exception significative |
| à améliorer | bien conçu, exceptions ponctuelles ; ou conception perfectible |
| défaillant | mal conçu, ou exceptions répétées |
| non testé | aucune preuve d'évaluation |

## Les erreurs fréquentes

- tester le fonctionnement d'un contrôle mal conçu ;
- conclure sur la base d'un seul exemple ;
- ignorer les contrôles automatiques dans le système d'information ;
- ne pas suivre les défaillances jusqu'à leur correction.

## L'effet sur la cotation des risques

Le résultat de l'évaluation doit alimenter la cotation nette du risque couvert : un contrôle défaillant ne peut pas justifier un risque net faible. Lorsque contrôles et risques sont reliés dans le même outil, la cohérence entre les deux devient visible et vérifiable.
""",
    faq=[
        ("Faut-il tester tous les contrôles chaque année ?", "Non : priorisez les contrôles clés, ceux qui couvrent des risques bruts élevés, et testez les autres selon une rotation."),
        ("Un contrôle automatique doit-il être testé ?", "Oui, mais différemment : on vérifie son paramétrage et les contrôles généraux informatiques qui garantissent qu'il n'a pas été modifié."),
    ],
    modules=['controle_interne', 'cartographie', 'audit', 'plans'],
    liens=['tests-de-controle-echantillonnage', 'risque-brut-risque-net-calcul', 'controle-premier-deuxieme-niveau', 'coso-2013-17-principes-controle-interne'],
),
dict(
    slug='tests-de-controle-echantillonnage',
    titre="Tests de contrôle et échantillonnage : quelle taille choisir",
    description="Population, taille d'échantillon selon la fréquence du contrôle, sélection, exceptions : un guide pratique de l'échantillonnage pour tester les contrôles.",
    h1="Tests de contrôle et échantillonnage : choisir la bonne taille d'échantillon",
    chapo="Tester un contrôle, c'est vérifier sur un échantillon qu'il a bien été appliqué. La question revient toujours : combien d'éléments tester ? Voici des repères pratiques et la façon de traiter les exceptions.",
    categorie='audit-interne', cible='tous',
    mots="échantillonnage audit, taille échantillon test de contrôle, tests de conformité audit interne, sélection échantillon audit",
    corps="""
## Le principe

On ne peut pas vérifier toutes les opérations. On en vérifie un échantillon et on en tire une conclusion sur l'ensemble. Pour que la conclusion soit défendable, l'échantillon doit être représentatif et de taille suffisante au regard du risque et de la fréquence du contrôle.

## Des repères selon la fréquence du contrôle

Les praticiens utilisent couramment des tailles d'échantillon de référence, à adapter au niveau de risque et à la méthodologie de chaque fonction d'audit :

| Fréquence du contrôle | Taille indicative de l'échantillon |
|---|---|
| annuel | 1 |
| trimestriel | 2 |
| mensuel | 2 à 5 |
| hebdomadaire | 5 à 15 |
| quotidien | 20 à 40 |
| plusieurs fois par jour | 25 à 60 |

Augmentez la taille lorsque le risque est élevé, que le contrôle est nouveau, ou que des exceptions ont été relevées précédemment.

## Sélectionner l'échantillon

- **aléatoire** : chaque élément a la même chance d'être choisi ; c'est la méthode la plus défendable ;
- **systématique** : un élément tous les n, à partir d'un point de départ aléatoire ;
- **ciblé** : éléments choisis pour leur risque (montants élevés, opérations inhabituelles) ; utile pour détecter, mais la conclusion ne s'étend pas à toute la population.

Documentez toujours la population, la méthode de sélection et les éléments retenus.

## Traiter les exceptions

Une exception est un élément pour lequel le contrôle n'a pas été réalisé ou n'a pas fonctionné correctement.

1. Comprendre la cause : oubli ponctuel, absence du responsable, défaut de conception ?
2. Évaluer la portée : exception isolée ou symptôme d'une défaillance ?
3. Le cas échéant, étendre l'échantillon pour confirmer.
4. Conclure et, si nécessaire, formuler un constat.

## Ce que doit contenir la feuille de travail

| Élément | Exemple |
|---|---|
| contrôle testé | validation des virements de plus de 10 millions par deux signataires |
| population | 312 virements de janvier à juin |
| méthode | sélection aléatoire de 25 virements |
| résultat | 24 conformes, 1 virement signé par un seul signataire |
| analyse | absence du second signataire, procédure de suppléance non appliquée |
| conclusion | contrôle à améliorer |

## L'apport de l'analyse de données

Lorsque les données sont disponibles, l'analyse de toute la population remplace avantageusement l'échantillon : on peut vérifier, par exemple, que tous les virements au-dessus du seuil portent deux validations. L'échantillonnage reste utile pour les preuves qui exigent un examen humain.
""",
    faq=[
        ("Un échantillon de 25 éléments suffit-il toujours ?", "C'est un ordre de grandeur courant pour un contrôle fréquent, mais la taille doit être adaptée au risque et à la méthodologie de votre fonction."),
        ("Que faire si une exception est trouvée ?", "Comprendre sa cause, évaluer si elle est isolée, étendre l'échantillon si nécessaire, puis conclure et formuler un constat si le contrôle est défaillant."),
    ],
    modules=['audit', 'controle_interne', 'analyse'],
    liens=['evaluer-efficacite-des-controles', 'feuille-de-travail-audit-documenter', 'tests-analyse-donnees-audit-interne'],
),
dict(
    slug='controle-premier-deuxieme-niveau',
    titre="Contrôle de 1er et de 2e niveau : qui fait quoi",
    description="Contrôles de premier et deuxième niveau, contrôle périodique : définitions, exemples, articulation et erreurs fréquentes d'organisation.",
    h1="Contrôle de premier et de deuxième niveau : définitions, exemples et articulation",
    chapo="La distinction entre contrôle de premier niveau, de deuxième niveau et contrôle périodique est au cœur des textes bancaires et des bonnes pratiques de contrôle interne. Mal comprise, elle produit des doublons ou des trous dans le dispositif.",
    categorie='controle-interne', cible='tous',
    mots="contrôle premier niveau deuxième niveau, contrôle permanent contrôle périodique, niveaux de contrôle banque, contrôle de second niveau exemples",
    corps="""
## Les trois niveaux

| Niveau | Qui | Quoi | Exemple |
|---|---|---|---|
| 1er niveau | opérationnels et leur hiérarchie | contrôles intégrés aux opérations, au quotidien | le chef d'agence vérifie l'arrêté de caisse chaque soir |
| 2e niveau | fonction de contrôle permanent, indépendante des opérations | vérification que le 1er niveau fonctionne, contrôles transversaux | le contrôle permanent teste chaque mois un échantillon d'arrêtés de caisse |
| contrôle périodique (3e niveau) | audit interne, inspection | évaluation périodique de l'ensemble du dispositif | mission d'audit sur la gestion des espèces dans le réseau |

## Le premier niveau

Il comprend l'autocontrôle (chacun vérifie son travail), le contrôle mutuel (double validation, séparation des tâches) et le contrôle hiérarchique (le responsable valide). Il doit être documenté : une signature, un visa, une trace dans le système.

## Le deuxième niveau

Il est exercé par des personnes indépendantes des opérations contrôlées. Ses missions :

- tester par échantillonnage la réalisation et la qualité des contrôles de premier niveau ;
- réaliser des contrôles transversaux (rapprochements, analyses de données) ;
- suivre les anomalies jusqu'à leur correction ;
- rendre compte à la direction.

## Le contrôle périodique

L'audit interne évalue, par des missions planifiées, l'efficacité de l'ensemble du dispositif, y compris du deuxième niveau. Il ne doit pas se substituer au contrôle permanent.

## Les erreurs d'organisation fréquentes

- **un deuxième niveau qui refait le premier** au lieu de le tester : il s'épuise et le premier niveau se déresponsabilise ;
- **un deuxième niveau rattaché aux opérations** qu'il contrôle : son indépendance est compromise ;
- **un premier niveau non documenté** : le deuxième niveau ne peut rien tester ;
- **des anomalies relevées mais non suivies** ;
- **un audit interne absorbé par du contrôle permanent**, faute de deuxième niveau.

## Organiser concrètement

1. Établir le référentiel des contrôles de premier niveau par processus, avec preuve attendue.
2. Définir le plan de contrôle de deuxième niveau : quels contrôles tester, à quelle fréquence, avec quel échantillon.
3. Documenter les résultats et les anomalies.
4. Suivre les actions correctives.
5. Produire un tableau de bord par entité et par processus.

## L'apport d'un outil commun

Lorsque les deux niveaux travaillent dans le même outil, le deuxième niveau voit directement ce que le premier a réalisé, sélectionne ses échantillons et documente ses tests au même endroit. L'audit interne, lui, dispose d'une base fiable pour orienter ses missions.
""",
    faq=[
        ("Le deuxième niveau peut-il être rattaché à la direction des risques ?", "Oui, c'est une organisation courante ; l'essentiel est son indépendance vis-à-vis des opérations contrôlées."),
        ("Une petite structure peut-elle se passer de deuxième niveau ?", "Elle peut le confier à une personne indépendante des opérations, éventuellement à temps partiel, ou à un prestataire externe."),
    ],
    modules=['controle_interne', 'audit', 'plans', 'pilotage', 'multi'],
    liens=['trois-lignes-modele-iia', 'circulaire-03-2017-cb-c-controle-interne-banques-umoa', 'evaluer-efficacite-des-controles', 'logiciel-controle-interne-banque-umoa'],
),
dict(
    slug='trois-lignes-modele-iia',
    titre="Le modèle des trois lignes de l'IIA : comprendre et appliquer",
    description="Gouvernance, direction, première, deuxième et troisième lignes : le modèle des trois lignes de l'IIA (2020) et comment l'appliquer.",
    h1="Le modèle des trois lignes de l'IIA : comprendre les rôles et les appliquer",
    chapo="En 2020, l'IIA a remplacé le modèle des « trois lignes de maîtrise » par le modèle des trois lignes. Moins rigide, il insiste sur la collaboration et sur la création de valeur, tout en préservant l'indépendance de l'audit interne.",
    categorie='audit-interne', cible='tous',
    mots="modèle des trois lignes IIA, trois lignes de défense, rôles gouvernance risques audit, première deuxième troisième ligne",
    corps="""
## Les rôles du modèle

| Acteur | Rôle |
|---|---|
| organe de gouvernance | rend compte aux parties prenantes, fixe l'orientation, supervise |
| direction : rôles de 1re ligne | fournit les produits et services, gère les risques au quotidien |
| direction : rôles de 2e ligne | expertise, soutien, suivi et remise en question en matière de risques (gestion des risques, conformité, contrôle interne, sécurité) |
| audit interne : rôle de 3e ligne | assurance et conseil indépendants et objectifs |
| prestataires d'assurance externes | assurance complémentaire (commissaires aux comptes, régulateurs) |

## Les six principes

1. La gouvernance requiert des structures et processus appropriés.
2. L'organe de gouvernance assure la responsabilité, l'intégrité et la supervision.
3. La direction et les rôles de première et deuxième lignes atteignent les objectifs en gérant les risques.
4. L'audit interne fournit une assurance et des conseils indépendants.
5. L'indépendance de l'audit interne est essentielle à son objectivité.
6. Tous les rôles collaborent pour créer et protéger la valeur.

## Ce qui a changé par rapport à l'ancien modèle

- le vocabulaire de « défense » a disparu au profit de la création de valeur ;
- la première et la deuxième ligne relèvent toutes deux de la direction et peuvent se recouper ;
- la collaboration et l'alignement entre les rôles sont mis en avant ;
- l'organe de gouvernance est explicitement placé au sommet.

## Appliquer le modèle : un exemple

**Risque** : fraude au virement par usurpation d'identité d'un fournisseur.

- **1re ligne** : la comptabilité fournisseurs vérifie par contre-appel tout changement de coordonnées bancaires ;
- **2e ligne** : le contrôle interne teste chaque trimestre un échantillon de changements, la sécurité informatique sensibilise aux tentatives d'hameçonnage ;
- **3e ligne** : l'audit interne évalue tous les deux ans le dispositif de sécurité des paiements ;
- **organe de gouvernance** : le comité d'audit suit les incidents de fraude et les recommandations.

## Les écueils dans la pratique

- des rôles de deuxième ligne flous, qui se chevauchent (risques, conformité, contrôle interne, qualité, sécurité) ;
- une première ligne qui considère que la maîtrise des risques est l'affaire des fonctions de contrôle ;
- un audit interne qui assure des tâches de deuxième ligne, au détriment de son indépendance.

## Rendre le modèle visible

Une matrice qui indique, pour chaque risque majeur, qui gère, qui surveille et qui donne l'assurance, révèle les doublons et les zones non couvertes. Lorsque risques, contrôles et missions d'audit sont reliés dans un même outil, cette matrice se construit naturellement et l'organe de gouvernance dispose d'une vision d'ensemble de l'assurance.
""",
    faq=[
        ("La deuxième ligne doit-elle être indépendante de la première ?", "Le modèle de 2020 reconnaît qu'elles relèvent toutes deux de la direction ; la deuxième ligne doit toutefois disposer d'une objectivité suffisante pour remettre en question la première."),
        ("L'audit interne peut-il conseiller la direction ?", "Oui : le modèle prévoit un rôle d'assurance et de conseil, à condition de préserver l'indépendance et l'objectivité."),
    ],
    modules=['controle_interne', 'audit', 'cartographie', 'pilotage'],
    liens=['controle-premier-deuxieme-niveau', 'audit-interne-3-lignes-defense', 'coso-2013-17-principes-controle-interne'],
),
dict(
    slug='plan-audit-fonde-sur-les-risques',
    titre="Plan d'audit fondé sur les risques : la méthode complète",
    description="Univers d'audit, critères de priorisation, cycle pluriannuel, validation par le comité : construire un plan d'audit fondé sur les risques.",
    h1="Construire un plan d'audit interne fondé sur les risques",
    chapo="Les normes professionnelles demandent un plan d'audit fondé sur les risques. Dans la pratique, beaucoup de plans reconduisent les missions de l'année précédente. Voici une méthode pour un plan défendable devant le comité d'audit.",
    categorie='audit-interne', cible='tous',
    mots="plan d'audit fondé sur les risques, planification audit interne, plan d'audit annuel, priorisation missions audit",
    corps="""
## Les étapes

### 1. Constituer l'univers d'audit

La liste de tout ce qui peut être audité : entités (filiales, directions, agences), processus, projets, systèmes d'information, thèmes transversaux (conformité, fraude, cybersécurité). Il doit être exhaustif et à jour.

### 2. Évaluer chaque élément

Avec des critères explicites et pondérés :

| Critère | Source |
|---|---|
| niveau de risque résiduel | cartographie des risques |
| poids financier ou stratégique | budget, chiffre d'affaires, enjeux |
| date du dernier audit et sa notation | historique des missions |
| incidents et pertes récents | base d'incidents |
| changements significatifs | réorganisation, nouveau système, nouvelle activité |
| demandes de la direction ou du comité | entretiens |
| recommandations en retard | suivi des recommandations |

### 3. Prioriser

Un score par élément, puis un cycle : les éléments à risque élevé tous les ans ou tous les deux ans, les autres tous les trois à cinq ans.

### 4. Confronter aux ressources

Estimer la charge de chaque mission en jours, la comparer aux jours disponibles (après congés, formation, missions non planifiées). Si les ressources ne suffisent pas, le dire au comité d'audit : c'est une information de gouvernance, pas un aveu d'échec.

### 5. Faire valider

Le plan est présenté au comité d'audit (ou à l'organe de gouvernance), avec la méthode, les éléments non couverts et les risques associés.

### 6. Ajuster en cours d'année

Le plan est révisé si le profil de risque change : incident majeur, acquisition, nouvelle réglementation. Les ajustements sont présentés au comité.

## Un exemple de grille de scoring

| Élément | Risque (×3) | Poids (×2) | Ancienneté (×2) | Incidents (×1) | Score |
|---|---|---|---|---|---|
| achats du siège | 4 | 4 | 3 | 2 | 28 |
| agence de Bouaké | 3 | 2 | 5 | 4 | 27 |
| paie | 3 | 3 | 2 | 1 | 20 |

## Garder une réserve

Prévoyez 10 à 20 % du temps pour les missions non planifiées : enquêtes, demandes de la direction, suivi des recommandations.

## Les erreurs fréquentes

- un univers d'audit incomplet, qui laisse des zones jamais auditées ;
- des critères appliqués sans trace : impossible d'expliquer pourquoi telle entité n'est pas auditée ;
- un plan surchargé, jamais réalisé ;
- aucune articulation avec la cartographie des risques de l'organisation.

## Relier plan et cartographie

Lorsque l'univers d'audit, la cartographie des risques, l'historique des missions et les incidents sont dans le même outil, le scoring se met à jour automatiquement et le plan se justifie de lui-même devant le comité d'audit.
""",
    faq=[
        ("Faut-il un plan pluriannuel ?", "C'est recommandé : un plan sur trois ans montre comment l'univers d'audit sera couvert, et le plan annuel en est la déclinaison."),
        ("Le comité d'audit doit-il approuver le plan ?", "Oui, selon les normes professionnelles et la plupart des chartes d'audit, le plan est approuvé par l'organe de gouvernance ou son comité d'audit."),
    ],
    modules=['audit', 'cartographie', 'incidents', 'recommandations', 'pilotage'],
    liens=['univers-audit-construire', 'normes-iia-2024-afrique-francophone', 'audit-interne-frequence-planification-2026', 'logiciel-audit-interne'],
),
]
