"""Guides — lot 20 : modèles et checklists (10 articles)."""

ARTICLES = [
    dict(
        slug='modele-cartographie-des-risques-excel',
        theme='modeles',
        titre='Modèle de cartographie des risques (structure Excel)',
        h1='Modèle de cartographie des risques : la structure à reprendre dans Excel',
        description='Modèle de cartographie des risques prêt à reproduire : colonnes, échelles, formules de cotation brute et nette, exemple rempli et conseils pour passer à un logiciel.',
        intro='Beaucoup de démarches de gestion des risques commencent dans un tableur. Voici une structure de cartographie simple, cohérente avec les bonnes pratiques, que vous pouvez reproduire dans Excel puis importer plus tard dans un logiciel.',
        sections=[
            ('Les colonnes du modèle', """| Colonne | Contenu |
| Référence | RSQ-001 |
| Processus | Achats |
| Intitulé du risque | Paiement d’un fournisseur fictif |
| Causes | Création de fiche fournisseur non contrôlée |
| Conséquences | Perte financière, réputation |
| Propriétaire | Directeur des achats |
| Probabilité brute (1-5) | 3 |
| Impact brut (1-5) | 4 |
| Score brut | = P × I → 12 |
| Contrôles existants | Validation des créations de fournisseurs par la comptabilité |
| Efficacité des contrôles | Moyenne |
| Probabilité nette / Impact net | 2 / 4 |
| Score net | 8 |
| Appétence respectée ? | Oui / Non |
| Plan d’action | Contre-appel des RIB, revue trimestrielle du fichier |
| Échéance et responsable | 30/06, responsable comptable |"""),
            ('Un onglet pour les échelles', """Ajoutez un onglet qui décrit chaque niveau de probabilité et d’impact (financier, réglementaire, réputation, humain), selon la méthode de notre guide sur les [échelles de cotation](/guides/echelle-probabilite-impact-cotation). Sans cet onglet, chacun interprète « 3 » à sa façon."""),
            ('La matrice', """Un tableau croisé dynamique (probabilité en lignes, impact en colonnes, nombre de risques dans les cases) et une mise en forme conditionnelle par zone produisent une [matrice de criticité](/guides/matrice-de-criticite-heatmap) simple."""),
            ('Les limites du tableur', """Un tableur ne gère ni l’historique des cotations, ni les liens avec les incidents et les contrôles, ni les droits par entité, ni les relances. Quand la cartographie dépasse quelques dizaines de risques ou plusieurs entités, un [logiciel de cartographie](/guides/logiciel-cartographie-des-risques) devient plus efficace."""),
        ],
        faq=[
            ('Quelles colonnes mettre dans une cartographie des risques ?', 'Référence, processus, risque, causes, conséquences, propriétaire, cotation brute, contrôles, cotation nette, appétence et plan d’action.'),
            ('Comment calculer le score d’un risque ?', 'Le plus souvent par le produit probabilité × impact, sur des échelles de 1 à 5.'),
            ('Peut-on importer ce modèle dans un logiciel ?', 'Oui, une structure propre de ce type facilite l’import dans un logiciel de gestion des risques.'),
        ],
        retenir='Une cartographie Excel bien structurée comprend la description du risque, la cotation brute et nette, les contrôles, l’appétence et le plan d’action, avec un onglet d’échelles.',
        liens=['cartographie-des-risques-methode', 'registre-des-risques-modele', 'echelle-probabilite-impact-cotation'],
        page_produit=('Logiciel de cartographie des risques', '/guides/logiciel-cartographie-des-risques'),
    ),
    dict(
        slug='modele-plan-d-action-correctif',
        theme='modeles',
        titre='Modèle de plan d’action correctif',
        h1='Modèle de plan d’action correctif : structure et exemple',
        description='Modèle de plan d’action correctif : rubriques, formulation des actions, responsables, échéances, preuves de réalisation, statuts et exemple rempli.',
        intro='Qu’il fasse suite à un audit, un incident, une inspection ou une non-conformité, un plan d’action correctif doit répondre à quatre questions : quoi, qui, quand, et comment saura-t-on que c’est fait ? Voici un modèle simple.',
        sections=[
            ('Les rubriques', """| Rubrique | Exemple |
| Référence | PA-2026-014 |
| Origine | Audit des achats, constat n° 3 |
| Constat ou risque | Modifications de RIB fournisseurs sans contrôle |
| Cause racine | Absence de procédure, droits trop larges |
| Action | Mettre en place un contre-appel et une double validation des modifications de RIB |
| Responsable | Responsable comptabilité fournisseurs |
| Échéance | 31 mars |
| Priorité | Élevée |
| Preuve attendue | Procédure diffusée et journal des modifications validées |
| Statut | À faire / En cours / Réalisé / Vérifié / Clos |
| Commentaire de suivi | Avancement, difficultés |"""),
            ('Bien formuler une action', """Une bonne action est **précise**, **réalisable** et **vérifiable**. « Renforcer les contrôles » ne se vérifie pas ; « mettre en place une double validation des modifications de RIB dans le système » oui. Traitez la [cause racine](/guides/cause-racine-analyse-5-pourquoi) plutôt que le symptôme."""),
            ('Les statuts et la clôture', """Distinguez « réalisé » (déclaré par le responsable) de « vérifié » (preuve examinée par la fonction qui a émis le constat). Seule la vérification permet la clôture. Les échéances dépassées sont relancées puis escaladées, comme décrit dans le [tableau de bord des plans d’action](/guides/tableau-de-bord-plans-d-action)."""),
            ('Exemple de plan sur plusieurs actions', """1. Rédiger la procédure de modification des RIB — comptabilité — 15 février.
2. Restreindre les droits de modification dans le système — informatique — 28 février.
3. Revoir les modifications des 12 derniers mois — contrôle interne — 31 mars.
4. Former l’équipe — comptabilité — 31 mars."""),
        ],
        faq=[
            ('Que doit contenir un plan d’action correctif ?', 'Le constat, la cause, l’action précise, le responsable, l’échéance, la priorité, la preuve attendue et le statut.'),
            ('Qui vérifie qu’une action est réalisée ?', 'La fonction qui a émis le constat (audit, contrôle, conformité) examine la preuve avant de clôturer.'),
            ('Comment éviter les actions vagues ?', 'En exigeant une formulation précise et une preuve de réalisation vérifiable.'),
        ],
        retenir='Formulez des actions précises qui traitent la cause, avec responsable, échéance et preuve attendue, et ne clôturez qu’après vérification.',
        liens=['tableau-de-bord-plans-d-action', 'cause-racine-analyse-5-pourquoi', 'suivi-des-recommandations-audit'],
        page_produit=('Logiciel de gestion des plans d’action', '/guides/logiciel-gestion-plans-d-action'),
    ),
    dict(
        slug='modele-fiche-de-constat-frap',
        theme='modeles',
        titre='Modèle de fiche de constat (FRAP)',
        h1='Modèle de fiche de constat d’audit (FRAP) : structure et exemple',
        description='Modèle de fiche de révélation et d’analyse de problème (FRAP) : faits, critère, causes, conséquences, recommandation, réponse de l’audité et exemple rempli.',
        intro='La FRAP — feuille de révélation et d’analyse de problème — est l’outil classique de l’auditeur francophone pour formaliser un constat. Elle oblige à distinguer les faits, la norme, les causes et les conséquences avant de recommander.',
        sections=[
            ('Les rubriques de la FRAP', """| Rubrique | Contenu |
| Intitulé du problème | Titre court et factuel |
| Constat (faits) | Ce qui a été observé, chiffré, avec la preuve |
| Critère | La règle, la procédure ou la bonne pratique attendue |
| Causes | Pourquoi l’écart existe |
| Conséquences | Risque ou impact réel ou potentiel |
| Recommandation | Action proposée, qui traite la cause |
| Réponse de l’audité | Accord, plan d’action, responsable, échéance |
| Référence aux papiers de travail | Où se trouvent les preuves |"""),
            ('Un exemple rempli', """- **Problème** : avances sur salaires non régularisées.
- **Constat** : sur 40 avances accordées en 2026, 11 (28 %) n’ont pas été récupérées sur la paie, pour un total de 3,2 millions FCFA.
- **Critère** : la procédure RH prévoit un remboursement sur les trois paies suivantes.
- **Causes** : aucun lien entre le registre des avances et le logiciel de paie ; pas de suivi mensuel.
- **Conséquences** : perte financière, inégalité de traitement.
- **Recommandation** : paramétrer la retenue automatique dans la paie et instaurer un rapprochement mensuel.
- **Réponse** : accord ; DRH ; 30 avril."""),
            ('Les erreurs à éviter', """Confondre constat et cause (« absence de procédure » est souvent une cause), recommander sans traiter la cause, ne pas chiffrer l’enjeu, ou formuler un jugement non étayé. Notre guide sur la [rédaction des constats](/guides/rediger-un-constat-d-audit) détaille ces points."""),
            ('De la FRAP au rapport', """Les FRAP validées avec l’audité en [réunion de clôture](/guides/reunion-de-cloture-audit) alimentent directement le rapport. Hiérarchisez-les selon le risque pour présenter d’abord les constats majeurs ([modèle de rapport](/guides/modele-rapport-d-audit-interne))."""),
        ],
        faq=[
            ('Que signifie FRAP ?', 'Feuille de révélation et d’analyse de problème, outil de formalisation des constats d’audit.'),
            ('Quelles sont les rubriques d’une FRAP ?', 'Problème, faits, critère, causes, conséquences, recommandation et réponse de l’audité.'),
            ('La FRAP est-elle partagée avec l’audité ?', 'Oui, elle est validée avec lui avant le rapport pour confirmer les faits et recueillir sa réponse.'),
        ],
        retenir='Une FRAP sépare faits, critère, causes et conséquences, chiffre l’enjeu, recommande sur la cause et recueille la réponse de l’audité avant le rapport.',
        liens=['rediger-un-constat-d-audit', 'modele-rapport-d-audit-interne', 'cause-racine-analyse-5-pourquoi'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='modele-plan-d-audit-annuel',
        theme='modeles',
        titre='Modèle de plan d’audit annuel',
        h1='Modèle de plan d’audit annuel : structure et présentation au comité',
        description='Modèle de plan d’audit annuel : contexte, méthode, liste des missions, calendrier, ressources, couverture des risques, réserve et missions non retenues.',
        intro='Le plan d’audit annuel est le document par lequel le comité d’audit approuve le travail de l’audit interne pour l’année. Il doit montrer en quelques pages pourquoi ces missions ont été retenues et avec quels moyens elles seront réalisées.',
        sections=[
            ('La structure du document', """1. **Contexte** : stratégie, changements de l’année, attentes de la direction et du comité.
2. **Méthode** : [univers d’audit](/guides/univers-d-audit-construire), cotation des risques, cycle de couverture.
3. **Missions retenues** : tableau détaillé.
4. **Ressources** : jours disponibles, compétences, co-sourcing.
5. **Couverture** : risques majeurs couverts et non couverts.
6. **Autres activités** : suivi des recommandations, conseil, qualité.
7. **Demande d’approbation**."""),
            ('Le tableau des missions', """| Mission | Risque principal | Priorité | Type | Trimestre | Jours |
| Achats et fournisseurs | Fraude aux paiements | Élevée | Assurance | T1 | 40 |
| Sécurité informatique | Cyberattaque | Élevée | Assurance (co-sourcing) | T2 | 35 |
| Conformité LCB-FT | Sanction du régulateur | Élevée | Conformité | T2 | 30 |
| Projet ERP | Dépassement, mauvaise conception | Moyenne | Conseil | T3 | 20 |
| Filiale X | Contrôle interne local | Moyenne | Assurance | T4 | 30 |
| Réserve | Missions non prévues | — | — | — | 25 |"""),
            ('Montrer ce qui n’est pas couvert', """Listez les risques élevés qui ne seront pas audités cette année et pourquoi (couverture par une autre fonction, ressources). Le comité accepte ce choix en connaissance de cause. La [cartographie des assurances](/guides/cartographie-des-assurances-assurance-map) aide à justifier ces arbitrages."""),
            ('Faire vivre le plan', """Le plan est révisé en cours d’année si les risques évoluent ; toute modification significative est soumise au comité. Le taux de réalisation est suivi dans les [indicateurs de l’audit](/guides/kpi-audit-interne-indicateurs). Voir aussi le [plan fondé sur les risques](/guides/plan-audit-fonde-sur-les-risques)."""),
        ],
        faq=[
            ('Qui approuve le plan d’audit annuel ?', 'Le conseil d’administration ou son comité d’audit, sur proposition du responsable de l’audit interne.'),
            ('Faut-il prévoir une réserve dans le plan ?', 'Oui, souvent 10 à 20 % des jours pour les missions non prévues.'),
            ('Le plan peut-il changer en cours d’année ?', 'Oui, si les risques évoluent ; les changements significatifs sont soumis au comité.'),
        ],
        retenir='Présentez la méthode, un tableau des missions reliées aux risques, les ressources, une réserve et les risques non couverts, puis faites approuver le plan par le comité.',
        liens=['plan-audit-fonde-sur-les-risques', 'univers-d-audit-construire', 'budget-fonction-audit-interne'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='modele-charte-de-controle-interne',
        theme='modeles',
        titre='Modèle de charte de contrôle interne',
        h1='Modèle de charte de contrôle interne : le plan type',
        description='Modèle de charte de contrôle interne : objectifs, référentiel, principes, rôles des acteurs, trois lignes, contrôle permanent, reporting et mise à jour.',
        intro='La charte de contrôle interne fixe le cadre : à quoi sert le contrôle interne, sur quel référentiel il s’appuie et qui fait quoi. Elle est approuvée par la direction générale, souvent présentée au conseil, et diffusée à tous les responsables.',
        sections=[
            ('Le plan type', """1. **Objet et champ d’application** : entités et activités couvertes.
2. **Définition et objectifs** : opérations, information financière, conformité, protection des actifs.
3. **Référentiel** : [COSO 2013](/guides/coso-2013-17-principes) ou référentiel adopté.
4. **Principes** : séparation des tâches, délégations, traçabilité, contrôle à tous les niveaux.
5. **Organisation et rôles** : conseil, comité d’audit, direction, managers, collaborateurs, fonctions de contrôle.
6. **Dispositif de contrôle permanent** : niveaux 1 et 2.
7. **Contrôle périodique** : rôle de l’audit interne.
8. **Documentation** : procédures, matrices, preuves.
9. **Reporting** : déficiences, plans d’action, rapport annuel.
10. **Mise à jour et approbation**."""),
            ('Les rôles à préciser', """| Acteur | Responsabilité |
| Conseil / comité d’audit | Supervise l’efficacité du dispositif |
| Direction générale | Définit et met en œuvre le dispositif |
| Managers | Exécutent et font exécuter les contrôles de premier niveau |
| Contrôle interne | Anime, documente, réalise les contrôles de deuxième niveau |
| Audit interne | Évalue de façon indépendante |
| Collaborateurs | Appliquent les procédures, signalent les anomalies |"""),
            ('Le lien avec les trois lignes', """La charte s’appuie sur le [modèle des trois lignes](/guides/trois-lignes-de-maitrise-modele-iia) et précise l’articulation entre contrôle permanent et contrôle périodique, notamment dans les secteurs régulés ([banque](/guides/controle-permanent-periodique-banque))."""),
            ('Faire vivre la charte', """Revue tous les deux ou trois ans, diffusion aux nouveaux managers, référence dans les procédures. Le [rapport annuel de contrôle interne](/guides/rapport-annuel-controle-interne) rend compte de sa mise en œuvre."""),
        ],
        faq=[
            ('Qu’est-ce qu’une charte de contrôle interne ?', 'Un document qui définit les objectifs, le référentiel, les principes et les rôles du dispositif de contrôle interne.'),
            ('Qui approuve la charte de contrôle interne ?', 'La direction générale, souvent après présentation au comité d’audit ou au conseil.'),
            ('Quelle différence avec la charte d’audit interne ?', 'La charte d’audit fixe le cadre de la fonction d’audit ; celle de contrôle interne couvre tout le dispositif de maîtrise.'),
        ],
        retenir='Une charte de contrôle interne définit objectifs, référentiel, principes et rôles de chaque acteur, articule contrôle permanent et périodique et se revoit régulièrement.',
        liens=['coso-2013-17-principes', 'trois-lignes-de-maitrise-modele-iia', 'charte-audit-interne-modele'],
        page_produit=('Logiciel de contrôle interne', '/guides/logiciel-controle-interne'),
    ),
    dict(
        slug='modele-politique-gestion-des-risques',
        theme='modeles',
        titre='Modèle de politique de gestion des risques',
        h1='Modèle de politique de gestion des risques : le plan type',
        description='Modèle de politique de gestion des risques : objectifs, référentiel, appétence, gouvernance, processus, échelles, reporting, rôles et revue.',
        intro='La politique de gestion des risques formalise l’engagement de l’organisation et les règles communes : comment identifier, évaluer, traiter et suivre les risques, et qui en est responsable. Elle est approuvée par le conseil d’administration.',
        sections=[
            ('Le plan type', """1. **Objet** : pourquoi l’organisation gère ses risques.
2. **Champ** : entités, activités, catégories de risques.
3. **Référentiel** : [ISO 31000](/guides/iso-31000-management-du-risque), [COSO ERM](/guides/coso-erm-2017).
4. **Appétence au risque** : déclaration générale et limites principales.
5. **Gouvernance** : conseil, comité des risques, direction, fonction risques, propriétaires.
6. **Processus** : identification, évaluation, traitement, suivi.
7. **Échelles de cotation** (en annexe).
8. **Indicateurs et incidents** : KRI, déclaration des incidents.
9. **Reporting** : contenu et fréquence.
10. **Revue de la politique**."""),
            ('La déclaration d’appétence', """Elle exprime en quelques phrases ce que l’organisation accepte et refuse : par exemple, « aucune tolérance pour la non-conformité réglementaire délibérée ; appétence modérée pour le risque de crédit dans la limite de X % de créances douteuses ; faible appétence pour les interruptions d’activité de plus de 24 heures ». Voir [appétence au risque](/guides/appetence-au-risque-definition)."""),
            ('Les rôles', """| Acteur | Rôle |
| Conseil | Approuve la politique et l’appétence, supervise |
| Comité des risques | Examine la cartographie et les dépassements |
| Direction générale | Met en œuvre, arbitre |
| Fonction risques | Méthode, animation, consolidation, reporting |
| Propriétaires de risques | Évaluent et traitent leurs risques |
| Audit interne | Évalue l’efficacité du dispositif |"""),
            ('Appliquer la politique', """La politique se traduit par une [cartographie](/guides/cartographie-des-risques-methode), des KRI, une base d’incidents et un reporting régulier. Elle est revue au moins tous les trois ans ou lors d’un changement majeur de stratégie."""),
        ],
        faq=[
            ('Qui approuve la politique de gestion des risques ?', 'Le conseil d’administration, sur proposition de la direction générale.'),
            ('Que contient une politique de gestion des risques ?', 'Objectifs, référentiel, appétence, gouvernance, processus, échelles, reporting et modalités de revue.'),
            ('À quelle fréquence la revoir ?', 'Au moins tous les trois ans, ou lors d’un changement majeur.'),
        ],
        retenir='La politique fixe le référentiel, l’appétence, les rôles, le processus et le reporting ; approuvée par le conseil, elle se traduit par la cartographie, les KRI et les incidents.',
        liens=['appetence-au-risque-definition', 'iso-31000-management-du-risque', 'cartographie-des-risques-methode'],
        page_produit=('Logiciel de gestion des risques', '/guides/logiciel-gestion-des-risques'),
    ),
    dict(
        slug='modele-politique-de-conformite',
        theme='modeles',
        titre='Modèle de politique de conformité',
        h1='Modèle de politique de conformité : le plan type',
        description='Modèle de politique de conformité : objet, périmètre réglementaire, rôle de la fonction conformité, responsabilités, risques, contrôles, formation, alerte et reporting.',
        intro='La politique de conformité affirme l’engagement de l’organisation à respecter les règles et décrit l’organisation qui le garantit. Elle donne à la fonction conformité son mandat et rappelle à chacun ses responsabilités.',
        sections=[
            ('Le plan type', """1. **Engagement** de la direction et du conseil.
2. **Définitions** : risque de non-conformité, obligations couvertes.
3. **Périmètre** : domaines réglementaires (LCB-FT, anticorruption, données personnelles, protection de la clientèle, sectoriel).
4. **Organisation** : rattachement, indépendance et moyens de la [fonction conformité](/guides/fonction-conformite-organiser).
5. **Responsabilités** des métiers, des managers et des collaborateurs.
6. **Dispositif** : cartographie, procédures, contrôles, veille.
7. **Formation et sensibilisation**.
8. **Dispositif d’alerte** et protection des lanceurs d’alerte.
9. **Sanctions** en cas de manquement.
10. **Reporting** et revue de la politique."""),
            ('Le mandat de la fonction conformité', """| Élément | Contenu |
| Accès | À toute information et toute personne nécessaires |
| Indépendance | Pas de responsabilité commerciale ou opérationnelle |
| Escalade | Accès direct au conseil ou au comité des risques |
| Avis | Consultation obligatoire sur les nouveaux produits et opérations sensibles |
| Reporting | Rapport annuel au conseil |"""),
            ('Le rôle de chacun', """La conformité est l’affaire de tous : chaque manager est responsable du respect des règles dans son activité, la fonction conformité conseille, contrôle et alerte. La politique rappelle les canaux pour poser une question ou [signaler un manquement](/guides/dispositif-d-alerte-lanceur)."""),
            ('Les documents liés', """La politique s’accompagne de procédures thématiques : [procédure LCB-FT](/guides/modele-procedure-lcb-ft), [code de conduite](/guides/modele-code-de-conduite-anticorruption), [politique cadeaux](/guides/modele-politique-cadeaux-invitations), procédure de protection des données."""),
        ],
        faq=[
            ('Qu’est-ce qu’une politique de conformité ?', 'Un document qui affirme l’engagement à respecter les règles et organise le dispositif qui le garantit.'),
            ('Qui approuve la politique de conformité ?', 'Le conseil d’administration ou la direction générale selon la gouvernance de l’organisation.'),
            ('La politique remplace-t-elle les procédures ?', 'Non : elle fixe le cadre, les procédures thématiques précisent les règles opérationnelles.'),
        ],
        retenir='Affirmez l’engagement de la direction, définissez le périmètre et le mandat de la conformité, rappelez les responsabilités de chacun et reliez la politique aux procédures thématiques.',
        liens=['fonction-conformite-organiser', 'cartographie-des-risques-de-non-conformite', 'modele-procedure-lcb-ft'],
        page_produit=('Logiciel de gestion de la conformité', '/guides/logiciel-gestion-conformite'),
    ),
    dict(
        slug='checklist-audit-immobilisations',
        theme='modeles',
        titre='Checklist d’audit des immobilisations',
        h1='Checklist d’audit des immobilisations : les points de contrôle',
        description='Checklist d’audit des immobilisations : procédures, acquisitions, fichier, inventaire physique, cessions, amortissements, dépréciations, assurances et tests.',
        intro='Cette checklist couvre les points essentiels d’un audit des immobilisations corporelles. Elle s’utilise pour préparer le programme de travail, à adapter selon la taille et le secteur de l’organisation.',
        sections=[
            ('Organisation et procédures', """- Une procédure d’investissement et de gestion des immobilisations existe et est à jour.
- Les seuils d’immobilisation et les durées d’amortissement sont définis.
- Les délégations d’autorisation des investissements sont formalisées.
- Les fonctions d’achat, d’enregistrement et de garde sont séparées."""),
            ('Acquisitions et fichier', """- Un échantillon d’acquisitions est autorisé, budgété et justifié.
- Les biens sont enregistrés à la bonne date et au bon montant.
- Le fichier des immobilisations est rapproché de la comptabilité.
- Chaque bien a un numéro d’inventaire, une localisation et un responsable.
- Les dépenses d’entretien ne sont pas immobilisées à tort (et inversement)."""),
            ('Existence et sorties', """- Un inventaire physique a été réalisé dans l’année ou le cycle prévu.
- Les écarts d’inventaire sont analysés et régularisés.
- Test d’existence : biens choisis dans le fichier retrouvés physiquement.
- Test d’exhaustivité : biens observés retrouvés dans le fichier.
- Les cessions et mises au rebut sont autorisées, justifiées et comptabilisées.
- Les cessions à des salariés ou dirigeants respectent un prix justifié."""),
            ('Évaluation et protection', """| Point | Test |
| Amortissements | Recalcul sur échantillon |
| Dépréciations | Revue des biens inutilisés ou endommagés |
| Assurances | Valeurs assurées cohérentes avec les biens |
| Biens en location ou mis à disposition | Contrats recensés |
| Titres de propriété | Vérification pour terrains, bâtiments, véhicules |

Les contrôles clés sont détaillés dans le guide [contrôle interne des immobilisations](/guides/controle-interne-immobilisations)."""),
        ],
        faq=[
            ('Comment tester l’existence des immobilisations ?', 'En sélectionnant des biens dans le fichier et en les retrouvant physiquement.'),
            ('Comment tester l’exhaustivité ?', 'En partant des biens observés sur site et en vérifiant qu’ils figurent dans le fichier.'),
            ('Faut-il recalculer les amortissements ?', 'Oui, sur un échantillon, pour vérifier les durées et les bases utilisées.'),
        ],
        retenir='Vérifiez procédures et délégations, testez l’existence et l’exhaustivité dans les deux sens, contrôlez les sorties et recalculez les amortissements.',
        liens=['controle-interne-immobilisations', 'modele-programme-de-travail-audit', 'checklist-cloture-comptable'],
        page_produit=('Logiciel de papiers de travail d’audit', '/guides/logiciel-papiers-de-travail-audit'),
    ),
    dict(
        slug='checklist-audit-gouvernance',
        theme='modeles',
        titre='Checklist d’audit de la gouvernance',
        h1='Checklist d’audit de la gouvernance : conseil, comités et direction',
        description='Checklist d’audit de la gouvernance : composition et fonctionnement du conseil, comités, délégations, éthique, information, gestion des risques et rémunérations.',
        intro='La gouvernance — la façon dont l’organisation est dirigée et contrôlée — est un sujet d’audit délicat mais essentiel. Les normes de l’IIA demandent à l’audit interne d’évaluer les processus de gouvernance. Cette checklist aide à cadrer une telle mission.',
        sections=[
            ('Conseil d’administration', """- La composition est conforme aux statuts et à la réglementation (nombre, indépendance, compétences).
- Le conseil se réunit selon la fréquence prévue ; les procès-verbaux sont tenus et signés.
- Un règlement intérieur précise le fonctionnement du conseil.
- Les administrateurs reçoivent l’information à temps avant les séances.
- Une évaluation du fonctionnement du conseil est réalisée périodiquement."""),
            ('Comités spécialisés', """- Le comité d’audit dispose d’une charte ([modèle](/guides/modele-charte-comite-d-audit)).
- Il examine les comptes, le contrôle interne, l’audit interne et externe.
- Il rencontre l’audit interne et les commissaires aux comptes, y compris hors présence de la direction.
- Les autres comités (risques, rémunérations) ont un mandat écrit et rendent compte au conseil."""),
            ('Direction et délégations', """| Point | Vérification |
| Délégations de pouvoirs | Formalisées, à jour, connues ([guide](/guides/delegation-de-pouvoirs-signature)) |
| Signatures bancaires | Cohérentes avec les délégations |
| Conflits d’intérêts | Déclarations annuelles des dirigeants et administrateurs |
| Conventions réglementées | Identifiées, autorisées et rapportées |
| Rémunérations des dirigeants | Approuvées par l’organe compétent |"""),
            ('Éthique, risques et information', """- Un code de conduite est adopté et diffusé.
- Un dispositif d’alerte fonctionne.
- Le conseil approuve l’appétence au risque et examine la cartographie.
- Le [reporting des risques](/guides/reporting-conseil-administration-risques) au conseil est régulier.
- Les décisions du conseil font l’objet d’un suivi d’exécution."""),
        ],
        faq=[
            ('L’audit interne peut-il auditer la gouvernance ?', 'Oui, les normes de l’IIA prévoient l’évaluation des processus de gouvernance, avec tact et le soutien du comité d’audit.'),
            ('Quels documents demander pour un audit de gouvernance ?', 'Statuts, règlement intérieur, procès-verbaux, chartes des comités, délégations, déclarations de conflits d’intérêts.'),
            ('À qui présenter les résultats ?', 'Au comité d’audit, puis au conseil, la direction générale étant elle-même concernée.'),
        ],
        retenir='Vérifiez composition et fonctionnement du conseil et des comités, délégations, conflits d’intérêts, éthique et reporting des risques, et présentez les résultats au comité d’audit.',
        liens=['comite-d-audit-role-missions', 'delegation-de-pouvoirs-signature', 'environnement-de-controle-tone-at-the-top'],
        page_produit=('Logiciel d’audit interne', '/guides/logiciel-audit-interne'),
    ),
    dict(
        slug='modele-tableau-suivi-recommandations',
        theme='modeles',
        titre='Modèle de tableau de suivi des recommandations',
        h1='Modèle de tableau de suivi des recommandations d’audit',
        description='Modèle de tableau de suivi des recommandations : colonnes, statuts, priorités, ancienneté, relances, vue de synthèse pour le comité d’audit et exemple.',
        intro='Une recommandation non suivie est un risque laissé ouvert. Le tableau de suivi centralise toutes les recommandations, quelle que soit leur origine, et permet de rendre compte au comité d’audit de leur mise en œuvre.',
        sections=[
            ('Les colonnes du tableau', """| Colonne | Exemple |
| Référence | REC-2026-031 |
| Origine | Audit interne / commissaire aux comptes / régulateur |
| Mission et date du rapport | Audit des achats, mars 2026 |
| Constat résumé | Modifications de RIB non contrôlées |
| Recommandation | Mettre en place une double validation |
| Priorité | Élevée |
| Responsable | Directeur financier |
| Échéance initiale / révisée | 30/06 – 30/09 |
| Statut | Non commencée / En cours / Réalisée / Vérifiée |
| Preuve | Procédure, journal de validation |
| Dernier commentaire | Paramétrage en test |"""),
            ('La synthèse pour le comité', """| Priorité | Ouvertes | En retard | Plus de 12 mois |
| Élevée | 8 | 3 | 1 |
| Moyenne | 21 | 6 | 2 |
| Faible | 14 | 4 | 3 |

Ajoutez la liste nominative des recommandations élevées en retard, avec l’explication du responsable."""),
            ('Les règles de suivi', """- relance avant échéance puis à échéance ;
- un seul report d’échéance sans validation du comité ;
- clôture sur preuve vérifiée par l’audit, avec test pour les priorités élevées ;
- acceptation du risque par la direction formalisée si elle renonce à une recommandation.

Voir le [suivi des recommandations](/guides/suivi-des-recommandations-audit)."""),
            ('Du tableur au logiciel', """Le tableur convient pour quelques dizaines de recommandations. Au-delà, ou avec plusieurs sources, les relances, l’historique et la synthèse automatique justifient un [logiciel de suivi des recommandations](/guides/logiciel-suivi-des-recommandations)."""),
        ],
        faq=[
            ('Quelles colonnes dans un tableau de suivi des recommandations ?', 'Référence, origine, constat, recommandation, priorité, responsable, échéances, statut, preuve et commentaire.'),
            ('Qui tient le tableau de suivi ?', 'En général l’audit interne, qui centralise les retours des responsables.'),
            ('Que faire si la direction refuse une recommandation ?', 'Formaliser l’acceptation du risque par la direction et en informer le comité d’audit.'),
        ],
        retenir='Centralisez toutes les recommandations avec priorité, responsable, échéance, statut et preuve, encadrez les reports et présentez une synthèse par priorité et ancienneté au comité.',
        liens=['suivi-des-recommandations-audit', 'tableau-de-bord-plans-d-action', 'logiciel-suivi-des-recommandations'],
        page_produit=('Logiciel de suivi des recommandations', '/guides/logiciel-suivi-des-recommandations'),
    ),
]
