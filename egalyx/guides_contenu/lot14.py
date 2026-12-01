"""Guides — lot 14 : gestion des risques (10 articles)."""

_GR = ('Logiciel de gestion des risques', '/guides/logiciel-gestion-des-risques')

ARTICLES = [
    dict(
        slug='coso-erm-2017',
        theme='gestion-des-risques',
        titre='COSO ERM 2017 : les 5 composantes et 20 principes',
        h1='COSO ERM 2017 : intégrer la gestion des risques à la stratégie et à la performance',
        description='Le référentiel COSO ERM 2017 expliqué simplement : 5 composantes, 20 principes, lien avec la stratégie, différences avec COSO 2013 et ISO 31000.',
        intro='Publié en 2017 sous le titre « Enterprise Risk Management — Integrating with Strategy and Performance », le COSO ERM est le référentiel de gestion des risques d’entreprise le plus cité avec ISO 31000. Sa force : relier les risques à la stratégie et à la performance, plutôt que d’en faire un exercice à part.',
        sections=[
            ('Les cinq composantes', """| Composante | Idée clé |
| Gouvernance et culture | Supervision par le conseil, culture et valeurs, compétences |
| Stratégie et définition des objectifs | Appétence au risque, analyse du contexte, choix stratégiques |
| Performance | Identifier, évaluer, hiérarchiser et traiter les risques, vue de portefeuille |
| Revue et révision | Tirer les leçons des changements et améliorer le dispositif |
| Information, communication et reporting | Exploiter l’information, communiquer, rendre compte |

Ces composantes se déclinent en **20 principes**, par exemple : définir l’[appétence au risque](/guides/appetence-au-risque-definition), évaluer la sévérité des risques, développer une vue de portefeuille, mettre en œuvre les réponses aux risques."""),
            ('Ce qui change par rapport à une approche classique', """- le risque est pris en compte **dès le choix de la stratégie**, pas seulement après ;
- l’appétence au risque devient un outil de décision ;
- la sévérité d’un risque s’apprécie au regard de la **performance** visée ;
- la culture du risque est une composante à part entière."""),
            ('COSO ERM et COSO 2013', """Le [COSO 2013](/guides/coso-2013-17-principes) porte sur le contrôle interne ; le COSO ERM couvre plus largement la gestion des risques d’entreprise. Le premier est en quelque sorte inclus dans le second : les contrôles sont une des réponses possibles aux risques."""),
            ('Par où commencer', """1. Formaliser l’appétence au risque avec le conseil.
2. Bâtir une [cartographie](/guides/cartographie-des-risques-methode) reliée aux objectifs stratégiques.
3. Désigner des propriétaires de risques et suivre des [KRI](/guides/indicateurs-cles-de-risque-kri).
4. Présenter régulièrement une vue de portefeuille au comité des risques."""),
        ],
        faq=[
            ('Combien de principes compte le COSO ERM 2017 ?', '20 principes répartis en 5 composantes.'),
            ('Quelle différence entre COSO ERM et ISO 31000 ?', 'Le COSO ERM insiste sur le lien avec la stratégie et la performance ; ISO 31000 propose des principes et un processus plus génériques. Ils sont compatibles.'),
            ('Le COSO ERM remplace-t-il le COSO 2013 ?', 'Non : le COSO 2013 reste le référentiel du contrôle interne ; le COSO ERM traite la gestion des risques d’entreprise.'),
        ],
        retenir='Le COSO ERM 2017 relie les risques à la stratégie et à la performance à travers 5 composantes et 20 principes ; l’appétence au risque en est la pierre angulaire.',
        liens=['iso-31000-management-du-risque', 'coso-2013-17-principes', 'appetence-au-risque-definition'],
        page_produit=_GR,
    ),
    dict(
        slug='indicateurs-cles-de-risque-kri',
        theme='gestion-des-risques',
        titre='Indicateurs clés de risque (KRI) : définir et suivre',
        h1='Indicateurs clés de risque (KRI) : comment les choisir, les seuiller et les suivre',
        description='Définir des indicateurs clés de risque (KRI) utiles : différence avec les KPI, exemples par domaine, seuils d’alerte, fréquence, propriétaire et escalade.',
        intro='Une cartographie des risques donne une photographie ; les indicateurs clés de risque (KRI) en font un film. Bien choisis, ils signalent qu’un risque se rapproche de la limite avant que l’incident ne survienne.',
        sections=[
            ('KRI ou KPI ?', """Un **KPI** mesure la performance (chiffre d’affaires, délai moyen) ; un **KRI** mesure l’exposition à un risque ou son évolution. Le même chiffre peut servir aux deux : le taux de rotation du personnel est un KPI RH et un KRI pour le risque de perte de compétences. Privilégiez les KRI **avancés** (qui annoncent le risque) plutôt que ceux qui constatent l’incident après coup."""),
            ('Exemples par domaine', """| Risque | KRI possible |
| Fraude aux paiements | Nombre de modifications de RIB fournisseurs dans le mois |
| Cybersécurité | Pourcentage de postes sans correctif critique à 30 jours |
| Crédit clients | Encours échu à plus de 90 jours / encours total |
| Conformité LCB-FT | Alertes non traitées depuis plus de 30 jours |
| Ressources humaines | Postes clés sans successeur identifié |
| Continuité | Jours depuis le dernier test de sauvegarde réussi |"""),
            ('Fixer des seuils', """Chaque KRI reçoit en général trois zones : **vert** (dans l’appétence), **orange** (seuil d’alerte, surveillance renforcée), **rouge** (limite dépassée, escalade). Les seuils se calent sur l’[appétence au risque](/guides/appetence-au-risque-definition), l’historique et le jugement des experts ; revoyez-les après un an de mesure."""),
            ('Faire vivre les KRI', """- un **propriétaire** par indicateur et une source de données identifiée ;
- une fréquence adaptée (mensuelle le plus souvent) ;
- une règle d’escalade écrite : qui est informé, sous quel délai, quelle action ;
- une présentation synthétique au [comité des risques](/guides/tableau-de-bord-risques-comite).

Dix à vingt KRI bien suivis valent mieux qu’une centaine que personne ne regarde."""),
        ],
        faq=[
            ('Qu’est-ce qu’un KRI ?', 'Un indicateur qui mesure l’exposition à un risque ou son évolution, assorti de seuils d’alerte.'),
            ('Combien de KRI suivre ?', 'Pour une entité, 10 à 20 KRI couvrant les risques majeurs suffisent généralement.'),
            ('Comment fixer un seuil de KRI ?', 'À partir de l’appétence au risque, de l’historique de l’indicateur et de l’avis des experts, puis en l’ajustant à l’usage.'),
        ],
        retenir='Choisissez des KRI avancés reliés aux risques majeurs, fixez des seuils vert-orange-rouge alignés sur l’appétence et écrivez la règle d’escalade.',
        liens=['appetence-au-risque-definition', 'tableau-de-bord-risques-comite', 'cartographie-des-risques-methode'],
        page_produit=('Logiciel de suivi des KRI', '/guides/logiciel-gestion-kri'),
    ),
    dict(
        slug='matrice-de-criticite-heatmap',
        theme='gestion-des-risques',
        titre='Matrice de criticité (heatmap) : construire et lire',
        h1='Matrice de criticité des risques : construire une heatmap lisible',
        description='Construire une matrice de criticité (heatmap) : dimensions 4×4 ou 5×5, zones de couleur, placement brut et net, limites et bonnes pratiques de présentation.',
        intro='La matrice de criticité — ou heatmap — place chaque risque selon sa probabilité et son impact. C’est la représentation la plus utilisée en comité, car elle se lit en quelques secondes. Encore faut-il qu’elle soit construite avec rigueur.',
        sections=[
            ('Choisir la taille', """La matrice **5×5** est la plus répandue : elle offre assez de nuances sans tomber dans une fausse précision. La 4×4 évite la tentation du niveau « moyen » au centre. L’essentiel est que les [échelles de probabilité et d’impact](/guides/echelle-probabilite-impact-cotation) soient définies par écrit."""),
            ('Définir les zones', """| Zone | Score (5×5, P × I) | Lecture |
| Vert | 1 à 4 | Risque acceptable, surveillance normale |
| Jaune | 5 à 9 | À surveiller, contrôles à maintenir |
| Orange | 10 à 14 | Risque élevé, plan d’action requis |
| Rouge | 15 à 25 | Risque critique, action prioritaire et suivi en comité |

Les seuils de zone traduisent l’[appétence au risque](/guides/appetence-au-risque-definition) : ils doivent être validés par la direction."""),
            ('Brut et net sur la même carte', """Présenter chaque risque deux fois — avant et après contrôles — avec une flèche entre les deux montre l’effet du dispositif de contrôle. Un risque qui ne bouge pas malgré de nombreux contrôles mérite une question : les contrôles sont-ils efficaces ? Voir [risque inhérent et résiduel](/guides/risque-inherent-risque-residuel)."""),
            ('Limites à connaître', """- deux risques au même score peuvent être très différents (fréquent et faible / rare et catastrophique) : regardez aussi l’impact seul ;
- les cotations restent subjectives : documentez la justification ;
- la heatmap ne montre pas les tendances : complétez-la par des [KRI](/guides/indicateurs-cles-de-risque-kri)."""),
        ],
        faq=[
            ('Qu’est-ce qu’une heatmap des risques ?', 'Une matrice qui positionne les risques selon leur probabilité et leur impact, avec des zones de couleur selon la criticité.'),
            ('Faut-il une matrice 4×4 ou 5×5 ?', 'Les deux fonctionnent ; la 5×5 est la plus courante, la 4×4 évite un niveau central trop commode.'),
            ('Comment traiter un risque rare mais catastrophique ?', 'Il doit être suivi même si son score est moyen : beaucoup d’organisations le placent d’office en zone élevée.'),
        ],
        retenir='Définissez les échelles par écrit, faites valider les zones par la direction, montrez le brut et le net, et ne laissez pas un risque rare mais catastrophique se perdre au milieu de la carte.',
        liens=['echelle-probabilite-impact-cotation', 'cartographie-des-risques-methode', 'risque-inherent-risque-residuel'],
        page_produit=('Logiciel de cartographie des risques', '/guides/logiciel-cartographie-des-risques'),
    ),
    dict(
        slug='risques-emergents-identifier',
        theme='gestion-des-risques',
        titre='Risques émergents : les identifier avant qu’ils frappent',
        h1='Risques émergents : méthodes pour les repérer et les suivre',
        description='Identifier les risques émergents : veille, analyse PESTEL, signaux faibles, ateliers prospectifs, registre dédié et intégration à la cartographie des risques.',
        intro='Les risques qui font le plus de dégâts sont souvent ceux qui n’étaient pas sur la cartographie. Un dispositif de détection des risques émergents ne prédit pas l’avenir, mais il réduit les surprises.',
        sections=[
            ('Qu’est-ce qu’un risque émergent ?', """Un risque nouveau ou en forte évolution, encore mal connu, dont la probabilité et l’impact sont difficiles à estimer : nouvelle réglementation, rupture technologique, changement climatique, évolution géopolitique, nouveau mode de fraude."""),
            ('Les sources de détection', """| Source | Exemple |
| Veille réglementaire | Projet de texte du régulateur |
| Analyse PESTEL | Politique, économique, social, technologique, environnemental, légal |
| Incidents du secteur | Fraude subie par un concurrent |
| Remontées du terrain | Commerciaux, agences, service client |
| Publications professionnelles | Rapports annuels sur les risques des grands cabinets et associations |"""),
            ('Un registre dédié', """Tenez une liste courte (10 à 15 sujets) distincte de la cartographie, avec pour chaque sujet : description, horizon de temps, signaux observés, impact potentiel, responsable de la veille. Lorsqu’un risque émergent se précise, il rejoint la [cartographie](/guides/cartographie-des-risques-methode) avec une cotation classique."""),
            ('Faire réfléchir la direction', """Une fois par an, un atelier avec la direction et quelques experts permet de passer en revue les signaux et d’imaginer des [scénarios](/guides/stress-test-scenarios-entreprise). La question utile n’est pas « que va-t-il arriver ? » mais « que ferions-nous si cela arrivait ? »."""),
        ],
        faq=[
            ('Comment identifier un risque émergent ?', 'Par la veille (réglementaire, sectorielle, technologique), l’analyse PESTEL, les incidents chez les pairs et les remontées du terrain.'),
            ('Faut-il coter un risque émergent ?', 'Une cotation indicative suffit ; il entre dans la cartographie classique quand il devient mieux connu.'),
            ('Qui suit les risques émergents ?', 'En général la fonction gestion des risques, avec un responsable de veille par sujet.'),
        ],
        retenir='Tenez un registre court des risques émergents alimenté par la veille et le terrain, discutez-le chaque année avec la direction et basculez-les dans la cartographie dès qu’ils se précisent.',
        liens=['veille-reglementaire-organiser', 'stress-test-scenarios-entreprise', 'risque-strategique-identifier'],
        page_produit=_GR,
    ),
    dict(
        slug='stress-test-scenarios-entreprise',
        theme='gestion-des-risques',
        titre='Stress tests et analyse de scénarios en entreprise',
        h1='Stress tests et scénarios : tester la résistance de l’entreprise',
        description='Conduire des stress tests et analyses de scénarios hors secteur bancaire : choix des scénarios, hypothèses, impacts financiers, réponses et suivi par la direction.',
        intro='Les banques pratiquent les stress tests sous la pression des régulateurs, mais toute entreprise gagne à se demander ce qui se passerait si son principal client faisait défaut ou si son usine s’arrêtait trois mois. L’analyse de scénarios transforme des risques abstraits en chiffres.',
        sections=[
            ('Choisir des scénarios', """Partez des risques majeurs de la [cartographie](/guides/cartographie-des-risques-methode) et retenez 3 à 5 scénarios **sévères mais plausibles** :

- perte du premier client ou fournisseur ;
- hausse brutale du coût d’une matière première ou du change ;
- cyberattaque paralysant les systèmes pendant deux semaines ;
- sinistre sur le site principal ;
- nouvelle réglementation imposant un investissement lourd."""),
            ('Chiffrer l’impact', """| Scénario | Hypothèses | Impact sur 12 mois |
| Perte du premier client | −25 % de chiffre d’affaires, coûts fixes inchangés | Résultat, trésorerie, covenants |
| Cyberattaque | 10 jours d’arrêt, coûts de reconstruction | Perte de marge, frais exceptionnels |
| Hausse de 20 % d’un intrant | Répercussion partielle sur les prix | Marge brute |

Le résultat attendu est un impact sur le résultat, la trésorerie et la solvabilité, comparé à l’[appétence au risque](/guides/appetence-au-risque-definition)."""),
            ('Préparer les réponses', """Pour chaque scénario, identifiez les leviers (lignes de crédit, assurance, fournisseur alternatif, [plan de continuité](/guides/plan-continuite-activite-bia)) et les signaux qui déclencheraient leur activation. Ce travail prépare aussi la [gestion de crise](/guides/gestion-de-crise-cellule-de-crise)."""),
            ('Présenter et refaire', """Présentez les résultats au comité des risques ou au conseil, avec les hypothèses clairement affichées. Refaites l’exercice chaque année et après tout changement majeur de contexte."""),
        ],
        faq=[
            ('Qu’est-ce qu’un stress test en entreprise ?', 'Une simulation de l’impact financier d’un scénario défavorable sévère mais plausible.'),
            ('Combien de scénarios retenir ?', 'Trois à cinq, choisis parmi les risques majeurs.'),
            ('Les stress tests sont-ils réservés aux banques ?', 'Non : obligatoires pour les banques, ils sont utiles à toute entreprise exposée à des risques concentrés.'),
        ],
        retenir='Retenez quelques scénarios sévères mais plausibles, chiffrez leur effet sur résultat et trésorerie, préparez les réponses et présentez les hypothèses au conseil.',
        liens=['cartographie-des-risques-methode', 'plan-continuite-activite-bia', 'gestion-de-crise-cellule-de-crise'],
        page_produit=_GR,
    ),
    dict(
        slug='gestion-du-risque-de-credit-clients',
        theme='gestion-des-risques',
        titre='Risque de crédit clients : prévenir les impayés',
        h1='Gérer le risque de crédit clients : de l’ouverture de compte au recouvrement',
        description='Maîtriser le risque de crédit clients en entreprise : politique de crédit, évaluation, limites, garanties, suivi de la balance âgée, provisions et indicateurs.',
        intro='Pour beaucoup d’entreprises, les créances clients sont le premier actif du bilan et les impayés la première cause de difficultés de trésorerie. Le risque de crédit se gère dès l’ouverture du compte, pas au moment de la relance.',
        sections=[
            ('Une politique de crédit écrite', """Elle fixe les conditions de paiement standards, les délégations pour accorder un encours, les garanties exigées, les règles de blocage des livraisons et le processus de recouvrement. Elle doit être connue des commerciaux, qui sont souvent tentés d’accorder des délais pour conclure une vente."""),
            ('Évaluer et limiter', """| Étape | Contrôle |
| Ouverture de compte | Vérification de l’existence légale, des états financiers, de l’historique de paiement |
| Limite d’encours | Fixée selon la solidité du client, validée selon les délégations |
| Garanties | Acompte, caution bancaire, lettre de crédit pour les clients à risque |
| Dépassement | Blocage automatique des commandes au-delà de la limite |"""),
            ('Surveiller la balance âgée', """La balance âgée (créances par ancienneté) est l’outil de base. Analysez chaque mois les créances échues à plus de 60 et 90 jours, les clients en dépassement de limite et les avoirs anormaux. Voir aussi le [contrôle interne du recouvrement](/guides/controle-interne-recouvrement-creances)."""),
            ('Indicateurs et provisions', """- **DSO** (délai moyen de règlement) et son évolution ;
- part des créances échues à plus de 90 jours ([KRI](/guides/indicateurs-cles-de-risque-kri)) ;
- taux de pertes sur créances ;
- concentration sur les dix premiers clients.

Les créances douteuses doivent être provisionnées selon une règle documentée, revue par le contrôle de gestion et les commissaires aux comptes."""),
        ],
        faq=[
            ('Comment réduire le risque d’impayés ?', 'Par une politique de crédit écrite, une évaluation des clients, des limites d’encours, des garanties et une relance rapide.'),
            ('Qu’est-ce que la balance âgée ?', 'Un état des créances clients classées par ancienneté d’échéance, outil de base du suivi du risque de crédit.'),
            ('Quel indicateur suivre en priorité ?', 'Le DSO et la part des créances échues à plus de 90 jours.'),
        ],
        retenir='Écrivez une politique de crédit, fixez des limites par client avec blocage automatique, suivez la balance âgée chaque mois et provisionnez selon une règle claire.',
        liens=['controle-interne-recouvrement-creances', 'checklist-audit-ventes-creances-clients', 'controle-interne-ventes-facturation'],
        page_produit=_GR,
    ),
    dict(
        slug='risque-de-change-couverture-pme',
        theme='gestion-des-risques',
        titre='Risque de change : comprendre et couvrir en PME',
        h1='Risque de change en PME : mesurer l’exposition et choisir une couverture',
        description='Comprendre le risque de change pour une PME importatrice ou exportatrice : types d’exposition, mesure, couvertures naturelles et bancaires, politique et contrôles.',
        intro='Une PME qui importe en dollars ou en yuans et vend en francs CFA ou en euros porte un risque de change, qu’elle le veuille ou non. Le gérer ne signifie pas spéculer : il s’agit d’éviter qu’une variation de cours n’efface la marge.',
        sections=[
            ('Les types d’exposition', """| Exposition | Exemple |
| Transactionnelle | Facture fournisseur en dollars payable dans 90 jours |
| De conversion | Filiale à l’étranger dont les comptes sont convertis |
| Économique | Concurrent dont la devise se déprécie et qui baisse ses prix |

Le franc CFA est arrimé à l’euro à parité fixe ; pour une entreprise de la zone, le risque porte surtout sur les devises autres que l’euro (dollar, yuan, livre…)."""),
            ('Mesurer la position', """Recensez par devise les montants à payer et à recevoir, par échéance. La **position nette** par devise et par mois indique le montant réellement exposé. Une matrice simple, mise à jour avec la trésorerie, suffit souvent."""),
            ('Les couvertures', """- **naturelles** : facturer et acheter dans la même devise, négocier des prix en euros, ajuster les délais ;
- **achat ou vente à terme** auprès de la banque : cours fixé aujourd’hui pour une échéance future ;
- **options** de change : protection contre une baisse en gardant le gain en cas de hausse, contre une prime ;
- clauses d’indexation des prix dans les contrats."""),
            ('Encadrer par une politique', """La politique de change fixe la part de l’exposition à couvrir, les instruments autorisés, les personnes habilitées et l’interdiction de positions spéculatives. Les opérations de couverture sont soumises à la [séparation des tâches](/guides/separation-des-taches-matrice) : celui qui négocie n’enregistre pas et ne rapproche pas les confirmations bancaires."""),
        ],
        faq=[
            ('Une PME doit-elle se couvrir contre le change ?', 'Dès que ses achats ou ventes en devises sont significatifs par rapport à sa marge, oui, au moins partiellement.'),
            ('Qu’est-ce qu’un achat à terme de devises ?', 'Un engagement avec la banque d’acheter une devise à une date future à un cours fixé aujourd’hui.'),
            ('Le franc CFA présente-t-il un risque face à l’euro ?', 'La parité est fixe ; le risque concerne principalement les autres devises comme le dollar ou le yuan.'),
        ],
        retenir='Mesurez votre position nette par devise et par échéance, privilégiez les couvertures naturelles, complétez par des instruments bancaires simples et interdisez la spéculation par écrit.',
        liens=['controle-interne-tresorerie-paiements', 'checklist-audit-tresorerie', 'separation-des-taches-matrice'],
        page_produit=_GR,
    ),
    dict(
        slug='risque-strategique-identifier',
        theme='gestion-des-risques',
        titre='Risque stratégique : identifier ce qui menace le projet d’entreprise',
        h1='Identifier et suivre les risques stratégiques',
        description='Identifier les risques stratégiques : lien avec le plan stratégique, hypothèses clés, concurrence, dépendances, gouvernance, suivi par le conseil et indicateurs.',
        intro='Les cartographies des risques se concentrent souvent sur les risques opérationnels, plus faciles à décrire. Pourtant, ce sont les risques stratégiques — mauvais choix de marché, rupture technologique, dépendance à un client — qui peuvent remettre en cause l’existence de l’entreprise.',
        sections=[
            ('Partir du plan stratégique', """Pour chaque objectif stratégique, posez trois questions :

1. Quelles **hypothèses** doivent se vérifier pour l’atteindre ?
2. Qu’est-ce qui pourrait les invalider ?
3. Quels signaux nous alerteraient ?

Exemple : l’objectif « doubler les ventes à l’export » suppose un accès stable aux marchés visés, un partenaire distributeur fiable et des coûts logistiques maîtrisés."""),
            ('Les familles de risques stratégiques', """| Famille | Exemples |
| Marché | Baisse de la demande, arrivée d’un concurrent, guerre des prix |
| Dépendance | Client, fournisseur ou partenaire dominant |
| Technologie | Produit dépassé, transformation numérique ratée |
| Projets | Acquisition mal intégrée, investissement surdimensionné |
| Gouvernance | Succession du dirigeant, conflits entre actionnaires |
| Environnement | Réglementation, politique, climat |"""),
            ('Les suivre au bon niveau', """Les risques stratégiques sont portés par la direction générale et discutés au conseil, au moins une fois par an lors de la revue de la stratégie. Ils sont peu nombreux (5 à 10) et suivis par des indicateurs adaptés : part du premier client, part de marché, avancement des projets clés."""),
            ('Le lien avec les autres outils', """Les [risques émergents](/guides/risques-emergents-identifier) alimentent la réflexion stratégique ; les [stress tests](/guides/stress-test-scenarios-entreprise) en chiffrent les conséquences ; le [COSO ERM](/guides/coso-erm-2017) fournit le cadre pour relier stratégie et risques."""),
        ],
        faq=[
            ('Qu’est-ce qu’un risque stratégique ?', 'Un risque qui menace la réalisation des objectifs stratégiques ou le modèle économique de l’organisation.'),
            ('Qui est responsable des risques stratégiques ?', 'La direction générale, sous la supervision du conseil d’administration.'),
            ('Comment identifier un risque stratégique ?', 'En listant les hypothèses clés du plan stratégique et ce qui pourrait les invalider.'),
        ],
        retenir='Partez des hypothèses du plan stratégique, limitez-vous à quelques risques majeurs portés par la direction et discutez-les chaque année au conseil.',
        liens=['coso-erm-2017', 'risques-emergents-identifier', 'reporting-conseil-administration-risques'],
        page_produit=_GR,
    ),
    dict(
        slug='risque-reputation-gestion',
        theme='gestion-des-risques',
        titre='Risque de réputation : prévenir et réagir',
        h1='Gérer le risque de réputation : prévention, veille et réaction',
        description='Gérer le risque de réputation : causes, lien avec les autres risques, veille médias et réseaux sociaux, préparation de crise, communication et indicateurs.',
        intro='La réputation se construit en années et se perd en quelques heures. Le risque de réputation est rarement un risque isolé : il est le plus souvent la conséquence d’un autre risque mal maîtrisé — une fraude, une fuite de données, un produit défectueux.',
        sections=[
            ('Un risque de conséquence', """| Événement d’origine | Effet sur la réputation |
| Fraude interne révélée | Perte de confiance des clients et partenaires |
| Fuite de données personnelles | Médiatisation, sanction de l’autorité de protection |
| Sanction du régulateur | Publication de la décision |
| Comportement d’un dirigeant | Reprise sur les réseaux sociaux |
| Défaut de qualité | Rappel de produit, avis négatifs |

Dans la [cartographie](/guides/cartographie-des-risques-methode), la réputation est souvent une **dimension d’impact** plutôt qu’un risque à part."""),
            ('Prévenir', """La meilleure protection reste la maîtrise des risques sous-jacents : conformité, éthique, qualité, protection des données. Un [programme d’éthique](/guides/ethique-des-affaires-programme) et un [dispositif d’alerte](/guides/dispositif-d-alerte-lanceur) permettent de traiter les problèmes en interne avant qu’ils ne deviennent publics."""),
            ('Surveiller', """- veille des médias et des réseaux sociaux sur le nom de l’entreprise et de ses dirigeants ;
- suivi des réclamations clients et de leur délai de traitement ;
- avis en ligne et notes ;
- signaux internes (alertes, climat social)."""),
            ('Réagir', """En cas de crise, la rapidité et la cohérence comptent : un porte-parole unique, des messages validés, des faits vérifiés, aucune promesse intenable. Préparez à l’avance une [cellule de crise](/guides/gestion-de-crise-cellule-de-crise) et des messages types pour les scénarios les plus probables."""),
        ],
        faq=[
            ('Qu’est-ce que le risque de réputation ?', 'Le risque d’une dégradation de l’image de l’organisation auprès de ses clients, partenaires, régulateurs ou du public.'),
            ('Comment mesurer le risque de réputation ?', 'Par des indicateurs indirects : réclamations, mentions négatives dans les médias, avis clients, alertes internes.'),
            ('Faut-il le traiter comme un risque séparé ?', 'Il est souvent plus pertinent de l’intégrer comme dimension d’impact de chaque risque.'),
        ],
        retenir='Traitez la réputation comme la conséquence des autres risques : maîtrisez les causes, surveillez les signaux et préparez la réaction de crise.',
        liens=['gestion-de-crise-cellule-de-crise', 'ethique-des-affaires-programme', 'dispositif-d-alerte-lanceur'],
        page_produit=_GR,
    ),
    dict(
        slug='risque-climatique-entreprise',
        theme='gestion-des-risques',
        titre='Risques climatiques et environnementaux pour l’entreprise',
        h1='Intégrer les risques climatiques à la gestion des risques',
        description='Identifier les risques climatiques et environnementaux : risques physiques et de transition, exemples sectoriels, évaluation, intégration à la cartographie et reporting.',
        intro='Inondations, sécheresses, chaleur extrême, mais aussi nouvelles réglementations et attentes des financeurs : le climat est devenu un sujet de gestion des risques. Les régulateurs et les investisseurs demandent de plus en plus aux organisations de montrer qu’elles l’ont pris en compte.',
        sections=[
            ('Deux catégories de risques', """| Catégorie | Exemples |
| Risques physiques aigus | Inondation d’un entrepôt, tempête, incendie de forêt |
| Risques physiques chroniques | Baisse des rendements agricoles, stress hydrique, chaleur sur les chantiers |
| Risques de transition | Taxe carbone, nouvelles normes, exigences des financeurs, changement de la demande |"""),
            ('Des impacts concrets par secteur', """- **agro-industrie** : rendements, approvisionnement en eau ([contrôle interne agro-industrie](/guides/controle-interne-agro-industrie)) ;
- **BTP** : arrêts de chantier, inondation des sites ;
- **banque et microfinance** : défauts d’emprunteurs agricoles, garanties dépréciées ;
- **assurance** : hausse de la sinistralité ;
- **industrie** : coût de l’énergie, normes d’émissions."""),
            ('Évaluer et intégrer', """Ajoutez les risques climatiques à la [cartographie](/guides/cartographie-des-risques-methode) avec les mêmes échelles que les autres risques, en distinguant l’horizon de temps (court, moyen, long terme). Les [scénarios](/guides/stress-test-scenarios-entreprise) permettent d’en chiffrer l’impact. Identifiez les sites et actifs les plus exposés."""),
            ('Rendre compte', """Le reporting de durabilité se développe rapidement et les exigences varient selon les pays et les financeurs. Présentez au conseil les principaux risques climatiques, les actions engagées et les indicateurs suivis (consommation d’énergie, émissions, sites exposés), en restant prudent sur les estimations."""),
        ],
        faq=[
            ('Qu’est-ce qu’un risque de transition ?', 'Un risque lié au passage vers une économie bas carbone : réglementation, coût du carbone, évolution de la demande ou des exigences des financeurs.'),
            ('Faut-il une cartographie climatique séparée ?', 'Non : il est préférable d’intégrer les risques climatiques à la cartographie générale, en précisant l’horizon de temps.'),
            ('Quels secteurs sont les plus exposés ?', 'Agriculture, BTP, assurance, énergie, industrie et les banques qui les financent.'),
        ],
        retenir='Distinguez risques physiques et de transition, intégrez-les à la cartographie avec un horizon de temps, chiffrez-les par scénario et rendez-en compte au conseil.',
        liens=['cartographie-des-risques-methode', 'stress-test-scenarios-entreprise', 'controle-interne-agro-industrie'],
        page_produit=_GR,
    ),
]
