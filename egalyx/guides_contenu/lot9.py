"""Guides — lot 9 : modèles et checklists (8) et secteurs (2)."""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='checklist-audit-ventes-creances-clients',
        theme='modeles',
        titre='Checklist d’audit des ventes et créances clients',
        h1='Checklist d’audit des ventes et des créances clients',
        description='Checklist d’audit du cycle ventes : clients, conditions commerciales, remises, facturation, encaissements, relances, créances douteuses et tests de données.',
        intro='Le cycle ventes conditionne le chiffre d’affaires et la trésorerie. Ses risques : ventes non facturées, remises non autorisées, crédits accordés sans contrôle, créances qui vieillissent sans relance, encaissements détournés. Voici les points à vérifier.',
        sections=[
            ('Clients et conditions commerciales', """- Création des clients sur justificatifs, séparée de la facturation et des encaissements.
- Limite de crédit fixée par client et respectée.
- Grille de prix et conditions de paiement validées.
- Remises et gestes commerciaux au-delà d’un seuil approuvés par un responsable.
- Clients sensibles soumis aux règles de [connaissance client](/guides/approche-par-les-risques-lcb-ft) si votre secteur l’exige."""),
            ('Facturation et encaissements', """- Toute livraison donne lieu à une facture (rapprochement bons de livraison et factures).
- Numérotation des factures continue, sans trou.
- Avoirs justifiés et approuvés.
- Encaissements enregistrés par une personne qui ne tient pas les comptes clients.
- Espèces remises en banque rapidement, sans compensation avec des dépenses."""),
            ('Créances et recouvrement', """- Balance âgée produite chaque mois et analysée.
- Relances graduées et tracées.
- Créances douteuses provisionnées selon une méthode écrite.
- Passages en perte approuvés à un niveau élevé.
- Confirmation des soldes auprès d’un échantillon de clients."""),
            ('Tests sur toutes les données', """| Test | Ce qu’il révèle |
| Livraisons sans facture | Ventes non facturées |
| Remises au-delà de la délégation | Avantages non autorisés |
| Avoirs émis juste après la clôture | Chiffre d’affaires gonflé |
| Clients au-delà de leur limite de crédit | Contrôle contourné |
| Écart entre encaissements et remises en banque | Détournement possible |

Ces tests sont proposés dans le [logiciel d’analyse de données](/guides/logiciel-analyse-de-donnees-audit) d’Egalyx (ventes, remises, avoirs)."""),
        ],
        faq=[
            ('Que vérifier dans un audit des ventes ?', 'La création des clients, les conditions et remises, la facturation de toutes les livraisons, la séparation des encaissements, la balance âgée et les provisions.'),
            ('Comment repérer des ventes non facturées ?', 'En rapprochant toutes les livraisons des factures sur la période.'),
            ('Pourquoi surveiller les avoirs de début de période ?', 'Parce qu’ils peuvent annuler des ventes enregistrées artificiellement avant la clôture.'),
        ],
        retenir='Clients et remises contrôlés, toute livraison facturée, encaissements séparés, balance âgée suivie et tests sur 100 % des ventes.',
        liens=['checklist-audit-tresorerie', 'checklist-cloture-comptable', 'analyse-de-donnees-audit-tests'],
        page_produit=_DEMO,
    ),
    dict(
        slug='checklist-audit-ressources-humaines',
        theme='modeles',
        titre='Checklist d’audit des ressources humaines et de la paie',
        h1='Checklist d’audit des ressources humaines et de la paie',
        description='Checklist d’audit RH et paie : recrutement, dossiers du personnel, entrées et sorties, éléments variables, changements de RIB, déclarations et tests.',
        intro='Les ressources humaines combinent risques financiers (paie), réglementaires (droit social, déclarations) et humains. Cette checklist couvre le cycle de l’embauche au départ, avec les tests qui détectent les anomalies de paie.',
        sections=[
            ('Recrutement et dossiers', """- Postes ouverts approuvés et budgétés.
- Processus de recrutement documenté, conflits d’intérêts déclarés.
- Dossier complet pour chaque salarié : contrat signé, pièces d’identité, diplômes vérifiés pour les postes sensibles.
- Données personnelles protégées, accès limité."""),
            ('Entrées, sorties, mouvements', """- Toute entrée en paie repose sur un contrat validé par les RH.
- Toute sortie est saisie à la date de départ, solde de tout compte calculé.
- Accès informatiques retirés au départ ([contrôles informatiques](/guides/itgc-controles-generaux-informatiques)).
- Changements de salaire approuvés par écrit selon les délégations."""),
            ('Paie et déclarations', """- Éléments variables (heures, primes, avances) justifiés par le responsable.
- Paie du mois comparée à celle du mois précédent, écarts expliqués.
- Changements de RIB vérifiés par une seconde personne.
- Total du journal de paie rapproché du virement.
- Déclarations sociales et fiscales faites dans les délais, rapprochées de la paie."""),
            ('Tests sur les données', """- comptes bancaires partagés entre salariés ;
- salariés payés après leur sortie ;
- salariés sans congé ni absence depuis longtemps ;
- hausses fortes des variables par service ;
- coordonnées identiques entre un salarié et un fournisseur.

Le détail est dans notre guide sur la [paie](/guides/controle-interne-paie-fraude) ; ces tests sont prêts à l’emploi dans le [logiciel d’analyse de données](/guides/logiciel-analyse-de-donnees-audit) d’Egalyx."""),
        ],
        faq=[
            ('Que vérifier dans un audit RH ?', 'Le recrutement, les dossiers du personnel, les entrées et sorties, la justification des éléments variables, les changements de RIB, les déclarations et la protection des données.'),
            ('Quel est le contrôle le plus efficace contre les salariés fictifs ?', 'La confirmation annuelle des effectifs par chaque responsable, complétée par la recherche de comptes bancaires partagés.'),
            ('Faut-il auditer les accès informatiques dans un audit RH ?', 'Oui : le retrait des accès au départ est un point de rencontre clé entre RH et informatique.'),
        ],
        retenir='Contrats et dossiers complets, entrées et sorties maîtrisées, variables justifiées, RIB vérifiés et tests sur toute la paie.',
        liens=['controle-interne-paie-fraude', 'itgc-controles-generaux-informatiques', 'conflit-d-interets-declaration'],
        page_produit=_DEMO,
    ),
    dict(
        slug='modele-procedure-lcb-ft',
        theme='modeles',
        titre='Modèle de procédure LCB-FT : plan et contenu',
        h1='Modèle de procédure LCB-FT : le plan à suivre',
        description='Modèle de procédure de lutte contre le blanchiment (LCB-FT) : organisation, classification des risques, vigilance, PPE, sanctions, déclaration de soupçon, formation.',
        intro='La procédure LCB-FT décrit comment l’organisation applique concrètement ses obligations de lutte contre le blanchiment et le financement du terrorisme. Les régulateurs la demandent en premier lors d’un contrôle. Voici un plan type, à adapter à votre réglementation (UEMOA, France…) et à votre activité.',
        sections=[
            ('Le plan type', """1. **Objet et cadre réglementaire** : textes applicables, autorité de contrôle, cellule de renseignement (CENTIF, Tracfin).
2. **Organisation** : responsable LCB-FT, déclarant, rôles des équipes, rattachement.
3. **Classification des risques** de l’organisation (produits, clients, pays, canaux).
4. **Identification et vérification** des clients et des [bénéficiaires effectifs](/guides/beneficiaire-effectif-identification).
5. **Niveaux de vigilance** : simplifiée, standard, renforcée, et [notation des clients](/guides/approche-par-les-risques-lcb-ft).
6. **PPE** et pays à haut risque.
7. **Gel des avoirs** et criblage des listes de sanctions.
8. **Surveillance des opérations** et signaux d’alerte.
9. **Déclaration de soupçon** : circuit, délais, interdiction de divulgation.
10. **Conservation** des documents.
11. **Formation** du personnel.
12. **Contrôle** du dispositif : niveau 2, audit, indicateurs."""),
            ('Rendre la procédure applicable', """- des seuils et des exemples concrets plutôt que des principes généraux ;
- des formulaires annexés (fiche client, questionnaire d’origine des fonds) ;
- un circuit d’alerte simple, avec des noms ;
- une mise à jour à chaque évolution des textes ([veille réglementaire](/guides/veille-reglementaire-organiser))."""),
            ('Les preuves qui accompagnent la procédure', """La procédure ne suffit pas : il faut prouver qu’elle est appliquée. Dossiers clients complets, notations, criblages tracés, décisions de vigilance, déclarations, attestations de formation. Dans Egalyx, les tiers et leur niveau de vigilance, le criblage, les tests sur les opérations en espèces et la formation LCB-FT (UEMOA ou France) conservent ces preuves au même endroit : voir le [logiciel KYC et LCB-FT](/guides/logiciel-kyc-lcb-ft)."""),
        ],
        faq=[
            ('Que doit contenir une procédure LCB-FT ?', 'Le cadre réglementaire, l’organisation, la classification des risques, l’identification des clients et bénéficiaires, les niveaux de vigilance, les PPE, le gel des avoirs, la surveillance, la déclaration de soupçon, la conservation, la formation et le contrôle.'),
            ('Qui approuve la procédure LCB-FT ?', 'La direction générale, sur proposition du responsable LCB-FT, avec information de l’organe de gouvernance.'),
            ('À quelle fréquence la mettre à jour ?', 'À chaque évolution des textes ou de l’activité, et au moins lors d’une revue annuelle.'),
        ],
        retenir='Douze rubriques, des seuils et exemples concrets, des formulaires annexés et des preuves d’application : une procédure LCB-FT se juge sur sa mise en œuvre.',
        liens=['approche-par-les-risques-lcb-ft', 'declaration-de-soupcon-blanchiment', 'logiciel-kyc-lcb-ft'],
        page_produit=_DEMO,
    ),
    dict(
        slug='modele-politique-cadeaux-invitations',
        theme='modeles',
        titre='Politique cadeaux et invitations : modèle de règles',
        h1='Modèle de politique cadeaux et invitations : règles claires et applicables',
        description='Modèle de politique cadeaux et invitations : principes, seuils, interdictions, agents publics, autorisation préalable, registre et contrôles.',
        intro='Un cadeau ou une invitation peut être un simple geste de courtoisie ou le début d’une relation de corruption. Une politique écrite fixe la frontière, pour que chacun sache quoi accepter, quoi refuser et quoi déclarer. Voici un modèle de règles.',
        sections=[
            ('Les principes', """- Les cadeaux et invitations sont acceptables s’ils sont **occasionnels**, de **valeur modeste**, **transparents** et sans lien avec une décision en cours.
- Tout cadeau qui pourrait influencer, ou sembler influencer, une décision est refusé.
- En cas de doute, on demande avant d’accepter."""),
            ('Les règles chiffrées', """| Situation | Règle (exemple à adapter) |
| Cadeau d’une valeur modeste | Accepté, sans formalité |
| Au-delà du seuil fixé | Déclaration au registre, accord du responsable |
| Au-delà d’un second seuil | Refus ou remise à l’entreprise |
| Espèces ou équivalents (bons d’achat) | Toujours interdits |
| Pendant un appel d’offres | Toujours refusés |
| Agents publics | Autorisation préalable de la conformité |

Fixez les seuils en monnaie locale et en valeur réaliste pour votre contexte."""),
            ('Le registre et les contrôles', """Chaque cadeau ou invitation au-delà du seuil est inscrit dans un registre : date, donateur, bénéficiaire, nature, valeur estimée, décision. Le contrôle consiste à vérifier que le registre est tenu, à comparer avec les notes de frais (invitations offertes) et à repérer les concentrations sur un même tiers. Ces règles s’inscrivent dans la [cartographie des risques de corruption](/guides/cartographie-risques-corruption-sapin-2) et la gestion des [conflits d’intérêts](/guides/conflit-d-interets-declaration)."""),
            ('Faire connaître la politique', """Diffusez la politique à tout le personnel, rappelez-la aux fonctions exposées (achats, commerce, direction) et intégrez-la à la formation anticorruption. Le module anticorruption de la [formation e-learning](/guides/formation-conformite-e-learning-entreprise) d’Egalyx traite justement les cadeaux, invitations et sollicitations, avec quiz et attestation."""),
        ],
        faq=[
            ('Quel montant de cadeau peut-on accepter ?', 'Celui fixé par la politique de l’organisation : une valeur modeste et occasionnelle, en dessous d’un seuil écrit, et jamais pendant une décision en cours.'),
            ('Les cadeaux aux agents publics sont-ils autorisés ?', 'Ils doivent être soumis à une autorisation préalable stricte, voire interdits, en raison du risque de corruption d’agent public.'),
            ('Faut-il tenir un registre des cadeaux ?', 'Oui pour tout cadeau ou invitation au-delà du seuil : il permet la transparence et le contrôle.'),
        ],
        retenir='Occasionnel, modeste, transparent et sans décision en cours : au-delà d’un seuil écrit, on déclare au registre ; les espèces et les cadeaux pendant un appel d’offres sont interdits.',
        liens=['cartographie-risques-corruption-sapin-2', 'conflit-d-interets-declaration', 'modele-code-de-conduite-anticorruption'],
        page_produit=_DEMO,
    ),
    dict(
        slug='modele-code-de-conduite-anticorruption',
        theme='modeles',
        titre='Code de conduite anticorruption : modèle de plan',
        h1='Modèle de code de conduite anticorruption : plan et rédaction',
        description='Modèle de plan pour un code de conduite anticorruption : engagement de la direction, comportements interdits, situations à risque, alerte, sanctions, exemples.',
        intro='Le code de conduite anticorruption est la première mesure d’un programme anticorruption : il dit clairement ce qui est interdit, illustre les situations à risque et explique comment réagir. Pour être utile, il doit être concret et compréhensible par tous.',
        sections=[
            ('Le plan type', """1. **Message de la direction** : engagement personnel, tolérance zéro.
2. **Champ d’application** : salariés, dirigeants, et attentes vis-à-vis des partenaires.
3. **Définitions simples** : corruption, trafic d’influence, paiement de facilitation.
4. **Comportements interdits**, illustrés.
5. **Situations à risque** et conduite à tenir : cadeaux et invitations, agents publics, intermédiaires, dons et mécénat, conflits d’intérêts, recrutement.
6. **Signaler** : le dispositif d’alerte et la protection des lanceurs d’alerte.
7. **Sanctions** disciplinaires.
8. **Contacts** : à qui poser une question."""),
            ('Écrire pour être compris', """- des phrases courtes, à la deuxième personne ;
- un cas pratique pour chaque situation à risque, tiré de votre secteur ;
- un encadré « Que faire ? » à chaque fois ;
- des renvois vers les procédures détaillées ([politique cadeaux](/guides/modele-politique-cadeaux-invitations), [conflits d’intérêts](/guides/conflit-d-interets-declaration)).

> Exemple : « Un agent vous propose d’accélérer un dédouanement contre une "commission" en espèces. Vous refusez, vous ne payez pas, et vous signalez la demande à la conformité. »"""),
            ('Le faire vivre', """- annexé au règlement intérieur lorsque c’est le cadre requis (c’est le cas en France pour les entreprises soumises à Sapin II) ;
- présenté à chaque nouvel arrivant ;
- appuyé par une formation annuelle avec quiz ;
- mis à jour après la [cartographie des risques de corruption](/guides/cartographie-risques-corruption-sapin-2).

Le signalement des manquements passe par une [plateforme de signalement](/guides/plateforme-signalement-lanceur-alerte), et la formation par l’[e-learning de conformité](/guides/formation-conformite-e-learning-entreprise) d’Egalyx."""),
        ],
        faq=[
            ('Que doit contenir un code de conduite anticorruption ?', 'L’engagement de la direction, les définitions, les comportements interdits, les situations à risque avec la conduite à tenir, le dispositif d’alerte, les sanctions et les contacts.'),
            ('Le code de conduite doit-il être illustré ?', 'Oui : des cas pratiques tirés du secteur le rendent compréhensible et applicable.'),
            ('Comment faire connaître le code de conduite ?', 'En le présentant à chaque arrivant, en l’appuyant par une formation annuelle et en l’intégrant au règlement intérieur quand c’est requis.'),
        ],
        retenir='Un code de conduite utile est court, concret, illustré par des cas de votre secteur, relié à l’alerte et aux sanctions, et appuyé par une formation annuelle.',
        liens=['cartographie-risques-corruption-sapin-2', 'modele-politique-cadeaux-invitations', 'plateforme-signalement-lanceur-alerte'],
        page_produit=_DEMO,
    ),
    dict(
        slug='modele-charte-comite-d-audit',
        theme='modeles',
        titre='Charte du comité d’audit : modèle de contenu',
        h1='Modèle de charte du comité d’audit : composition, missions, fonctionnement',
        description='Modèle de charte du comité d’audit : composition, indépendance, missions, pouvoirs, réunions, relations avec l’audit interne et les commissaires aux comptes.',
        intro='La charte (ou règlement intérieur) du comité d’audit fixe sa composition, ses missions et son fonctionnement. Elle est adoptée par le conseil d’administration et donne au comité l’autorité nécessaire pour remplir son rôle. Voici un modèle de contenu.',
        sections=[
            ('Le contenu type', """1. **Objet** : mission confiée par le conseil.
2. **Composition** : nombre de membres, indépendance, compétence financière, président.
3. **Missions** : information financière, contrôle interne et risques, audit interne, commissaires aux comptes, conformité.
4. **Pouvoirs** : accès à l’information, audition des responsables, recours à des experts.
5. **Fonctionnement** : fréquence des réunions (au moins quatre par an en pratique courante), quorum, ordre du jour, procès-verbaux.
6. **Relations avec l’audit interne** : approbation de la [charte d’audit](/guides/charte-audit-interne-modele) et du plan, huis clos.
7. **Compte rendu au conseil**.
8. **Évaluation** annuelle du comité."""),
            ('Les missions détaillées', """| Domaine | Missions |
| Information financière | Examen des comptes, méthodes comptables, estimations |
| Contrôle interne et risques | Efficacité du dispositif, risques majeurs, déficiences |
| Audit interne | Charte, plan, moyens, rapports, suivi des recommandations |
| Audit externe | Choix, indépendance et travaux des commissaires aux comptes |
| Conformité | Sujets réglementaires, contrôles des autorités, alertes significatives |

Le rôle est détaillé dans notre guide sur le [comité d’audit](/guides/comite-d-audit-role-missions)."""),
            ('Donner au comité de bonnes informations', """Une charte ne suffit pas si les dossiers arrivent tard et mal construits. Fixez dans la charte un délai d’envoi (par exemple une semaine avant la séance) et un format de synthèse. Un [logiciel de reporting au comité](/guides/logiciel-rapport-comite-d-audit) comme celui d’Egalyx produit ces dossiers à partir des données à jour."""),
            ('Évaluer le comité chaque année', """Une autoévaluation annuelle du comité, par questionnaire anonyme auprès de ses membres et des principaux interlocuteurs, porte sur :

- la qualité et le délai de réception des dossiers ;
- le temps consacré aux sujets à risque plutôt qu’aux présentations ;
- la compétence collective sur les sujets techniques (informatique, réglementation) ;
- la qualité des échanges en huis clos ;
- le suivi effectif des décisions.

Les résultats et les améliorations retenues sont présentés au conseil d’administration."""),
        ],
        faq=[
            ('Qui adopte la charte du comité d’audit ?', 'Le conseil d’administration, qui délègue au comité les missions décrites dans la charte.'),
            ('Combien de fois le comité d’audit se réunit-il ?', 'Au moins quatre fois par an en pratique courante, et davantage selon l’activité et la réglementation applicable.'),
            ('Le comité d’audit peut-il entendre l’audit interne sans la direction ?', 'Oui, et c’est recommandé : un huis clos est prévu à chaque séance.'),
        ],
        retenir='Composition indépendante, missions écrites, pouvoir d’accès à l’information, huis clos avec l’audit et dossiers envoyés à temps : c’est ce que la charte doit garantir.',
        liens=['comite-d-audit-role-missions', 'charte-audit-interne-modele', 'logiciel-rapport-comite-d-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='checklist-inspection-regulateur',
        theme='modeles',
        titre='Préparer une inspection du régulateur : checklist',
        h1='Préparer un contrôle sur place du régulateur : la checklist',
        description='Checklist pour préparer une inspection du superviseur (Commission bancaire, ACPR…) : documents, preuves, entretiens, suivi des recommandations et organisation.',
        intro='Une mission d’inspection du superviseur se prépare bien avant l’arrivée des inspecteurs. L’enjeu : pouvoir produire rapidement des documents cohérents et des preuves que le dispositif fonctionne. Cette checklist aide à s’y préparer.',
        sections=[
            ('Les documents de base', """- organigramme, délégations, comités et procès-verbaux ;
- politiques et procédures à jour (crédit, LCB-FT, contrôle interne, continuité) ;
- cartographie des risques et appétence au risque ;
- rapport annuel sur le contrôle interne ([plan type](/guides/rapport-annuel-controle-interne)) ;
- plan d’audit et rapports de l’année ;
- états des recommandations, y compris celles des précédentes inspections."""),
            ('Les preuves de fonctionnement', """- tests de contrôle permanent avec échantillons et résultats ;
- incidents et pertes, et actions menées ;
- dossiers clients complets, notations LCB-FT, criblages ;
- déclarations de soupçon et registre des décisions ;
- attestations de formation du personnel ;
- tests de continuité d’activité."""),
            ('L’organisation pendant la mission', """1. Un **coordinateur** unique pour les demandes des inspecteurs.
2. Un **registre des demandes** : qui, quoi, délai, réponse transmise.
3. Des réponses **vérifiées** avant transmission, cohérentes entre elles.
4. Des **interlocuteurs préparés** aux entretiens, sans improvisation.
5. Un **point quotidien** avec la direction."""),
            ('Après la mission', """Les recommandations du superviseur entrent dans le registre unique, avec responsables et échéances, et font l’objet d’un suivi présenté au conseil. Dans Egalyx, le [registre des recommandations](/guides/logiciel-suivi-des-recommandations) accepte les recommandations du régulateur au même titre que celles de l’audit, et toutes les preuves (tests, échantillons, criblages, formations) sont déjà dans l’outil."""),
        ],
        faq=[
            ('Comment se préparer à une inspection bancaire ?', 'En tenant à jour procédures, cartographie, rapports et recommandations, en rassemblant les preuves de fonctionnement des contrôles et en désignant un coordinateur unique.'),
            ('Que demandent les inspecteurs en premier ?', 'Généralement l’organisation, les procédures, la cartographie des risques, les rapports de contrôle et d’audit et le suivi des recommandations précédentes.'),
            ('Que faire des recommandations du superviseur ?', 'Les intégrer au registre unique avec responsables et échéances, et rendre compte de leur avancement au conseil.'),
        ],
        retenir='Documents à jour, preuves de fonctionnement prêtes, un coordinateur et un registre des demandes : une inspection se gagne avant l’arrivée des inspecteurs.',
        liens=['controle-permanent-periodique-banque', 'rapport-annuel-controle-interne', 'logiciel-grc-banque-microfinance'],
        page_produit=_DEMO,
    ),
    dict(
        slug='checklist-audit-plan-continuite',
        theme='modeles',
        titre='Checklist d’audit du plan de continuité d’activité',
        h1='Checklist d’audit du plan de continuité d’activité (PCA)',
        description='Checklist d’audit du PCA : gouvernance, bilan d’impact, stratégies de continuité, plans de reprise, cellule de crise, exercices, sauvegardes et prestataires.',
        intro='Auditer un plan de continuité d’activité consiste à vérifier qu’il couvre les bonnes activités, qu’il est à jour et, surtout, qu’il a été testé. Voici les points à contrôler.',
        sections=[
            ('Gouvernance et analyse', """- Politique de continuité approuvée par la direction.
- Responsable du PCA désigné.
- [Bilan d’impact (BIA)](/guides/plan-continuite-activite-bia) à jour, activités critiques identifiées.
- Durées d’interruption et pertes de données admissibles validées par la direction.
- Scénarios couverts : indisponibilité des locaux, des systèmes, du personnel, d’un fournisseur."""),
            ('Plans et moyens', """- Stratégies de continuité pour chaque activité critique (site de repli, télétravail, mode dégradé).
- Procédures de reprise écrites, courtes, à jour.
- Cellule de crise définie, annuaire à jour et accessible hors système.
- Sauvegardes conformes aux pertes admissibles, copies hors site.
- Prestataires critiques couverts par des engagements de continuité ([évaluation des tiers](/guides/evaluation-risque-fournisseur-tiers))."""),
            ('Tests et amélioration', """- Programme annuel d’exercices.
- Comptes rendus d’exercices, écarts constatés.
- Restauration des sauvegardes testée, durées mesurées.
- Actions correctives suivies jusqu’à leur clôture.
- Mise à jour du PCA après chaque exercice et chaque changement important."""),
            ('Le constat le plus fréquent', """> Attention : un PCA rédigé il y a plusieurs années, jamais testé, avec un annuaire obsolète, est le constat d’audit le plus courant.

Un [logiciel de PCA](/guides/logiciel-plan-de-continuite-activite) comme le module d’Egalyx conserve les plans, les exercices et leurs actions correctives, ce qui facilite à la fois la mise à jour et l’audit."""),
        ],
        faq=[
            ('Que vérifier dans un audit de PCA ?', 'La gouvernance, le bilan d’impact, les stratégies et procédures de reprise, la cellule de crise, les sauvegardes, les prestataires et surtout les exercices et leurs suites.'),
            ('Un PCA non testé est-il valable ?', 'Il n’offre aucune garantie : seuls des exercices réguliers prouvent qu’il fonctionne.'),
            ('Pourquoi l’annuaire de crise doit-il être accessible hors système ?', 'Parce qu’en cas de panne informatique, il doit rester consultable pour joindre les personnes clés.'),
        ],
        retenir='BIA à jour, procédures courtes, cellule de crise joignable, sauvegardes adaptées et exercices suivis d’actions : c’est ce que l’audit d’un PCA doit trouver.',
        liens=['plan-continuite-activite-bia', 'logiciel-plan-de-continuite-activite', 'checklist-audit-securite-informatique'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-assurance-cima',
        theme='processus-metiers',
        titre='Contrôle interne en assurance (zone CIMA) : priorités',
        h1='Contrôle interne d’une compagnie d’assurance en zone CIMA : les priorités',
        description='Priorités du contrôle interne en assurance (zone CIMA) : souscription, primes, sinistres, intermédiaires, provisions techniques, LCB-FT et réassurance.',
        intro='Une compagnie d’assurance gère des engagements de long terme, de nombreux intermédiaires et des flux de primes et de sinistres importants. Dans la zone CIMA, le Code CIMA et la Commission régionale de contrôle des assurances (CRCA) encadrent son activité. Voici les priorités du contrôle interne.',
        sections=[
            ('Souscription et primes', """- tarification conforme aux grilles validées ;
- contrôle de la date d’effet et de l’encaissement des primes : en zone CIMA, la garantie suppose le paiement de la prime ;
- suivi des primes émises et non encaissées ;
- rapprochement des primes encaissées par les intermédiaires et de celles reversées."""),
            ('Sinistres', """- ouverture du dossier, évaluation par une personne différente de celle qui paie ;
- vérification de la couverture (contrat en vigueur, prime payée, exclusions) ;
- contre-appel avant tout changement de coordonnées bancaires du bénéficiaire ;
- rapprochement des dossiers pour repérer les schémas répétitifs (mêmes garages, experts, adresses) ;
- suivi des recours et récupérations."""),
            ('Provisions, réassurance, LCB-FT', """- provisions techniques calculées selon les règles applicables, documentées et revues ;
- traités de réassurance appliqués, cessions et recouvrements rapprochés ;
- vigilance LCB-FT sur l’assurance vie : versements importants, rachats rapides, changements de bénéficiaire ([approche par les risques](/guides/approche-par-les-risques-lcb-ft))."""),
            ('Les outils', """Les risques et contrôles se suivent dans une cartographie dédiée, les fraudes dans le [registre des incidents](/guides/logiciel-gestion-des-incidents), les intermédiaires comme [tiers évalués](/guides/logiciel-evaluation-fournisseurs). Egalyx propose aussi des risques types par secteur dans sa bibliothèque et des formations métier pour l’assurance (fraude, devoir de conseil, vigilance sur l’assurance vie) dans son module e-learning."""),
        ],
        faq=[
            ('Quels sont les principaux risques d’une compagnie d’assurance ?', 'La souscription et l’encaissement des primes, la fraude aux sinistres, la gestion des intermédiaires, le calcul des provisions techniques, la réassurance et la LCB-FT en assurance vie.'),
            ('Qui contrôle les assurances en zone CIMA ?', 'La Commission régionale de contrôle des assurances (CRCA), dans le cadre du Code CIMA.'),
            ('Comment détecter la fraude aux sinistres ?', 'En séparant évaluation et paiement, en vérifiant la couverture et en rapprochant les dossiers pour repérer les schémas répétitifs.'),
        ],
        retenir='En assurance, priorité aux primes encaissées avant garantie, à la séparation évaluation-paiement des sinistres, aux intermédiaires et à la vigilance sur l’assurance vie.',
        liens=['approche-par-les-risques-lcb-ft', 'logiciel-gestion-des-incidents', 'base-incidents-pertes-operationnelles'],
        page_produit=_DEMO,
    ),
    dict(
        slug='controle-interne-secteur-public',
        theme='processus-metiers',
        titre='Contrôle interne dans le secteur public : repères',
        h1='Contrôle interne dans les administrations et établissements publics : repères',
        description='Repères de contrôle interne pour administrations et établissements publics : chaîne de la dépense, ordonnateur et comptable, marchés publics, régies, patrimoine.',
        intro='Dans une administration ou un établissement public, le contrôle interne protège l’argent public et la régularité des décisions. Les règles de finances publiques imposent déjà des contrôles ; l’enjeu est de les organiser, de les documenter et de les piloter par les risques.',
        sections=[
            ('La chaîne de la dépense', """1. **Engagement** : la décision de dépenser, dans la limite des crédits.
2. **Liquidation** : constat du service fait et calcul du montant dû.
3. **Ordonnancement** : l’ordre de payer, donné par l’ordonnateur.
4. **Paiement** : exécuté par le comptable public, après ses contrôles.

La séparation de l’ordonnateur et du comptable est le contrôle fondamental. Le contrôle interne vérifie en plus que le service fait est réellement constaté, et que les pièces justificatives sont complètes."""),
            ('Les zones de risque', """| Domaine | Risque | Contrôle |
| Marchés publics | Fractionnement, favoritisme | Procédure, traçabilité, revue des seuils |
| Régies | Détournement d’espèces | Plafonds, contrôles inopinés |
| Paie | Agents fictifs, cumuls | Rapprochement avec les effectifs |
| Patrimoine | Biens non inventoriés | Inventaire physique périodique |
| Subventions | Usage non conforme | Justification des dépenses |

Les marchés publics sont détaillés dans notre guide sur la [délégation de pouvoirs](/guides/delegation-de-pouvoirs-signature) et le [cycle achats](/guides/controle-interne-achats-procure-to-pay)."""),
            ('Piloter par les risques', """Une cartographie des risques par direction, des contrôles documentés dans des fiches, des tests réguliers et un suivi des recommandations des corps de contrôle (inspection, Cour des comptes) font passer d’une logique de conformité formelle à un pilotage. Egalyx propose une bibliothèque de risques par secteur, la cartographie, les campagnes de contrôle et un registre unique des recommandations, et des formations métier pour le secteur public (marchés publics, déontologie et deniers publics)."""),
        ],
        faq=[
            ('Quelles sont les étapes de la dépense publique ?', 'Engagement, liquidation, ordonnancement et paiement, avec séparation entre l’ordonnateur et le comptable public.'),
            ('Quels sont les principaux risques dans le secteur public ?', 'Les marchés publics, les régies d’avances et de recettes, la paie, le patrimoine et l’usage des subventions.'),
            ('Comment suivre les recommandations des corps de contrôle ?', 'Dans un registre unique avec responsables et échéances, présenté régulièrement à la direction.'),
        ],
        retenir='Séparation ordonnateur-comptable, service fait réellement constaté, marchés et régies sous contrôle, et pilotage par une cartographie des risques et un suivi des recommandations.',
        liens=['delegation-de-pouvoirs-signature', 'controle-interne-achats-procure-to-pay', 'conflit-d-interets-declaration'],
        page_produit=_DEMO,
    ),
]
