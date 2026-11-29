"""Guides — lot 1 : contrôle interne (10 articles)."""

ARTICLES = [
    dict(
        slug='separation-des-taches-matrice',
        theme='controle-interne',
        titre='Séparation des tâches : matrice et exemples concrets',
        h1='Séparation des tâches : construire la matrice et traiter les conflits',
        description='Comment construire une matrice de séparation des tâches, repérer les cumuls de fonctions incompatibles et compenser quand l’effectif est réduit.',
        intro='La séparation des tâches est le contrôle le plus ancien et le plus efficace contre la fraude et l’erreur : une même personne ne doit pas pouvoir engager une opération, la valider, l’enregistrer et en détenir les actifs. Encore faut-il savoir où sont les cumuls dans votre organisation. La matrice de séparation des tâches répond exactement à cette question.',
        sections=[
            ('Le principe : quatre fonctions à ne jamais réunir', """Dans tout processus qui touche à des actifs (argent, stocks, données), on distingue quatre fonctions :

1. **Autoriser** : décider qu’une opération doit avoir lieu (approuver une commande, accorder un crédit).
2. **Exécuter** : réaliser l’opération (passer la commande, décaisser).
3. **Enregistrer** : la saisir en comptabilité ou dans le système.
4. **Conserver** : détenir physiquement l’actif (caisse, magasin, accès au compte bancaire).

Une personne qui cumule deux de ces fonctions sur le même flux peut commettre une irrégularité et la dissimuler. C’est ce cumul que la matrice rend visible."""),
            ('Construire la matrice pas à pas', """La matrice croise les **tâches sensibles** (en lignes et en colonnes) et indique, à chaque intersection, si le cumul est autorisé, toléré avec contrôle compensatoire, ou interdit.

1. Listez les tâches sensibles par processus : créer un fournisseur, modifier un RIB, saisir une facture, valider un paiement, rapprocher la banque…
2. Marquez les paires incompatibles. Exemple classique : « créer un fournisseur » et « valider un paiement ».
3. Croisez ensuite avec les **habilitations réelles** : qui a effectivement chaque droit dans le système et sur le terrain.
4. Chaque cumul constaté devient une ligne à traiter : retrait du droit, ou contrôle compensatoire documenté.

| Tâche A | Tâche B | Statut |
| Créer ou modifier un fournisseur | Valider un paiement | Interdit |
| Saisir une facture | Valider la même facture | Interdit |
| Tenir la caisse | Enregistrer les écritures de caisse | Interdit |
| Saisir une commande | Réceptionner la marchandise | Toléré avec revue mensuelle |"""),
            ('Les conflits les plus fréquents', """Les mêmes cumuls reviennent dans presque toutes les organisations :

- un comptable qui peut à la fois modifier les coordonnées bancaires des tiers et préparer les virements ;
- un administrateur informatique qui dispose aussi de droits métier dans l’application de paiement ;
- un responsable d’agence qui ouvre les comptes, valide les crédits et suit les impayés ;
- un magasinier qui réceptionne, sort la marchandise et saisit les inventaires.

> Attention : les droits informatiques comptent autant que l’organigramme. Une personne « sans rôle » de validation mais disposant du profil administrateur dans le logiciel cumule, de fait, toutes les fonctions."""),
            ('Petite équipe : les contrôles compensatoires', """Dans une PME ou une petite agence, séparer toutes les fonctions est souvent impossible. On compense alors par un contrôle exercé par une autre personne, a posteriori :

- revue mensuelle par la direction de la liste des fournisseurs créés ou modifiés ;
- double signature bancaire au-delà d’un seuil ;
- rapprochement bancaire fait par une personne qui n’a pas accès aux paiements ;
- inventaire tournant compté par un tiers au magasin.

Un contrôle compensatoire n’a de valeur que s’il est **régulier, documenté et effectué par quelqu’un d’indépendant** du cumul qu’il compense."""),
            ('Faire vivre la matrice', """La matrice se dégrade vite : arrivées, départs, intérims, nouveaux droits accordés « temporairement ». Prévoyez une revue au moins annuelle des habilitations, et une revue à chaque changement de poste. Rattachez chaque conflit à un risque de votre [cartographie des risques](/guides/registre-des-risques-modele) et suivez les corrections comme des plans d’action."""),
        ],
        faq=[
            ('Qu’est-ce qu’une matrice de séparation des tâches ?', 'C’est un tableau qui croise les tâches sensibles d’un processus et indique quels cumuls sont interdits, tolérés avec un contrôle compensatoire ou autorisés. Croisée avec les habilitations réelles, elle fait apparaître les personnes en situation de conflit.'),
            ('Que faire quand l’effectif ne permet pas de séparer les tâches ?', 'Mettre en place un contrôle compensatoire exercé par une personne indépendante : revue périodique par la direction, double signature, rapprochement fait par un tiers. Il doit être régulier et documenté.'),
            ('À quelle fréquence revoir les habilitations ?', 'Au moins une fois par an pour l’ensemble, et à chaque mouvement de personnel (arrivée, départ, changement de poste) pour les personnes concernées.'),
        ],
        retenir='Ne réunissez jamais autorisation, exécution, enregistrement et conservation entre les mêmes mains ; quand c’est inévitable, compensez par un contrôle indépendant et documenté.',
        liens=['controle-preventif-detectif-correctif', 'itgc-controles-generaux-informatiques', 'delegation-de-pouvoirs-signature'],
        page_produit=('Le contrôle interne dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='tester-efficacite-controle-cle',
        theme='controle-interne',
        titre='Tester l’efficacité d’un contrôle clé : méthode en 5 étapes',
        h1='Tester l’efficacité d’un contrôle clé : conception, application, conclusion',
        description='Méthode pour tester un contrôle clé : test de conception, test d’efficacité opérationnelle, échantillon, preuves à conserver et conclusion.',
        intro='Un contrôle décrit dans une procédure n’est pas un contrôle qui fonctionne. Le test de contrôle sert à démontrer, preuves à l’appui, qu’il est bien conçu et qu’il a été appliqué toute la période. Voici une méthode simple, utilisable aussi bien par le contrôle permanent que par l’audit interne.',
        sections=[
            ('Qu’est-ce qu’un contrôle clé ?', """Un contrôle clé est un contrôle dont la défaillance laisserait un risque important sans couverture. On ne teste pas tout : on concentre l’effort sur les contrôles qui couvrent les risques majeurs de la [cartographie](/guides/registre-des-risques-modele), ou ceux sur lesquels d’autres contrôles s’appuient.

Pour chaque contrôle clé, il faut connaître : son objectif, le risque couvert, l’exécutant, la fréquence, la preuve produite et le seuil éventuel."""),
            ('Étape 1 : le test de conception', """On vérifie d’abord que le contrôle, **s’il est appliqué comme prévu**, couvre bien le risque. Questions à poser :

- Le contrôle porte-t-il sur la bonne population (toutes les opérations, ou seulement celles au-dessus d’un seuil pertinent) ?
- L’exécutant est-il indépendant de l’opération contrôlée ?
- La fréquence est-elle adaptée au rythme des opérations ?
- Que se passe-t-il quand une anomalie est trouvée ?

Un **cheminement** (walkthrough) sur une opération réelle, du début à la fin, permet de confirmer que le contrôle existe tel que décrit."""),
            ('Étapes 2 et 3 : échantillon et test d’efficacité', """Le test d’efficacité opérationnelle vérifie que le contrôle a été appliqué **à chaque occurrence** sur la période. On tire un échantillon d’occurrences (voir [la taille d’échantillon](/guides/taille-echantillon-test-controle)) et, pour chacune, on vérifie la preuve :

- le contrôle a-t-il été réalisé (signature, visa, trace dans le système) ?
- par la bonne personne et dans les délais ?
- les anomalies détectées ont-elles été traitées ?

On peut combiner observation, inspection des documents, interrogation et réexécution. La **réexécution** (refaire le contrôle soi-même) est la preuve la plus forte."""),
            ('Étape 4 : les preuves à conserver', """Le dossier de test doit permettre à un tiers de refaire le raisonnement : description du contrôle, population et méthode de tirage, liste des éléments testés, résultat élément par élément, copies ou références des preuves, conclusion. C’est le rôle de la [feuille de travail](/guides/feuille-de-travail-audit)."""),
            ('Étape 5 : conclure', """Trois conclusions sont possibles :

| Résultat | Conclusion |
| Aucune exception | Contrôle efficace sur la période |
| Exceptions isolées, expliquées | Efficace avec réserve, à surveiller |
| Exceptions répétées ou non traitées | Non efficace : déficience à évaluer |

Une exception n’est pas forcément une déficience grave : c’est l’objet de l’[évaluation des déficiences](/guides/deficience-controle-interne-classement)."""),
        ],
        faq=[
            ('Quelle différence entre test de conception et test d’efficacité ?', 'Le test de conception vérifie que le contrôle couvrirait le risque s’il était appliqué ; le test d’efficacité vérifie, sur un échantillon, qu’il a réellement été appliqué tout au long de la période.'),
            ('Qu’est-ce qu’un walkthrough ?', 'C’est le suivi d’une opération réelle du début à la fin du processus pour confirmer que les contrôles existent bien tels qu’ils sont décrits.'),
            ('Faut-il tester tous les contrôles chaque année ?', 'Non. On teste en priorité les contrôles clés couvrant les risques majeurs, avec une rotation pour les autres.'),
        ],
        retenir='Un contrôle clé se teste en deux temps — conception puis application sur échantillon — et la conclusion doit pouvoir être refaite par un tiers à partir des preuves conservées.',
        liens=['taille-echantillon-test-controle', 'fiche-de-controle-modele', 'deficience-controle-interne-classement'],
        page_produit=('Campagnes de contrôle dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='taille-echantillon-test-controle',
        theme='controle-interne',
        titre='Taille d’échantillon pour tester un contrôle : repères',
        h1='Quelle taille d’échantillon pour tester un contrôle ?',
        description='Repères de taille d’échantillon selon la fréquence du contrôle, méthode de tirage, traitement des exceptions et cas des contrôles automatisés.',
        intro='Combien d’occurrences faut-il examiner pour conclure qu’un contrôle a fonctionné toute l’année ? Il n’existe pas de chiffre unique imposé par une norme, mais des repères largement utilisés par les auditeurs, qui dépendent surtout de la fréquence du contrôle et du niveau de risque.',
        sections=[
            ('La fréquence du contrôle d’abord', """Plus un contrôle est fréquent, plus la population est grande, plus l’échantillon doit être important. Les repères ci-dessous sont couramment utilisés pour un contrôle manuel et un risque normal ; on prend le haut de la fourchette pour un risque élevé.

| Fréquence du contrôle | Occurrences sur un an | Échantillon usuel |
| Annuel | 1 | 1 |
| Trimestriel | 4 | 2 |
| Mensuel | 12 | 2 à 5 |
| Hebdomadaire | 52 | 5 à 15 |
| Quotidien | environ 250 | 20 à 40 |
| Plusieurs fois par jour | plus de 250 | 25 à 60 |

Ces chiffres sont des repères de pratique professionnelle, à adapter et à justifier dans votre méthodologie."""),
            ('Comment tirer l’échantillon', """L’échantillon doit être **représentatif de toute la période** : ne prenez pas les douze occurrences de décembre pour conclure sur l’année.

- **Tirage aléatoire** : chaque occurrence a la même chance d’être retenue ; c’est la méthode par défaut.
- **Tirage systématique** : une occurrence toutes les N, à partir d’un point de départ aléatoire.
- **Sélection ciblée** : en complément, pour les opérations à risque (montants élevés, fin de période, utilisateurs inhabituels). Elle ne permet pas d’extrapoler.

Documentez la population de départ (source, nombre, période) et la méthode : c’est ce qui rend le test reproductible."""),
            ('Que faire en cas d’exception', """Une exception, c’est une occurrence où le contrôle n’a pas été appliqué correctement. Commencez par en comprendre la cause : oubli ponctuel, remplaçant non formé, changement de procédure.

Si une exception apparaît sur un petit échantillon, deux options : **étendre l’échantillon** pour vérifier qu’elle est isolée, ou conclure directement à l’inefficacité si la cause est systémique. Ne remplacez jamais l’élément en anomalie par un autre plus « propre »."""),
            ('Contrôles automatisés : un seul test suffit souvent', """Un contrôle automatisé (blocage d’un paiement au-delà d’un plafond, rapprochement automatique) se comporte toujours de la même façon tant que le programme n’est pas modifié. On teste alors un cas positif et un cas négatif, puis on s’appuie sur les [contrôles généraux informatiques](/guides/itgc-controles-generaux-informatiques) pour s’assurer que le programme n’a pas changé sur la période."""),
            ('Et l’échantillonnage statistique ?', """Pour tirer une conclusion chiffrée avec un niveau de confiance (par exemple 95 %), on utilise des méthodes statistiques : voir [l’échantillonnage statistique en audit](/guides/echantillonnage-statistique-audit). Pour la plupart des tests de contrôle interne, les repères ci-dessus suffisent, à condition d’être justifiés."""),
        ],
        faq=[
            ('Combien d’éléments tester pour un contrôle mensuel ?', 'Les repères usuels vont de 2 à 5 occurrences sur l’année pour un contrôle mensuel, davantage si le risque est élevé.'),
            ('Peut-on remplacer un élément en anomalie dans l’échantillon ?', 'Non. L’exception doit être analysée ; on peut étendre l’échantillon pour vérifier qu’elle est isolée, mais jamais l’écarter.'),
            ('Pourquoi un contrôle automatisé demande-t-il moins de tests ?', 'Parce qu’il s’exécute de façon identique tant que le programme ne change pas ; on vérifie son fonctionnement une fois et on s’assure, via les contrôles informatiques généraux, qu’il n’a pas été modifié.'),
        ],
        retenir='La taille d’échantillon dépend d’abord de la fréquence du contrôle et du risque ; tirez sur toute la période, documentez la population et n’écartez jamais une exception.',
        liens=['tester-efficacite-controle-cle', 'echantillonnage-statistique-audit', 'itgc-controles-generaux-informatiques'],
        page_produit=('Échantillons et tests dans Egalyx', '/audit-interne-automatise'),
    ),
    dict(
        slug='controle-preventif-detectif-correctif',
        theme='controle-interne',
        titre='Contrôle préventif, détectif, correctif : différences',
        h1='Contrôles préventifs, détectifs et correctifs : les différences et le bon dosage',
        description='Définitions, exemples et rôle des contrôles préventifs, détectifs et correctifs ; comment les combiner pour couvrir un risque.',
        intro='Classer les contrôles selon le moment où ils agissent — avant, pendant ou après l’incident — aide à voir si un risque est vraiment couvert. Un dispositif ne comptant que des contrôles détectifs découvre les problèmes trop tard ; un dispositif uniquement préventif ne voit pas ce qui passe entre les mailles.',
        sections=[
            ('Le contrôle préventif : empêcher', """Il agit **avant** l’opération et l’empêche si elle n’est pas conforme. Exemples :

- validation hiérarchique obligatoire d’une commande au-delà d’un seuil ;
- blocage informatique d’un paiement vers un fournisseur non validé ;
- [séparation des tâches](/guides/separation-des-taches-matrice) ;
- contrôle d’accès physique au coffre.

Il est en général le plus efficace, mais il peut ralentir les opérations s’il est mal calibré."""),
            ('Le contrôle détectif : repérer', """Il agit **après** l’opération et révèle les anomalies. Exemples :

- [rapprochement bancaire](/guides/rapprochement-bancaire-controle) ;
- revue mensuelle des écritures manuelles ;
- inventaire physique comparé au stock théorique ;
- analyse de données à la recherche de doublons de paiement.

Il ne coûte rien aux opérations courantes, mais n’a de valeur que si les anomalies trouvées sont traitées vite."""),
            ('Le contrôle correctif : réparer et éviter la récidive', """Il intervient une fois l’anomalie constatée : régularisation de l’écriture, récupération du trop-payé, mise à jour de la procédure, sanction. Sans lui, les mêmes anomalies réapparaissent à chaque contrôle détectif. Le suivi des [plans d’action](/guides/suivi-des-recommandations-audit) en est la forme organisée."""),
            ('Bien doser les trois', """Un risque important devrait être couvert par **au moins un préventif et un détectif**. Le tableau suivant aide à vérifier la couverture :

| Risque | Préventif | Détectif | Correctif |
| Paiement en double | Contrôle d’unicité du numéro de facture | Analyse des doublons mensuelle | Recouvrement et blocage du fournisseur |
| Vol en caisse | Plafond d’encaisse, coffre | Arrêté de caisse quotidien contrôlé | Enquête, procédure disciplinaire |
| Crédit hors délégation | Contrôle système des pouvoirs | Revue des dossiers accordés | Retour au comité, rappel des règles |"""),
            ('Manuel ou automatisé, une autre dimension', """La classification préventif / détectif se combine avec la nature du contrôle : manuel ou automatisé. Un contrôle préventif automatisé (blocage système) est souvent le plus robuste, à condition que les [contrôles informatiques généraux](/guides/itgc-controles-generaux-informatiques) garantissent qu’il ne peut pas être contourné."""),
        ],
        faq=[
            ('Quel est le meilleur type de contrôle ?', 'Aucun ne suffit seul. Un risque important doit être couvert par un contrôle préventif et un contrôle détectif, complétés par une action corrective quand une anomalie est trouvée.'),
            ('Un rapprochement bancaire est-il préventif ou détectif ?', 'Détectif : il intervient après les opérations et révèle les écarts entre la comptabilité et la banque.'),
            ('Qu’est-ce qu’un contrôle correctif ?', 'C’est l’action menée après la détection d’une anomalie pour la réparer et éviter qu’elle se reproduise : régularisation, recouvrement, mise à jour de procédure.'),
        ],
        retenir='Préventif pour empêcher, détectif pour repérer, correctif pour réparer : couvrez chaque risque majeur par au moins un préventif et un détectif.',
        liens=['separation-des-taches-matrice', 'rapprochement-bancaire-controle', 'fiche-de-controle-modele'],
        page_produit=('Dispositifs de maîtrise dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='itgc-controles-generaux-informatiques',
        theme='controle-interne',
        titre='ITGC : les contrôles généraux informatiques expliqués',
        h1='ITGC : comprendre les contrôles généraux informatiques',
        description='Les quatre domaines des contrôles généraux informatiques (accès, changements, exploitation, développement) et leur lien avec les contrôles applicatifs.',
        intro='Dès qu’un contrôle repose sur un logiciel — un plafond de paiement, un calcul d’intérêts, un rapprochement automatique — sa fiabilité dépend de l’environnement informatique. Les contrôles généraux informatiques, ou ITGC (IT General Controls), garantissent que les programmes et les données ne peuvent pas être modifiés sans contrôle.',
        sections=[
            ('Pourquoi les ITGC conditionnent tout le reste', """Un contrôle applicatif (le logiciel refuse un paiement sans validation) n’a de valeur que si personne ne peut désactiver la règle, modifier le programme ou se donner des droits supplémentaires. Les ITGC sont donc le **socle** : s’ils sont défaillants, l’auditeur ne peut plus s’appuyer sur les contrôles automatisés et doit multiplier les tests manuels."""),
            ('Domaine 1 : la gestion des accès', """C’est le domaine le plus testé :

- création, modification et suppression des comptes sur demande validée ;
- retrait des accès au départ d’un collaborateur, dans un délai court ;
- revue périodique des droits par les responsables métier ;
- comptes à privilèges (administrateurs) limités, nominatifs et surveillés ;
- règles de mot de passe et double authentification.

> Exemple : un ancien salarié dont le compte est resté actif six mois après son départ est une constatation fréquente — et grave si le compte permettait des paiements."""),
            ('Domaine 2 : la gestion des changements', """Toute modification d’un programme ou d’un paramétrage en production doit être demandée, testée, approuvée et tracée. Le développeur qui écrit le code ne devrait pas pouvoir le mettre lui-même en production. On vérifie sur échantillon que chaque changement dispose de sa demande, de ses tests et de son approbation."""),
            ('Domaines 3 et 4 : exploitation et développement', """- **Exploitation** : sauvegardes réalisées et restaurations testées, traitements planifiés surveillés, incidents suivis jusqu’à résolution.
- **Développement et acquisition** : nouveaux systèmes conçus avec les contrôles nécessaires, recette par les utilisateurs, migration des données contrôlée.

La continuité (sauvegardes, plan de reprise) rejoint le [plan de continuité d’activité](/guides/plan-continuite-activite-bia)."""),
            ('Tester les ITGC en pratique', """| Domaine | Test typique | Preuve |
| Accès | Rapprocher la liste des départs et des comptes actifs | Extraction des comptes, liste RH |
| Accès | Revue des droits faite et signée | Compte rendu de revue |
| Changements | Échantillon de mises en production | Tickets, approbations, tests |
| Exploitation | Restauration d’une sauvegarde | Rapport de test de restauration |

Ces tests se prêtent bien à l’[analyse de données](/guides/analyse-de-donnees-audit-tests) : croiser les fichiers RH et les comptes actifs prend quelques minutes."""),
        ],
        faq=[
            ('Que signifie ITGC ?', 'IT General Controls : les contrôles généraux informatiques qui encadrent les accès, les changements de programmes, l’exploitation et le développement des systèmes.'),
            ('Quel lien entre ITGC et contrôles applicatifs ?', 'Les contrôles applicatifs (règles dans un logiciel) ne sont fiables que si les ITGC empêchent de les modifier ou de les contourner.'),
            ('Quel est le test ITGC le plus courant ?', 'Le rapprochement entre la liste des départs du personnel et les comptes encore actifs, ainsi que la revue périodique des droits.'),
        ],
        retenir='Sans contrôles généraux informatiques fiables — accès, changements, exploitation — aucun contrôle automatisé ne peut être considéré comme efficace.',
        liens=['separation-des-taches-matrice', 'taille-echantillon-test-controle', 'analyse-de-donnees-audit-tests'],
        page_produit=('Habilitations et analyse de données dans Egalyx', '/audit-interne-automatise'),
    ),
    dict(
        slug='rapprochement-bancaire-controle',
        theme='controle-interne',
        titre='Rapprochement bancaire : le contrôle pas à pas',
        h1='Le rapprochement bancaire comme contrôle interne : méthode et pièges',
        description='Réaliser et contrôler un rapprochement bancaire : étapes, suspens à analyser, signes de fraude et règles de séparation des tâches.',
        intro='Le rapprochement bancaire compare le solde du compte en banque et le solde du compte banque en comptabilité, puis explique chaque écart. C’est l’un des contrôles détectifs les plus puissants contre l’erreur et la fraude… à condition d’être fait régulièrement, par la bonne personne, et de traiter les suspens.',
        sections=[
            ('Les étapes', """1. Partir du solde du relevé bancaire et du solde comptable à la même date.
2. Pointer les opérations présentes des deux côtés.
3. Lister les **suspens** : opérations en comptabilité non encore passées en banque (chèques émis non encaissés) et opérations en banque non comptabilisées (frais, prélèvements, virements reçus).
4. Vérifier que les soldes, corrigés des suspens, sont égaux.
5. Faire viser l’état de rapprochement par un responsable, avec la date."""),
            ('Analyser les suspens, pas seulement les compter', """Un rapprochement « équilibré » peut cacher un problème. Les points d’attention :

- **suspens anciens** (plus de 30 ou 60 jours) : chèque jamais encaissé, virement reçu non identifié ;
- suspens qui se répètent chaque mois pour des montants proches ;
- écritures de régularisation sans justificatif pour « faire tomber » l’écart ;
- chèques encaissés pour un montant différent de celui comptabilisé."""),
            ('Les signaux de fraude', """> Attention : la fraude classique consiste à détourner un paiement puis à masquer l’écart dans les suspens ou par une écriture d’ajustement.

Points à vérifier : bénéficiaires des virements comparés au fichier fournisseurs, chèques encaissés par un tiers différent du bénéficiaire comptable, ruptures de séquence dans les numéros de chèques, opérations entre comptes internes en fin de mois."""),
            ('Qui doit le faire ?', """La personne qui rapproche ne doit **pas** pouvoir initier ou valider les paiements, ni modifier les fiches fournisseurs. C’est une application directe de la [séparation des tâches](/guides/separation-des-taches-matrice). Dans une petite structure, le dirigeant peut lui-même relire et viser le rapprochement chaque mois."""),
            ('Fréquence et preuve', """Au minimum mensuel ; hebdomadaire voire quotidien pour les comptes très mouvementés. La preuve du contrôle est l’état de rapprochement daté et visé, avec l’analyse des suspens. Pour le tester, on suit la méthode du [test de contrôle clé](/guides/tester-efficacite-controle-cle) sur quelques mois tirés au hasard."""),
        ],
        faq=[
            ('À quelle fréquence faire un rapprochement bancaire ?', 'Au moins une fois par mois, plus souvent pour les comptes très mouvementés.'),
            ('Qu’est-ce qu’un suspens bancaire ?', 'C’est une opération enregistrée d’un seul côté — en comptabilité ou en banque — à la date du rapprochement, comme un chèque émis non encore encaissé.'),
            ('Qui ne doit pas faire le rapprochement ?', 'Une personne qui peut initier ou valider des paiements, ou modifier les coordonnées bancaires des tiers.'),
        ],
        retenir='Un rapprochement bancaire utile est mensuel, fait par une personne sans accès aux paiements, visé par un responsable, et chaque suspens ancien est expliqué.',
        liens=['controle-preventif-detectif-correctif', 'controle-interne-caisse-especes', 'separation-des-taches-matrice'],
        page_produit=('Analyse des écritures dans Egalyx', '/audit-interne-automatise'),
    ),
    dict(
        slug='delegation-de-pouvoirs-signature',
        theme='controle-interne',
        titre='Délégation de pouvoirs et de signature : bonnes règles',
        h1='Délégations de pouvoirs et de signature : les règles d’un dispositif maîtrisé',
        description='Différence entre délégation de pouvoirs et de signature, contenu d’un tableau des délégations, plafonds et contrôles pour éviter les dépassements.',
        intro='Qui peut engager l’entreprise, jusqu’à quel montant, pour quel type d’opération ? Sans réponse écrite, chacun décide selon l’urgence, et les dépassements ne se voient qu’au moment du problème. Un tableau des délégations clair est un contrôle préventif de base.',
        sections=[
            ('Délégation de pouvoirs ou de signature ?', """- La **délégation de pouvoirs** transfère une partie des responsabilités du dirigeant à un collaborateur, qui agit alors en son nom propre et en porte la responsabilité, y compris pénale dans certains domaines (sécurité, environnement). Elle suppose que le délégataire ait la compétence, l’autorité et les moyens.
- La **délégation de signature** autorise seulement à signer au nom du délégant, qui reste responsable.

Les deux doivent être écrites, précises, acceptées et datées."""),
            ('Le tableau des délégations', """Il récapitule, par type d’opération, qui peut décider et jusqu’à quel montant :

| Opération | Jusqu’à 5 M | De 5 à 50 M | Au-delà de 50 M |
| Achat de fournitures | Chef de service | Directeur | Directeur général |
| Octroi de crédit | Chargé de clientèle | Comité d’agence | Comité de crédit |
| Remise de pénalités | Responsable recouvrement | Directeur | Comité |

Les montants sont des exemples à adapter à votre taille et à votre devise."""),
            ('Les pièges classiques', """- **Fractionnement** : découper un achat en plusieurs commandes sous le seuil. L’[analyse de données](/guides/analyse-de-donnees-audit-tests) le repère facilement.
- Délégations jamais mises à jour après un départ ou une réorganisation.
- Intérims non formalisés : pendant les congés, qui signe ?
- Écart entre le tableau et le **paramétrage du logiciel** : le système accepte des validations que le tableau interdit."""),
            ('Les contrôles associés', """- Le paramétrage des circuits de validation dans les logiciels reprend exactement le tableau.
- Une revue périodique compare un échantillon d’opérations aux pouvoirs du signataire.
- Les banques reçoivent la liste à jour des signataires autorisés à chaque changement.

Ces contrôles s’inscrivent dans la [séparation des tâches](/guides/separation-des-taches-matrice) et le [référentiel COSO](/guides/coso-2013-17-principes) (activités de contrôle)."""),
        ],
        faq=[
            ('Quelle différence entre délégation de pouvoirs et délégation de signature ?', 'La délégation de pouvoirs transfère la responsabilité au délégataire ; la délégation de signature lui permet seulement de signer au nom du délégant, qui reste responsable.'),
            ('Comment détecter un fractionnement d’achats ?', 'En recherchant, sur une période courte, plusieurs commandes au même fournisseur dont les montants sont juste sous un seuil de validation.'),
            ('Faut-il mettre à jour les délégations après un départ ?', 'Oui, immédiatement, ainsi que la liste des signataires transmise aux banques et les droits dans les logiciels.'),
        ],
        retenir='Écrivez qui décide quoi et jusqu’à quel montant, alignez les logiciels et les banques sur ce tableau, et contrôlez régulièrement les fractionnements et dépassements.',
        liens=['separation-des-taches-matrice', 'controle-interne-achats-procure-to-pay', 'coso-2013-17-principes'],
        page_produit=('Contrôle interne dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='coso-2013-17-principes',
        theme='controle-interne',
        titre='COSO 2013 : les 5 composantes et 17 principes',
        h1='COSO 2013 : les cinq composantes et les dix-sept principes, simplement',
        description='Le référentiel COSO 2013 expliqué : cinq composantes, dix-sept principes, et comment s’en servir pour évaluer un dispositif de contrôle interne.',
        intro='Le COSO est le référentiel de contrôle interne le plus utilisé dans le monde. Sa version 2013 organise le contrôle interne en cinq composantes déclinées en dix-sept principes. Les connaître permet d’évaluer un dispositif de façon structurée et de parler le même langage que les auditeurs et les régulateurs.',
        sections=[
            ('La définition du COSO', """Le contrôle interne est un processus mis en œuvre par la gouvernance, la direction et le personnel, destiné à fournir une **assurance raisonnable** quant à la réalisation d’objectifs liés aux opérations, au reporting et à la conformité. « Raisonnable » et non absolue : aucun dispositif n’élimine tout risque."""),
            ('Les cinq composantes et leurs principes', """| Composante | Principes (numéros) |
| Environnement de contrôle | 1 intégrité et éthique ; 2 surveillance par l’organe de gouvernance ; 3 structure, pouvoirs et responsabilités ; 4 compétence ; 5 responsabilisation |
| Évaluation des risques | 6 objectifs clairs ; 7 identification et analyse des risques ; 8 risque de fraude ; 9 changements significatifs |
| Activités de contrôle | 10 choix des contrôles ; 11 contrôles informatiques généraux ; 12 politiques et procédures |
| Information et communication | 13 information pertinente ; 14 communication interne ; 15 communication externe |
| Pilotage | 16 évaluations continues ou ponctuelles ; 17 communication des déficiences |"""),
            ('Comment s’en servir concrètement', """Pour évaluer votre dispositif, prenez les dix-sept principes comme grille :

1. Pour chaque principe, listez les éléments qui le mettent en œuvre (code de conduite, comité d’audit, cartographie, procédures…).
2. Évaluez s’ils sont **présents** (ils existent) et **fonctionnels** (ils marchent en pratique).
3. Notez les déficiences et leur gravité.

Le COSO exige que les cinq composantes soient présentes, fonctionnelles et opèrent **ensemble**."""),
            ('Les principes souvent négligés', """- **Principe 8, risque de fraude** : rarement traité à part ; le [triangle de la fraude](/guides/triangle-de-la-fraude-cressey) aide à l’aborder.
- **Principe 9, changements significatifs** : nouvelle activité, nouveau système, réorganisation sont autant de moments où les contrôles se perdent.
- **Principe 11, contrôles informatiques** : voir les [ITGC](/guides/itgc-controles-generaux-informatiques).
- **Principe 17, communication des déficiences** : les faiblesses doivent remonter à temps à ceux qui peuvent agir."""),
            ('COSO 2013 et COSO ERM', """Le COSO 2013 porte sur le contrôle interne. Le COSO ERM (version 2017) porte sur la gestion des risques de l’entreprise dans son ensemble et intègre la stratégie et l’[appétence au risque](/guides/appetence-au-risque-definition). Les deux sont complémentaires."""),
        ],
        faq=[
            ('Combien de principes compte le COSO 2013 ?', 'Dix-sept principes, répartis entre cinq composantes : environnement de contrôle, évaluation des risques, activités de contrôle, information et communication, pilotage.'),
            ('Le COSO est-il obligatoire ?', 'Ce n’est pas une loi, mais il sert de référence à de nombreux régulateurs, auditeurs et réglementations ; l’utiliser facilite l’évaluation et le dialogue.'),
            ('Quelle différence entre COSO 2013 et COSO ERM ?', 'Le COSO 2013 traite du contrôle interne ; le COSO ERM traite de la gestion des risques à l’échelle de l’entreprise, en lien avec la stratégie et l’appétence au risque.'),
        ],
        retenir='Le COSO 2013, c’est cinq composantes et dix-sept principes à utiliser comme grille : chacun doit être présent, fonctionnel, et l’ensemble doit opérer de façon cohérente.',
        liens=['deficience-controle-interne-classement', 'appetence-au-risque-definition', 'triangle-de-la-fraude-cressey'],
        page_produit=('Référentiels dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='fiche-de-controle-modele',
        theme='controle-interne',
        titre='Fiche de contrôle : modèle et rubriques indispensables',
        h1='Rédiger une fiche de contrôle : modèle et rubriques indispensables',
        description='Les rubriques d’une fiche de contrôle bien rédigée : objectif, risque couvert, exécutant, fréquence, mode opératoire, preuve et traitement des anomalies.',
        intro='Un contrôle mal décrit est un contrôle qui varie selon la personne qui l’exécute, et qu’on ne peut ni tester ni transmettre. La fiche de contrôle fixe ce qui doit être fait, par qui, quand, et ce qui doit rester comme preuve. Voici les rubriques à ne pas oublier.',
        sections=[
            ('Les rubriques essentielles', """| Rubrique | Contenu |
| Référence et intitulé | Code unique, nom court et parlant |
| Processus et risque couvert | Le lien avec la cartographie des risques |
| Objectif | Ce que le contrôle doit garantir, en une phrase |
| Type | Préventif ou détectif, manuel ou automatisé |
| Exécutant et suppléant | Fonction, pas seulement le nom |
| Fréquence | À chaque opération, quotidienne, mensuelle… |
| Population et seuil | Ce qui est contrôlé : tout, ou au-dessus d’un montant |
| Mode opératoire | Les étapes, concrètement |
| Preuve | Ce qui reste : visa, rapport, trace système |
| Traitement des anomalies | Qui est prévenu, sous quel délai |"""),
            ('Écrire un mode opératoire utilisable', """Décrivez le contrôle comme si un remplaçant devait l’exécuter demain :

- partir d’une source précise (« l’état des virements émis du mois, extrait du logiciel de trésorerie ») ;
- dire ce qu’on compare à quoi ;
- donner le seuil de tolérance ;
- dire ce qu’on fait de l’écart.

> Exemple : « Chaque lundi, le contrôleur compare la liste des fournisseurs créés ou modifiés la semaine précédente aux demandes signées. Tout écart est signalé au directeur financier le jour même. »"""),
            ('La preuve, souvent oubliée', """Sans preuve, le contrôle n’existe pas pour l’auditeur. La fiche doit préciser **où** la preuve est conservée et **combien de temps**. Une signature sur un document papier non daté, une case cochée sans référence au contenu contrôlé ne suffisent pas. Préférez une trace qui montre ce qui a été regardé."""),
            ('Rattacher la fiche au reste du dispositif', """Chaque fiche est reliée à un ou plusieurs risques de la [cartographie](/guides/registre-des-risques-modele), et ses résultats alimentent les [campagnes de tests](/guides/tester-efficacite-controle-cle). Indiquez aussi sa nature [préventive ou détective](/guides/controle-preventif-detectif-correctif) : c’est ce qui permet de vérifier qu’un risque majeur est couvert des deux côtés."""),
        ],
        faq=[
            ('Que doit contenir une fiche de contrôle ?', 'Au minimum : le risque couvert, l’objectif, l’exécutant, la fréquence, la population contrôlée, le mode opératoire, la preuve à conserver et le traitement des anomalies.'),
            ('Pourquoi décrire la preuve du contrôle ?', 'Parce qu’un contrôle sans preuve ne peut pas être testé ; la fiche doit dire ce qui reste et où c’est conservé.'),
            ('Faut-il nommer une personne ou une fonction ?', 'Une fonction, avec un suppléant : le contrôle doit survivre aux absences et aux départs.'),
        ],
        retenir='Une bonne fiche de contrôle permet à un remplaçant de l’exécuter et à un auditeur de la tester : risque, mode opératoire, fréquence, preuve et traitement des écarts.',
        liens=['tester-efficacite-controle-cle', 'controle-preventif-detectif-correctif', 'registre-des-risques-modele'],
        page_produit=('Fiches de contrôle dans Egalyx', '/controle-interne-logiciel-pme'),
    ),
    dict(
        slug='deficience-controle-interne-classement',
        theme='controle-interne',
        titre='Déficience de contrôle interne : comment la classer',
        h1='Déficience de contrôle interne : évaluer sa gravité et décider quoi faire',
        description='Distinguer déficience simple, significative et faiblesse majeure ; critères de gravité, exemples et communication à la direction et au comité.',
        intro='Toutes les anomalies trouvées lors des tests ne se valent pas. Classer correctement une déficience permet de concentrer l’attention de la direction et du comité d’audit sur ce qui compte, et d’éviter de noyer les sujets graves dans une liste de détails.',
        sections=[
            ('Trois niveaux de gravité', """Le vocabulaire varie selon les référentiels, mais on distingue généralement :

- **Déficience** : un contrôle manque ou ne fonctionne pas, sans conséquence importante probable.
- **Déficience significative** : suffisamment importante pour être portée à l’attention de la gouvernance.
- **Faiblesse majeure** : il existe une possibilité raisonnable qu’une erreur ou une fraude importante ne soit ni évitée ni détectée à temps."""),
            ('Les critères pour juger', """Deux questions guident l’évaluation :

1. **Probabilité** : quelle est la probabilité que la défaillance conduise à une erreur ou une perte ?
2. **Ampleur** : quel montant ou quel impact (réglementaire, image) serait en jeu ?

Prenez aussi en compte l’existence de **contrôles compensatoires** qui limiteraient l’impact, et le cumul : plusieurs déficiences sur le même processus peuvent former ensemble une déficience significative."""),
            ('Des exemples pour se calibrer', """| Constat | Classement probable |
| Un rapprochement bancaire visé avec trois jours de retard, sans écart | Déficience |
| Comptes de salariés partis toujours actifs avec droits de paiement | Déficience significative, voire majeure |
| Aucun contrôle des créations de fournisseurs et paiements sans double validation | Faiblesse majeure |

Le classement dépend toujours du contexte : montants, volumes, autres contrôles en place."""),
            ('Communiquer la déficience', """Le [principe 17 du COSO](/guides/coso-2013-17-principes) demande que les déficiences soient communiquées **à temps** à ceux qui peuvent agir. En pratique :

- les déficiences simples vont au responsable du processus, avec un plan d’action ;
- les déficiences significatives et faiblesses majeures remontent à la direction générale et au [comité d’audit](/guides/comite-d-audit-role-missions).

Chaque déficience donne lieu à une action corrective suivie jusqu’à sa clôture : voir le [suivi des recommandations](/guides/suivi-des-recommandations-audit)."""),
        ],
        faq=[
            ('Qu’est-ce qu’une faiblesse majeure de contrôle interne ?', 'Une déficience telle qu’il existe une possibilité raisonnable qu’une erreur ou une fraude importante ne soit ni évitée ni détectée à temps.'),
            ('Comment évaluer la gravité d’une déficience ?', 'En croisant la probabilité qu’elle conduise à une erreur ou une perte et l’ampleur de cet impact, en tenant compte des contrôles compensatoires.'),
            ('À qui communiquer une déficience significative ?', 'À la direction générale et à l’organe de gouvernance, généralement le comité d’audit.'),
        ],
        retenir='Classez chaque déficience selon la probabilité et l’ampleur de l’impact, tenez compte des compensations et des cumuls, et faites remonter les plus graves au comité d’audit.',
        liens=['tester-efficacite-controle-cle', 'comite-d-audit-role-missions', 'suivi-des-recommandations-audit'],
        page_produit=('Déficiences et plans d’action dans Egalyx', '/plan-action-correctif-logiciel'),
    ),
]
