"""Lot 3 — réglementation bancaire et assurance en Afrique (UMOA, CEMAC, CIMA)."""

_A_LIRE_TEXTE = "Cet article présente les grandes lignes du texte pour vous aider à organiser votre dispositif ; il ne remplace pas la lecture de la version officielle publiée par l'autorité."

ARTICLES = [
dict(
    slug='circulaire-03-2017-cb-c-controle-interne-banques-umoa',
    titre="Circulaire 03-2017/CB/C : le contrôle interne des banques",
    description="Ce qu'exige la circulaire n° 03-2017/CB/C de la Commission bancaire de l'UMOA sur le contrôle interne, et comment organiser un dispositif qui le démontre.",
    h1="Circulaire n° 03-2017/CB/C : organiser le contrôle interne d'une banque de l'UMOA",
    chapo="Adoptée le 27 septembre 2017 par la Commission bancaire de l'UMOA, la circulaire n° 03-2017/CB/C fixe le cadre du contrôle interne des établissements de crédit et des compagnies financières. Voici comment la traduire en dispositif concret. " + _A_LIRE_TEXTE,
    categorie='controle-interne', cible='afrique',
    mots="circulaire 03-2017/CB/C, contrôle interne banque UMOA, Commission bancaire UMOA contrôle interne, contrôle permanent contrôle périodique banque",
    corps="""
## Un texte d'un ensemble cohérent

La circulaire n° 03-2017/CB/C relative au contrôle interne fait partie des cinq circulaires adoptées le même jour par la Commission bancaire : gouvernance (01), administrateurs et dirigeants (02), contrôle interne (03), gestion des risques (04) et conformité (05). Elles se lisent ensemble : le contrôle interne s'appuie sur une gouvernance qui le supervise, une fonction de gestion des risques qui les mesure et une fonction conformité qui veille au respect des normes.

## Les grands principes d'un dispositif conforme

### Un dispositif adapté et proportionné

Le dispositif doit être adapté à la nature, au volume et à la complexité des activités de l'établissement. Une petite banque n'a pas les mêmes moyens qu'un groupe régional, mais toutes doivent couvrir l'ensemble de leurs activités et de leurs risques.

### Deux composantes : contrôle permanent et contrôle périodique

- **Le contrôle permanent** est exercé en continu : contrôles de premier niveau par les opérationnels et leur hiérarchie, contrôles de deuxième niveau par des fonctions dédiées, indépendantes des opérations.
- **Le contrôle périodique** (audit interne, inspection) vérifie, par des missions, la conformité des opérations, le respect des procédures et l'efficacité du contrôle permanent.

### L'indépendance des fonctions de contrôle

Les responsables des fonctions de contrôle doivent disposer de l'indépendance, de l'autorité et des moyens nécessaires, avec un accès direct aux organes de gouvernance.

### Le rôle des organes de gouvernance

Le conseil d'administration et ses comités (dont le comité d'audit) supervisent le dispositif ; la direction générale en est responsable au quotidien. L'organe délibérant est informé régulièrement des résultats des contrôles et des insuffisances relevées.

### La documentation et le reporting

Procédures écrites, traçabilité des contrôles, rapports réguliers aux organes de gouvernance et au superviseur.

## Traduire les exigences en dispositif

| Exigence | Traduction pratique |
|---|---|
| couverture de toutes les activités | référentiel de contrôles par processus et par entité |
| contrôle permanent de 1er niveau | contrôles quotidiens en agence et dans les directions, documentés |
| contrôle permanent de 2e niveau | tests par échantillonnage, constats, actions correctives |
| contrôle périodique | plan d'audit fondé sur les risques, missions, rapports |
| information des organes | tableau de bord trimestriel au comité d'audit |
| suivi des insuffisances | recommandations suivies jusqu'à leur mise en œuvre |

## Les faiblesses souvent relevées

- contrôles de premier niveau prévus dans les procédures mais non documentés ;
- deuxième niveau absorbé par des tâches opérationnelles ;
- plan d'audit non relié à une cartographie des risques à jour ;
- recommandations anciennes jamais clôturées ;
- information du conseil d'administration irrégulière ou trop générale.

## L'apport d'un outil

Un logiciel de contrôle interne ne rend pas un dispositif conforme à lui seul. Il rend en revanche visibles et démontrables les éléments que le superviseur examine : quels contrôles existent, qui les réalise, avec quels résultats, quelles anomalies ont été corrigées. Il évite surtout la reconstitution de preuves dans l'urgence avant une mission de la Commission bancaire.

## Par où commencer

1. Recenser les contrôles existants, processus par processus.
2. Les rattacher aux risques de la cartographie.
3. Définir pour chacun fréquence, responsable et preuve attendue.
4. Organiser le deuxième niveau sur les contrôles clés.
5. Mettre en place le tableau de bord destiné au comité d'audit.
""",
    faq=[
        ("La circulaire s'applique-t-elle aux systèmes financiers décentralisés ?", "Elle vise les établissements de crédit et les compagnies financières de l'UMOA. Les SFD relèvent de leur propre réglementation, qui comporte aussi des exigences de contrôle interne."),
        ("Quelle différence entre contrôle permanent et contrôle périodique ?", "Le contrôle permanent est exercé en continu par les opérationnels et des fonctions dédiées ; le contrôle périodique vérifie par des missions ponctuelles l'ensemble du dispositif, y compris le contrôle permanent."),
        ("Où trouver le texte officiel ?", "Les circulaires de la Commission bancaire sont publiées par la BCEAO et le Secrétariat général de la Commission bancaire de l'UMOA."),
    ],
    modules=['controle_interne', 'cartographie', 'audit', 'recommandations', 'pilotage', 'multi'],
    liens=['logiciel-controle-interne-banque-umoa', 'circulaire-04-2017-cb-c-gestion-risques-umoa', 'controle-premier-deuxieme-niveau', 'rapport-annuel-controle-interne-banque-umoa'],
),
dict(
    slug='circulaire-04-2017-cb-c-gestion-risques-umoa',
    titre="Circulaire 04-2017/CB/C : la gestion des risques en banque",
    description="Circulaire 04-2017/CB/C de la Commission bancaire de l'UMOA : fonction risques, cartographie, appétence et reporting attendus des banques.",
    h1="Circulaire n° 04-2017/CB/C : mettre en place la gestion des risques d'une banque de l'UMOA",
    chapo="La circulaire n° 04-2017/CB/C relative à la gestion des risques demande aux établissements de crédit de l'UMOA un dispositif complet d'identification, de mesure, de surveillance et de maîtrise des risques. " + _A_LIRE_TEXTE,
    categorie='gestion-des-risques', cible='afrique',
    mots="circulaire 04-2017/CB/C, gestion des risques banque UMOA, fonction gestion des risques banque, appétence au risque banque Afrique",
    corps="""
## L'esprit du texte

La circulaire n° 04-2017/CB/C s'inscrit dans la convergence de l'UMOA vers les standards internationaux de supervision. Elle demande que la gestion des risques soit une fonction à part entière, avec une vision globale de tous les risques de l'établissement, et pas seulement du risque de crédit.

## Les risques à couvrir

| Famille | Exemples |
|---|---|
| crédit et contrepartie | défaut des emprunteurs, concentration sur un client ou un groupe |
| marché | taux, change |
| liquidité | incapacité à faire face aux retraits ou échéances |
| opérationnel | fraude, erreurs, défaillance des systèmes, événements externes |
| non-conformité | sanctions, pertes liées au non-respect des normes |
| réputation, stratégique | atteinte à l'image, décisions inadaptées |

## Les composantes d'un dispositif solide

### Une fonction de gestion des risques indépendante

Un responsable de la gestion des risques avec l'indépendance et les moyens nécessaires, rendant compte à la direction générale et ayant accès aux organes de gouvernance.

### Une cartographie des risques

Identification de tous les risques significatifs, évaluation de leur probabilité et de leur impact, avant et après les dispositifs de maîtrise, mise à jour régulière.

### Une appétence et des limites

Le niveau de risque que l'établissement accepte de prendre, défini par l'organe délibérant, traduit en limites opérationnelles et suivi par des indicateurs.

### Une surveillance continue

Indicateurs de risque avec seuils d'alerte, collecte des incidents et des pertes, suivi des dépassements de limites.

### Un reporting aux organes de gouvernance

Information régulière du conseil d'administration et du comité des risques sur le profil de risque, les dépassements et les actions engagées.

## Le cas du risque opérationnel

C'est souvent le parent pauvre. Pourtant, fraudes en agence, erreurs de traitement, pannes informatiques et défaillances de prestataires coûtent cher aux banques de la sous-région. Une base d'incidents bien tenue, reliée à la cartographie, est la première pierre d'une gestion sérieuse du risque opérationnel.

## Les écueils à éviter

- une cartographie faite une fois pour l'inspection, jamais mise à jour ;
- une appétence au risque formulée en termes généraux, sans limites mesurables ;
- des indicateurs sans seuils ni responsables ;
- une fonction risques réduite au risque de crédit.

## Une feuille de route

1. Valider la méthode de cotation (échelles de probabilité et d'impact) avec la direction générale.
2. Construire la cartographie avec les directions, par processus.
3. Faire approuver l'appétence au risque par le conseil.
4. Définir dix à vingt indicateurs clés avec seuils.
5. Organiser la remontée des incidents.
6. Mettre en place un reporting trimestriel au comité des risques.

## Ce qu'apporte un logiciel

La cartographie, les indicateurs, les incidents et les plans d'action reliés dans un même outil : une cotation qui évolue quand un incident survient, une alerte quand un indicateur franchit son seuil, un tableau de bord pour le comité des risques sans consolidation manuelle.
""",
    faq=[
        ("La gestion des risques doit-elle être séparée du contrôle interne ?", "Les fonctions sont distinctes mais complémentaires : la gestion des risques identifie et mesure, le contrôle interne s'assure que les dispositifs de maîtrise fonctionnent. Les deux s'appuient sur la même cartographie."),
        ("Combien d'indicateurs de risque suivre ?", "Mieux vaut une vingtaine d'indicateurs pertinents, avec seuils et responsables, qu'une centaine que personne ne regarde."),
    ],
    modules=['cartographie', 'kri', 'incidents', 'plans', 'pilotage'],
    liens=['circulaire-03-2017-cb-c-controle-interne-banques-umoa', 'appetence-au-risque-definir', 'seuils-kri-alerte', 'gestion-risques-banques-afrique-ouest'],
),
dict(
    slug='circulaire-05-2017-cb-c-conformite-banques-umoa',
    titre="Circulaire 05-2017/CB/C : la fonction conformité en banque",
    description="Fonction conformité, cartographie des risques de non-conformité, contrôles et reporting : ce que prévoit la circulaire n° 05-2017/CB/C de l'UMOA.",
    h1="Circulaire n° 05-2017/CB/C : organiser la fonction conformité d'une banque de l'UMOA",
    chapo="La circulaire n° 05-2017/CB/C de la Commission bancaire de l'UMOA porte sur la gestion de la conformité aux normes en vigueur. Elle fait de la conformité une fonction structurée, avec ses outils et son reporting. " + _A_LIRE_TEXTE,
    categorie='conformite', cible='afrique',
    mots="circulaire 05-2017/CB/C, conformité banque UMOA, fonction conformité banque Afrique, risque de non-conformité",
    corps="""
## Qu'est-ce que le risque de non-conformité ?

C'est le risque de sanction judiciaire, administrative ou disciplinaire, de perte financière ou d'atteinte à la réputation résultant du non-respect des dispositions législatives et réglementaires, des normes professionnelles et déontologiques ou des instructions des organes de gouvernance. Pour une banque, il couvre notamment la lutte contre le blanchiment, la protection de la clientèle, la réglementation des changes, la protection des données et l'éthique.

## Les attentes envers la fonction conformité

### Une fonction identifiée et indépendante

Un responsable de la conformité doté de l'autorité, des ressources et de l'accès à l'information nécessaires, rendant compte à la direction générale et ayant accès aux organes de gouvernance.

### Une connaissance à jour des normes

Une veille réglementaire organisée : identification des textes nouveaux (circulaires de la Commission bancaire, instructions de la BCEAO, lois nationales), analyse de leur impact, diffusion aux métiers.

### Une cartographie des risques de non-conformité

Par activité et par processus : quelles normes s'appliquent, quel risque de manquement, quels dispositifs de maîtrise.

### Des contrôles de conformité

Un plan de contrôle qui vérifie l'application effective des règles, avec documentation des résultats et suivi des actions correctives.

### Le conseil et la formation

Avis de conformité sur les nouveaux produits et les opérations sensibles, formation régulière des collaborateurs.

### Le reporting

Information régulière de la direction générale et du conseil d'administration sur l'état de la conformité, les manquements constatés et les actions engagées.

## Organiser le travail au quotidien

| Activité | Livrable |
|---|---|
| veille | fiche d'analyse par texte, décision d'applicabilité |
| cartographie | risques de non-conformité cotés par activité |
| contrôles | plan annuel, fiches de contrôle, résultats |
| avis | avis écrits sur nouveaux produits et opérations |
| formation | campagnes, attestations, taux de réalisation |
| incidents | manquements déclarés, analysés, corrigés |
| reporting | rapport périodique aux organes de gouvernance |

## La lutte contre le blanchiment, pilier de la conformité

Connaissance du client, vigilance proportionnée au risque, criblage des listes de sanctions, détection des opérations atypiques, déclarations de soupçon à la cellule nationale de traitement des informations financières (CENTIF) : ce volet mobilise une grande partie des ressources. Il s'appuie sur la loi nationale (en Côte d'Ivoire, l'ordonnance n° 2023-875 du 23 novembre 2023) et sur les textes communautaires.

## Les difficultés fréquentes

- une veille réalisée par une seule personne, sans traçabilité des décisions ;
- des contrôles de conformité confondus avec ceux du contrôle interne, ou réalisés deux fois ;
- une formation obligatoire sans suivi des attestations ;
- un reporting trop qualitatif pour être utile au conseil.

## Ce qu'apporte un outil partagé

La conformité gagne à travailler dans le même outil que la gestion des risques et le contrôle interne : le risque de non-conformité apparaît dans la cartographie générale, les contrôles ne sont pas faits deux fois, et l'audit interne peut évaluer la fonction sur des données fiables.
""",
    faq=[
        ("La conformité peut-elle être rattachée au contrôle interne ?", "L'organisation varie selon la taille de l'établissement ; l'essentiel est que la fonction dispose d'un responsable identifié, d'une indépendance suffisante et d'un accès aux organes de gouvernance."),
        ("Comment prouver que les collaborateurs ont été formés ?", "Par des campagnes de formation tracées : contenu, participants, résultats aux quiz et attestations datées."),
    ],
    modules=['conformite', 'lcbft', 'cartographie', 'controle_interne', 'elearning', 'pilotage'],
    liens=['logiciel-conformite-reglementaire-choisir', 'lbc-ft-cote-divoire-ordonnance-2023-875', 'veille-reglementaire-organiser', 'formation-conformite-e-learning-obligatoire'],
),
dict(
    slug='circulaire-01-2017-cb-c-gouvernance-banques-umoa',
    titre="Circulaire 01-2017/CB/C : la gouvernance des banques UMOA",
    description="Conseil d'administration, comités spécialisés, fonctions de contrôle : les exigences de gouvernance de la circulaire n° 01-2017/CB/C de l'UMOA.",
    h1="Circulaire n° 01-2017/CB/C : la gouvernance des établissements de crédit de l'UMOA",
    chapo="La circulaire n° 01-2017/CB/C relative à la gouvernance place le conseil d'administration au centre de la surveillance des risques et du contrôle interne. Voici ce qu'elle change pour les administrateurs et les fonctions de contrôle. " + _A_LIRE_TEXTE,
    categorie='gouvernance-rse', cible='afrique',
    mots="circulaire 01-2017/CB/C, gouvernance banque UMOA, conseil d'administration banque, comité d'audit comité des risques banque",
    corps="""
## Pourquoi la gouvernance est au cœur de la supervision

Les crises bancaires ont presque toujours une origine de gouvernance : prises de risque non contrôlées, conflits d'intérêts, conseil peu informé. La circulaire n° 01-2017/CB/C répond à ces faiblesses en précisant les responsabilités de l'organe délibérant et de la direction générale.

## Les principes clés

### Un conseil d'administration responsable

Le conseil définit la stratégie, approuve l'appétence au risque, supervise le dispositif de contrôle interne et de gestion des risques, et s'assure de l'efficacité des fonctions de contrôle. Il doit disposer d'une information suffisante, régulière et fiable pour exercer ce rôle.

### Des administrateurs compétents et disponibles

Compétence collective adaptée aux activités, présence d'administrateurs indépendants, prévention des conflits d'intérêts. La circulaire n° 02-2017/CB/C précise les conditions d'exercice des fonctions d'administrateurs et de dirigeants.

### Des comités spécialisés

Comité d'audit, comité des risques, et selon la taille, comité des rémunérations ou de nomination : ils préparent les travaux du conseil sur leurs domaines.

### Des fonctions de contrôle avec un accès direct

Audit interne, gestion des risques et conformité doivent pouvoir rendre compte au conseil ou à ses comités, sans filtre de la direction générale.

## Ce que doit recevoir le conseil

| Information | Fréquence indicative | Source |
|---|---|---|
| profil de risque et respect de l'appétence | trimestrielle | gestion des risques |
| résultats du contrôle permanent | trimestrielle | contrôle permanent |
| synthèse des missions d'audit | à chaque comité d'audit | audit interne |
| recommandations en retard | à chaque comité d'audit | audit interne |
| état de la conformité et manquements | semestrielle | conformité |
| incidents significatifs | dès survenance, puis en synthèse | gestion des risques |

## Les difficultés concrètes

- des dossiers de conseil volumineux mais peu exploitables ;
- des comités d'audit qui découvrent les recommandations anciennes lors des inspections ;
- une information sur les risques trop technique pour des administrateurs non spécialistes ;
- des délais de production des rapports incompatibles avec le calendrier des comités.

## Rendre l'information utile aux administrateurs

1. Un tableau de bord court, toujours dans le même format, d'un comité à l'autre.
2. Des indicateurs avec seuils et tendances, pas seulement des valeurs.
3. Une synthèse rédigée qui dit ce qui va bien, ce qui ne va pas et ce qui est attendu du conseil.
4. Les pièces détaillées disponibles pour qui veut approfondir.

## L'apport d'un outil

Quand risques, contrôles, audits et recommandations sont dans le même outil, le rapport au comité d'audit se produit en quelques minutes à partir de données à jour, au lieu de plusieurs jours de consolidation. Les administrateurs reçoivent une information homogène et comparable d'une séance à l'autre.
""",
    faq=[
        ("Le comité d'audit et le comité des risques peuvent-ils être fusionnés ?", "Cela dépend de la taille de l'établissement et du texte applicable ; vérifiez les dispositions exactes de la circulaire et les attentes du superviseur."),
        ("Les administrateurs doivent-ils avoir accès à l'outil de gestion des risques ?", "Ce n'est pas nécessaire : un rapport synthétique produit depuis l'outil répond mieux à leur besoin."),
    ],
    modules=['pilotage', 'cartographie', 'audit', 'recommandations', 'controle_interne'],
    liens=['tableau-de-bord-comite-audit-indicateurs', 'comite-des-risques-role', 'gouvernance-conseil-administration-risques', 'circulaire-03-2017-cb-c-controle-interne-banques-umoa'],
),
dict(
    slug='reglement-cobac-r-2016-04-controle-interne',
    titre="Règlement COBAC R-2016/04 : contrôle interne en CEMAC",
    description="Banques et holdings financières de la CEMAC : les principes du règlement COBAC R-2016/04 sur le contrôle interne et comment s'organiser pour les respecter.",
    h1="Règlement COBAC R-2016/04 : le contrôle interne des banques de la CEMAC",
    chapo="En Afrique centrale, le règlement COBAC R-2016/04 relatif au contrôle interne dans les établissements de crédit et les holdings financières a remplacé le règlement R-2001/07. Il a réorienté le dispositif vers une approche fondée sur les risques. " + _A_LIRE_TEXTE,
    categorie='controle-interne', cible='afrique',
    mots="règlement COBAC R-2016/04, contrôle interne banque CEMAC, COBAC contrôle interne, contrôle interne Cameroun Gabon Congo banque",
    corps="""
## Le contexte

La Commission bancaire de l'Afrique centrale (COBAC) supervise les établissements de crédit des six États de la CEMAC : Cameroun, Centrafrique, Congo, Gabon, Guinée équatoriale et Tchad. Le règlement R-2001/07 sur le contrôle interne avait fait l'objet d'une évaluation critique dix ans après son entrée en vigueur ; la réforme a abouti au règlement R-2016/04, qui étend le champ aux holdings financières et renforce l'approche par les risques.

## Les axes du dispositif

### Un système de contrôle interne complet

Contrôle des opérations et des procédures internes, organisation comptable et traitement de l'information, systèmes de mesure, de surveillance et de maîtrise des risques, documentation et information.

### Des niveaux de contrôle distincts

Contrôles permanents réalisés par les opérationnels et par des fonctions indépendantes, contrôle périodique par l'audit interne : la séparation des fonctions est une exigence constante.

### La mesure et la surveillance des risques

Crédit, marché, liquidité, taux, opérationnel, non-conformité : chaque risque significatif doit être identifié, mesuré, encadré par des limites et suivi.

### L'implication des organes

L'organe délibérant et l'organe exécutif sont responsables du dispositif ; ils reçoivent une information régulière sur les résultats des contrôles et les risques.

### Le rapport annuel

La COBAC demande depuis longtemps un rapport annuel sur l'exécution du contrôle interne, la mesure et la surveillance des risques ; un canevas indicatif en précise le contenu attendu.

## Les difficultés observées dans la zone

- des procédures écrites mais anciennes, non mises à jour après les évolutions des systèmes ;
- un contrôle permanent insuffisamment documenté ;
- des fonctions de contrôle cumulant des tâches opérationnelles ;
- des systèmes d'information qui compliquent la production d'indicateurs fiables.

## Organiser le dispositif

| Chantier | Livrable |
|---|---|
| procédures | manuel à jour, par processus |
| cartographie des risques | risques cotés, propriétaires désignés |
| référentiel de contrôles | contrôles par risque, fréquence, preuve attendue |
| contrôle permanent | résultats documentés, anomalies suivies |
| audit interne | plan fondé sur les risques, missions, recommandations |
| reporting | tableau de bord trimestriel, rapport annuel |

## Ce qu'apporte un logiciel commun

Une banque présente dans plusieurs pays de la CEMAC, ou un groupe présent à la fois en CEMAC et en UMOA, gagne à structurer ses contrôles dans un outil unique, avec des références réglementaires différentes selon les filiales. Les données du rapport annuel sont alors disponibles en continu, et non reconstituées en fin d'exercice.

## Premiers pas

Commencez par les processus les plus exposés (crédit, caisse, moyens de paiement, systèmes d'information), avec un nombre limité de contrôles clés réellement réalisés, avant d'élargir.
""",
    faq=[
        ("Le règlement s'applique-t-il aux établissements de microfinance ?", "La microfinance en CEMAC a sa propre réglementation ; les principes de contrôle interne y sont proches, mais vérifiez les textes applicables à votre catégorie."),
        ("Un groupe présent en UMOA et en CEMAC peut-il avoir un seul outil ?", "Oui : chaque filiale rattache ses contrôles à ses propres textes, et le groupe consolide."),
    ],
    modules=['controle_interne', 'cartographie', 'audit', 'kri', 'pilotage', 'multi'],
    liens=['logiciel-grc-afrique-francophone', 'rapport-annuel-controle-interne-banque-umoa', 'afrique-centrale-cemac-gestion-risques'],
),
dict(
    slug='cima-article-331-15-controle-interne-assurances',
    titre="Article 331-15 du Code CIMA : la réforme de décembre 2024",
    description="Le règlement CIMA du 17 décembre 2024 réécrit l'article 331-15 : contrôle interne, surveillance et maîtrise des risques des assureurs. Ce qu'il faut revoir.",
    h1="Article 331-15 du Code CIMA : ce que change la réforme de décembre 2024 pour les assureurs",
    chapo="Le règlement n° 009/CIMA/PCMA/CE/SG/2024, adopté à Abidjan le 17 décembre 2024, a modifié l'article 331-15 du Code des assurances. Le texte vise désormais le dispositif de contrôle interne, de surveillance et de maîtrise des risques. " + _A_LIRE_TEXTE,
    categorie='conformite', cible='afrique',
    mots="article 331-15 code CIMA, règlement 009 CIMA 2024, contrôle interne assurance CIMA, maîtrise des risques assurance Afrique",
    corps="""
## D'où l'on part

Depuis une décision du Conseil des ministres de 2009, l'article 331-15 imposait à toute entreprise d'assurance d'un État membre de la CIMA un dispositif permanent de contrôle interne, adapté à la nature, à l'importance et à la complexité de ses activités, avec un suivi périodique de l'application et de l'efficacité des procédures. L'article 331-16 prévoit un rapport sur le contrôle interne approuvé au moins annuellement par le conseil d'administration et transmis au ministre chargé des assurances.

## Ce que change la nouvelle écriture

Le titre même de l'article évolue : il ne porte plus seulement sur le contrôle interne, mais sur le dispositif de contrôle interne, de surveillance et de maîtrise des risques. Pour les compagnies, cela signifie concrètement que la gestion des risques doit être organisée et démontrée au même titre que le contrôle interne : identification, évaluation, surveillance et traitement des risques, avec un reporting aux organes de gouvernance.

## Les chantiers à ouvrir

### 1. Formaliser la cartographie des risques

Par processus : souscription, tarification, gestion des contrats, sinistres, réassurance, placements, distribution, systèmes d'information. Chaque risque coté avant et après les dispositifs de maîtrise.

### 2. Relier contrôles et risques

Chaque contrôle doit couvrir un risque identifié. Les contrôles sans risque associé sont souvent inutiles ; les risques sans contrôle sont des zones de faiblesse.

### 3. Mettre en place une surveillance

Indicateurs de risque avec seuils : taux de sinistralité, délais de règlement, primes impayées, dépassements de délégation, incidents informatiques.

### 4. Collecter les incidents

Fraudes, erreurs, réclamations significatives : une base d'incidents alimente la cotation des risques et montre la vie réelle du dispositif.

### 5. Adapter le rapport annuel

Le rapport approuvé par le conseil doit refléter le nouveau périmètre : contrôle interne, surveillance et maîtrise des risques.

## Un tableau de correspondance utile

| Attente | Élément de preuve |
|---|---|
| dispositif adapté aux activités | cartographie par processus, référentiel de contrôles |
| suivi périodique | plan de contrôle, résultats datés |
| surveillance des risques | indicateurs, seuils, alertes |
| maîtrise des risques | plans d'action, responsables, échéances |
| information du conseil | rapport annuel, tableaux de bord |

## Les erreurs à éviter

- réécrire le rapport annuel sans changer le dispositif ;
- confier la gestion des risques à une personne isolée sans relais dans les directions ;
- multiplier les indicateurs sans seuils ni responsables.

## Calendrier conseillé

Faites un diagnostic d'écart entre votre dispositif actuel et le texte, présentez-le à votre comité d'audit, puis planifiez les chantiers sur l'exercice, de façon à ce que le prochain rapport annuel reflète le dispositif renforcé.
""",
    faq=[
        ("Où consulter le règlement de décembre 2024 ?", "Les textes de la CIMA sont publiés par le Secrétariat général de la CIMA ; vérifiez la version officielle avant d'en tirer des conclusions pour votre compagnie."),
        ("Le rapport annuel doit-il être approuvé par le conseil d'administration ?", "Oui, l'article 331-16 prévoit une approbation au moins annuelle par le conseil d'administration et une transmission au ministre en charge des assurances."),
    ],
    modules=['cartographie', 'controle_interne', 'kri', 'incidents', 'plans', 'pilotage'],
    liens=['logiciel-grc-assurance-cima', 'rapport-annuel-controle-interne-assurance-cima', 'gestion-risques-assurance-afrique'],
),
dict(
    slug='rapport-annuel-controle-interne-assurance-cima',
    titre="Rapport annuel de contrôle interne d'un assureur CIMA",
    description="Contenu, données à rassembler, calendrier et pièges : préparer le rapport annuel sur le contrôle interne exigé des compagnies d'assurance de la zone CIMA.",
    h1="Rapport annuel sur le contrôle interne d'une compagnie d'assurance CIMA : le préparer sans stress",
    chapo="Chaque année, le conseil d'administration d'une compagnie d'assurance de la zone CIMA approuve un rapport sur le contrôle interne. Bien préparé, ce rapport devient un outil de pilotage ; improvisé, il devient un exercice de rédaction stérile.",
    categorie='controle-interne', cible='afrique',
    mots="rapport contrôle interne assurance, article 331-16 code CIMA, rapport annuel contrôle interne CIMA, conseil d'administration assurance contrôle interne",
    corps="""
## Le cadre

L'article 331-16 du Code des assurances de la CIMA prévoit que le conseil d'administration approuve, au moins annuellement, un rapport sur le contrôle interne, transmis au ministre en charge du secteur des assurances. Ce rapport rend compte du dispositif et de son efficacité, notamment de la compétence et de l'expérience des équipes chargées de le mettre en œuvre et des suites données aux insuffisances relevées.

Depuis la réécriture de l'article 331-15 en décembre 2024, le dispositif à décrire couvre explicitement la surveillance et la maîtrise des risques.

## Une structure de rapport claire

1. **Organisation du dispositif** : acteurs, rattachements, moyens, évolutions de l'année.
2. **Cartographie des risques** : principaux risques, évolution de leur cotation, risques nouveaux.
3. **Contrôle permanent** : contrôles prévus et réalisés, taux de réalisation, défaillances relevées.
4. **Contrôle périodique** : missions d'audit réalisées, principales conclusions.
5. **Incidents** : incidents significatifs, pertes, causes, actions correctives.
6. **Suivi des recommandations** : audit interne, commissaires aux comptes, CRCA ; taux de mise en œuvre, retards.
7. **Conformité** : lutte contre le blanchiment, protection de la clientèle, autres obligations.
8. **Plan d'action pour l'exercice suivant**.

## Les données à rassembler

| Rubrique | Données |
|---|---|
| contrôle permanent | nombre de contrôles prévus, réalisés, en défaillance, par direction |
| audit | missions réalisées, notations, constats majeurs |
| incidents | nombre, coût, répartition par catégorie, causes principales |
| recommandations | ouvertes, clôturées, en retard, ancienneté |
| risques | top 10, évolution, nouveaux risques |

## Le calendrier conseillé

- **trois mois avant le conseil** : arrêté des données de l'exercice ;
- **deux mois avant** : premier projet, relecture par la direction générale ;
- **un mois avant** : examen par le comité d'audit ;
- **séance du conseil** : approbation, puis transmission.

## Les pièges classiques

- **un rapport descriptif** qui répète les procédures sans dire si elles fonctionnent ;
- **des chiffres impossibles à retrouver** l'année suivante, faute de source unique ;
- **des insuffisances non suivies** d'une année sur l'autre ;
- **une consolidation de dernière minute** à partir de fichiers de chaque direction.

## Rédiger un rapport utile

Le conseil d'administration doit pouvoir répondre à trois questions en lisant le rapport : le dispositif est-il adapté ? Fonctionne-t-il ? Que faut-il améliorer, et qui s'en charge ? Une synthèse d'une page, en tête, aide considérablement.

## Préparer le rapport tout au long de l'année

Le meilleur rapport annuel est celui dont les données s'accumulent au fil de l'exercice : contrôles documentés au moment où ils sont réalisés, incidents déclarés quand ils surviennent, recommandations mises à jour à chaque relance. En fin d'exercice, il reste à analyser et à rédiger, pas à reconstituer.
""",
    faq=[
        ("Qui rédige le rapport ?", "En général le responsable du contrôle interne, avec les contributions de la gestion des risques, de l'audit interne et de la conformité ; la direction générale le valide avant le comité d'audit et le conseil."),
        ("Faut-il y mentionner les recommandations de la CRCA ?", "Le suivi des suites données aux insuffisances relevées en fait partie ; les recommandations des contrôles de la CRCA y ont naturellement leur place."),
    ],
    modules=['controle_interne', 'cartographie', 'incidents', 'audit', 'recommandations', 'pilotage'],
    liens=['cima-article-331-15-controle-interne-assurances', 'logiciel-grc-assurance-cima', 'tableau-de-bord-comite-audit-indicateurs'],
),
dict(
    slug='rapport-annuel-controle-interne-banque-umoa',
    titre="Rapport annuel sur le contrôle interne d'une banque UMOA",
    description="Banques de l'UMOA : comment préparer le rapport annuel sur le contrôle interne à partir de données fiables, en évitant la consolidation de dernière minute.",
    h1="Rapport annuel sur le contrôle interne d'une banque de l'UMOA : méthode de préparation",
    chapo="Le rapport annuel sur le contrôle interne est l'un des documents que la Commission bancaire examine de près. Sa qualité dépend moins de la rédaction que des données accumulées pendant l'année.",
    categorie='controle-interne', cible='afrique',
    mots="rapport annuel contrôle interne banque, rapport contrôle interne Commission bancaire UMOA, reporting contrôle interne banque, rapport contrôle interne BCEAO",
    corps="""
## Un document de démonstration

Pour le superviseur comme pour le conseil d'administration, le rapport annuel sur le contrôle interne doit démontrer trois choses : le dispositif couvre les activités et les risques de l'établissement, il fonctionne effectivement, et les insuffisances identifiées sont corrigées. Il s'inscrit dans le cadre des circulaires de 2017 de la Commission bancaire de l'UMOA, en particulier la circulaire n° 03-2017/CB/C relative au contrôle interne. Reportez-vous au texte et aux instructions du Secrétariat général de la Commission bancaire pour le format et le calendrier exacts.

## Le contenu attendu, en pratique

### L'organisation du dispositif

Fonctions de contrôle permanent, de gestion des risques, de conformité et d'audit interne : rattachements, effectifs, compétences, évolutions de l'année.

### Les résultats du contrôle permanent

Contrôles prévus, réalisés, résultats, anomalies relevées par activité et par entité (siège, agences, filiales), et actions correctives engagées.

### Les résultats du contrôle périodique

Missions d'audit réalisées par rapport au plan, principales conclusions, notation des entités auditées.

### La mesure et la surveillance des risques

Profil de risque, dépassements de limites, incidents significatifs et pertes opérationnelles.

### La conformité

Évolution du dispositif de lutte contre le blanchiment, manquements constatés, formations réalisées.

### Le suivi des recommandations

Recommandations de l'audit interne, des commissaires aux comptes et de la Commission bancaire : mises en œuvre, en cours, en retard.

## Les indicateurs qui donnent du relief

| Indicateur | Ce qu'il montre |
|---|---|
| taux de réalisation des contrôles de 1er niveau | effectivité dans le réseau |
| taux d'anomalies du 2e niveau | qualité du 1er niveau |
| couverture du plan d'audit | capacité de l'audit |
| recommandations en retard de plus de 6 mois | réactivité de la direction |
| pertes opérationnelles de l'année | coût des défaillances |
| collaborateurs formés à la LCB-FT | culture de conformité |

## Les causes de rapports faibles

- données consolidées à la main à partir de fichiers hétérogènes, avec des incohérences d'une section à l'autre ;
- anomalies relevées mais pas d'information sur leur correction ;
- recommandations du superviseur suivies dans un document séparé ;
- absence de comparaison avec l'année précédente.

## Une méthode qui allège l'exercice

1. **Pendant l'année** : chaque contrôle, incident et recommandation est enregistré au fil de l'eau dans un outil commun.
2. **À la clôture** : les tableaux sont extraits directement, par entité et par activité.
3. **Rédaction** : l'équipe se concentre sur l'analyse et les priorités de l'année suivante.
4. **Validation** : direction générale, comité d'audit, conseil d'administration.

Cette méthode a un effet secondaire précieux : lors d'une mission de la Commission bancaire, toutes les pièces justificatives sont disponibles immédiatement.
""",
    faq=[
        ("Peut-on réutiliser le rapport de l'année précédente ?", "La structure, oui ; les constats, non. Le superviseur attend une analyse de l'exercice et une comparaison avec l'année précédente."),
        ("Combien de temps prévoir pour la rédaction ?", "Avec des données tenues à jour dans un outil, quelques semaines suffisent ; sans, la collecte seule peut prendre plus d'un mois."),
    ],
    modules=['controle_interne', 'audit', 'recommandations', 'incidents', 'kri', 'pilotage'],
    liens=['circulaire-03-2017-cb-c-controle-interne-banques-umoa', 'logiciel-controle-interne-banque-umoa', 'suivi-recommandations-taux-mise-en-oeuvre'],
),
dict(
    slug='lbc-ft-cote-divoire-ordonnance-2023-875',
    titre="LBC-FT en Côte d'Ivoire : l'ordonnance n° 2023-875 expliquée",
    description="L'ordonnance n° 2023-875 du 23 novembre 2023 remplace la loi LBC/FT de 2016. Ce que les assujettis ivoiriens doivent mettre en place.",
    h1="Lutte contre le blanchiment en Côte d'Ivoire : ce que l'ordonnance n° 2023-875 impose aux assujettis",
    chapo="Depuis l'ordonnance n° 2023-875 du 23 novembre 2023 relative à la lutte contre le blanchiment de capitaux, le financement du terrorisme et de la prolifération des armes de destruction massive, la loi n° 2016-992 est abrogée. Les assujettis doivent revoir leur dispositif. " + _A_LIRE_TEXTE,
    categorie='conformite', cible='ci',
    mots="ordonnance 2023-875 Côte d'Ivoire, LBC-FT Côte d'Ivoire, blanchiment de capitaux Côte d'Ivoire assujettis, CENTIF déclaration de soupçon",
    corps="""
## Pourquoi un nouveau texte

L'évaluation mutuelle de la Côte d'Ivoire par le GIABA en 2023 avait relevé des lacunes dans le dispositif national. L'ordonnance n° 2023-875, qui a force de loi, reprend les acquis de la loi n° 2016-992 du 14 novembre 2016 et remédie à la plupart des insuffisances identifiées, en intégrant aussi le financement de la prolifération des armes de destruction massive. Le rapport de suivi publié en 2024 en fait état.

## Qui est concerné

Les assujettis comprennent les institutions financières (banques, établissements financiers, SFD, assurances vie, sociétés de bourse, émetteurs de monnaie électronique…) et de nombreuses entreprises et professions non financières désignées : professions juridiques et comptables, agents immobiliers, négociants en métaux et pierres précieuses, casinos, notamment. Vérifiez dans le texte si votre activité y figure.

## Les obligations structurantes

### Une approche fondée sur les risques

Identifier et évaluer les risques de blanchiment et de financement du terrorisme auxquels l'entité est exposée (clients, produits, canaux, pays), et proportionner les mesures de vigilance.

### La connaissance du client

Identification et vérification de l'identité du client et du bénéficiaire effectif, compréhension de l'objet de la relation, vigilance renforcée pour les situations à risque élevé (personnes politiquement exposées, pays à risque, opérations complexes).

### La vigilance constante

Suivi des opérations tout au long de la relation, détection des opérations inhabituelles, mise à jour des informations.

### Les sanctions financières ciblées

Criblage des clients et des opérations contre les listes de sanctions, gel des avoirs le cas échéant.

### La déclaration de soupçon

Déclaration à la CENTIF des opérations suspectes, sans en informer le client.

### L'organisation interne

Responsable LCB-FT désigné, procédures écrites, formation du personnel, contrôle interne et audit du dispositif, conservation des documents.

## Traduire les obligations en dispositif

| Obligation | Outil ou preuve |
|---|---|
| évaluation des risques | cartographie des risques LCB-FT approuvée |
| connaissance du client | fiche client, niveau de vigilance, documents |
| criblage | traces des contrôles contre les listes, résultats |
| détection | scénarios d'alerte, revue des alertes |
| déclaration | procédure, registre interne confidentiel |
| formation | campagnes, attestations |
| contrôle | contrôles de 2e niveau, missions d'audit |

## Les priorités pour les assujettis non financiers

Beaucoup d'entreprises découvrent qu'elles sont assujetties. Commencez par une évaluation des risques simple, une procédure d'identification des clients, un criblage des tiers et une formation des équipes en contact avec la clientèle.
""",
    faq=[
        ("La loi n° 2016-992 est-elle encore applicable ?", "Non : l'ordonnance n° 2023-875 du 23 novembre 2023 l'abroge et la remplace."),
        ("Le criblage des listes de sanctions est-il obligatoire ?", "La mise en œuvre des sanctions financières ciblées suppose de vérifier que clients et contreparties ne figurent pas sur les listes ; le criblage est le moyen pratique de le faire et d'en garder la preuve."),
        ("Egalyx effectue-t-il les déclarations à la CENTIF ?", "Non. Egalyx aide à structurer le dispositif (risques, connaissance des tiers, criblage, contrôles, formation) ; la déclaration de soupçon reste une démarche de l'assujetti auprès de la CENTIF."),
    ],
    modules=['lcbft', 'cartographie', 'controle_interne', 'elearning', 'audit'],
    liens=['approche-par-les-risques-lbc-ft', 'criblage-listes-sanctions-tiers', 'declaration-soupcon-centif-procedure-interne', 'cote-divoire'],
),
dict(
    slug='approche-par-les-risques-lbc-ft',
    titre="Approche par les risques en LBC-FT : la méthode pas à pas",
    description="Évaluer les risques de blanchiment par client, produit, canal et pays, puis proportionner la vigilance : la méthode de l'approche par les risques en LBC-FT.",
    h1="Approche par les risques en LBC-FT : construire son évaluation des risques pas à pas",
    chapo="Les recommandations du GAFI, les textes communautaires et les lois nationales demandent aux assujettis une approche fondée sur les risques. Concrètement, cela veut dire évaluer ses risques puis adapter sa vigilance. Voici une méthode applicable.",
    categorie='conformite', cible='afrique',
    mots="approche par les risques LBC-FT, évaluation des risques blanchiment, classification des risques clients, cartographie risques LBC-FT",
    corps="""
## Le principe

Plutôt que d'appliquer les mêmes mesures à tous les clients, l'assujetti concentre ses efforts là où le risque est le plus élevé : vigilance simplifiée lorsque le risque est faible (dans les cas permis par la loi), standard dans la majorité des cas, renforcée lorsque le risque est élevé. Cette logique figure dans les recommandations du GAFI et dans les lois nationales, comme l'ordonnance ivoirienne n° 2023-875.

## Étape 1 : identifier les facteurs de risque

| Axe | Exemples de facteurs de risque élevé |
|---|---|
| clients | personnes politiquement exposées, structures opaques, activités à forte intensité d'espèces |
| produits et services | transferts internationaux, monnaie électronique à forts plafonds, produits anonymes |
| canaux | relation à distance sans vérification, intermédiaires non contrôlés |
| zones géographiques | pays identifiés par le GAFI, zones de conflit, régions frontalières |

## Étape 2 : évaluer le risque inhérent

Pour chaque combinaison significative (type de client × produit, par exemple), estimez la probabilité d'utilisation à des fins de blanchiment et l'impact. Appuyez-vous sur l'évaluation nationale des risques de votre pays, les typologies publiées par la CENTIF et le GIABA, et votre propre expérience (déclarations de soupçon passées, alertes).

## Étape 3 : évaluer les dispositifs de maîtrise

Procédures d'identification, outils de criblage, scénarios de détection, contrôles, formation : sont-ils en place, appliqués, efficaces ?

## Étape 4 : déterminer le risque résiduel et décider

Le risque résiduel indique où renforcer les mesures. La direction générale l'approuve et accepte, ou non, le niveau de risque restant.

## Étape 5 : classer les clients

Chaque client reçoit un niveau de risque (faible, moyen, élevé) selon une grille simple et documentée, qui détermine la fréquence de mise à jour de son dossier et le niveau de vigilance sur ses opérations.

## Étape 6 : mettre à jour

Au moins une fois par an, et à chaque événement significatif : nouveau produit, nouveau pays, nouvelle typologie, résultat d'un contrôle.

## Les erreurs fréquentes

- une évaluation générique copiée d'un modèle, sans lien avec l'activité réelle ;
- une classification des clients sans critères écrits ;
- une évaluation jamais mise à jour ;
- des mesures identiques quel que soit le niveau de risque.

## Le lien avec la gestion des risques de l'entité

Le risque de blanchiment est un risque de l'organisation comme un autre : il doit figurer dans la cartographie générale, avec ses contrôles et ses plans d'action. Les superviseurs apprécient de voir une évaluation des risques LCB-FT cohérente avec la cartographie globale et suivie dans le temps.
""",
    faq=[
        ("Une petite structure doit-elle faire une évaluation des risques LCB-FT ?", "Oui, si elle est assujettie. L'évaluation peut être simple et proportionnée, mais elle doit être écrite, approuvée et mise à jour."),
        ("Quelle est la différence entre risque inhérent et risque résiduel ?", "Le risque inhérent est évalué avant les mesures de maîtrise ; le risque résiduel après. C'est le risque résiduel qui guide les décisions."),
    ],
    modules=['lcbft', 'cartographie', 'controle_interne', 'plans'],
    liens=['lbc-ft-cote-divoire-ordonnance-2023-875', 'criblage-listes-sanctions-tiers', 'kyc-connaissance-client-microfinance', 'risque-brut-risque-net-calcul'],
),
]
