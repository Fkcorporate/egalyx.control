"""Guides — lot 24 : logiciels d'audit interne, variantes de recherche (10 articles).

Ne décrire que des fonctions qui existent dans Egalyx (centre d'aide, catégorie « audit »).
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-gestion-mission-audit',
        theme='logiciels',
        titre='Logiciel de gestion des missions d’audit',
        h1='Gérer ses missions d’audit dans un logiciel : du lancement au dossier figé',
        description='Logiciel de gestion des missions d’audit : lancement, équipe, feuilles de travail, tests, preuves, constats, rapport, dossier figé et temps passé.',
        intro='Une mission d’audit, c’est une équipe, des dizaines de tests, des centaines de pièces et un rapport à produire dans les délais. Un logiciel de gestion des missions réunit tout dans un dossier unique, consultable par le chef de mission et le directeur de l’audit à tout moment.',
        sections=[
            ('Le cycle de la mission', """| Phase | Dans le logiciel |
| Lancement | Titre, type, périmètre, objectifs, dates, chef de mission, équipe |
| Préparation | Lettre de mission, programme de travail |
| Terrain | Feuilles de travail, tests, preuves jointes |
| Conclusions | Constats et recommandations |
| Rapport | Provisoire, réponses, définitif, signature |
| Clôture | Dossier figé, satisfaction des audités |"""),
            ('Avec Egalyx', """- **Nouvel audit** : titre, type, périmètre, objectifs, dates, chef de mission et équipe.
- **Feuilles de travail** avec tests et **preuves** (PDF, Word, Excel, images), progression calculée sur les tests réalisés.
- **Constatations** et recommandations, avec aide à la rédaction par l’IA si elle est activée.
- **Rapport** : circuit de relecture et de validation, rapport provisoire, réponses de l’audité, rapport définitif et signature électronique.
- **Dossier figé** dès le rapport définitif, conformément aux normes, avec réouverture tracée si besoin.
- **Questionnaire de satisfaction** envoyé aux audités."""),
            ('Ce que gagne le directeur de l’audit', """Une vue en temps réel de toutes les missions : avancement par phase, retards, constats majeurs, recommandations émises. Le [tableau de bord de l’audit](/guides/kpi-audit-interne-indicateurs) se calcule sans ressaisie."""),
            ('Aller plus loin', """Voir le [logiciel d’audit interne](/guides/logiciel-audit-interne) et les [papiers de travail](/guides/logiciel-papiers-de-travail-audit)."""),
        ],
        faq=[
            ('Que devient le dossier après le rapport définitif ?', 'Dans Egalyx, il est figé : feuilles, tests, preuves et constats ne se modifient plus, sauf réouverture tracée.'),
            ('Peut-on travailler à plusieurs sur une mission ?', 'Oui, l’équipe de mission partage le même dossier, avec les droits définis.'),
            ('Comment est calculée la progression d’une mission ?', 'Par étape : préparation, terrain selon l’avancement des feuilles de travail, rédaction, rapport provisoire puis définitif.'),
        ],
        retenir='Un logiciel de gestion des missions réunit équipe, tests, preuves, constats et rapport dans un dossier unique, figé au rapport définitif.',
        liens=['logiciel-audit-interne', 'logiciel-papiers-de-travail-audit', 'logiciel-rapport-audit-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-plan-audit-annuel',
        theme='logiciels',
        titre='Logiciel de plan d’audit annuel et pluriannuel',
        h1='Construire et suivre le plan d’audit dans un logiciel',
        description='Logiciel de plan d’audit annuel ou pluriannuel : missions fondées sur les risques, priorités, charge, approbation, chronogramme, taux de réalisation.',
        intro='Le plan d’audit engage la fonction pour l’année devant le comité d’audit. Construit dans un tableur, il se déconnecte vite de la cartographie des risques et des missions réelles. Dans un logiciel, il se nourrit des risques et se met à jour avec l’avancement des missions.',
        sections=[
            ('Ce que l’outil doit permettre', """- partir de l’**univers d’audit** et de la cartographie des risques ;
- planifier les missions : thème, entité, trimestre, charge ;
- faire approuver le plan ;
- lancer chaque mission depuis le plan ;
- suivre le **taux de réalisation** et l’avancement réel."""),
            ('Avec Egalyx', """**Programme d’audit** → **Créer un programme** : période annuelle ou pluriannuelle, missions prévues, priorités fondées sur les risques. Les missions se lancent depuis le programme. Un **chronogramme** montre les missions dans le temps. La mission devient **réalisée** automatiquement à l’émission du rapport définitif de son audit, et l’avancement du programme suit l’avancement réel des audits liés ; les missions annulées ne pénalisent pas le taux de réalisation."""),
            ('Présenter au comité', """| Indicateur | Lecture |
| Taux de réalisation | Missions réalisées / prévues (hors annulées) |
| Avancement moyen | Où en sont les missions en cours |
| Missions en retard | Écart au calendrier |
| Couverture des risques élevés | Ce qui est audité et ce qui ne l’est pas |"""),
            ('Aller plus loin', """Voir le [modèle de plan d’audit annuel](/guides/modele-plan-d-audit-annuel) et le [plan fondé sur les risques](/guides/plan-audit-fonde-sur-les-risques)."""),
        ],
        faq=[
            ('Le plan se met-il à jour seul ?', 'Dans Egalyx, une mission devient réalisée dès le rapport définitif de son audit, et l’avancement suit celui des audits liés.'),
            ('Peut-on faire un plan pluriannuel ?', 'Oui, le programme peut être annuel ou pluriannuel.'),
            ('Les missions annulées comptent-elles ?', 'Non, elles sont exclues du calcul du taux de réalisation.'),
        ],
        retenir='Un plan d’audit logiciel part de l’univers d’audit et des risques, lance les missions et calcule seul taux de réalisation et avancement pour le comité.',
        liens=['modele-plan-d-audit-annuel', 'plan-audit-fonde-sur-les-risques', 'logiciel-univers-d-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-univers-d-audit',
        theme='logiciels',
        titre='Logiciel d’univers d’audit',
        h1='Univers d’audit dans un logiciel : ce qui doit être audité, et quand',
        description='Gérer l’univers d’audit dans un logiciel : entités auditables, niveau de risque, cycle, date du dernier audit, échéance, entités jamais auditées.',
        intro='L’univers d’audit répond à une question simple que le comité pose souvent : qu’est-ce qui n’a jamais été audité ? Tenu à jour automatiquement à partir des processus et directions, il devient la base du plan fondé sur les risques.',
        sections=[
            ('Le contenu de l’univers', """| Information | Usage |
| Entité auditable (processus, direction, filiale, système, projet) | Périmètre |
| Niveau de risque | Priorité |
| Cycle d’audit | Fréquence cible |
| Date du dernier audit | Couverture |
| Échéance du prochain | Planification |"""),
            ('Avec Egalyx', """Menu Audit interne → **Univers d’audit**. « Ajouter ceux qui manquent » crée une entité par processus (logigramme) et, si vous le souhaitez, par direction ; vous pouvez aussi ajouter une filiale ou un système à la main. Le cycle suit le niveau de risque (élevé 1 an, moyen 2 ans, faible 3 ans) ou se fixe librement. L’**assistant** répond à « Quels processus à risque élevé n’ont jamais été audités ? »."""),
            ('Le lien avec le plan', """L’univers alimente le [programme d’audit](/guides/logiciel-plan-audit-annuel) : les entités dont l’échéance arrive et les risques élevés passent en priorité. Voir [construire l’univers d’audit](/guides/univers-d-audit-construire)."""),
            ('Bonnes pratiques', """- revoir l’univers chaque année avec la cartographie ;
- ne pas multiplier les entités trop fines ;
- documenter les choix de cycle ;
- présenter la couverture au comité."""),
        ],
        faq=[
            ('Comment créer l’univers d’audit rapidement ?', 'Dans Egalyx, « Ajouter ceux qui manquent » crée les entités à partir des processus et des directions.'),
            ('Quel cycle d’audit retenir ?', 'Par défaut un an pour les risques élevés, deux ans pour les moyens, trois ans pour les faibles, ajustables.'),
            ('Comment savoir ce qui n’a jamais été audité ?', 'Par l’univers d’audit, ou en posant la question à l’assistant.'),
        ],
        retenir='Un univers d’audit tenu dans le logiciel, alimenté par processus et directions, montre la couverture réelle et prépare le plan fondé sur les risques.',
        liens=['univers-d-audit-construire', 'logiciel-plan-audit-annuel', 'plan-audit-fonde-sur-les-risques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-rapport-audit-interne',
        theme='logiciels',
        titre='Logiciel de rapport d’audit interne',
        h1='Produire le rapport d’audit interne avec un logiciel : circuit, mise en forme, signature',
        description='Logiciel de rapport d’audit interne : génération depuis les constats, relecture et validation, rapport provisoire et définitif, PDF et Word aux couleurs, signature.',
        intro='Copier les constats dans un document Word, harmoniser la mise en forme, gérer les versions et les réponses des audités : la production du rapport absorbe un temps disproportionné. Un logiciel génère le rapport depuis les constats validés et gère tout le circuit.',
        sections=[
            ('Le circuit du rapport', """1. Génération à partir des constats et recommandations.
2. Relecture (niveau 1) puis validation (niveau 2).
3. **Rapport provisoire** envoyé aux audités.
4. **Réponses** et plans d’action des audités.
5. **Rapport définitif**, signé et diffusé."""),
            ('Avec Egalyx', """- Circuit **brouillon → en relecture → approuvé → validé** ; le rapport validé est exportable et signable.
- **Rapport provisoire**, réponses de l’audité, puis **rapport définitif** ; le dossier de mission est alors figé.
- Export **PDF** et **Word** aux couleurs de l’organisation (logo, couleurs), avec en option un **cartouche qualité** (code, date, version, pagination).
- **Signature électronique** interne : code à usage unique, empreinte SHA-256 du document, modification ultérieure détectée.
- **Premier jet** du résumé exécutif et de la conclusion proposé par l’IA, si elle est active."""),
            ('Ce qu’il faut vérifier chez un éditeur', """| Point | Question |
| Mise en forme | Le rapport reprend-il votre charte sans retouche ? |
| Contenu | Peut-on choisir les rubriques du rapport ? |
| Réponses | Les réponses des audités sont-elles intégrées ? |
| Preuve | Le rapport signé est-il protégé contre les modifications ? |"""),
            ('Aller plus loin', """Voir le [modèle de rapport d’audit](/guides/modele-rapport-d-audit-interne) et [rédiger le rapport avec l’IA](/guides/ia-rediger-rapport-audit)."""),
        ],
        faq=[
            ('Le rapport peut-il être au format Word ?', 'Oui, Egalyx exporte le rapport en PDF et en Word.'),
            ('La signature électronique a-t-elle valeur légale ?', 'C’est une preuve d’approbation interne horodatée avec empreinte du document, pas une signature qualifiée eIDAS.'),
            ('Peut-on ajouter un en-tête qualité ?', 'Oui, un cartouche qualité (code, date, version, page) peut figurer en tête des rapports téléchargés.'),
        ],
        retenir='Générez le rapport depuis les constats validés, gérez provisoire, réponses et définitif dans l’outil, exportez aux couleurs de l’organisation et signez.',
        liens=['modele-rapport-d-audit-interne', 'ia-rediger-rapport-audit', 'logiciel-gestion-mission-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-audit-interne-pme',
        theme='logiciels',
        titre='Logiciel d’audit interne pour PME et petites équipes',
        h1='Logiciel d’audit interne pour une petite équipe : l’essentiel sans complexité',
        description='Logiciel d’audit interne adapté aux PME et équipes de 1 à 3 auditeurs : programme, missions, constats, rapport, suivi des recommandations, coût maîtrisé.',
        intro='Une fonction d’audit d’une ou deux personnes n’a pas le temps de paramétrer un outil complexe. Elle a besoin de produire des rapports propres, de suivre ses recommandations et de rendre compte au comité, sans y passer ses soirées.',
        sections=[
            ('L’essentiel pour une petite équipe', """- un plan d’audit simple ;
- des missions avec feuilles de travail et preuves ;
- des constats bien structurés ;
- un rapport généré aux couleurs de l’organisation ;
- un **suivi des recommandations** avec relances automatiques ;
- un tableau de bord pour le comité."""),
            ('Avec Egalyx', """Tout le cycle d’audit est disponible sans développement, et les gains de temps comptent double pour une petite équipe : **programme de travail proposé** à partir des risques, **constats rédigés à partir des notes**, **premier jet du rapport** (si l’IA est active), **registre des recommandations** commun à l’audit, au contrôle de niveau 2 et aux recommandations externes (commissaire aux comptes, régulateur)."""),
            ('Externaliser une partie ?', """| Besoin | Réponse |
| Expertise ponctuelle (informatique, actuariat) | [Co-sourcing](/guides/co-sourcing-audit-interne) |
| Volume de données | [Analyse de données](/guides/logiciel-analyse-de-donnees-audit) |
| Qualité | Évaluation interne guidée sur les 15 principes de l’IIA |"""),
            ('Aller plus loin', """Voir [contrôle interne en PME](/guides/controle-interne-pme) et [prix d’un logiciel d’audit interne](/guides/prix-logiciel-audit-interne)."""),
        ],
        faq=[
            ('Un logiciel d’audit est-il rentable pour un seul auditeur ?', 'Souvent oui : le temps gagné sur la préparation, la rédaction et le suivi est proportionnellement plus important dans une petite équipe.'),
            ('Faut-il un paramétrage long ?', 'Non, les fonctions d’audit sont utilisables dès l’ouverture du compte.'),
            ('Peut-on suivre les recommandations du commissaire aux comptes ?', 'Oui, le registre accepte les recommandations externes.'),
        ],
        retenir='Une petite équipe d’audit a besoin de l’essentiel, sans paramétrage : missions, constats, rapport, suivi des recommandations et gains de temps sur la rédaction.',
        liens=['controle-interne-pme', 'logiciel-audit-interne', 'prix-logiciel-audit-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-audit-interne-secteur-public',
        theme='logiciels',
        titre='Logiciel d’audit interne pour le secteur public',
        h1='Audit interne dans le secteur public : quel logiciel pour administrations, établissements et collectivités ?',
        description='Logiciel d’audit interne pour le secteur public : missions, suivi des recommandations des corps de contrôle, cartographie des risques, hébergement et sécurité.',
        intro='Ministères, établissements publics, sociétés d’État et collectivités ont souvent plusieurs organes de contrôle à satisfaire : audit interne, inspection, cour des comptes, bailleurs. Le premier enjeu est de suivre toutes leurs recommandations au même endroit.',
        sections=[
            ('Les besoins spécifiques', """- suivi des recommandations de **plusieurs corps de contrôle** ;
- cartographie des risques par direction et par programme ;
- traçabilité forte (marchés publics, deniers publics) ;
- hébergement et souveraineté des données ;
- rapports au format institutionnel."""),
            ('Avec Egalyx', """- **Registre des recommandations** : audit interne, contrôle de niveau 2, et recommandations **externes** (inspection, régulateur, auditeur externe, commissaire aux comptes), avec responsable et échéance.
- **Bibliothèque de risques** incluant le secteur public.
- **Journal d’activité** (qui a fait quoi) et cloisonnement des données.
- **Rapports** aux couleurs de l’institution, cartouche qualité possible.
- **Installation sur site** possible quand les données doivent rester dans l’infrastructure de l’État."""),
            ('Points d’attention', """| Sujet | Question à trancher |
| Hébergement | Cloud ou serveur de l’administration ? |
| Achat | Procédure de marché public, cahier des charges |
| Adoption | Formation des directions auditées |"""),
            ('Aller plus loin', """Voir [contrôle interne dans le secteur public](/guides/controle-interne-secteur-public) et [répondre à un appel d’offres GRC](/guides/appel-d-offres-logiciel-grc)."""),
        ],
        faq=[
            ('Peut-on suivre les recommandations de l’inspection générale ?', 'Oui, comme recommandations externes, avec origine, responsable et échéance.'),
            ('Les données peuvent-elles rester sur nos serveurs ?', 'Oui avec une installation sur site.'),
            ('Comment acheter le logiciel ?', 'Le plus souvent par une procédure de marché public, à partir d’un cahier des charges.'),
        ],
        retenir='Dans le secteur public, privilégiez un outil qui suit les recommandations de tous les corps de contrôle, trace tout et peut être hébergé sur l’infrastructure publique.',
        liens=['controle-interne-secteur-public', 'appel-d-offres-logiciel-grc', 'logiciel-grc-secteur-public'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-audit-interne-normes-iia-2024',
        theme='logiciels',
        titre='Logiciel d’audit interne conforme aux Normes IIA 2024',
        h1='Un logiciel pour appliquer les Normes mondiales d’audit interne 2024',
        description='Ce qu’un logiciel d’audit doit permettre pour appliquer les Normes IIA 2024 : charte, univers, documentation, dossier figé, qualité, évaluation des 15 principes.',
        intro='Les Normes mondiales d’audit interne publiées par l’IIA en 2024, en vigueur depuis le 9 janvier 2025, renforcent les exigences sur la stratégie de la fonction, la documentation et le programme qualité. Un logiciel bien conçu rend ces exigences naturelles au quotidien.',
        sections=[
            ('Les exigences qui se traduisent dans l’outil', """| Exigence | Traduction logicielle |
| Charte approuvée | Charte d’audit tenue dans l’outil |
| Plan fondé sur les risques | Univers d’audit et programme |
| Documentation suffisante | Feuilles de travail, preuves, revue |
| Dossier conforme au rapport | Dossier figé au rapport définitif |
| Communication des résultats | Circuit du rapport, réponses des audités |
| Suivi des recommandations | Registre et relances |
| Programme qualité | Évaluation interne et externe, satisfaction |"""),
            ('Avec Egalyx', """Le module **Qualité de la fonction** évalue la conformité aux **15 principes** : évaluation interne au moins annuelle (conforme, partiellement, non conforme, sans objet, avec constat et action), évaluation externe au moins tous les cinq ans, alertes et indicateurs de l’année. S’y ajoutent la **charte d’audit**, l’**univers d’audit**, le **dossier figé** après le rapport définitif, le **questionnaire de satisfaction** des audités et le suivi des **compétences et formations** des auditeurs."""),
            ('Ce que l’outil ne fait pas', """Le logiciel structure et prouve ; il ne remplace ni l’indépendance de la fonction, ni le jugement professionnel, ni la relation avec le comité d’audit. Voir [Normes mondiales 2024](/guides/normes-mondiales-audit-interne-2024)."""),
            ('Aller plus loin', """Voir [programme d’assurance qualité](/guides/programme-assurance-qualite-audit-interne) et [évaluation externe](/guides/evaluation-externe-qualite-audit-interne)."""),
        ],
        faq=[
            ('Combien de principes comptent les Normes 2024 ?', '15 principes répartis en 5 domaines.'),
            ('Le logiciel garantit-il la conformité aux normes ?', 'Non, il facilite la démarche et conserve les preuves ; la conformité dépend des pratiques de la fonction.'),
            ('Peut-on préparer l’évaluation externe dans l’outil ?', 'Oui, l’évaluation interne par principe et ses actions servent de base à l’évaluation externe.'),
        ],
        retenir='Un logiciel aligné sur les Normes 2024 tient charte, univers, dossiers figés, suivi des recommandations et évaluation des 15 principes au même endroit.',
        liens=['normes-mondiales-audit-interne-2024', 'programme-assurance-qualite-audit-interne', 'logiciel-audit-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-lettre-de-mission-audit',
        theme='logiciels',
        titre='Générer la lettre de mission d’audit avec un logiciel',
        h1='Lettre de mission d’audit : la générer, la mettre en forme et l’envoyer depuis le logiciel',
        description='Générer la lettre de mission d’audit dans un logiciel : modèle d’en-tête, pré-remplissage depuis la mission, aperçu, PDF, envoi aux bons destinataires.',
        intro='La lettre de mission ouvre officiellement la mission auprès des audités. Rédigée à chaque fois dans un traitement de texte, elle prend du temps et sa mise en forme varie. Générée depuis la mission, elle est cohérente, rapide et bien diffusée.',
        sections=[
            ('Le contenu attendu', """- objet et périmètre de la mission ;
- objectifs ;
- période et calendrier ;
- équipe d’audit ;
- interlocuteurs et documents demandés ;
- signature du directeur de l’audit."""),
            ('Avec Egalyx', """Dans la feuille de travail de la mission, l’onglet **Lettre de mission** :

1. choix du **modèle d’en-tête** (logo, couleurs, mentions, signature) ;
2. **Générer** : la lettre est pré-remplie à partir de la mission, vous la corrigez puis sauvegardez ;
3. **Aperçu** et **PDF** ;
4. **Envoyer** : participants et membres externes en destinataires, responsable et équipe d’audit en copie ; l’e-mail joint la lettre en PDF et les réponses arrivent au chef de mission.

Le pied de page se règle (taille, alignement, pagination) et l’intitulé de l’organisation peut être affiché ou masqué."""),
            ('Bonnes pratiques', """| Pratique | Effet |
| Envoi 2 à 3 semaines avant le terrain | Préparation des audités |
| Liste des documents jointe | Gain de temps à la réunion d’ouverture |
| Copie au responsable hiérarchique | Implication du management |"""),
            ('Aller plus loin', """Voir [lettre de mission d’audit interne](/guides/lettre-de-mission-audit-interne) et [réunion d’ouverture](/guides/reunion-d-ouverture-audit)."""),
        ],
        faq=[
            ('La lettre reprend-elle notre en-tête ?', 'Oui, à partir des modèles d’en-tête préparés pour votre organisation.'),
            ('Peut-on l’envoyer depuis le logiciel ?', 'Oui, par e-mail avec la lettre en PDF, aux destinataires proposés et ajustables.'),
            ('Peut-on modifier le texte généré ?', 'Oui, la lettre pré-remplie se corrige avant sauvegarde.'),
        ],
        retenir='Générez la lettre de mission depuis la mission, avec votre en-tête, corrigez, prévisualisez et envoyez-la aux bons destinataires sans quitter l’outil.',
        liens=['lettre-de-mission-audit-interne', 'reunion-d-ouverture-audit', 'logiciel-gestion-mission-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-competences-auditeurs',
        theme='logiciels',
        titre='Suivre les compétences et formations des auditeurs',
        h1='Gérer les compétences et la formation de l’équipe d’audit dans un logiciel',
        description='Suivre les compétences des auditeurs internes : référentiel, niveaux requis, évaluations, formations, coûts, et lien avec les exigences des Normes IIA.',
        intro='Les normes demandent que la fonction d’audit dispose collectivement des compétences nécessaires pour couvrir les risques. Le démontrer suppose un référentiel, des évaluations et un plan de formation suivis, ce qu’un tableau isolé fait mal.',
        sections=[
            ('Les éléments à suivre', """| Élément | Contenu |
| Référentiel | Compétences, catégories, niveaux requis |
| Évaluation | Niveau de chaque auditeur par compétence |
| Écarts | Compétences manquantes face aux risques |
| Formations | Titre, type, durée, dates, coût, formateur |
| Inscriptions | Qui suit quoi |"""),
            ('Avec Egalyx', """Menu Audit interne → **Développement des auditeurs** :

- **Compétences** : code, nom, catégorie, niveau requis ; activez celles servant aux évaluations ;
- **Auditeurs** : niveau de chacun par compétence ;
- **Formations** : titre, type, durée, dates, coût, formateur, objectifs ; inscription des auditeurs."""),
            ('L’exploiter', """Comparez chaque année les compétences aux risques de l’[univers d’audit](/guides/univers-d-audit-construire) : un manque se comble par formation, recrutement ou co-sourcing. Les heures de formation alimentent les [indicateurs de la fonction](/guides/kpi-audit-interne-indicateurs)."""),
            ('Aller plus loin', """Voir le [référentiel de compétences](/guides/competences-auditeur-interne-referentiel)."""),
        ],
        faq=[
            ('Pourquoi suivre les compétences dans le logiciel ?', 'Pour démontrer au comité et à l’évaluateur externe que l’équipe couvre les risques, et planifier les formations.'),
            ('Peut-on suivre le coût des formations ?', 'Oui, chaque formation enregistre durée, dates et coût.'),
            ('Quelles compétences retenir ?', 'Techniques d’audit, connaissance métier, informatique et données, compétences comportementales.'),
        ],
        retenir='Tenez référentiel, évaluations et formations des auditeurs dans l’outil d’audit pour démontrer la compétence collective et planifier les formations.',
        liens=['competences-auditeur-interne-referentiel', 'logiciel-audit-interne-normes-iia-2024', 'budget-fonction-audit-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-comparaison-missions-audit',
        theme='logiciels',
        titre='Comparer les missions d’audit : tendances et récurrences',
        h1='Comparer plusieurs missions d’audit pour repérer les faiblesses récurrentes',
        description='Comparer des missions d’audit dans un logiciel : constats récurrents, taux de réalisation des recommandations, scores, entités, et lecture pour le comité.',
        intro='Une mission isolée montre un état ; plusieurs missions comparées montrent des tendances : une faiblesse qui revient d’une agence à l’autre, une direction qui ne met jamais en œuvre ses recommandations. Cette lecture transversale intéresse particulièrement le comité d’audit.',
        sections=[
            ('Ce qu’on cherche', """- constats **récurrents** d’une entité à l’autre ;
- entités qui **progressent** ou régressent d’un audit à l’autre ;
- **taux de réalisation** des recommandations par entité ;
- délai de traitement des constats."""),
            ('Avec Egalyx', """La page **Comparer plusieurs missions d’audit** met les audits côte à côte : constats traités, taux de réalisation des recommandations et des plans d’action, scores. Les recommandations rejetées et les plans annulés sont exclus des taux. Seules les missions de votre organisation apparaissent."""),
            ('Utiliser la comparaison', """| Constat | Action |
| Même faiblesse dans plusieurs entités | Recommandation transverse au siège |
| Entité qui ne clôture pas ses actions | Escalade au comité |
| Amélioration nette après audit | Allonger le cycle d’audit |"""),
            ('Aller plus loin', """Voir [suivi des recommandations](/guides/suivi-des-recommandations-audit) et [indicateurs de l’audit](/guides/kpi-audit-interne-indicateurs)."""),
        ],
        faq=[
            ('Pourquoi comparer des missions ?', 'Pour repérer les faiblesses récurrentes et les entités qui ne mettent pas en œuvre leurs recommandations.'),
            ('Les recommandations rejetées faussent-elles le taux ?', 'Non, elles sont exclues du calcul dans Egalyx.'),
            ('Peut-on comparer des missions d’organisations différentes ?', 'Non, chaque organisation ne voit que ses propres missions.'),
        ],
        retenir='Comparer les missions fait ressortir faiblesses récurrentes et entités en retard ; c’est une lecture précieuse pour le comité et le plan d’audit suivant.',
        liens=['suivi-des-recommandations-audit', 'kpi-audit-interne-indicateurs', 'logiciel-suivi-des-recommandations'],
        page_produit=_DEMO,
    ),
]
