"""Guides — lot 21 : logiciels et intelligence artificielle (10 articles).

Ne décrire que des fonctions qui existent dans Egalyx (centre d'aide : egalyx/aide_contenu.py, catégorie « ia »).
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-ia-audit-interne',
        theme='logiciels',
        titre='Logiciel d’audit interne avec IA : ce qu’il apporte vraiment',
        h1='Logiciel d’audit interne avec intelligence artificielle : usages concrets et garde-fous',
        description='Ce qu’un logiciel d’audit interne avec IA apporte : programme de travail, constats, premier jet du rapport, analyse de données, et les garde-fous indispensables.',
        intro='L’intelligence artificielle est devenue un argument commercial pour tous les éditeurs. Pour un directeur de l’audit, la vraie question est simple : quelles tâches l’IA accélère-t-elle, et comment garder la maîtrise du jugement et des données ? Voici les usages qui font gagner du temps sans fragiliser le dossier.',
        sections=[
            ('Les tâches que l’IA accélère', """| Étape de la mission | Apport de l’IA | Ce qui reste à l’auditeur |
| Préparation | Proposition de programme de travail à partir des risques et contrôles | Choisir les tests, ajuster les échantillons |
| Terrain | Synthèse et correspondance des colonnes lors de l’analyse de données | Examiner les anomalies avec les pièces |
| Constats | Mise en forme des notes brutes en constat structuré (fait, critère, cause, conséquence) | Vérifier chaque élément |
| Rapport | Premier jet du résumé exécutif et de la conclusion | Relire, corriger, valider |"""),
            ('Ce que fait Egalyx', """Dans Egalyx, l’IA intervient à trois moments de la mission :

- **Préparer la mission** : depuis la fiche de l’audit, « Proposer le programme de travail » suggère objectifs, tests (procédure, critères, échantillon, pièces) et documents à demander. Vous cochez ce que vous gardez et les feuilles de travail sont créées.
- **Rédiger un constat à partir de vos notes** : le fait, le critère, la cause, la conséquence, la recommandation et la gravité sont proposés ; les points à vérifier s’affichent.
- **Proposer un premier jet du rapport** : résumé exécutif et conclusion à partir des constats ; seul le texte que vous validez figure dans le rapport PDF ou Word.

Sans IA (désactivée ou indisponible), une proposition automatique est faite et annoncée comme telle, et le reste de l’outil fonctionne normalement."""),
            ('Les garde-fous à exiger', """- **Masquage** des données personnelles avant tout envoi à l’IA (Egalyx masque noms, e-mails, téléphones, numéros de compte et nom de l’organisation, puis les remet en clair).
- **Pas d’invention** : ce qui manque doit être signalé « À compléter », pas inventé.
- **Validation humaine** systématique avant enregistrement.
- **Désactivation possible** pour toute la plateforme, une organisation ou une personne.
- **Traçabilité** des analyses réalisées (tableau de suivi de l’utilisation de l’IA)."""),
            ('Comment évaluer un éditeur', """Demandez une démonstration sur l’une de vos missions passées : notes de terrain réelles, constats réels. Vérifiez ce qui part vers le modèle d’IA, ce qui est conservé, et si le résultat est reproductible. Pour aller plus loin, voir notre guide sur [l’IA en audit interne](/guides/intelligence-artificielle-audit-interne) et le [logiciel d’audit interne](/guides/logiciel-audit-interne)."""),
        ],
        faq=[
            ('L’IA peut-elle rédiger un rapport d’audit à ma place ?', 'Elle peut proposer un premier jet à partir de vos constats ; l’auditeur relit, corrige et valide, et reste responsable du contenu.'),
            ('Mes données d’audit sont-elles envoyées à l’IA ?', 'Dans Egalyx, les noms et coordonnées sont masqués avant l’envoi ; l’IA peut aussi être désactivée pour l’organisation ou pour une personne.'),
            ('Que se passe-t-il si l’IA est désactivée ?', 'Les boutons d’IA disparaissent, des propositions automatiques sans IA restent disponibles et tout le reste fonctionne.'),
        ],
        retenir='Un bon logiciel d’audit avec IA accélère préparation, constats et rapport, mais masque les données, n’invente rien et laisse toujours la validation à l’auditeur.',
        liens=['intelligence-artificielle-audit-interne', 'logiciel-audit-interne', 'ia-rediger-rapport-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-ia-gestion-des-risques',
        theme='logiciels',
        titre='Logiciel de gestion des risques avec IA',
        h1='Gestion des risques assistée par l’IA : ce qu’un logiciel peut faire aujourd’hui',
        description='Logiciel de gestion des risques avec IA : analyses rédigées de la cartographie, des KRI et des incidents, suggestions de plans d’action, limites et bonnes pratiques.',
        intro='Une cartographie de 80 risques, des dizaines de KRI et d’incidents : les données ne manquent pas, c’est le temps de les lire qui manque. L’IA peut produire une première lecture rédigée de ces informations, à condition que les chiffres viennent du logiciel et non du modèle.',
        sections=[
            ('Où l’IA aide le risk manager', """- **Lecture de la cartographie** : principaux risques, concentrations par catégorie ou par direction, risques hors appétence.
- **Analyse des KRI** : indicateurs qui se dégradent, seuils franchis, explications possibles à vérifier.
- **Analyse des incidents** : causes récurrentes, processus les plus touchés.
- **Suggestions de plans d’action** pour les risques élevés, à adapter.
- **Préparation du comité** : synthèse rédigée à partir des données de la période."""),
            ('Ce que fait Egalyx', """Les chiffres (nombre de risques, niveaux, scores brut et net, évolution) sont **calculés sans IA** et restent disponibles même IA désactivée. Quand l’IA est active pour vous, l’« analyse IA ultra » d’une cartographie ajoute une lecture rédigée ; des analyses rédigées existent aussi pour les KRI, les incidents, la veille et la qualité, ainsi que des suggestions de plans d’action. Toutes ces propositions sont à relire et valider par un humain.

Le [rapport au comité](/guides/logiciel-rapport-comite-d-audit) est généré automatiquement à partir des données : risques majeurs et hors appétence, incidents, KRI, audits et plans d’action."""),
            ('Les limites à connaître', """| Limite | Conséquence | Bonne pratique |
| L’IA ne connaît pas votre contexte | Suggestions génériques | Toujours adapter au métier |
| Elle peut se tromper dans l’interprétation | Fausse piste | Vérifier sur les données sources |
| Elle ne décide pas | Pas de responsabilité | Le propriétaire du risque arbitre |"""),
            ('Pour choisir', """Vérifiez que les calculs ne dépendent pas de l’IA, que l’IA peut être coupée par organisation et par utilisateur, et que les données sensibles sont protégées. Voir aussi notre [logiciel de gestion des risques](/guides/logiciel-gestion-des-risques) et la [cartographie assistée par l’IA](/guides/ia-cartographie-des-risques)."""),
        ],
        faq=[
            ('L’IA peut-elle coter les risques ?', 'Les cotations restent celles des évaluateurs ; l’IA commente et synthétise, elle ne remplace pas l’évaluation.'),
            ('Les chiffres sont-ils fiables avec l’IA ?', 'Dans Egalyx, les chiffres sont calculés par le logiciel, sans IA ; l’IA ne produit que du texte d’analyse.'),
            ('Peut-on désactiver l’IA ?', 'Oui : pour toute la plateforme, pour une organisation ou pour une personne.'),
        ],
        retenir='En gestion des risques, l’IA sert à lire plus vite cartographie, KRI et incidents ; les chiffres doivent venir du logiciel et les décisions des propriétaires de risques.',
        liens=['logiciel-gestion-des-risques', 'ia-cartographie-des-risques', 'indicateurs-cles-de-risque-kri'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-ia-controle-interne',
        theme='logiciels',
        titre='Logiciel de contrôle interne avec IA',
        h1='Contrôle interne et intelligence artificielle : quel logiciel, pour quoi faire ?',
        description='Logiciel de contrôle interne avec IA : tests sur données, détection d’anomalies, analyses rédigées, suggestions d’actions, et ce qui doit rester manuel.',
        intro='Le contrôle interne repose sur des milliers d’opérations à vérifier et des preuves à collecter. L’IA y a sa place, mais pas partout : le plus efficace reste souvent une batterie de tests déterministes sur les données, complétée par l’IA pour la synthèse et la rédaction.',
        sections=[
            ('Tests déterministes d’abord', """La détection d’anomalies fiable repose sur des règles reproductibles : doublons de factures, fractionnement sous un seuil, modification de RIB, écritures le week-end, droits incompatibles. Mêmes données et mêmes réglages doivent donner le même résultat, condition indispensable pour un dossier de contrôle opposable."""),
            ('Ce que fait Egalyx', """- **63 tests d’audit** sur les achats, la comptabilité, les ventes, la paie, les habilitations, le crédit et la LCB-FT, dont le résultat **ne dépend d’aucune IA**.
- L’IA, si elle est activée, propose la **correspondance des colonnes**, la **synthèse** et la **rédaction du constat**, sans jamais recevoir les fichiers.
- Les campagnes de contrôle de niveau 2 suivent un circuit saisie → soumission → validation → non-conformités ; les non-conformités alimentent les plans d’action.
- Des suggestions de plans d’action et des analyses rédigées sont proposées quand l’IA est active.

Voir le [logiciel de contrôle interne](/guides/logiciel-controle-interne)."""),
            ('Ce qui reste humain', """| Tâche | Pourquoi |
| Conception du contrôle | Connaissance du processus et du risque |
| Jugement sur une anomalie | Une anomalie est un cas à examiner, pas une conclusion |
| Validation de la campagne | Indépendance du validateur |
| Décision d’action | Responsabilité du management |"""),
            ('Démarrer', """Commencez par un processus à fort enjeu (achats, trésorerie), importez les extractions, lancez les tests, puis utilisez l’IA pour rédiger les constats. Notre guide [digitaliser le contrôle interne](/guides/digitaliser-controle-interne-etapes) détaille la démarche."""),
        ],
        faq=[
            ('L’IA détecte-t-elle la fraude ?', 'La détection fiable repose sur des tests déterministes ; l’IA aide à synthétiser et rédiger, pas à conclure.'),
            ('Les fichiers sont-ils envoyés à l’IA ?', 'Non dans Egalyx : l’IA ne reçoit jamais les fichiers analysés, seulement de quoi proposer correspondances, synthèse et rédaction.'),
            ('Faut-il des compétences techniques ?', 'Non : on importe des fichiers Excel, CSV ou FEC, les colonnes sont reconnues et les tests se cochent.'),
        ],
        retenir='En contrôle interne, combinez des tests déterministes reproductibles avec une IA qui synthétise et rédige ; le jugement et la validation restent humains.',
        liens=['logiciel-controle-interne', 'logiciel-analyse-de-donnees-audit', 'digitaliser-controle-interne-etapes'],
        page_produit=_DEMO,
    ),
    dict(
        slug='ia-cartographie-des-risques',
        theme='logiciels',
        titre='Cartographie des risques et IA : analyser plus vite',
        h1='Cartographie des risques avec l’IA : de la matrice à l’analyse rédigée',
        description='Utiliser l’IA pour analyser une cartographie des risques : synthèse rédigée, concentrations, risques hors appétence, comparaison dans le temps, limites.',
        intro='Une matrice 5×5 se lit en quelques secondes ; expliquer ce qu’elle signifie pour la direction prend des heures. L’IA peut produire cette lecture à partir des données de la cartographie, à condition de partir de cotations fiables.',
        sections=[
            ('Ce que l’analyse doit couvrir', """- répartition des risques par niveau, catégorie et périmètre ;
- risques critiques et hors appétence ;
- écart entre risque brut et net : effet des dispositifs de maîtrise ;
- évolution depuis la campagne précédente ;
- risques sans dispositif ou sans propriétaire."""),
            ('Ce que fait Egalyx', """Chaque cartographie dispose d’un **tableau d’analyse** : répartition par niveau, catégorie et périmètre, évolution, principaux risques. Ces chiffres sont calculés sans IA. L’**analyse IA ultra** ajoute une lecture rédigée quand l’IA est active pour vous.

La page de la cartographie propose aussi des **suggestions de dispositifs de maîtrise** pour les risques de niveau modéré ou supérieur qui n’en ont pas, et la **comparaison de deux matrices** (deux cartographies ou deux périodes) montre les risques qui montent ou baissent."""),
            ('Bien préparer les données', """L’IA ne corrige pas une mauvaise cartographie. Avant de l’utiliser : risques formulés comme des événements, échelles écrites, [évaluation](/guides/logiciel-campagne-evaluation-des-risques) validée, dispositifs reliés. Voir notre [méthode de cartographie](/guides/cartographie-des-risques-methode)."""),
            ('Utiliser l’analyse', """Relisez la synthèse, vérifiez chaque affirmation sur la matrice, puis reprenez les messages clés dans le [reporting au conseil](/guides/reporting-conseil-administration-risques). Gardez la trace de ce qui a été modifié par rapport à la proposition."""),
        ],
        faq=[
            ('L’IA peut-elle construire ma cartographie ?', 'Elle peut aider à formuler et analyser ; l’identification et la cotation se font avec les opérationnels. Une bibliothèque de risques types accélère le démarrage.'),
            ('Les statistiques dépendent-elles de l’IA ?', 'Non : dans Egalyx elles sont calculées par le logiciel et restent disponibles sans IA.'),
            ('Peut-on comparer deux cartographies ?', 'Oui, la comparaison des matrices montre l’évolution entre deux cartographies ou deux périodes.'),
        ],
        retenir='L’IA rédige l’analyse d’une cartographie fiable ; les chiffres viennent du logiciel, les cotations des opérationnels, la validation du risk manager.',
        liens=['logiciel-cartographie-des-risques', 'cartographie-des-risques-methode', 'logiciel-ia-gestion-des-risques'],
        page_produit=_DEMO,
    ),
    dict(
        slug='ia-rediger-rapport-audit',
        theme='logiciels',
        titre='Rédiger un rapport d’audit avec l’IA',
        h1='Rapport d’audit interne rédigé avec l’IA : méthode et précautions',
        description='Utiliser l’IA pour rédiger le rapport d’audit interne : premier jet du résumé exécutif et de la conclusion, relecture, validation, confidentialité.',
        intro='La rédaction du rapport est souvent le goulot d’étranglement d’une mission : le terrain est fini, les constats sont validés, mais le rapport attend des semaines. L’IA peut produire un premier jet à partir des constats, ce qui raccourcit nettement ce délai.',
        sections=[
            ('Ce que l’IA rédige bien', """- le **résumé exécutif** : contexte, opinion, constats majeurs ;
- la **conclusion** et les priorités ;
- la reformulation de constats en style homogène ;
- la synthèse des réponses des audités.

Elle ne doit pas produire les chiffres ni les faits : ceux-ci viennent des constats validés."""),
            ('La méthode dans Egalyx', """1. Fiche de l’audit → **Rédaction du rapport** → **Proposer un premier jet** : résumé exécutif et conclusion sont proposés à partir des constats et recommandations.
2. Corrigez, puis **Enregistrer le brouillon**.
3. **Valider pour le rapport** : seul le texte validé figure dans les rapports PDF et Word.
4. Le rapport suit ensuite le circuit [provisoire → réponses → définitif](/guides/logiciel-rapport-audit-interne), avec signature électronique et dossier figé.

Ce qui manque est signalé « À compléter » ; les données personnelles sont masquées avant l’envoi à l’IA."""),
            ('Relire efficacement', """| Point de relecture | Question |
| Faits | Chaque affirmation correspond-elle à un constat validé ? |
| Ton | Le rapport est-il factuel, sans jugement de personnes ? |
| Priorités | Les constats majeurs apparaissent-ils en premier ? |
| Opinion | Est-elle cohérente avec la [notation de la mission](/guides/opinion-audit-notation-mission) ? |"""),
            ('Et la présentation', """Le rapport reprend la charte de l’organisation (logo, couleurs) et, si besoin, un cartouche qualité (code, version, date, page) en tête des documents téléchargés. Voir le [modèle de rapport d’audit](/guides/modele-rapport-d-audit-interne)."""),
        ],
        faq=[
            ('Le rapport rédigé par l’IA est-il conforme aux normes ?', 'C’est l’auditeur qui en garantit la conformité : l’IA propose, il relit, corrige et valide.'),
            ('L’IA invente-t-elle des chiffres ?', 'Dans Egalyx, elle ne doit ni inventer de chiffre, de nom ou de date : ce qui manque est signalé « À compléter ».'),
            ('Le texte proposé part-il directement dans le rapport ?', 'Non : seul le texte validé par l’auditeur figure dans les rapports PDF et Word.'),
        ],
        retenir='Faites rédiger le premier jet par l’IA à partir des constats validés, relisez faits, ton et priorités, puis validez : le rapport reste celui de l’auditeur.',
        liens=['logiciel-ia-audit-interne', 'modele-rapport-d-audit-interne', 'ia-constat-audit-redaction'],
        page_produit=_DEMO,
    ),
    dict(
        slug='ia-programme-de-travail-audit',
        theme='logiciels',
        titre='Programme de travail d’audit généré par l’IA',
        h1='Préparer une mission d’audit avec l’IA : le programme de travail en quelques minutes',
        description='Générer un programme de travail d’audit avec l’IA à partir des risques, contrôles et audits précédents : tests, échantillons, documents à demander, feuilles de travail.',
        intro='Construire le programme de travail d’une mission prend souvent plusieurs jours : relire la cartographie, les contrôles, les rapports précédents, puis traduire tout cela en tests. Un logiciel qui connaît déjà ces éléments peut proposer un programme de départ que l’auditeur ajuste.',
        sections=[
            ('Les données de départ', """Un programme pertinent s’appuie sur :

- les **risques** associés au périmètre audité ;
- les **contrôles** (dispositifs de maîtrise) qui les couvrent ;
- les **audits précédents** et les recommandations encore ouvertes ;
- les incidents récents du périmètre.

D’où l’intérêt d’un outil où cartographie, contrôle interne et audit partagent les mêmes données."""),
            ('Comment Egalyx procède', """1. Associez les risques à l’audit (ou rattachez-les au processus audité).
2. Fiche de l’audit → **Préparer la mission** : la page montre les risques, contrôles et audits précédents retenus.
3. **Proposer le programme de travail** : objectifs, points d’attention, tests (procédure, critères, échantillon, pièces, charge) et documents à demander.
4. Décochez ce que vous ne gardez pas, corrigez, puis **Créer les feuilles de travail** : une feuille par risque, une pour les tests transverses et le suivi des recommandations, et la liste des documents à demander.

Les échantillons suivent la fréquence du contrôle (quotidien 25, hebdomadaire 10, mensuel 3, trimestriel 2, annuel 1). Sans IA, un programme type est proposé : un test par contrôle et un test de suivi par recommandation ouverte."""),
            ('Ce que l’auditeur doit ajuster', """- la profondeur des tests selon le risque ;
- les échantillons au regard de la population réelle ([taille d’échantillon](/guides/taille-echantillon-test-controle)) ;
- les tests sur données exhaustives quand c’est possible ;
- le budget de la mission."""),
            ('Le gain', """Le temps économisé sur la mise en forme est réinvesti dans la [prise de connaissance](/guides/preparation-mission-audit-prise-de-connaissance) et l’analyse des risques. Les feuilles existantes ne sont jamais remplacées : les nouvelles s’ajoutent."""),
        ],
        faq=[
            ('L’IA choisit-elle les tests à ma place ?', 'Elle propose ; l’auditeur coche ce qu’il garde et ajuste échantillons et procédures.'),
            ('Faut-il l’IA pour générer un programme ?', 'Non : sans IA, Egalyx propose un programme type à partir des contrôles et recommandations ouvertes.'),
            ('Le programme crée-t-il les feuilles de travail ?', 'Oui, une feuille par risque, une pour les tests transverses et le suivi des recommandations, plus la liste des documents à demander.'),
        ],
        retenir='Un programme de travail proposé à partir des risques, contrôles et audits précédents fait gagner des jours ; l’auditeur ajuste tests et échantillons avant de créer les feuilles.',
        liens=['modele-programme-de-travail-audit', 'preparation-mission-audit-prise-de-connaissance', 'logiciel-ia-audit-interne'],
        page_produit=_DEMO,
    ),
    dict(
        slug='ia-constat-audit-redaction',
        theme='logiciels',
        titre='Rédiger un constat d’audit avec l’IA',
        h1='Du carnet de notes au constat structuré : l’IA au service de l’auditeur',
        description='Transformer des notes de terrain en constat d’audit structuré avec l’IA : fait, critère, cause, conséquence, recommandation, gravité et points à vérifier.',
        intro='Sur le terrain, l’auditeur note vite : un échantillon, un écart, une explication. Transformer ces notes en constat rédigé selon la méthode (fait, critère, cause, conséquence, recommandation) prend du temps. C’est exactement le genre de tâche où l’IA est utile.',
        sections=[
            ('De la note au constat', """| Notes de terrain | Constat structuré |
| « 12 factures sur 40 sans bon de commande, surtout service généraux, ok directeur » | **Fait** : 12 factures sur 40 (30 %) payées sans bon de commande, principalement pour les services généraux. **Critère** : la procédure achats impose un bon de commande préalable. **Cause** : à compléter. **Conséquence** : achats non autorisés, risque de fraude. **Recommandation** : bloquer le paiement des factures sans bon de commande. |"""),
            ('Dans Egalyx', """1. **Nouvelle constatation** → **Rédiger à partir de mes notes** : tapez vos notes brutes.
2. **Proposer le constat** : fait, critère, cause, conséquence, recommandation, gravité et type sont remplis ; les points à vérifier s’affichent.
3. Corrigez puis **Créer la constatation**.

Depuis l’[analyse de données](/guides/logiciel-analyse-de-donnees-audit), le bouton « Rédiger le constat » pré-remplit aussi les « 5 C » à partir des anomalies d’un test."""),
            ('Les règles de relecture', """- la **cause** doit être vérifiée auprès de l’audité, l’IA ne peut que la supposer ;
- le **chiffrage** doit correspondre à la feuille de travail ;
- la **recommandation** doit traiter la cause, pas le symptôme ;
- la **gravité** doit respecter l’échelle de l’organisation.

Voir notre guide [rédiger un constat d’audit](/guides/rediger-un-constat-d-audit) et la [fiche FRAP](/guides/modele-fiche-de-constat-frap)."""),
            ('Confidentialité', """Les noms, e-mails, téléphones, numéros de compte et le nom de l’organisation sont masqués avant l’envoi à l’IA, puis remis en clair dans la proposition."""),
        ],
        faq=[
            ('L’IA peut-elle trouver la cause d’un écart ?', 'Elle peut en suggérer une ; la cause réelle se confirme avec l’audité et les preuves.'),
            ('Le constat proposé est-il enregistré automatiquement ?', 'Non, l’auditeur le corrige puis le crée lui-même.'),
            ('Peut-on rédiger un constat depuis une anomalie de données ?', 'Oui : depuis un test de l’analyse de données, « Rédiger le constat » pré-remplit les 5 C.'),
        ],
        retenir='Saisissez vos notes brutes, laissez l’IA structurer le constat selon les 5 C, puis vérifiez la cause, le chiffrage et la recommandation avant de l’enregistrer.',
        liens=['rediger-un-constat-d-audit', 'modele-fiche-de-constat-frap', 'ia-rediger-rapport-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='ia-conformite-reglementaire',
        theme='logiciels',
        titre='IA et conformité réglementaire : veille, analyse, priorités',
        h1='Conformité réglementaire assistée par l’IA : ce qu’un logiciel peut faire',
        description='IA et conformité : analyse rédigée de la veille réglementaire, détection des textes à échéance proche, priorités, avec les limites d’une IA face au droit.',
        intro='Le responsable conformité reçoit chaque mois de nouveaux textes, instructions et listes. Le défi n’est pas seulement de les lire, mais d’identifier ceux qui imposent une action, avant l’échéance. Un logiciel peut organiser cette veille et l’IA aider à la synthétiser.',
        sections=[
            ('Organiser avant d’automatiser', """L’IA n’est utile que sur une veille structurée : chaque texte enregistré avec sa source, son domaine, sa date d’effet, son impact et les actions de mise en conformité. Voir [organiser la veille réglementaire](/guides/veille-reglementaire-organiser)."""),
            ('Ce que fait Egalyx', """- **Veille réglementaire** avec tableau de bord, vue kanban, calendrier et favoris, et suivi des actions de conformité.
- **Détection de menaces réglementaires** : les textes dont l’échéance approche ou dont l’impact est fort sans action prévue sont signalés ; on peut relancer l’analyse ou ignorer une menace avec une raison.
- **Analyses rédigées** de la veille quand l’IA est active, à relire et valider.
- **Profil réglementaire** (Côte d’Ivoire / UEMOA ou France / UE) qui adapte les références citées."""),
            ('Les limites de l’IA face au droit', """| Risque | Parade |
| Interprétation erronée d’un texte | Validation par le juriste ou le responsable conformité |
| Texte non à jour | Toujours vérifier la version officielle |
| Contexte de l’entreprise ignoré | Analyse d’impact par les métiers |"""),
            ('Aller plus loin', """La veille alimente la [cartographie des risques de non-conformité](/guides/cartographie-des-risques-de-non-conformite) et le plan de la fonction conformité. Voir le [logiciel de gestion de la conformité](/guides/logiciel-gestion-conformite)."""),
        ],
        faq=[
            ('L’IA peut-elle me dire si je suis conforme ?', 'Non : elle aide à synthétiser et prioriser ; l’appréciation de conformité reste un jugement humain sur les textes officiels.'),
            ('Comment repérer les textes urgents ?', 'Egalyx signale comme menaces les textes à échéance proche ou à fort impact sans action prévue.'),
            ('La veille fonctionne-t-elle sans IA ?', 'Oui, la veille, ses vues et la détection des menaces fonctionnent sans IA.'),
        ],
        retenir='Structurez la veille, faites signaler les textes à échéance sans action, utilisez l’IA pour synthétiser, et gardez l’interprétation juridique humaine.',
        liens=['veille-reglementaire-organiser', 'logiciel-veille-reglementaire', 'logiciel-gestion-conformite'],
        page_produit=_DEMO,
    ),
    dict(
        slug='assistant-ia-grc-questions-donnees',
        theme='logiciels',
        titre='Assistant IA pour la GRC : interroger ses données en langage courant',
        h1='Un assistant pour interroger vos données de risques, d’audit et de contrôle',
        description='Interroger ses données GRC en langage courant : recommandations en retard, processus jamais audités, indicateurs de l’audit ; fonctionnement avec et sans IA.',
        intro='« Quelles recommandations critiques sont en retard ? », « Quels processus à risque élevé n’ont jamais été audités ? ». Ces questions reviennent sans cesse en comité. Un assistant intégré au logiciel GRC peut y répondre en quelques secondes, avec des liens vers les fiches.',
        sections=[
            ('Des questions utiles au quotidien', """- recommandations critiques en retard, par direction ;
- processus à risque élevé jamais audités ;
- indicateurs de l’audit de l’année : programme réalisé, délai des rapports, recommandations mises en œuvre, satisfaction, couverture ;
- tâches et échéances de la semaine ;
- fonctionnement de l’outil (« comment créer un KRI ? »)."""),
            ('Ce que fait Egalyx', """La bulle de l’assistant, en bas à droite, répond aux questions sur l’outil (à partir du centre d’aide) et sur vos données, avec les chiffres et des liens vers les fiches, **selon vos droits**.

- Les **questions courantes reçoivent une réponse sans IA** : aucune donnée ne sort du serveur.
- Pour des questions plus libres, l’IA choisit les données à lire, si elle est activée, **en lecture seule**, dans votre organisation, et les noms sont masqués avant l’envoi.
- L’assistant fonctionne même IA désactivée."""),
            ('Pourquoi c’est important pour l’adoption', """Un outil GRC est souvent boudé parce que trouver l’information demande trop de clics. Un assistant qui répond en langage courant le rend accessible aux directeurs et aux opérationnels, pas seulement aux spécialistes. Voir aussi [tableaux de bord GRC](/guides/logiciel-tableau-de-bord-grc)."""),
            ('Points de vigilance', """| Exigence | Pourquoi |
| Respect des droits d’accès | Un directeur ne doit voir que son périmètre |
| Lecture seule | L’assistant ne modifie rien |
| Cloisonnement par organisation | Aucune fuite entre clients |
| Réponses chiffrées vérifiables | Liens vers les fiches sources |"""),
        ],
        faq=[
            ('L’assistant peut-il modifier mes données ?', 'Non, il lit en lecture seule, dans la limite de vos droits.'),
            ('Faut-il l’IA pour utiliser l’assistant ?', 'Non : les questions courantes et l’aide sur l’outil fonctionnent sans IA.'),
            ('Mes données partent-elles vers un service d’IA ?', 'Les questions courantes sont traitées sans IA ; pour les questions libres, l’IA ne lit que ce que vos droits permettent et les noms sont masqués.'),
        ],
        retenir='Un assistant intégré qui répond en langage courant, selon les droits de chacun et en lecture seule, rend les données GRC accessibles à toute l’organisation.',
        liens=['logiciel-tableau-de-bord-grc', 'logiciel-ia-audit-interne', 'kpi-audit-interne-indicateurs'],
        page_produit=_DEMO,
    ),
    dict(
        slug='ia-grc-confidentialite-donnees',
        theme='logiciels',
        titre='IA dans un logiciel GRC : confidentialité et maîtrise des données',
        h1='IA et logiciel GRC : comment protéger des données d’audit et de risques sensibles',
        description='Les questions à poser sur l’IA d’un logiciel GRC : données envoyées, masquage, désactivation, traçabilité, validation humaine, réversibilité.',
        intro='Constats d’audit, fraudes, signalements, risques majeurs : un logiciel GRC contient les informations les plus sensibles de l’organisation. Avant d’activer l’IA, la direction et le délégué à la protection des données doivent savoir exactement ce qui part, où, et sous quel contrôle.',
        sections=[
            ('Les six questions à poser', """1. **Quelles données sont envoyées** au service d’IA, et lesquelles ne le sont jamais ?
2. **Les données personnelles sont-elles masquées** avant l’envoi ?
3. **Peut-on désactiver l’IA** pour toute la plateforme, une organisation, une personne ?
4. **Les fonctions restent-elles utilisables sans IA ?**
5. **L’usage est-il tracé** (qui a lancé quelle analyse) ?
6. **Une validation humaine** est-elle imposée avant tout enregistrement ?"""),
            ('Les réponses d’Egalyx', """| Question | Réponse |
| Données envoyées | Les noms, e-mails, téléphones, numéros de compte et nom de l’organisation sont masqués avant l’envoi puis remis en clair ; l’analyse de données n’envoie jamais les fichiers |
| Désactivation | Pour toute la plateforme, pour une organisation (module « Analyse IA ») ou pour une personne (permission) |
| Sans IA | Les boutons d’IA disparaissent, le reste fonctionne ; des propositions automatiques sans IA restent disponibles |
| Traçabilité | Tableau de suivi des analyses IA pour l’administrateur |
| Validation | Toutes les propositions sont à relire et valider ; seul le texte validé entre dans les rapports |
| Assistant | Questions courantes traitées sans IA ; sinon lecture seule, selon les droits, noms masqués |"""),
            ('Le cadre réglementaire', """Selon le pays, la protection des données relève du RGPD, de la loi ivoirienne de 2013 ([ARTCI](/guides/protection-donnees-personnelles-cote-d-ivoire-artci)) ou d’autres lois nationales. Documentez l’usage de l’IA dans le registre des traitements et, si nécessaire, dans une [analyse d’impact](/guides/analyse-impact-protection-donnees-aipd)."""),
            ('Une politique d’usage interne', """Fixez par écrit qui peut utiliser l’IA, pour quelles tâches, et l’obligation de relecture. Le module peut être activé progressivement : d’abord l’audit interne, puis les autres fonctions."""),
        ],
        faq=[
            ('Peut-on utiliser Egalyx sans IA ?', 'Oui : l’IA est optionnelle et peut être coupée à tous les niveaux sans perdre les autres fonctions.'),
            ('Les fichiers d’analyse de données passent-ils par l’IA ?', 'Non, l’IA ne reçoit jamais les fichiers ; elle propose seulement correspondances, synthèse et rédaction.'),
            ('Qui voit l’utilisation de l’IA ?', 'L’administrateur de l’organisation dispose d’un tableau de suivi des analyses IA.'),
        ],
        retenir='Avant d’activer l’IA d’un logiciel GRC, vérifiez masquage, désactivation à tous les niveaux, fonctionnement sans IA, traçabilité et validation humaine.',
        liens=['logiciel-ia-audit-interne', 'rgpd-registre-des-traitements', 'logiciel-grc-hebergement-securite-donnees'],
        page_produit=_DEMO,
    ),
]
