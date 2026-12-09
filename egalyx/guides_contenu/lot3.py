"""Guides — lot 3 : gestion des risques (10 articles)."""

ARTICLES = [
    dict(
        slug='appetence-au-risque-definition',
        theme='gestion-des-risques',
        titre='Appétence au risque : définition et exemples',
        h1='Appétence au risque : la définir, la chiffrer et la piloter',
        description='Définition de l’appétence au risque, différence avec la tolérance et la capacité, exemples de déclaration et d’indicateurs, rôle du conseil.',
        intro='L’appétence au risque répond à une question simple en apparence : quel niveau de risque l’organisation est-elle prête à accepter pour atteindre ses objectifs ? Sans réponse claire, chaque responsable fixe ses propres limites, et la direction découvre les écarts trop tard.',
        sections=[
            ('Trois notions à distinguer', """- **Capacité de risque** : le niveau maximal de pertes que l’organisation peut absorber sans mettre en danger sa survie (fonds propres, liquidité).
- **Appétence** : le niveau de risque que l’organisation **choisit** d’accepter pour réaliser sa stratégie, en dessous de la capacité.
- **Tolérance** (ou limites) : la traduction opérationnelle de l’appétence, avec des seuils mesurables par risque ou par activité."""),
            ('Écrire une déclaration d’appétence', """La déclaration mêle des éléments qualitatifs et quantitatifs. Exemples :

- « Nous n’acceptons aucun risque de non-conformité délibérée avec la réglementation anti-blanchiment. »
- « Le coût du risque de crédit ne doit pas dépasser 2 % de l’encours moyen. »
- « Les pertes opérationnelles annuelles doivent rester sous 1 % du produit net. »
- « Aucune interruption des services critiques de plus de 4 heures. »

Les chiffres sont des exemples : chaque organisation fixe les siens selon sa stratégie et sa capacité."""),
            ('Décliner en limites et indicateurs', """| Domaine | Appétence | Indicateur | Seuil d’alerte | Limite |
| Crédit | Modérée | Taux de créances en souffrance | 4 % | 6 % |
| Conformité | Nulle | Dossiers clients incomplets | 2 % | 5 % |
| Opérationnel | Faible | Pertes du trimestre | 60 % du budget | 100 % du budget |
| Continuité | Faible | Durée d’indisponibilité | 2 h | 4 h |

Chaque indicateur devient un KRI suivi régulièrement, avec une [présentation claire au comité](/guides/tableau-de-bord-risques-comite)."""),
            ('Qui fait quoi', """Le **conseil d’administration** approuve l’appétence ; la **direction générale** la propose et la fait appliquer ; la **fonction risques** mesure et alerte ; l’**audit interne** vérifie que le dispositif fonctionne. Revoyez la déclaration au moins une fois par an, et après tout changement de stratégie. Le [COSO ERM](/guides/coso-2013-17-principes) place l’appétence au cœur du lien entre stratégie et risques."""),
        ],
        faq=[
            ('Quelle différence entre appétence et tolérance au risque ?', 'L’appétence est le niveau global de risque accepté pour atteindre les objectifs ; la tolérance la traduit en seuils mesurables par risque ou activité.'),
            ('Qui approuve l’appétence au risque ?', 'Le conseil d’administration, sur proposition de la direction générale.'),
            ('Comment suivre l’appétence au risque ?', 'Par des indicateurs de risque assortis de seuils d’alerte et de limites, présentés régulièrement à la direction et au conseil.'),
        ],
        retenir='Capacité, appétence, limites : déclarez ce que vous acceptez, traduisez-le en indicateurs chiffrés avec seuils, et faites-le approuver par le conseil.',
        liens=['echelle-probabilite-impact-cotation', 'tableau-de-bord-risques-comite', 'risque-inherent-risque-residuel'],
        page_produit=('KRI et seuils dans Egalyx', '/indicateurs-risques-kri'),
    ),
    dict(
        slug='risque-inherent-risque-residuel',
        theme='gestion-des-risques',
        titre='Risque inhérent et risque résiduel : la différence',
        h1='Risque inhérent, risque résiduel : comprendre et calculer',
        description='Différence entre risque inhérent (brut) et risque résiduel (net), comment évaluer l’efficacité des contrôles, et décider de traiter ou d’accepter.',
        intro='Une cartographie des risques sérieuse évalue chaque risque deux fois : avant et après les contrôles. Le risque inhérent mesure l’exposition brute, le risque résiduel ce qui reste une fois les dispositifs de maîtrise pris en compte. L’écart entre les deux montre ce que valent vos contrôles.',
        sections=[
            ('Les définitions', """- **Risque inhérent (ou brut)** : le niveau de risque en l’absence de tout contrôle, compte tenu de la nature de l’activité.
- **Risque résiduel (ou net)** : le niveau de risque qui subsiste une fois les contrôles existants appliqués.
- **Risque cible** : le niveau que l’on veut atteindre, compatible avec l’[appétence au risque](/guides/appetence-au-risque-definition)."""),
            ('Évaluer le risque inhérent', """On cote la probabilité et l’impact **comme si** aucun contrôle n’existait. L’exercice est utile parce qu’il montre la dépendance de l’organisation à ses contrôles : un risque inhérent très élevé avec un résiduel faible signifie que tout repose sur des contrôles qui doivent être testés en priorité. Voir l’[échelle de cotation](/guides/echelle-probabilite-impact-cotation)."""),
            ('Passer au résiduel', """Deux méthodes sont courantes :

1. **Recotation directe** : on réévalue probabilité et impact en tenant compte des contrôles.
2. **Coefficient de maîtrise** : on applique au risque inhérent un abattement selon la qualité des contrôles.

| Qualité des contrôles | Abattement indicatif |
| Inexistants ou inefficaces | 0 % |
| Partiels | 25 % |
| Satisfaisants | 50 % |
| Forts, testés et efficaces | 75 % |

Les pourcentages sont des exemples à définir dans votre méthodologie. L’important : ne compter que les contrôles **testés** ou au moins documentés, pas ceux qu’on suppose."""),
            ('Décider : traiter, accepter, transférer, éviter', """Si le résiduel dépasse le niveau cible :

- **réduire** : renforcer ou ajouter des contrôles, plan d’action ;
- **transférer** : assurance, sous-traitance avec garanties ;
- **éviter** : renoncer à l’activité ;
- **accepter** : décision formelle d’un responsable habilité, documentée.

Les décisions sont suivies dans le [registre des risques](/guides/registre-des-risques-modele)."""),
        ],
        faq=[
            ('Quelle est la différence entre risque brut et risque net ?', 'Le risque brut (inhérent) est évalué sans tenir compte des contrôles ; le risque net (résiduel) est ce qui subsiste après application des contrôles existants.'),
            ('Pourquoi évaluer le risque inhérent ?', 'Pour mesurer la dépendance aux contrôles et savoir lesquels tester en priorité.'),
            ('Que faire si le risque résiduel est trop élevé ?', 'Le réduire par de nouveaux contrôles, le transférer, éviter l’activité, ou l’accepter formellement si c’est un choix assumé.'),
        ],
        retenir='Évaluez chaque risque avant et après contrôles ; ne comptez que les contrôles réellement efficaces, et traitez tout résiduel supérieur au niveau cible.',
        liens=['echelle-probabilite-impact-cotation', 'registre-des-risques-modele', 'tester-efficacite-controle-cle'],
        page_produit=('Cartographie des risques dans Egalyx', '/logiciel-cartographie-des-risques'),
    ),
    dict(
        slug='echelle-probabilite-impact-cotation',
        theme='gestion-des-risques',
        titre='Échelle de probabilité et d’impact : exemples',
        h1='Construire une échelle de cotation probabilité × impact',
        description='Exemples d’échelles de probabilité et d’impact sur 4 ou 5 niveaux, critères financiers et non financiers, matrice de criticité et pièges à éviter.',
        intro='Coter un risque « élevé » n’a de sens que si tout le monde entend la même chose. Les échelles de probabilité et d’impact rendent les évaluations comparables d’une direction à l’autre et d’une année à l’autre. Voici comment les construire.',
        sections=[
            ('L’échelle de probabilité', """| Niveau | Libellé | Repère |
| 1 | Rare | Moins d’une fois tous les 10 ans |
| 2 | Peu probable | Une fois tous les 3 à 10 ans |
| 3 | Possible | Une fois tous les 1 à 3 ans |
| 4 | Probable | Une ou plusieurs fois par an |
| 5 | Quasi certain | Plusieurs fois par trimestre |

Donnez des repères de **fréquence** : « possible » sans repère est interprété différemment par chacun."""),
            ('L’échelle d’impact, sur plusieurs axes', """Un risque peut frapper les finances, la conformité, l’image, les personnes ou l’activité. On retient le niveau de l’axe le plus touché.

| Niveau | Financier (exemple) | Réglementaire | Image | Activité |
| 1 | Moins de 1 M | Remarque orale | Aucune visibilité | Gêne de quelques heures |
| 2 | 1 à 10 M | Observation écrite | Plainte isolée | Interruption d’un jour |
| 3 | 10 à 100 M | Injonction | Presse locale | Interruption de quelques jours |
| 4 | 100 M à 1 Md | Sanction financière | Presse nationale | Interruption d’une semaine |
| 5 | Plus de 1 Md | Retrait d’agrément | Crise durable | Arrêt prolongé |

Calibrez les montants sur votre taille (par exemple en pourcentage du résultat ou des fonds propres)."""),
            ('La matrice de criticité', """La criticité combine les deux : le plus souvent **probabilité × impact**, de 1 à 25. On définit des zones :

- 1 à 4 : faible — surveillance ;
- 5 à 9 : modéré — contrôles à maintenir ;
- 10 à 16 : élevé — plan d’action ;
- 20 à 25 : critique — action immédiate, information de la direction.

Certaines organisations donnent plus de poids à l’impact qu’à la probabilité : un risque rare mais catastrophique mérite l’attention."""),
            ('Les pièges', """- Trop de niveaux : au-delà de cinq, les évaluateurs hésitent et tout converge vers le milieu.
- Le niveau 3 « refuge » : une échelle paire (4 niveaux) oblige à trancher.
- Des montants fixés une fois pour toutes, jamais revus avec la croissance.
- Coter seul : faites coter en atelier, avec les opérationnels, puis confrontez aux [incidents réels](/guides/base-incidents-pertes-operationnelles)."""),
        ],
        faq=[
            ('Combien de niveaux pour une échelle de risques ?', 'Quatre ou cinq niveaux sont la norme ; quatre évitent le niveau médian refuge, cinq offrent plus de finesse.'),
            ('Comment calculer la criticité d’un risque ?', 'Le plus souvent en multipliant la note de probabilité par la note d’impact, puis en positionnant le résultat dans des zones de criticité.'),
            ('Faut-il un seul axe d’impact ?', 'Non : on évalue l’impact financier, réglementaire, d’image, humain et sur l’activité, et l’on retient le plus élevé.'),
        ],
        retenir='Des repères de fréquence pour la probabilité, plusieurs axes chiffrés pour l’impact, quatre ou cinq niveaux, et des zones de criticité qui déclenchent une action précise.',
        liens=['risque-inherent-risque-residuel', 'registre-des-risques-modele', 'appetence-au-risque-definition'],
        page_produit=('Matrice des risques dans Egalyx', '/logiciel-cartographie-des-risques'),
    ),
    dict(
        slug='registre-des-risques-modele',
        theme='gestion-des-risques',
        titre='Registre des risques : colonnes et modèle',
        h1='Registre des risques : les colonnes indispensables et comment le tenir à jour',
        description='Les colonnes d’un registre des risques (risk register), exemples de libellés, propriétaires, contrôles, cotations, plans d’action et fréquence de mise à jour.',
        intro='Le registre des risques est la base de données de la gestion des risques : chaque ligne décrit un risque, son évaluation, ses contrôles et les actions prévues. Un registre bien tenu alimente la cartographie, le plan d’audit et le reporting au comité.',
        sections=[
            ('Les colonnes indispensables', """| Colonne | Contenu |
| Référence | Code unique et stable |
| Intitulé | Événement redouté, formulé clairement |
| Cause(s) et conséquence(s) | Ce qui provoque le risque, ce qu’il entraîne |
| Catégorie | Opérationnel, financier, conformité, stratégique… |
| Processus et propriétaire | Le processus concerné, la personne responsable |
| Risque inhérent | Probabilité, impact, criticité |
| Contrôles existants | Avec leur référence et leur efficacité |
| Risque résiduel | Probabilité, impact, criticité |
| Décision | Réduire, accepter, transférer, éviter |
| Plan d’action | Action, responsable, échéance |
| Indicateur (KRI) | S’il existe, avec ses seuils |
| Dernière revue | Date et auteur |"""),
            ('Bien formuler un risque', """Un risque est un **événement incertain** qui affecterait les objectifs. Évitez les intitulés trop vagues (« risque informatique ») et les constats déguisés (« absence de procédure »). Une formulation efficace :

> Exemple : « Paiement d’un fournisseur fictif (événement) en raison de l’absence de contrôle des créations de fournisseurs (cause), entraînant une perte financière et une fraude non détectée (conséquence). »

Le [nœud papillon](/guides/analyse-noeud-papillon-bowtie) aide à structurer causes et conséquences."""),
            ('Un propriétaire par risque', """Chaque risque a **un** propriétaire, de niveau suffisant pour décider des actions : en général le responsable du processus. Le gestionnaire des risques anime et consolide, il ne « possède » pas les risques des autres."""),
            ('Le tenir à jour', """- Revue complète au moins une fois par an, en atelier avec les propriétaires.
- Mise à jour au fil de l’eau en cas d’incident majeur, de nouveau produit, de réorganisation.
- Rapprochement avec la [base des incidents](/guides/base-incidents-pertes-operationnelles) : un incident sur un risque coté « rare » doit faire revoir la cotation.
- Historique conservé : on doit pouvoir montrer l’évolution d’un risque dans le temps."""),
        ],
        faq=[
            ('Quelle différence entre registre et cartographie des risques ?', 'Le registre est la liste détaillée des risques et de leurs caractéristiques ; la cartographie en est la représentation graphique, souvent sous forme de matrice.'),
            ('Qui est propriétaire d’un risque ?', 'Le responsable du processus concerné, qui a l’autorité pour décider et financer les actions de maîtrise.'),
            ('À quelle fréquence mettre à jour le registre des risques ?', 'Une revue complète annuelle au minimum, et une mise à jour à chaque événement important : incident majeur, nouvelle activité, réorganisation.'),
        ],
        retenir='Une ligne par risque, un propriétaire, une cotation avant et après contrôles, une décision et une action suivie : c’est ce qui fait d’un registre un outil de pilotage.',
        liens=['risque-inherent-risque-residuel', 'analyse-noeud-papillon-bowtie', 'base-incidents-pertes-operationnelles'],
        page_produit=('Registre et cartographie dans Egalyx', '/logiciel-cartographie-des-risques'),
    ),
    dict(
        slug='analyse-noeud-papillon-bowtie',
        theme='gestion-des-risques',
        titre='Analyse nœud papillon (bowtie) : méthode et exemple',
        h1='L’analyse en nœud papillon (bowtie) : méthode et exemple',
        description='Méthode du nœud papillon : événement redouté, causes, conséquences, barrières de prévention et de protection, avec un exemple appliqué.',
        intro='Le nœud papillon représente un risque sur une seule page : à gauche les causes qui peuvent provoquer l’événement, au centre l’événement redouté, à droite ses conséquences. Les barrières placées de chaque côté montrent comment le risque est maîtrisé et où il manque des contrôles.',
        sections=[
            ('La structure', """1. **L’événement redouté**, au centre : le moment où l’on perd le contrôle (par exemple « paiement frauduleux émis »).
2. **Les causes**, à gauche : ce qui peut mener à l’événement.
3. **Les conséquences**, à droite : ce qui arrive ensuite.
4. **Les barrières de prévention**, entre causes et événement : elles empêchent l’événement — ce sont les [contrôles préventifs](/guides/controle-preventif-detectif-correctif).
5. **Les barrières de protection**, entre événement et conséquences : elles limitent les dégâts (détection, réaction, assurance)."""),
            ('Un exemple : le faux ordre de virement', """| Causes | Barrières de prévention |
| Courriel usurpant un dirigeant | Contre-appel au numéro connu, formation |
| Changement de RIB frauduleux | Validation à deux personnes des changements de RIB |
| Urgence et pression | Procédure qui interdit l’exception « urgente » |

| Conséquences | Barrières de protection |
| Perte financière | Rappel de fonds dans les heures qui suivent |
| Atteinte à l’image | Plan de communication |
| Sanction réglementaire | Déclaration aux autorités dans les délais |

Ce schéma montre en un coup d’œil que la défense repose sur deux contrôles humains : il faut les tester."""),
            ('Les facteurs de dégradation', """Chaque barrière peut elle-même faillir : remplaçant non formé, contre-appel fait au numéro indiqué dans le courriel frauduleux. On ajoute ces **facteurs de dégradation** et les mesures qui les traitent. C’est souvent là que l’analyse apporte le plus."""),
            ('Quand l’utiliser', """Le nœud papillon prend du temps : réservez-le aux **risques majeurs** du [registre](/guides/registre-des-risques-modele), aux risques complexes à plusieurs causes, ou après un incident grave. Il se construit en atelier avec les personnes qui connaissent le terrain, et il sert ensuite de support de formation."""),
        ],
        faq=[
            ('Qu’est-ce qu’une analyse bowtie ?', 'Une représentation d’un risque en forme de nœud papillon : causes à gauche, événement redouté au centre, conséquences à droite, avec les barrières de prévention et de protection.'),
            ('Quelle différence entre barrière de prévention et de protection ?', 'La prévention empêche l’événement de se produire ; la protection limite ses conséquences une fois qu’il s’est produit.'),
            ('Pour quels risques utiliser le nœud papillon ?', 'Pour les risques majeurs ou complexes, et après un incident grave pour comprendre ce qui a manqué.'),
        ],
        retenir='Le nœud papillon met sur une page causes, événement, conséquences et barrières : idéal pour les risques majeurs et pour voir où il manque un contrôle.',
        liens=['registre-des-risques-modele', 'controle-preventif-detectif-correctif', 'triangle-de-la-fraude-cressey'],
        page_produit=('Analyse des risques dans Egalyx', '/logiciel-gestion-des-risques'),
    ),
    dict(
        slug='risque-operationnel-categories-bale',
        theme='gestion-des-risques',
        titre='Risque opérationnel : les 7 catégories de Bâle',
        h1='Risque opérationnel : les sept catégories d’événements de Bâle',
        description='Les sept catégories de risque opérationnel du Comité de Bâle, avec exemples, et comment les utiliser pour classer incidents et risques au-delà des banques.',
        intro='Le Comité de Bâle définit le risque opérationnel comme le risque de pertes résultant de processus internes, de personnes et de systèmes inadéquats ou défaillants, ou d’événements extérieurs. Sa classification en sept catégories est devenue une référence, bien au-delà des banques.',
        sections=[
            ('Les sept catégories', """| Catégorie | Exemples |
| 1. Fraude interne | Détournement par un salarié, opérations non autorisées |
| 2. Fraude externe | Faux ordres de virement, vol, piratage |
| 3. Pratiques en matière d’emploi et sécurité au travail | Accidents du travail, discrimination, litiges sociaux |
| 4. Clients, produits et pratiques commerciales | Défaut de conseil, vente abusive, manquement réglementaire |
| 5. Dommages aux actifs corporels | Incendie, inondation, catastrophe naturelle |
| 6. Interruption de l’activité et dysfonctionnement des systèmes | Panne informatique, coupure de réseau |
| 7. Exécution, livraison et gestion des processus | Erreur de saisie, délai non respecté, erreur de documentation |"""),
            ('Pourquoi une classification commune', """Classer de la même manière les **risques** (dans le [registre](/guides/registre-des-risques-modele)) et les **incidents** (dans la [base des pertes](/guides/base-incidents-pertes-operationnelles)) permet de comparer l’exposition estimée et les pertes réelles. Une catégorie avec beaucoup d’incidents mais des risques cotés faibles signale une cartographie à revoir."""),
            ('Utile hors du secteur bancaire', """Une entreprise industrielle, une compagnie d’assurance ou une administration peuvent reprendre ces catégories telles quelles. Elles couvrent l’essentiel des risques opérationnels et facilitent le dialogue avec les banques, assureurs et auditeurs, habitués à ce vocabulaire."""),
            ('Les limites', """- Certaines pertes relèvent de plusieurs catégories : fixez une règle (la cause première).
- Les risques cyber se répartissent entre fraude externe et interruption des systèmes ; beaucoup d’organisations ajoutent une sous-catégorie dédiée.
- Le risque de réputation et le risque stratégique ne sont pas couverts par la définition de Bâle : traitez-les à part."""),
        ],
        faq=[
            ('Quelles sont les 7 catégories de risque opérationnel ?', 'Fraude interne ; fraude externe ; pratiques en matière d’emploi et sécurité au travail ; clients, produits et pratiques commerciales ; dommages aux actifs corporels ; interruption d’activité et dysfonctionnement des systèmes ; exécution, livraison et gestion des processus.'),
            ('Le risque de réputation fait-il partie du risque opérationnel ?', 'Non, la définition de Bâle l’exclut ; il est généralement suivi séparément, même s’il découle souvent d’incidents opérationnels.'),
            ('Ces catégories sont-elles réservées aux banques ?', 'Non : toute organisation peut les utiliser pour classer ses risques et incidents de manière homogène.'),
        ],
        retenir='Classez risques et incidents dans les sept catégories de Bâle : vous pourrez comparer exposition estimée et pertes réelles, et parler le langage des auditeurs.',
        liens=['base-incidents-pertes-operationnelles', 'registre-des-risques-modele', 'triangle-de-la-fraude-cressey'],
        page_produit=('Incidents et risques dans Egalyx', '/logiciel-gestion-des-risques'),
    ),
    dict(
        slug='base-incidents-pertes-operationnelles',
        theme='gestion-des-risques',
        titre='Base d’incidents et de pertes : la mettre en place',
        h1='Mettre en place une base d’incidents et de pertes opérationnelles',
        description='Collecter les incidents et pertes opérationnelles : champs à saisir, seuil de déclaration, quasi-incidents, analyse des causes et lien avec la cartographie.',
        intro='Les incidents sont la meilleure source d’information sur les risques réels. Une base d’incidents bien alimentée montre où l’organisation perd de l’argent, quels contrôles ont failli et si la cartographie correspond à la réalité. Encore faut-il que les incidents soient déclarés.',
        sections=[
            ('Que déclarer ?', """- Les **incidents avec perte** : montant perdu, même partiellement récupéré.
- Les **incidents sans perte** : défaillance sans conséquence financière, mais révélatrice.
- Les **quasi-incidents** : l’événement a été évité de justesse. Ce sont souvent les plus instructifs.

Fixez un **seuil** de déclaration (par exemple tout incident au-dessus d’un montant, et tout incident de conformité ou de fraude quel que soit le montant)."""),
            ('Les champs à saisir', """| Champ | Pourquoi |
| Date de survenance et de détection | Mesurer le délai de détection |
| Description factuelle | Comprendre ce qui s’est passé |
| Catégorie (Bâle) | Comparer avec la cartographie |
| Montant brut, récupérations, perte nette | Chiffrer l’impact réel |
| Cause | Processus, personne, système, externe |
| Contrôle défaillant | Relier au dispositif |
| Risque associé | Mettre à jour la cotation |
| Actions correctives | Éviter la récidive |

Voir les [sept catégories de Bâle](/guides/risque-operationnel-categories-bale)."""),
            ('Faire déclarer', """La sous-déclaration est le problème n° 1. Pour la limiter :

- un formulaire simple, accessible à tous, en quelques minutes ;
- un principe clair : on déclare pour apprendre, pas pour sanctionner (sauf faute intentionnelle) ;
- des rapprochements avec la comptabilité (comptes de pertes, litiges, remboursements clients) pour retrouver les incidents non déclarés ;
- un retour aux déclarants sur les actions menées."""),
            ('Exploiter la base', """- Analyse des causes sur les incidents significatifs, par exemple avec un [nœud papillon](/guides/analyse-noeud-papillon-bowtie).
- Comparaison avec la [cotation des risques](/guides/echelle-probabilite-impact-cotation) : un risque coté « rare » qui produit trois incidents par an doit être revu.
- Indicateurs : nombre d’incidents, pertes nettes par catégorie, délai de détection.
- Présentation au comité des incidents majeurs et des tendances."""),
        ],
        faq=[
            ('Pourquoi déclarer les quasi-incidents ?', 'Parce qu’ils révèlent des failles avant qu’une perte se produise ; ce sont des signaux d’alerte précieux.'),
            ('Quels champs saisir pour un incident opérationnel ?', 'Dates de survenance et de détection, description, catégorie, montants brut et net, cause, contrôle défaillant, risque associé et actions correctives.'),
            ('Comment lutter contre la sous-déclaration ?', 'Avec un formulaire simple, une culture qui ne sanctionne pas la déclaration de bonne foi, et des rapprochements avec la comptabilité.'),
        ],
        retenir='Déclarez pertes, incidents sans perte et quasi-incidents, reliez-les aux risques et aux contrôles défaillants, et servez-vous-en pour corriger la cartographie.',
        liens=['risque-operationnel-categories-bale', 'registre-des-risques-modele', 'echelle-probabilite-impact-cotation'],
        page_produit=('Gestion des incidents dans Egalyx', '/logiciel-gestion-des-risques'),
    ),
    dict(
        slug='plan-continuite-activite-bia',
        theme='gestion-des-risques',
        titre='Plan de continuité d’activité : faire le BIA',
        h1='Plan de continuité d’activité : réaliser le bilan d’impact (BIA)',
        description='Réaliser le bilan d’impact sur l’activité (BIA) : activités critiques, durée maximale d’interruption (DMIA), perte de données admissible (PDMA), ressources et tests.',
        intro='Un plan de continuité d’activité (PCA) prépare l’organisation à continuer de fonctionner après un sinistre : panne informatique majeure, incendie, cyberattaque, indisponibilité d’un site. Tout part du bilan d’impact sur l’activité, ou BIA, qui dit quoi reprendre en premier et en combien de temps.',
        sections=[
            ('Le BIA en quatre questions', """Pour chaque activité :

1. Quel est l’impact d’un arrêt, dans le temps (après 4 heures, 1 jour, 1 semaine) ?
2. Combien de temps peut-on l’interrompre au maximum ? C’est la **DMIA** (durée maximale d’interruption admissible), en anglais RTO.
3. Quelle perte de données est acceptable ? C’est la **PDMA** (perte de données maximale admissible), en anglais RPO.
4. De quelles ressources a-t-elle besoin : personnes, systèmes, locaux, fournisseurs ?"""),
            ('Exemple de tableau de BIA', """| Activité | Impact après 1 jour | DMIA | PDMA | Ressources critiques |
| Paiements clients | Élevé (pénalités, image) | 4 h | 15 min | Système central, réseau, 3 opérateurs |
| Paie | Moyen (si proche de l’échéance) | 3 jours | 1 jour | Logiciel de paie, gestionnaire |
| Archivage | Faible | 2 semaines | 1 semaine | Local d’archives |

Les DMIA et PDMA sont validées par la direction : elles engagent des coûts (sauvegardes, site de secours)."""),
            ('Du BIA au plan', """Le BIA alimente les **stratégies de continuité** : site de repli, télétravail, procédures dégradées sur papier, contrats de secours avec les fournisseurs, sauvegardes adaptées à la PDMA. Le plan décrit ensuite qui déclenche, qui fait quoi, dans quel ordre, avec les annuaires de crise. La norme ISO 22301 fournit un cadre de référence."""),
            ('Tester, sinon le plan ne vaut rien', """- Exercices sur table avec la cellule de crise.
- Tests techniques de **restauration** des sauvegardes et de bascule informatique.
- Exercice grandeur nature au moins une fois par an pour les activités critiques.

Chaque test donne lieu à un compte rendu et à des actions. La restauration des sauvegardes fait aussi partie des [contrôles informatiques généraux](/guides/itgc-controles-generaux-informatiques)."""),
        ],
        faq=[
            ('Qu’est-ce que le BIA ?', 'Le bilan d’impact sur l’activité : l’analyse qui identifie les activités critiques, l’impact de leur arrêt dans le temps, les durées d’interruption et pertes de données acceptables, et les ressources nécessaires.'),
            ('Que signifient DMIA et PDMA ?', 'DMIA : durée maximale d’interruption admissible (RTO). PDMA : perte de données maximale admissible (RPO).'),
            ('À quelle fréquence tester un PCA ?', 'Au moins une fois par an pour les activités critiques, avec des tests de restauration des sauvegardes plus fréquents.'),
        ],
        retenir='Le BIA fixe, activité par activité, la durée d’arrêt et la perte de données acceptables ; le plan en découle, et seuls les tests réguliers prouvent qu’il fonctionne.',
        liens=['itgc-controles-generaux-informatiques', 'risque-operationnel-categories-bale', 'evaluation-risque-fournisseur-tiers'],
        page_produit=('Plans de continuité dans Egalyx', '/logiciel-gestion-des-risques'),
    ),
    dict(
        slug='evaluation-risque-fournisseur-tiers',
        theme='gestion-des-risques',
        titre='Évaluer le risque fournisseur et tiers : méthode',
        h1='Évaluer le risque d’un fournisseur ou d’un tiers : méthode pratique',
        description='Méthode d’évaluation des fournisseurs et tiers : classement par criticité, questionnaire, vérifications, clauses contractuelles et suivi dans le temps.',
        intro='Sous-traitants, fournisseurs informatiques, agents, partenaires : une part croissante des risques vient de l’extérieur. Fraude, défaillance, fuite de données, corruption — le tiers peut exposer l’organisation autant que ses propres équipes. L’évaluation des tiers permet de proportionner les vérifications.',
        sections=[
            ('Classer les tiers par criticité', """On ne vérifie pas un fournisseur de fournitures de bureau comme un hébergeur de données clients. Classez d’abord :

| Critère | Question |
| Dépendance | Peut-on le remplacer rapidement ? |
| Données | A-t-il accès à des données personnelles ou sensibles ? |
| Montant | Quel volume d’achats annuel ? |
| Conformité | Interagit-il avec des agents publics pour votre compte ? |
| Pays | Opère-t-il dans un pays à risque élevé ? |

Trois niveaux suffisent souvent : critique, important, standard."""),
            ('Les vérifications selon le niveau', """- **Standard** : identité légale, coordonnées bancaires contrôlées, absence des [listes de sanctions](/guides/gel-des-avoirs-listes-sanctions).
- **Important** : en plus, santé financière, références, questionnaire de conformité, [bénéficiaire effectif](/guides/beneficiaire-effectif-identification).
- **Critique** : en plus, audit sur place ou attestations (certifications, rapports d’audit), plan de continuité, clauses de sécurité des données, recherche d’informations négatives (presse, contentieux)."""),
            ('Les clauses contractuelles', """Le contrat est un outil de maîtrise : droit d’audit, obligations de confidentialité et de protection des données, engagements anticorruption, niveaux de service et pénalités, notification des incidents, réversibilité et sortie. Pour les prestations critiques, prévoyez une solution de repli dans le [plan de continuité](/guides/plan-continuite-activite-bia)."""),
            ('Le suivi dans le temps', """L’évaluation n’est pas faite une fois pour toutes. Réévaluez les tiers critiques chaque année, les autres tous les deux ou trois ans, et immédiatement en cas d’alerte : incident, changement d’actionnaire, article de presse. Surveillez aussi les signaux internes : un fournisseur créé récemment qui reçoit beaucoup de paiements mérite un contrôle — voir les [tests d’analyse de données](/guides/analyse-de-donnees-audit-tests)."""),
        ],
        faq=[
            ('Comment classer les fournisseurs par niveau de risque ?', 'Selon la dépendance, l’accès aux données, le montant des achats, les interactions avec des agents publics et le pays ; trois niveaux suffisent souvent.'),
            ('Quelles clauses prévoir avec un fournisseur critique ?', 'Droit d’audit, confidentialité et protection des données, anticorruption, niveaux de service, notification des incidents, réversibilité.'),
            ('À quelle fréquence réévaluer les tiers ?', 'Chaque année pour les tiers critiques, tous les deux ou trois ans pour les autres, et immédiatement en cas d’alerte.'),
        ],
        retenir='Classez les tiers par criticité, proportionnez les vérifications, sécurisez le contrat et réévaluez régulièrement, surtout en cas d’alerte.',
        liens=['beneficiaire-effectif-identification', 'gel-des-avoirs-listes-sanctions', 'cartographie-risques-corruption-sapin-2'],
        page_produit=('Tiers et KYC dans Egalyx', '/conformite-ohada-logiciel'),
    ),
    dict(
        slug='triangle-de-la-fraude-cressey',
        theme='gestion-des-risques',
        titre='Triangle de la fraude (Cressey) : l’utiliser',
        h1='Le triangle de la fraude : comprendre pour mieux prévenir',
        description='Le triangle de la fraude de Cressey — pression, opportunité, rationalisation — et comment l’utiliser pour évaluer et réduire le risque de fraude.',
        intro='Pourquoi un collaborateur honnête depuis vingt ans finit-il par détourner de l’argent ? Le criminologue Donald Cressey a proposé une explication devenue classique : la fraude apparaît quand trois conditions se réunissent. Les connaître aide à concentrer la prévention là où elle agit.',
        sections=[
            ('Les trois côtés', """1. **La pression (ou motivation)** : un besoin financier, des objectifs inatteignables, une dette, un mode de vie au-dessus de ses moyens.
2. **L’opportunité** : une faille de contrôle qui permet d’agir sans être vu — cumul de fonctions, absence de revue, confiance aveugle.
3. **La rationalisation** : la justification que se donne la personne (« je rembourserai », « on me doit bien ça », « tout le monde le fait »)."""),
            ('Le levier principal : l’opportunité', """L’organisation agit peu sur les pressions personnelles et sur la rationalisation, mais elle **contrôle l’opportunité**. C’est là que portent les contrôles :

- [séparation des tâches](/guides/separation-des-taches-matrice) ;
- revue des opérations sensibles par un tiers ;
- congés obligatoires et rotation sur les postes sensibles — beaucoup de fraudes se découvrent quand l’auteur est absent ;
- [analyse de données](/guides/analyse-de-donnees-audit-tests) : doublons, fournisseurs sans commande, écritures le week-end."""),
            ('Agir aussi sur la pression et la rationalisation', """- Objectifs commerciaux réalistes, pour ne pas pousser à la falsification.
- Dispositif d’aide sociale ou d’avances encadré.
- Un code de conduite expliqué, et l’exemple donné par la direction : la tolérance aux « petits arrangements » nourrit la rationalisation.
- Un [dispositif d’alerte](/guides/dispositif-d-alerte-lanceur) accessible et protecteur."""),
            ('Évaluer le risque de fraude', """Le [COSO](/guides/coso-2013-17-principes) demande d’évaluer spécifiquement le risque de fraude (principe 8). Pour chaque processus sensible, posez trois questions : qui pourrait être sous pression ? comment pourrait-il agir sans être vu ? qu’est-ce qui l’en empêche aujourd’hui ? Les réponses enrichissent le [registre des risques](/guides/registre-des-risques-modele)."""),
        ],
        faq=[
            ('Quels sont les trois éléments du triangle de la fraude ?', 'La pression (ou motivation), l’opportunité et la rationalisation.'),
            ('Sur quel élément l’entreprise peut-elle le plus agir ?', 'Sur l’opportunité, en fermant les failles de contrôle : séparation des tâches, revues indépendantes, congés obligatoires, analyse de données.'),
            ('Pourquoi imposer des congés sur les postes sensibles ?', 'Parce que de nombreuses fraudes exigent une présence continue pour être masquées ; l’absence de l’auteur permet souvent de les découvrir.'),
        ],
        retenir='Pression, opportunité, rationalisation : fermez d’abord les opportunités par les contrôles, et réduisez pressions et justifications par la culture et l’exemple.',
        liens=['separation-des-taches-matrice', 'analyse-de-donnees-audit-tests', 'dispositif-d-alerte-lanceur'],
        page_produit=('Lutte contre la fraude dans Egalyx', '/logiciel-gestion-des-risques'),
    ),
]
