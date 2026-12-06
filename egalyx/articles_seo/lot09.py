"""Lot 9 — méthodes de l'audit interne, de la mission au comité d'audit."""

ARTICLES = [
dict(
    slug='univers-audit-construire',
    titre="Univers d'audit : comment le construire et le tenir à jour",
    description="Entités, processus, projets, systèmes : construire un univers d'audit exhaustif, au bon niveau de détail, et le maintenir à jour pour planifier les missions.",
    h1="Univers d'audit : le construire au bon niveau et le tenir à jour",
    chapo="L'univers d'audit est la liste de tout ce que l'audit interne peut auditer. C'est la base du plan d'audit : ce qui n'y figure pas ne sera jamais audité.",
    categorie='audit-interne', cible='tous',
    mots="univers d'audit, construire univers d'audit, entités auditables, cartographie audit interne",
    corps="""
## Choisir le bon découpage

Trois approches coexistent, souvent combinées :

| Approche | Éléments | Intérêt |
|---|---|---|
| par entité | filiales, directions, agences, sites | facile à comprendre, aligné sur l'organigramme |
| par processus | achats, ventes, paie, crédit, systèmes d'information | couvre les risques transversaux |
| par thème | conformité, fraude, cybersécurité, continuité | répond aux préoccupations du comité |

Une matrice entités × processus permet souvent de voir les combinaisons à risque : les achats d'une filiale récemment acquise, par exemple.

## Le bon niveau de détail

Trop fin, l'univers compte des centaines d'éléments impossibles à couvrir ; trop large, chaque élément représente une mission irréaliste. Un repère pratique : un élément de l'univers doit pouvoir être audité en une mission de deux à six semaines.

## Les informations à associer à chaque élément

- responsable (propriétaire) ;
- risques associés et leur niveau, issus de la cartographie ;
- poids (budget, chiffre d'affaires, effectifs) ;
- date et notation du dernier audit ;
- recommandations ouvertes ;
- incidents récents ;
- autres sources d'assurance (commissaires aux comptes, certifications, inspections).

## Les éléments souvent oubliés

- les projets majeurs (nouveau système, construction, fusion) ;
- les prestataires critiques et activités externalisées ;
- les systèmes d'information et la cybersécurité ;
- la culture et l'éthique ;
- les entités récemment créées ou acquises ;
- la gouvernance elle-même.

## Tenir l'univers à jour

L'univers évolue avec l'organisation : créations et fermetures d'entités, nouveaux processus, nouveaux systèmes, réorganisations. Une revue annuelle, avant la construction du plan, et une mise à jour à chaque changement significatif suffisent.

## L'intérêt d'un outil

Lorsque l'univers d'audit est relié à l'organigramme, à la cartographie des risques, aux missions passées et aux recommandations, chaque élément porte automatiquement son niveau de risque, son ancienneté d'audit et ses recommandations ouvertes. La priorisation du plan devient objective et documentée.
""",
    faq=[
        ("Combien d'éléments un univers d'audit doit-il compter ?", "Cela dépend de l'organisation ; l'important est que chaque élément corresponde à une mission réaliste et que l'ensemble couvre toute l'organisation."),
        ("L'univers doit-il inclure les filiales à l'étranger ?", "Oui, si elles entrent dans le mandat de l'audit interne du groupe."),
    ],
    modules=['audit', 'cartographie', 'multi', 'recommandations'],
    liens=['plan-audit-fonde-sur-les-risques', 'charte-audit-interne-modele', 'creer-fonction-audit-interne'],
),
dict(
    slug='lettre-de-mission-audit-modele',
    titre="Lettre de mission d'audit : contenu et modèle commenté",
    description="Objectifs, périmètre, calendrier, équipe, accès aux informations : le contenu d'une lettre de mission d'audit interne et un modèle commenté à adapter.",
    h1="Lettre de mission d'audit interne : contenu et modèle commenté",
    chapo="La lettre de mission annonce officiellement la mission d'audit à l'entité auditée. Bien rédigée, elle cadre les attentes, facilite l'accès aux informations et évite les malentendus en fin de mission.",
    categorie='audit-interne', cible='tous',
    mots="lettre de mission audit interne, modèle lettre de mission, ordre de mission audit, cadrage mission d'audit",
    corps="""
## À quoi sert la lettre de mission

- informer l'audité de la mission et de ses objectifs ;
- rappeler le mandat de l'audit interne (charte) et ses droits d'accès ;
- fixer le calendrier et les interlocuteurs ;
- éviter les surprises : ce qui est dans le périmètre, et ce qui n'y est pas.

Elle est signée par le responsable de l'audit interne et, dans certaines organisations, cosignée par la direction générale.

## Le contenu type

| Rubrique | Contenu |
|---|---|
| objet | intitulé de la mission, entité ou processus audité |
| origine | plan d'audit annuel, demande de la direction, comité d'audit |
| objectifs | ce sur quoi la mission doit donner une assurance |
| périmètre | entités, processus, période couverte, exclusions |
| calendrier | réunion d'ouverture, travaux sur place, réunion de clôture, rapport |
| équipe | chef de mission, auditeurs, superviseur |
| interlocuteurs | responsable audité, correspondant désigné |
| informations demandées | liste initiale de documents |
| droits d'accès | rappel de la charte : accès aux personnes, documents, systèmes |
| suite | rapport provisoire, réponses de l'audité, rapport définitif, suivi des recommandations |

## Un exemple d'objectifs bien formulés

« La mission a pour objectif d'apprécier la maîtrise des risques liés au processus de paiement des fournisseurs de la filiale, en particulier : la sécurité des modifications des coordonnées bancaires, la validation des paiements selon les délégations, et la prévention des doubles paiements. Elle couvre les opérations de janvier à septembre. »

Des objectifs précis orientent le programme de travail et donnent à l'audité une idée claire de ce qui sera examiné.

## Les erreurs à éviter

- des objectifs vagues (« auditer les achats ») ;
- un périmètre non borné dans le temps ;
- une liste de documents demandés interminable, envoyée sans tri ;
- un calendrier incompatible avec les échéances de l'audité (clôture comptable, période de pointe).

## La réunion d'ouverture

La lettre est complétée par une réunion d'ouverture : présentation de l'équipe, des objectifs, de la méthode, du calendrier, et écoute des préoccupations de l'audité. Une mission qui commence par un dialogue se déroule mieux.

## Industrialiser sans perdre la personnalisation

Un modèle de lettre dans l'outil d'audit, prérempli avec les informations de la mission (entité, équipe, dates, objectifs issus du plan), fait gagner du temps et garantit qu'aucune rubrique n'est oubliée. Le chef de mission ajuste ensuite les objectifs et la liste des documents.
""",
    faq=[
        ("Qui signe la lettre de mission ?", "Le responsable de l'audit interne, parfois avec la direction générale selon la charte d'audit."),
        ("Combien de temps avant la mission l'envoyer ?", "Deux à quatre semaines avant le début des travaux est une pratique courante, sauf mission inopinée."),
    ],
    modules=['audit', 'ia'],
    liens=['programme-de-travail-audit', 'charte-audit-interne-modele', 'rapport-audit-interne-structure'],
),
dict(
    slug='programme-de-travail-audit',
    titre="Programme de travail d'audit : le construire à partir des risques",
    description="Du risque au test : comment construire le programme de travail d'une mission d'audit interne, avec des objectifs de contrôle, des tests et un exemple concret.",
    h1="Programme de travail d'audit : le construire à partir des risques",
    chapo="Le programme de travail traduit les objectifs de la mission en tests concrets. Construit à partir des risques, il garantit que l'équipe passe son temps sur ce qui compte.",
    categorie='audit-interne', cible='tous',
    mots="programme de travail audit, programme d'audit interne, tests d'audit, objectifs de contrôle audit",
    corps="""
## De la prise de connaissance au programme

La prise de connaissance (entretiens, documents, données, visite) permet de comprendre le processus, d'identifier les risques et les contrôles existants. Le programme de travail en découle : pour chaque risque significatif, quels contrôles tester et comment.

## La structure d'un programme

| Colonne | Contenu |
|---|---|
| risque | l'événement redouté |
| contrôles attendus | ce qui devrait exister pour le maîtriser |
| contrôles observés | ce qui existe réellement |
| test | ce que l'auditeur va faire |
| échantillon ou donnée | population, taille, méthode |
| auditeur | qui réalise le test |
| référence | feuille de travail associée |

## Un exemple : paiements fournisseurs

| Risque | Test |
|---|---|
| paiement à un fournisseur fictif | rapprocher le fichier fournisseurs des données RH (adresses, comptes bancaires communs) |
| modification frauduleuse des coordonnées bancaires | examiner un échantillon de 25 modifications : demande écrite, contre-appel, validation |
| double paiement | analyser toutes les factures payées : même fournisseur, même montant, même référence ou dates proches |
| paiement non autorisé | vérifier sur 25 paiements la conformité aux délégations de signature |
| paiement sans service fait | vérifier sur 25 factures l'existence d'un bon de réception |

## Les types de tests

- **entretiens et observation** : comprendre et constater ;
- **cheminement** : suivre une opération de bout en bout ;
- **tests de fonctionnement** sur échantillon ;
- **analyse de données** sur toute la population ;
- **contrôles de détail** : examen de pièces justificatives ;
- **confirmations** externes ou internes.

## Réutiliser sans copier

Les programmes de travail se capitalisent : celui de l'audit des achats de l'an dernier est un bon point de départ. Mais il doit être adapté aux risques actuels, aux résultats de la prise de connaissance et aux constats précédents. Un outil qui propose des programmes types, modifiables mission par mission, combine efficacité et pertinence.

## La validation par le superviseur

Le programme est revu par le superviseur ou le responsable de l'audit avant le début des tests : couvre-t-il les objectifs de la mission ? les risques majeurs ? la charge est-elle réaliste ?
""",
    faq=[
        ("Faut-il un programme de travail pour chaque mission ?", "Oui, les normes professionnelles prévoient que les travaux de chaque mission soient planifiés et documentés."),
        ("Peut-on modifier le programme en cours de mission ?", "Oui, si de nouveaux risques apparaissent ; la modification est documentée et validée par le superviseur."),
    ],
    modules=['audit', 'analyse', 'cartographie', 'processus'],
    liens=['lettre-de-mission-audit-modele', 'feuille-de-travail-audit-documenter', 'tests-de-controle-echantillonnage', 'tests-analyse-donnees-audit-interne'],
),
dict(
    slug='feuille-de-travail-audit-documenter',
    titre="Feuille de travail d'audit : bien documenter ses tests",
    description="Objectif, source, méthode, résultat, conclusion, preuves : ce que doit contenir une feuille de travail d'audit interne pour être compréhensible et défendable.",
    h1="Feuille de travail d'audit : documenter ses tests pour qu'ils soient défendables",
    chapo="Une feuille de travail doit permettre à un auditeur expérimenté, qui n'a pas participé à la mission, de comprendre ce qui a été fait, sur quelle base, et ce que l'on en a conclu. C'est l'exigence des normes, et la protection de l'auditeur.",
    categorie='audit-interne', cible='tous',
    mots="feuille de travail audit, documentation des travaux d'audit, papiers de travail audit interne, preuves d'audit",
    corps="""
## Pourquoi documenter

- justifier les constats et les conclusions du rapport ;
- permettre la revue par le superviseur ;
- servir de base à l'évaluation de la qualité de la fonction ;
- répondre à une contestation de l'audité ;
- capitaliser pour la mission suivante.

## Le contenu d'une feuille de travail

| Rubrique | Exemple |
|---|---|
| référence | FT-ACH-04 |
| objectif du test | vérifier que les modifications de coordonnées bancaires des fournisseurs sont validées |
| source | journal des modifications du fichier fournisseurs, janvier à juin |
| population | 48 modifications |
| méthode | sélection aléatoire de 15 modifications ; vérification de la demande écrite, du contre-appel et de la validation |
| résultats | 12 conformes ; 3 sans trace de contre-appel |
| analyse | les 3 exceptions concernent le même gestionnaire, en période de congé du titulaire |
| conclusion | contrôle à améliorer ; constat C-03 |
| preuves | extraction du journal, copies des 15 dossiers |
| auteur, date | auditeur, date de réalisation |
| revue | superviseur, date, commentaires |

## Les principes de qualité

- **suffisance** : assez d'éléments pour étayer la conclusion ;
- **fiabilité** : sources identifiées, preuves originales ou extraites du système ;
- **pertinence** : le test répond à l'objectif ;
- **clarté** : compréhensible sans explication orale.

## Les erreurs fréquentes

- une conclusion sans lien explicite avec les résultats ;
- des preuves jointes sans indication de ce qu'elles démontrent ;
- l'absence de description de la population et de l'échantillon ;
- une revue du superviseur non tracée.

## Relier feuilles de travail et constats

Chaque constat du rapport doit renvoyer aux feuilles de travail qui l'étayent. Inversement, chaque feuille qui conclut à une faiblesse doit avoir donné lieu à un constat ou à une décision motivée de ne pas en faire un.

## La dématérialisation

Des feuilles de travail dans l'outil d'audit, avec pièces jointes, revue tracée, liens vers les risques testés et vers les constats, remplacent avantageusement les dossiers papier et les répertoires partagés : rien ne se perd, la revue est plus rapide et la mission suivante repart d'une base solide.
""",
    faq=[
        ("Combien de temps conserver les feuilles de travail ?", "La durée est fixée par la politique de la fonction d'audit et les règles de l'organisation ; plusieurs années sont courantes."),
        ("L'audité peut-il consulter les feuilles de travail ?", "Selon la charte et les règles internes ; en général, il a accès aux constats et aux éléments qui les étayent, pas nécessairement à l'ensemble du dossier."),
    ],
    modules=['audit', 'analyse', 'ia'],
    liens=['programme-de-travail-audit', 'rediger-constat-audit-critere-cause-consequence', 'tests-de-controle-echantillonnage', 'preuves-audit-gestion-documentaire'],
),
dict(
    slug='rediger-constat-audit-critere-cause-consequence',
    titre="Rédiger un constat d'audit : critère, cause, conséquence",
    description="Critère, constat, cause, conséquence, recommandation : la structure en cinq éléments, avec des exemples pour des constats d'audit convaincants.",
    h1="Rédiger un constat d'audit convaincant : critère, constat, cause, conséquence, recommandation",
    chapo="Un bon constat d'audit convainc l'audité d'agir. Il repose sur une structure simple, reconnue par la profession, et sur des faits précis. Voici comment l'appliquer, exemples à l'appui.",
    categorie='audit-interne', cible='tous',
    mots="rédiger constat audit, structure constat audit, critère constat cause conséquence, observation d'audit exemple",
    corps="""
## Les cinq éléments

| Élément | Question | Contenu |
|---|---|---|
| critère | qu'est-ce qui devrait être ? | règle, procédure, norme, bonne pratique |
| constat | qu'est-ce qui est ? | faits observés, chiffrés, sourcés |
| cause | pourquoi l'écart ? | origine profonde, pas le symptôme |
| conséquence | et alors ? | risque ou impact, réel ou potentiel |
| recommandation | que faire ? | action qui traite la cause |

## Un exemple avant/après

**Avant** : « Les rapprochements bancaires ne sont pas bien faits. Il faut les améliorer. »

**Après** :

- **Critère** : la procédure comptable prévoit un rapprochement mensuel de chaque compte bancaire, revu et signé par le chef comptable dans les dix jours suivant la fin du mois.
- **Constat** : sur les 36 rapprochements attendus pour les trois comptes entre janvier et décembre, 11 n'ont pas été réalisés et 14 n'ont pas été revus. Au 31 décembre, 23 opérations non rapprochées dataient de plus de trois mois, pour 42 millions de francs CFA.
- **Cause** : le poste de comptable trésorerie est resté vacant cinq mois et la tâche n'a pas été réaffectée.
- **Conséquence** : des erreurs ou détournements peuvent rester non détectés pendant plusieurs mois ; les comptes de fin d'exercice risquent d'être inexacts.
- **Recommandation** : réaffecter formellement les rapprochements en cas d'absence (suppléance), apurer les opérations anciennes avant la clôture, et faire suivre mensuellement par le directeur financier l'état des rapprochements.

## Les règles de rédaction

- **des faits, pas des opinions** : chiffres, périodes, échantillons ;
- **la cause racine** : « manque de rigueur » n'est pas une cause ; une absence de suppléance, une procédure inexistante ou un outil inadapté en sont ;
- **une conséquence proportionnée** : ni dramatisée ni minimisée ;
- **une recommandation actionnable**, qui traite la cause, avec un niveau de priorité ;
- **un ton neutre**, sans mise en cause personnelle.

## La hiérarchisation

Classez les constats (par exemple majeur, important, mineur) selon la gravité de la conséquence, et présentez-les dans cet ordre. Le lecteur doit voir immédiatement ce qui compte.

## Le dialogue avec l'audité

Partagez les constats avec l'audité avant le rapport, lors de la réunion de clôture : il peut corriger une erreur de fait, apporter un élément nouveau ou s'engager sur un plan d'action. Un constat validé dans les faits est un constat qui sera suivi.

## L'aide de l'outil

Un modèle de constat structuré en cinq rubriques, relié aux feuilles de travail et au risque concerné, transformé ensuite automatiquement en recommandation suivie, garantit la cohérence et évite les pertes d'information. L'assistant IA peut proposer un premier jet de rédaction ; l'auditeur reste maître du contenu.
""",
    faq=[
        ("Faut-il toujours une recommandation ?", "Pour un constat de faiblesse, oui ; pour une bonne pratique relevée, une simple mention dans le rapport suffit."),
        ("L'audité doit-il répondre à chaque recommandation ?", "C'est la pratique recommandée : il indique son accord, le plan d'action, le responsable et l'échéance."),
    ],
    modules=['audit', 'recommandations', 'ia', 'cartographie'],
    liens=['rapport-audit-interne-structure', 'suivi-recommandations-taux-mise-en-oeuvre', 'analyse-causes-racines-incident', 'feuille-de-travail-audit-documenter'],
),
dict(
    slug='rapport-audit-interne-structure',
    titre="Rapport d'audit interne : structure et conseils de rédaction",
    description="Synthèse, opinion, constats hiérarchisés, plan d'action de l'audité : la structure d'un rapport d'audit interne lu, compris et suivi d'effet.",
    h1="Rapport d'audit interne : une structure qui donne envie de lire et d'agir",
    chapo="Un rapport d'audit n'a de valeur que s'il est lu et suivi d'effet. Sa structure doit permettre au directeur général de comprendre l'essentiel en deux minutes, et au responsable audité de savoir exactement quoi faire.",
    categorie='audit-interne', cible='tous',
    mots="rapport d'audit interne structure, rédaction rapport audit, synthèse rapport audit, opinion d'audit",
    corps="""
## La structure recommandée

### 1. La synthèse (une page)

- objectif et périmètre en deux lignes ;
- opinion globale (par exemple : satisfaisant, à améliorer, insuffisant) ;
- trois à cinq constats majeurs ;
- points positifs relevés ;
- engagement de l'audité sur le plan d'action.

C'est souvent la seule page lue par la direction générale et le comité d'audit.

### 2. Le contexte

Organisation, chiffres clés, évolutions récentes, en quelques paragraphes.

### 3. Les constats et recommandations

Classés par ordre d'importance, chacun avec sa structure (critère, constat, cause, conséquence, recommandation), son niveau de priorité et la réponse de l'audité : accord, action prévue, responsable, échéance.

### 4. Les annexes

Méthodologie, échantillons, détail des tests, liste des personnes rencontrées.

## L'opinion globale

Une échelle de notation commune à toutes les missions permet de comparer et de suivre les entités dans le temps :

| Notation | Signification |
|---|---|
| satisfaisant | risques maîtrisés ; constats mineurs |
| à améliorer | faiblesses significatives sur certains points |
| insuffisant | faiblesses majeures exposant l'organisation |

Les critères de chaque niveau doivent être écrits dans la méthodologie de la fonction.

## Les règles de rédaction

- phrases courtes, vocabulaire de l'audité, pas de jargon d'audit ;
- des faits chiffrés plutôt que des appréciations ;
- des recommandations concrètes, priorisées et réalistes ;
- un équilibre : signaler aussi ce qui fonctionne.

## Le circuit du rapport

1. Réunion de clôture : présentation orale des constats.
2. Rapport provisoire : envoyé à l'audité pour réponses dans un délai fixé.
3. Rapport définitif : intègre les réponses et le plan d'action.
4. Diffusion : selon la charte (direction générale, audité, comité d'audit).
5. Suivi : chaque recommandation entre dans le registre de suivi.

## Réduire les délais

Le délai entre la fin des travaux et le rapport définitif est un indicateur de performance de la fonction. Les rapports produits à partir des constats déjà saisis dans l'outil, avec un modèle homogène, se finalisent en jours plutôt qu'en semaines.
""",
    faq=[
        ("Quelle longueur pour un rapport d'audit ?", "La synthèse tient en une page ; le corps dépend du nombre de constats. Un rapport de dix à vingt pages, annexes comprises, est courant."),
        ("Le rapport doit-il contenir les réponses de l'audité ?", "C'est une bonne pratique : le rapport définitif intègre les réponses et le plan d'action, ce qui engage l'audité."),
    ],
    modules=['audit', 'recommandations', 'ia', 'pilotage'],
    liens=['rediger-constat-audit-critere-cause-consequence', 'suivi-recommandations-taux-mise-en-oeuvre', 'lettre-de-mission-audit-modele'],
),
dict(
    slug='suivi-recommandations-taux-mise-en-oeuvre',
    titre="Suivi des recommandations : taux de mise en œuvre et relances",
    description="Registre unique, responsables, échéances, relances, preuves, taux de mise en œuvre : comment suivre les recommandations d'audit jusqu'à leur clôture effective.",
    h1="Suivi des recommandations d'audit : du registre au taux de mise en œuvre",
    chapo="Une recommandation non mise en œuvre annule le bénéfice d'une mission d'audit. Le suivi des recommandations est pourtant souvent le maillon faible des fonctions d'audit. Voici comment le rendre efficace.",
    categorie='audit-interne', cible='tous',
    mots="suivi des recommandations audit, taux de mise en œuvre recommandations, relance recommandations, registre des recommandations",
    corps="""
## Un registre unique, toutes origines confondues

Audit interne, commissaires aux comptes, superviseurs (Commission bancaire, CRCA, ACPR), Cour des comptes, inspection générale, bailleurs, certifications : toutes les recommandations gagnent à figurer dans un même registre, avec leur origine. La direction a ainsi une vision complète de ce qui lui est demandé.

## Les informations à suivre

| Champ | Exemple |
|---|---|
| référence et origine | REC-ACH-2026-03, audit interne |
| intitulé | mettre en place un contre-appel pour toute modification de coordonnées bancaires |
| priorité | majeure |
| responsable | directeur financier |
| échéance | 31 mars |
| statut | non commencée, en cours, réalisée, vérifiée, abandonnée |
| avancement et commentaires | point d'étape mensuel |
| preuve de réalisation | procédure signée, captures du système |

## Le cycle de suivi

1. **Engagement** : à la fin de la mission, l'audité accepte la recommandation et fixe une échéance réaliste.
2. **Relances** : automatiques avant l'échéance et en cas de retard.
3. **Déclaration de réalisation** : l'audité déclare la recommandation réalisée et joint une preuve.
4. **Vérification** : l'audit vérifie, sur pièces ou lors d'une mission de suivi, que l'action traite effectivement le constat.
5. **Clôture** : seulement après vérification.

## Les indicateurs à présenter au comité d'audit

- taux de mise en œuvre à l'échéance ;
- nombre de recommandations en retard, par ancienneté (moins de 6 mois, 6 à 12 mois, plus de 12 mois) ;
- répartition par entité et par priorité ;
- recommandations majeures en retard, nommément ;
- reports d'échéance accordés.

## Les règles qui rendent le suivi crédible

- un report d'échéance doit être demandé et justifié, pas automatique ;
- une recommandation abandonnée doit faire l'objet d'une acceptation formelle du risque par la direction ;
- une déclaration de réalisation sans preuve n'est pas une clôture ;
- les recommandations majeures en retard sont présentées au comité d'audit avec leur responsable.

## Le gain d'un outil

Relances automatiques, preuves jointes, historique des échanges, tableau de bord à jour : le suivi cesse d'être une tâche administrative qui absorbe l'équipe d'audit, et devient un levier de gouvernance. Les responsables voient eux-mêmes leurs recommandations et leurs échéances.
""",
    faq=[
        ("Quel taux de mise en œuvre viser ?", "Il n'existe pas de norme universelle ; l'essentiel est de suivre son évolution et d'expliquer les retards au comité d'audit."),
        ("Qui peut clôturer une recommandation ?", "L'audit interne, après vérification de la preuve de réalisation ; l'audité déclare, l'audit valide."),
    ],
    modules=['recommandations', 'audit', 'plans', 'pilotage'],
    liens=['logiciel-suivi-recommandations-audit', 'tableau-de-bord-comite-audit-indicateurs', 'rediger-constat-audit-critere-cause-consequence', 'plan-action-correctif-logiciel'],
),
dict(
    slug='charte-audit-interne-modele',
    titre="Charte d'audit interne : contenu et modèle conforme aux normes",
    description="Mission, indépendance, rattachement, droits d'accès, responsabilités : le contenu d'une charte d'audit interne conforme aux Normes mondiales de l'IIA de 2024.",
    h1="Charte d'audit interne : un contenu conforme aux Normes mondiales de 2024",
    chapo="La charte d'audit interne est le document fondateur de la fonction : elle définit sa mission, son indépendance et ses droits. Les Normes mondiales de l'IIA, en vigueur depuis janvier 2025, en précisent le contenu attendu.",
    categorie='audit-interne', cible='tous',
    mots="charte d'audit interne, modèle charte audit, mandat audit interne, indépendance audit interne charte",
    corps="""
## Pourquoi une charte

La charte formalise le mandat de l'audit interne, c'est-à-dire l'autorité, le rôle et les responsabilités que lui confient l'organe de gouvernance et la direction. Elle protège l'indépendance de la fonction et donne aux auditeurs une base pour accéder aux informations et aux personnes.

## Le contenu attendu

| Rubrique | Contenu |
|---|---|
| raison d'être et mandat | mission de l'audit interne, types de services (assurance, conseil) |
| engagement envers les normes | référence aux Normes mondiales d'audit interne |
| rattachement | hiérarchique au conseil ou au comité d'audit, fonctionnel à la direction générale |
| indépendance et objectivité | garanties, interdiction de responsabilités opérationnelles, déclaration des conflits |
| périmètre | toute l'organisation, filiales, activités externalisées |
| droits d'accès | accès sans restriction aux documents, systèmes, personnes et biens |
| responsabilités du responsable de l'audit | stratégie, plan, ressources, qualité, communication |
| relations avec le comité d'audit | approbation du plan, communication des résultats, entretiens sans la direction |
| déroulement des missions | lettre de mission, rapport, réponses, suivi |
| qualité | programme d'assurance et d'amélioration de la qualité, évaluations externes |
| approbation et révision | approuvée par le conseil, revue périodique |

## Les points d'attention des normes de 2024

Le domaine III des Normes mondiales (gouvernance de la fonction) précise les responsabilités de l'organe de gouvernance : approuver la charte et le mandat, s'assurer de l'indépendance et des ressources, échanger régulièrement avec le responsable de l'audit. Une charte qui ne mentionne pas ces éléments n'est plus alignée.

## Les erreurs fréquentes

- une charte approuvée il y a dix ans et jamais revue ;
- un rattachement exclusif à la direction générale, sans lien avec le conseil ;
- des droits d'accès formulés de façon restrictive ;
- l'absence de mention des missions de conseil et de leurs limites ;
- aucune référence au programme d'assurance qualité.

## La révision

La charte est revue périodiquement (par exemple tous les deux ou trois ans) et à chaque changement significatif : nouvelle organisation, nouvelles normes, nouveau périmètre. La date d'approbation et les versions successives doivent être conservées, car elles sont examinées lors des évaluations externes de la qualité.

## La faire vivre

Une charte n'est utile que si elle est connue. Présentez-la aux nouveaux dirigeants, rappelez-la dans chaque lettre de mission, et référez-vous-y en cas de difficulté d'accès à l'information.
""",
    faq=[
        ("Qui approuve la charte d'audit ?", "L'organe de gouvernance (conseil d'administration ou comité d'audit), selon les Normes mondiales."),
        ("La charte d'audit est-elle publique ?", "Elle est au minimum diffusée en interne ; certaines organisations, notamment publiques, la publient."),
    ],
    modules=['audit', 'pilotage'],
    liens=['normes-iia-2024-afrique-francophone', 'programme-assurance-qualite-audit-interne', 'creer-fonction-audit-interne', 'ohada-comite-audit-societe-anonyme'],
),
dict(
    slug='programme-assurance-qualite-audit-interne',
    titre="Programme d'assurance qualité de l'audit interne (PAQ)",
    description="Évaluations continues, autoévaluations, évaluation externe tous les cinq ans : construire le programme qualité de la fonction d'audit interne.",
    h1="Programme d'assurance et d'amélioration de la qualité de l'audit interne",
    chapo="Les normes professionnelles demandent à chaque fonction d'audit interne un programme d'assurance et d'amélioration de la qualité. C'est le moyen de démontrer qu'elle applique les normes et qu'elle progresse.",
    categorie='audit-interne', cible='tous',
    mots="programme assurance qualité audit interne, évaluation externe audit interne, autoévaluation audit interne, qualité fonction audit",
    corps="""
## Les composantes

### Les évaluations continues

Intégrées au travail quotidien : supervision des missions, revue des feuilles de travail et des rapports, indicateurs de performance, enquêtes de satisfaction auprès des audités.

### Les évaluations internes périodiques

Une autoévaluation, au moins annuelle, de la conformité de la fonction aux normes : charte, indépendance, plan, méthodologie, documentation des missions, suivi des recommandations, compétences.

### L'évaluation externe

Réalisée au moins tous les cinq ans par un évaluateur qualifié et indépendant, ou sous forme d'autoévaluation validée par un tiers indépendant.

## Les indicateurs utiles

| Indicateur | Ce qu'il mesure |
|---|---|
| taux de réalisation du plan | capacité de la fonction |
| délai entre fin des travaux et rapport définitif | réactivité |
| taux de mise en œuvre des recommandations | influence de l'audit |
| satisfaction des audités | qualité perçue |
| heures de formation par auditeur | compétences |
| part des missions revues par un superviseur | qualité interne |

## Mener l'autoévaluation annuelle

1. Reprendre les exigences des normes, domaine par domaine.
2. Pour chaque exigence, rassembler la preuve : document, dossier de mission, procès-verbal du comité.
3. Conclure : conforme, partiellement conforme, non conforme.
4. Établir un plan d'amélioration.
5. Présenter les résultats au comité d'audit.

## Préparer l'évaluation externe

L'évaluateur examinera notamment :

- la charte et son approbation ;
- les procès-verbaux du comité d'audit ;
- le plan d'audit et sa méthode ;
- un échantillon de dossiers de missions complets ;
- le suivi des recommandations ;
- les résultats des enquêtes de satisfaction ;
- les plans de formation.

Une fonction dont les missions sont documentées dans un outil structuré (lettres de mission, programmes, feuilles de travail revues, rapports, recommandations suivies) se prépare en quelques jours : l'évaluateur a accès à des dossiers complets et homogènes.

## Communiquer les résultats

Les résultats du programme qualité, et ceux de l'évaluation externe, sont communiqués à la direction générale et au comité d'audit, avec le plan d'amélioration. C'est un élément de crédibilité de la fonction.
""",
    faq=[
        ("Une petite fonction d'audit doit-elle faire une évaluation externe ?", "Les normes la prévoient pour toutes les fonctions qui s'y réfèrent ; l'autoévaluation avec validation indépendante est une option adaptée aux petites équipes."),
        ("Les enquêtes de satisfaction des audités sont-elles utiles ?", "Oui : elles éclairent la qualité perçue des missions et la relation avec les audités, et constituent une preuve pour l'évaluation."),
    ],
    modules=['audit', 'pilotage', 'recommandations'],
    liens=['charte-audit-interne-modele', 'indicateurs-performance-fonction-audit', 'normes-iia-2024-afrique-francophone'],
),
dict(
    slug='tableau-de-bord-comite-audit-indicateurs',
    titre="Tableau de bord du comité d'audit : les indicateurs clés",
    description="Risques majeurs, plan d'audit, recommandations, incidents, contrôle interne : les indicateurs à présenter au comité d'audit et un modèle de tableau de bord.",
    h1="Tableau de bord du comité d'audit : quels indicateurs présenter",
    chapo="Le comité d'audit dispose de peu de temps et doit pourtant se forger une opinion sur la maîtrise des risques. Un tableau de bord stable, synthétique et commenté est le meilleur outil pour l'y aider.",
    categorie='kri', cible='tous',
    mots="tableau de bord comité d'audit, indicateurs comité d'audit, reporting comité d'audit, rapport au comité d'audit",
    corps="""
## Les principes

- **stable** : la même structure d'une séance à l'autre, pour voir les évolutions ;
- **synthétique** : une à deux pages, avec des détails en annexe ;
- **commenté** : chaque bloc accompagné d'une phrase qui dit ce qu'il faut retenir ;
- **orienté décision** : ce qui est attendu du comité est explicite.

## Les blocs du tableau de bord

### 1. Profil de risque

Les risques majeurs, leur cotation nette, l'évolution depuis la dernière séance, les risques hors appétence.

### 2. Audit interne

| Indicateur | Exemple |
|---|---|
| avancement du plan | 7 missions réalisées sur 12 prévues |
| notation des missions | 2 satisfaisantes, 4 à améliorer, 1 insuffisante |
| constats majeurs | 3 constats majeurs, résumés |

### 3. Recommandations

Taux de mise en œuvre à l'échéance, recommandations en retard par ancienneté, recommandations majeures en retard nommées avec leur responsable.

### 4. Contrôle interne

Taux de réalisation des contrôles clés, contrôles en défaillance, principales anomalies du deuxième niveau.

### 5. Incidents

Incidents significatifs de la période, pertes, causes, actions engagées.

### 6. Conformité

Points saillants : contrôles de l'autorité, manquements, formations obligatoires, signalements reçus (sans élément identifiant).

### 7. Décisions attendues

Approbation du plan d'audit, acceptation d'un risque, arbitrage de ressources.

## Les erreurs fréquentes

- des dossiers de cinquante pages envoyés la veille ;
- des indicateurs sans comparaison avec la période précédente ;
- des tableaux sans commentaire ;
- l'absence de suivi des demandes formulées par le comité lors des séances précédentes.

## Produire le tableau de bord sans consolidation

Lorsque les données vivent dans un même outil (cartographie, missions, recommandations, contrôles, incidents), le tableau de bord du comité se génère en quelques minutes, toujours dans la même structure. Le travail de préparation se concentre sur l'analyse et les messages à faire passer, et non sur la collecte des chiffres.
""",
    faq=[
        ("Combien d'indicateurs présenter ?", "Une quinzaine d'indicateurs bien choisis suffisent ; au-delà, le comité ne peut plus les suivre."),
        ("Faut-il présenter les incidents de fraude au comité d'audit ?", "Oui, les fraudes significatives et leurs suites font partie des informations attendues par le comité."),
    ],
    modules=['pilotage', 'cartographie', 'audit', 'recommandations', 'incidents', 'controle_interne'],
    liens=['comite-audit-france-missions-code-commerce', 'ohada-comite-audit-societe-anonyme', 'suivi-recommandations-taux-mise-en-oeuvre', 'logiciel-kri-tableau-de-bord-risques'],
),
]
