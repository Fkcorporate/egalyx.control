"""Guides — lot 23 : logiciels de cartographie des risques, variantes de recherche (10 articles).

Ne décrire que des fonctions qui existent dans Egalyx (centre d'aide, catégorie « risques »).
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-cartographie-des-risques-gratuit',
        theme='logiciels',
        titre='Logiciel de cartographie des risques gratuit : quelles options ?',
        h1='Cartographie des risques gratuite : modèles, outils libres et leurs limites',
        description='Faire sa cartographie des risques gratuitement : modèle Excel, outils libres, versions d’essai ; ce qu’ils permettent, leurs limites et quand passer à un logiciel.',
        intro='Beaucoup d’organisations cherchent d’abord une solution gratuite pour leur cartographie des risques, et c’est souvent raisonnable pour démarrer. Voici les options réelles, ce qu’elles permettent, et les signes qui indiquent qu’il est temps de passer à un outil dédié.',
        sections=[
            ('Les options gratuites', """| Option | Intérêt | Limite |
| Modèle Excel | Rapide, connu de tous | Versions multiples, pas d’historique ni de droits |
| Outils libres (open source) | Pas de licence | Installation, maintenance et sécurité à votre charge |
| Tableurs en ligne partagés | Collaboration | Confidentialité, contrôle des modifications |
| Démonstration d’un éditeur | Voir un outil complet | Durée limitée |"""),
            ('Démarrer avec un modèle', """Pour une première cartographie, notre [modèle de cartographie des risques](/guides/modele-cartographie-des-risques-excel) donne une structure propre : description du risque, cotation brute et nette, contrôles, appétence, plan d’action, et un onglet d’échelles. Bien construit, il s’importera plus tard dans un logiciel."""),
            ('Les signes qu’il faut passer à un logiciel', """- plusieurs entités ou directions à consolider ;
- plus de 40 à 50 risques ;
- besoin de faire valider les évaluations ;
- lien attendu avec incidents, KRI, contrôles et audits ;
- reporting au comité qui prend des jours ;
- exigence d’historique par le régulateur ou l’auditeur."""),
            ('Le vrai coût du « gratuit »', """Le temps passé à consolider, vérifier les versions et refaire les tableaux est un coût réel. Comparez-le au prix d’un abonnement : voir [prix d’un logiciel de gestion des risques](/guides/prix-logiciel-gestion-des-risques). Egalyx importe directement votre fichier Excel existant ([import de cartographie](/guides/importer-cartographie-excel-logiciel)), ce qui protège le travail déjà fait."""),
        ],
        faq=[
            ('Existe-t-il un logiciel de cartographie des risques gratuit ?', 'Il existe des modèles et des outils libres ; ils conviennent pour démarrer mais demandent du temps de maintenance et offrent peu de traçabilité.'),
            ('Excel suffit-il pour une cartographie ?', 'Pour une petite structure et une première cartographie, oui ; au-delà de plusieurs entités ou d’un suivi régulier, un logiciel devient plus efficace.'),
            ('Pourra-t-on reprendre le fichier Excel plus tard ?', 'Oui, Egalyx importe une cartographie Excel ou CSV existante après aperçu des colonnes reconnues.'),
        ],
        retenir='Démarrez gratuitement avec un modèle bien structuré, puis passez à un logiciel quand la consolidation, la validation et le reporting coûtent plus cher que l’abonnement.',
        liens=['modele-cartographie-des-risques-excel', 'cartographie-des-risques-excel-ou-logiciel', 'logiciel-cartographie-des-risques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='cartographie-des-risques-excel-ou-logiciel',
        theme='logiciels',
        titre='Cartographie des risques : Excel ou logiciel ?',
        h1='Cartographie des risques sur Excel ou dans un logiciel : le comparatif honnête',
        description='Comparatif Excel ou logiciel pour la cartographie des risques : coût, collaboration, historique, consolidation, validation, reporting, sécurité.',
        intro='Excel a construit la majorité des cartographies des risques existantes. La question n’est donc pas de savoir s’il fonctionne, mais jusqu’où. Voici un comparatif point par point pour décider en connaissance de cause.',
        sections=[
            ('Le comparatif', """| Critère | Excel | Logiciel dédié |
| Coût d’entrée | Nul | Abonnement ou licence |
| Prise en main | Immédiate | Courte formation |
| Travail à plusieurs | Versions concurrentes | Une seule base, droits par personne |
| Historique des cotations | Manuel | Automatique |
| Validation des évaluations | Par courriel | Circuit intégré |
| Lien incidents, KRI, contrôles | Liens fragiles | Natif |
| Consolidation multi-entités | Laborieuse | Automatique |
| Reporting au comité | À refaire à chaque fois | Généré |
| Traçabilité | Faible | Journal des actions |"""),
            ('Quand Excel suffit', """Une seule entité, une trentaine de risques, une mise à jour annuelle, un risk manager qui tient le fichier seul : Excel reste un choix rationnel, avec un [modèle bien structuré](/guides/modele-cartographie-des-risques-excel)."""),
            ('Quand le logiciel s’impose', """Dès que plusieurs personnes évaluent, que les cotations doivent être validées, que la direction demande des tendances ou que le régulateur exige un historique. Dans Egalyx, l’évaluation se fait en trois phases (pré-évaluation, validation, confirmation), la matrice et le tableau d’analyse se calculent seuls, et le rapport au comité est généré."""),
            ('Passer de l’un à l’autre', """La transition ne doit pas faire perdre le travail fait : un import de l’Excel existant, avec aperçu des colonnes reconnues et des anomalies, permet de repartir de votre cartographie. Voir [importer une cartographie Excel](/guides/importer-cartographie-excel-logiciel) et [remplacer Excel](/guides/remplacer-excel-controle-interne)."""),
        ],
        faq=[
            ('Excel est-il accepté par les auditeurs et régulateurs ?', 'Oui s’il est fiable et maîtrisé ; mais l’absence d’historique et de traçabilité est un point faible fréquent.'),
            ('Combien de temps pour passer d’Excel à un logiciel ?', 'Avec un import automatique, la cartographie existante peut être reprise en quelques heures ; la mise en route complète prend quelques semaines.'),
            ('Peut-on continuer à exporter vers Excel ?', 'Oui, les listes de risques s’exportent en Excel depuis Egalyx.'),
        ],
        retenir='Excel convient à une cartographie simple tenue par une personne ; dès qu’il faut collaborer, valider, consolider et tracer, un logiciel fait gagner un temps considérable.',
        liens=['remplacer-excel-controle-interne', 'importer-cartographie-excel-logiciel', 'logiciel-cartographie-des-risques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-matrice-des-risques',
        theme='logiciels',
        titre='Logiciel de matrice des risques (heatmap)',
        h1='Logiciel de matrice des risques : générer une heatmap fiable et lisible',
        description='Logiciel de matrice des risques : matrice impact × probabilité, niveaux brut et net, vues criticité et priorisation, couleurs, export et comparaison.',
        intro='La matrice des risques est l’image que retient la direction. Dessinée à la main, elle est vite fausse ou obsolète. Générée par un logiciel à partir des évaluations, elle est toujours à jour et cohérente avec les chiffres.',
        sections=[
            ('Ce que doit offrir l’outil', """- placement automatique selon impact et probabilité ;
- distinction **brut / net** ;
- couleurs alignées sur des seuils paramétrables ;
- plusieurs vues (classique, par criticité, par priorité) ;
- accès au détail d’un risque depuis la matrice ;
- comparaison entre deux périodes."""),
            ('Avec Egalyx', """La matrice 5×5 de chaque cartographie place chaque risque avec sa référence, son score **net** et, entre parenthèses, son score **brut** ; la couleur reflète le niveau net. Trois vues sont proposées : **classique**, **criticité** et **priorisation**. Les niveaux par défaut sont Faible (1-4), Moyen (5-10), Élevé (11-16) et Critique (17-25), paramétrables. Un tableau de bord classe les risques en actions prioritaires, surveillance renforcée, surveillance courante et actions limitées."""),
            ('Lire la matrice', """| Lecture | Signification |
| Point rouge avec un score net faible | Risque grave bien maîtrisé |
| Point qui ne bouge pas entre brut et net | Contrôles peu efficaces |
| Concentration dans une colonne | Une catégorie d’impact dominante |"""),
            ('Comparer dans le temps', """La **comparaison des matrices** met côte à côte deux cartographies ou deux périodes pour voir les risques qui montent ou baissent. Voir [matrice de criticité](/guides/matrice-de-criticite-heatmap)."""),
        ],
        faq=[
            ('Peut-on changer les seuils de couleur ?', 'Oui, les seuils de niveau et les échelles sont paramétrables dans Egalyx.'),
            ('La matrice montre-t-elle le risque brut ou net ?', 'Les deux : chaque point affiche le score net et le score brut, la couleur suit le net.'),
            ('Peut-on exporter la matrice ?', 'Oui, la cartographie s’exporte en PDF et la liste des risques en Excel.'),
        ],
        retenir='Une matrice générée par le logiciel est toujours à jour, montre brut et net, propose plusieurs vues et se compare d’une période à l’autre.',
        liens=['matrice-de-criticite-heatmap', 'logiciel-cartographie-des-risques', 'echelle-probabilite-impact-cotation'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-registre-des-risques',
        theme='logiciels',
        titre='Logiciel de registre des risques',
        h1='Tenir un registre des risques dans un logiciel : structure et bénéfices',
        description='Logiciel de registre des risques : fiche risque complète, champs personnalisés, catégories, propriétaires, dispositifs, historique, archives et recherche.',
        intro='Le registre des risques est la base de données de la gestion des risques : chaque risque, sa description, son propriétaire, ses cotations, ses contrôles et ses actions. Un logiciel en fait un référentiel vivant plutôt qu’un tableau figé.',
        sections=[
            ('La fiche risque idéale', """| Rubrique | Contenu |
| Identification | Référence, intitulé, description, catégorie, processus |
| Responsabilité | Propriétaire, direction, entité |
| Évaluation | Impact, probabilité, maîtrise, scores brut et net |
| Maîtrise | Dispositifs reliés, efficacité |
| Suivi | KRI, incidents, plans d’action |
| Historique | Évaluations successives |"""),
            ('Avec Egalyx', """La fiche risque se **paramètre** : champs personnalisés, listes déroulantes, fiches adaptées à votre méthode. Une liste de **30 catégories** (dont Informatique et Cybersécurité) est fournie. Chaque risque se relie à ses **dispositifs de maîtrise**, **KRI**, **incidents** et **plans d’action**. Les risques se clôturent ou s’**archivent** plutôt que de se supprimer, pour garder l’historique. Une **recherche avancée** et un tableau de bord des risques permettent de retrouver n’importe quel risque."""),
            ('Démarrer vite', """- importez votre registre Excel existant ;
- ou piochez dans la **bibliothèque de 84 risques types** répartis en 8 secteurs ;
- adaptez l’intitulé et la description à votre contexte, puis évaluez."""),
            ('Aller plus loin', """Voir le [modèle de registre des risques](/guides/registre-des-risques-modele) et la [méthode de cartographie](/guides/cartographie-des-risques-methode)."""),
        ],
        faq=[
            ('Quelle différence entre registre et cartographie des risques ?', 'Le registre est la liste détaillée des risques ; la cartographie en est la représentation hiérarchisée, souvent sous forme de matrice.'),
            ('Peut-on ajouter nos propres champs ?', 'Oui, la fiche risque d’Egalyx accepte des champs personnalisés et des listes déroulantes.'),
            ('Que devient un risque qui n’existe plus ?', 'Il est archivé, avec son historique, plutôt que supprimé.'),
        ],
        retenir='Un registre des risques logiciel relie chaque risque à ses contrôles, KRI, incidents et actions, garde l’historique et s’adapte à votre méthode.',
        liens=['registre-des-risques-modele', 'logiciel-cartographie-des-risques', 'logiciel-dispositifs-de-maitrise-dmr'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-cartographie-risques-operationnels',
        theme='logiciels',
        titre='Logiciel de cartographie des risques opérationnels',
        h1='Cartographier les risques opérationnels avec un logiciel',
        description='Logiciel de cartographie des risques opérationnels : par processus, catégories, incidents et pertes, dispositifs de maîtrise, KRI et reporting.',
        intro='Les risques opérationnels — erreurs, fraudes, défaillances de systèmes, événements externes — se gèrent processus par processus. Leur cartographie gagne à être reliée aux incidents réellement survenus, ce qu’un tableur fait mal.',
        sections=[
            ('Une approche par processus', """Chaque processus (achats, paie, crédit, trésorerie…) est décrit, ses risques identifiés et rattachés à ses étapes. La [carte des processus](/guides/logiciel-cartographie-des-processus) sert de colonne vertébrale."""),
            ('Le lien avec les incidents', """| Élément | Rôle |
| Base d’incidents | Montre les risques qui se réalisent |
| Pertes | Chiffrent l’impact réel |
| Analyse des causes | Ajuste la cotation |
| Dispositif défaillant | Révèle un contrôle à renforcer |"""),
            ('Avec Egalyx', """Les risques se rattachent aux processus et aux logigrammes ; les **incidents** se déclarent avec escalade et délais, et un incident rattaché à un dispositif fait automatiquement baisser son efficacité selon sa gravité. Les **tableaux de bord des incidents** analysent causes et processus touchés. Les **KRI** suivent l’exposition entre deux campagnes. Voir [risque opérationnel et catégories](/guides/risque-operationnel-categories-bale)."""),
            ('Pour les banques et microfinances', """La catégorisation bâloise des pertes est souvent attendue ; elle se retrouve dans les catégories de risques et d’incidents. Voir [logiciel GRC pour banques et microfinance](/guides/logiciel-grc-banque-microfinance)."""),
        ],
        faq=[
            ('Comment identifier les risques opérationnels ?', 'Processus par processus, en ateliers avec les opérationnels, en s’appuyant sur les incidents passés et une bibliothèque de risques.'),
            ('Pourquoi relier incidents et cartographie ?', 'Pour vérifier que les cotations reflètent la réalité et repérer les contrôles défaillants.'),
            ('Le logiciel gère-t-il les pertes ?', 'La base d’incidents enregistre les incidents et leurs impacts, analysés dans des tableaux de bord.'),
        ],
        retenir='Cartographiez les risques opérationnels par processus et reliez-les aux incidents et pertes pour que les cotations suivent la réalité.',
        liens=['risque-operationnel-categories-bale', 'logiciel-gestion-des-incidents', 'logiciel-gestion-risque-operationnel'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-cartographie-risques-pme',
        theme='logiciels',
        titre='Logiciel de cartographie des risques pour PME',
        h1='Cartographie des risques en PME : un logiciel simple pour démarrer vite',
        description='Logiciel de cartographie des risques adapté aux PME : démarrage rapide, bibliothèque de risques, peu de paramétrage, coût maîtrisé, accompagnement.',
        intro='Une PME n’a ni risk manager à plein temps ni budget pour un projet de six mois. Elle a besoin d’une cartographie utile en quelques semaines, tenue par le dirigeant ou le responsable financier. Le bon logiciel doit s’adapter à cette réalité.',
        sections=[
            ('Les besoins d’une PME', """- démarrer sans consultant ;
- une liste de risques types pour ne rien oublier ;
- peu de paramétrage ;
- un tableau de bord lisible par le dirigeant ;
- un coût proportionné ;
- un support en français."""),
            ('Avec Egalyx', """- **Bibliothèque de 84 risques types** par secteur, importés en quelques clics.
- **Import** de votre fichier Excel si vous en avez un.
- **Évaluation guidée** : impact, probabilité, maîtrise sur 5, scores calculés.
- **Matrice et tableau d’analyse** automatiques.
- **Assistant** intégré qui répond aux questions sur l’outil.
- **Paiement en ligne**, y compris Mobile Money en Afrique francophone, selon les moyens activés."""),
            ('Une démarche en 4 semaines', """| Semaine | Étape |
| 1 | Choisir 20 à 30 risques dans la bibliothèque |
| 2 | Évaluer avec les responsables |
| 3 | Relier les contrôles existants, définir 5 KRI |
| 4 | Plans d’action sur les risques élevés, premier point en comité |"""),
            ('Aller plus loin', """Voir [contrôle interne en PME](/guides/controle-interne-pme) et [gestion des risques en PME](/guides/logiciel-gestion-risques-pme)."""),
        ],
        faq=[
            ('Une PME a-t-elle besoin d’une cartographie des risques ?', 'Oui, à son échelle : elle aide à prioriser, à rassurer banques et partenaires, et à éviter les risques majeurs.'),
            ('Combien de risques pour une PME ?', 'Souvent 20 à 40 suffisent.'),
            ('Faut-il un consultant ?', 'Pas nécessairement : une bibliothèque de risques et un outil guidé permettent de démarrer seul.'),
        ],
        retenir='Une PME doit pouvoir démarrer seule, à partir d’une bibliothèque de risques, avec un outil guidé, un tableau de bord lisible et un coût proportionné.',
        liens=['controle-interne-pme', 'logiciel-gestion-risques-pme', 'logiciel-cartographie-des-risques-gratuit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-cartographie-risques-groupe-multi-entites',
        theme='logiciels',
        titre='Cartographie des risques d’un groupe multi-entités',
        h1='Logiciel de cartographie des risques pour un groupe : pays, pôles, filiales, directions',
        description='Cartographie des risques multi-entités : structure pays, pôles, filiales, directions ; échelles communes, consolidation, droits par entité, vue groupe.',
        intro='Un groupe présent dans plusieurs pays ou métiers doit à la fois laisser chaque filiale gérer ses risques et donner à la direction une vue consolidée. Sans outil commun, chaque entité invente ses échelles et la consolidation devient impossible.',
        sections=[
            ('Les conditions d’une consolidation', """1. Des **échelles communes** de probabilité et d’impact.
2. Une **taxonomie** commune des risques.
3. Une **structure** de l’organisation partagée.
4. Des **droits** qui laissent chaque entité gérer son périmètre.
5. Une **vue groupe** pour la direction."""),
            ('Avec Egalyx', """La structure de l’organisation décrit **pays, pôles, filiales, directions et services** ; l’organigramme la représente en arbre. Chaque direction peut avoir sa cartographie, avec des **échelles et seuils communs** paramétrés une fois. Le **tableau de bord stratégique** consolide l’évolution des risques sur 12 mois, les risques hors appétence et les priorités, avec des filtres par **pays, pôle, direction**. Les permissions limitent chacun à son périmètre."""),
            ('Les pièges', """| Piège | Parade |
| Échelles différentes par pays | Paramétrage unique, imposé |
| Doublons de risques entre entités | Bibliothèque commune |
| Consolidation par moyenne | Regarder aussi les risques critiques isolés |
| Filiales qui ne mettent pas à jour | Campagnes d’évaluation avec échéance |"""),
            ('Aller plus loin', """Voir [contrôle interne dans un groupe](/guides/controle-interne-groupe-filiales) et [logiciel GRC pour groupe et filiales](/guides/logiciel-grc-groupe-filiales)."""),
        ],
        faq=[
            ('Chaque filiale voit-elle les risques des autres ?', 'Non si les permissions sont réglées par périmètre ; la direction du groupe dispose de la vue consolidée.'),
            ('Peut-on filtrer par pays ?', 'Oui, le tableau de bord stratégique filtre par pays, pôle et direction.'),
            ('Comment harmoniser les cotations ?', 'Par des échelles communes décrites par écrit et paramétrées une seule fois.'),
        ],
        retenir='Pour un groupe, imposez échelles et taxonomie communes, décrivez pays, pôles et filiales dans l’outil, et consolidez dans un tableau de bord filtrable.',
        liens=['controle-interne-groupe-filiales', 'logiciel-grc-groupe-filiales', 'logiciel-cartographie-des-risques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='importer-cartographie-excel-logiciel',
        theme='logiciels',
        titre='Importer sa cartographie Excel dans un logiciel',
        h1='Importer une cartographie des risques Excel dans un logiciel sans tout ressaisir',
        description='Importer une cartographie des risques Excel ou CSV dans un logiciel : préparation du fichier, reconnaissance des colonnes, échelles, doublons, aperçu avant import.',
        intro='La crainte la plus fréquente avant d’adopter un logiciel : devoir tout ressaisir. Un bon import reprend votre fichier tel qu’il est, reconnaît les colonnes, convertit les échelles et montre ce qui sera créé avant d’enregistrer quoi que ce soit.',
        sections=[
            ('Préparer le fichier', """- une ligne par risque, une ligne d’en-tête ;
- des colonnes nommées clairement (Risque, Description, Processus, Impact, Probabilité, Contrôle…) ;
- des cotations homogènes ;
- les cellules fusionnées défusionnées."""),
            ('Avec Egalyx', """1. Menu **Importer une cartographie** : déposez le fichier .xlsx ou .csv.
2. **Aperçu** : colonnes reconnues, cotations converties sur 1 à 5, anomalies et doublons signalés.
3. Corrigez une colonne mal reconnue, puis « Actualiser l’aperçu ».
4. Choisissez la cartographie (existante ou nouvelle) et **Importer**.
5. Complétez les dispositifs créés (type, fréquence, responsable) et lancez l’évaluation.

Échelles acceptées : 1 à 5, 1 à 10 (ramenée sur 5) ou en mots (faible, moyen, élevé…)."""),
            ('Après l’import', """| Étape | Pourquoi |
| Relire les intitulés | Formuler des événements, pas des constats |
| Rattacher aux directions | Responsabilités claires |
| Lancer une campagne d’évaluation | Valider les cotations reprises |
| Relier incidents et KRI | Faire vivre la cartographie |"""),
            ('Aller plus loin', """Voir [Excel ou logiciel](/guides/cartographie-des-risques-excel-ou-logiciel) et la [campagne d’évaluation](/guides/logiciel-campagne-evaluation-des-risques)."""),
        ],
        faq=[
            ('Faut-il respecter un modèle d’import ?', 'Non : le fichier est repris tel quel, les colonnes sont reconnues par leur titre et corrigeables.'),
            ('Mes cotations sur 10 sont-elles acceptées ?', 'Oui, elles sont ramenées sur 5.'),
            ('Peut-on annuler un import ?', 'Rien n’est enregistré avant la validation de l’aperçu ; vérifiez-le soigneusement.'),
        ],
        retenir='Un bon import reprend votre Excel tel quel, reconnaît colonnes et échelles, signale doublons et anomalies et ne crée rien avant votre validation.',
        liens=['cartographie-des-risques-excel-ou-logiciel', 'modele-cartographie-des-risques-excel', 'migrer-vers-logiciel-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-campagne-evaluation-des-risques',
        theme='logiciels',
        titre='Campagne d’évaluation des risques : l’organiser dans un logiciel',
        h1='Organiser une campagne d’évaluation des risques avec un logiciel',
        description='Campagne d’évaluation des risques dans un logiciel : période, évaluateurs, valideurs, évaluation en trois phases, suivi de l’avancement, clôture et rapport.',
        intro='Mettre à jour la cartographie, c’est faire réévaluer des dizaines de risques par des dizaines de personnes, dans un délai donné, avec une validation. Par courriel et tableur, c’est des semaines de relances. Une campagne dans un logiciel le rend pilotable.',
        sections=[
            ('Les étapes d’une campagne', """1. Ouvrir la campagne : période, cartographies concernées.
2. Désigner évaluateurs et valideurs.
3. Évaluer : impact, probabilité, maîtrise, commentaire.
4. Valider ou corriger.
5. Suivre l’avancement et relancer.
6. Clôturer et produire le rapport."""),
            ('Avec Egalyx', """Chaque cartographie affiche sa **campagne d’évaluation** active : dates, avancement (« 10/11 risques évalués »), boutons **Évaluer tous**, **Rapport PDF** et **Clôturer**. L’évaluation suit trois phases : **pré-évaluation**, **validation**, **confirmation**. Un **valideur des opérateurs** peut être désigné par cartographie ; vous choisissez aussi qui a le droit de clôturer une campagne. Les réévaluations demandées après un audit sont traitées dans le même esprit."""),
            ('Bonnes pratiques', """| Pratique | Effet |
| Délai court (3 à 6 semaines) | Évite l’essoufflement |
| Commentaire obligatoire en cas de changement | Justifie la cotation |
| Revue des écarts par le risk manager | Cohérence entre entités |
| Comparaison avec la campagne précédente | Tendances visibles |"""),
            ('Aller plus loin', """Voir la [méthode de cartographie](/guides/cartographie-des-risques-methode) et la [réévaluation des risques](/guides/logiciel-reevaluation-des-risques)."""),
        ],
        faq=[
            ('Qui doit valider les évaluations ?', 'Une personne différente de l’évaluateur : validateur désigné, risk manager ou responsable hiérarchique.'),
            ('Peut-on suivre l’avancement ?', 'Oui, la campagne affiche le nombre et le pourcentage de risques évalués et sa période.'),
            ('Que produit la clôture ?', 'Les cotations confirmées deviennent officielles et un rapport PDF de campagne est disponible.'),
        ],
        retenir='Une campagne bien organisée fixe une période, désigne évaluateurs et valideurs, suit l’avancement et se clôture par un rapport, sans relances par courriel.',
        liens=['cartographie-des-risques-methode', 'logiciel-reevaluation-des-risques', 'logiciel-cartographie-des-risques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-cartographie-risques-corruption',
        theme='logiciels',
        titre='Logiciel de cartographie des risques de corruption',
        h1='Cartographie des risques de corruption : quel logiciel, quelle méthode ?',
        description='Logiciel pour la cartographie des risques de corruption (loi Sapin 2 et équivalents) : processus, scénarios, tiers, contrôles comptables, plans d’action, preuves.',
        intro='Les lois anticorruption, comme la loi Sapin 2 en France, exigent une cartographie des risques de corruption formalisée, mise à jour et documentée. Un logiciel facilite la démonstration attendue par l’autorité de contrôle : méthode, preuves, actions.',
        sections=[
            ('Ce que la cartographie doit contenir', """- les **processus** exposés (achats, ventes, ressources humaines, mécénat…) ;
- des **scénarios** de corruption concrets par processus ;
- la cotation brute et nette ;
- les mesures de maîtrise (évaluation des tiers, contrôles comptables, formation) ;
- les plans d’action et leur suivi."""),
            ('Avec Egalyx', """- une **cartographie dédiée** avec catégories et fiches risque paramétrables ;
- les **tiers** évalués avec un niveau de vigilance, et le **criblage** des listes de sanctions ;
- l’**évaluation des fournisseurs** ;
- le **dispositif d’alerte** confidentiel ;
- les **formations conformité** en ligne avec preuve de suivi exportable ;
- les **plans d’action** reliés aux risques, et l’historique des évaluations."""),
            ('Les preuves à conserver', """| Preuve | Source dans l’outil |
| Méthode et échelles | Paramétrage des évaluations |
| Évaluations datées | Historique des campagnes |
| Mesures de maîtrise | Dispositifs reliés aux risques |
| Formation | Suivi des formations exporté en Excel |
| Traitement des alertes | Dossiers du dispositif d’alerte |"""),
            ('Aller plus loin', """Voir [cartographie des risques de corruption Sapin 2](/guides/cartographie-risques-corruption-sapin-2) et [due diligence des tiers](/guides/due-diligence-anticorruption-tiers)."""),
        ],
        faq=[
            ('La cartographie anticorruption doit-elle être séparée ?', 'Elle peut être une cartographie dédiée, avec les mêmes échelles que la cartographie générale.'),
            ('Le logiciel suffit-il à être conforme ?', 'Non : il structure et prouve la démarche, mais les mesures doivent être réellement appliquées.'),
            ('Peut-on suivre la formation anticorruption ?', 'Oui, les campagnes de formation montrent qui a validé et s’exportent comme preuve.'),
        ],
        retenir='Cartographiez les scénarios de corruption par processus, reliez-les aux mesures (tiers, contrôles, formation, alerte) et gardez les preuves datées dans un même outil.',
        liens=['cartographie-risques-corruption-sapin-2', 'due-diligence-anticorruption-tiers', 'logiciel-gestion-conformite'],
        page_produit=_DEMO,
    ),
]
