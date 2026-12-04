"""
egalyx/formation_bibliotheque_lot3.py — bibliothèque Egalyx de formation, lot 3 :
  - finances publiques (secteur public, zone UEMOA) : chaîne de la dépense, budget-programme, régies, pièces justificatives,
    accueil des usagers ;
  - BTP (nouveau secteur) : sécurité sur chantier, sous-traitance, situations de travaux, réception, corruption, matériel ;
  - parcours qualité (tous secteurs) : la démarche qualité au quotidien, les réclamations.

Mêmes règles que formation_bibliotheque.py. Champ « publics » : à qui s'adresse le module en priorité
(tous, encadrement, agents, controle ; plusieurs codes séparés par des virgules) — voir PUBLICS dans formation_bibliotheque.py.
Les textes sur les finances publiques suivent le cadre harmonisé de l'UEMOA (directives de 2009 sur les lois de finances et
le règlement général sur la comptabilité publique, transposées par chaque État) : ils restent généraux et renvoient aux
textes nationaux pour les seuils et les procédures précises.
"""


def _q(texte, choix, bonnes, explication=''):
    return {'texte': texte, 'choix': choix, 'bonnes': bonnes, 'explication': explication}


MODULES_LOT3 = [
    # ================================================================================================ finances publiques
    dict(code='fp_chaine_depense', parcours='metier', ordre=3, profil='uemoa', secteurs='public', categorie='finances_publiques',
         publics='agents,encadrement', duree_minutes=15,
         titre='Finances publiques : la chaîne de la dépense, de l’engagement au paiement',
         resume='Les quatre étapes de la dépense publique, qui fait quoi, et les contrôles qui protègent les deniers publics.',
         contenu="""## Pourquoi la dépense publique suit une chaîne
Chaque franc dépensé par l’État vient du budget voté. Pour qu’aucune dépense ne soit faite sans crédit, sans service rendu ou au profit de la mauvaise personne, la dépense passe par **quatre étapes** et par **deux acteurs séparés** : l’ordonnateur et le comptable public.

> À retenir : celui qui décide la dépense n’est pas celui qui paie. Cette séparation est la première protection des deniers publics.

## Les quatre étapes
1. **Engagement** : l’ordonnateur crée l’obligation de payer (bon de commande, contrat, marché). Il vérifie que les **crédits sont disponibles** et que la dépense est autorisée. Le contrôle financier vise l’engagement avant qu’il ne produise ses effets.
2. **Liquidation** : on vérifie que le **service a été fait** (livraison, travaux, prestation) et on arrête le montant exact dû, au vu des pièces.
3. **Ordonnancement** : l’ordonnateur donne l’ordre de payer (mandat ou ordre de paiement) au comptable.
4. **Paiement** : le **comptable public** contrôle la régularité de la dépense puis paie le créancier. Il refuse de payer si une pièce manque ou si un contrôle échoue.

Les trois premières étapes sont **administratives** (côté ordonnateur) ; la dernière est **comptable**.

## Ce que vérifie le comptable avant de payer
- la **qualité de l’ordonnateur** (est-il habilité à signer ?) ;
- la **disponibilité des crédits** et l’exacte imputation budgétaire ;
- la **validité de la créance** : service fait, calcul exact, pièces justificatives complètes ;
- le **caractère libératoire** du paiement : le bon créancier, le bon compte.

> Attention : le comptable public engage sa **responsabilité personnelle** sur les paiements qu’il fait. Il a le droit, et le devoir, de suspendre un paiement irrégulier.

## Les risques les plus fréquents
- Dépense **engagée sans crédit** ou avant le visa du contrôle financier (« engagement de régularisation »).
- **Service non fait** ou partiellement fait mais liquidé en totalité.
- **Fractionnement** des commandes pour rester sous un seuil de contrôle ou de mise en concurrence.
- **Double paiement** d’une même facture.
- Paiement sur un **compte bancaire modifié** à la demande d’un faux fournisseur.
- **Retards de paiement** qui créent des arriérés et des intérêts.

> Exemple : un service commande en trois bons de 4,9 millions le même matériel, juste sous le seuil de 5 millions au-delà duquel une mise en concurrence est exigée. C’est un fractionnement, même si chaque bon est régulier pris isolément.

## Les bons réflexes
- Ne jamais commencer une prestation avant que l’engagement soit visé.
- Attester le **service fait** seulement après l’avoir constaté (procès-verbal de réception, bon de livraison signé).
- Vérifier tout **changement de coordonnées bancaires** d’un fournisseur auprès de lui, par un canal connu.
- Classer les pièces au fur et à mesure : elles seront demandées par le contrôle, l’inspection et la juridiction des comptes.

## Dans Egalyx
- **Cartographie des risques** du secteur public : dépenses irrégulières, fractionnement, double paiement.
- **Analyse de données** : les tests sur les achats repèrent doublons de factures, fractionnements et fournisseurs aux coordonnées modifiées.
- **Indicateurs** : délai moyen de paiement, taux de rejet par le comptable, arriérés.""",
         questions=[
             _q('Dans quel ordre se déroule la dépense publique ?',
                ['Engagement, liquidation, ordonnancement, paiement', 'Paiement, engagement, liquidation, ordonnancement', 'Liquidation, engagement, paiement, ordonnancement'], [0]),
             _q('Pourquoi l’ordonnateur et le comptable sont-ils deux personnes différentes ?',
                ['Pour que celui qui décide la dépense ne soit pas celui qui paie', 'Pour partager la charge de travail', 'Par tradition, sans raison de contrôle'], [0],
                'La séparation des fonctions d’ordonnateur et de comptable est le premier contrôle sur les deniers publics.'),
             _q('À quelle étape vérifie-t-on que le service a été fait ?', ['La liquidation', 'L’engagement', 'Le paiement'], [0]),
             _q('Un service passe trois commandes juste sous le seuil de mise en concurrence pour le même besoin. De quoi s’agit-il ?',
                ['D’un fractionnement irrégulier', 'D’une bonne gestion', 'D’une simple facilité administrative'], [0]),
             _q('Que doit faire le comptable si une pièce justificative manque ?',
                ['Suspendre le paiement et demander la pièce', 'Payer et régulariser plus tard', 'Payer si l’ordonnateur insiste'], [0],
                'Le comptable engage sa responsabilité personnelle : il ne paie pas une dépense irrégulière.'),
         ]),
    dict(code='fp_budget_programme', parcours='metier', ordre=4, profil='uemoa', secteurs='public', categorie='finances_publiques',
         publics='encadrement', duree_minutes=15,
         titre='Finances publiques : budget-programme et pilotage de la performance',
         resume='Programmes, responsables de programme, objectifs et indicateurs : ce que change la gestion axée sur les résultats.',
         contenu="""## D’un budget de moyens à un budget de résultats
Dans l’UEMOA, la directive de 2009 relative aux lois de finances a fait passer les États d’un budget voté par nature de dépense (personnel, fonctionnement, investissement) à un **budget-programme** : les crédits sont votés par **programme**, c’est-à-dire par grande politique publique, avec des **objectifs** et des **indicateurs** de performance. Chaque État l’applique selon sa propre loi organique et son calendrier.

> À retenir : le gestionnaire reçoit plus de liberté dans l’usage des crédits, en échange d’une obligation de **rendre compte des résultats**.

## Les acteurs
- Le **ministre** fixe les orientations de son ministère.
- Le **responsable de programme** pilote un programme : il répartit les crédits, fixe les objectifs opérationnels et répond des résultats.
- Les **responsables d’activité** ou de budget opérationnel (directions centrales, directions régionales) exécutent et remontent les données.
- Le **contrôleur financier** et le **comptable public** gardent leurs contrôles de régularité.

## Les documents de la performance
| Document | Quand | Contenu |
| Document de programmation pluriannuelle | Avant le vote | Prévisions de dépenses sur trois ans |
| Projet annuel de performance (PAP) | Avec le projet de budget | Objectifs, indicateurs, cibles, crédits demandés |
| Rapport annuel de performance (RAP) | Avec la loi de règlement | Résultats obtenus, écarts, explications |

## Un bon indicateur
- **Mesurable** et alimenté par une source fiable (pas une estimation de fin d’année).
- **Utile au pilotage** : il doit pouvoir changer une décision.
- **Assorti d’une cible** datée et réaliste.
- **Défini** dans une fiche : formule, source, fréquence, responsable de la mesure.

> Exemple : « Délai moyen de traitement des dossiers de dépenses en direction régionale », cible 10 jours, mesuré chaque mois à partir du registre d’arrivée et de la date de transmission au comptable.

## Le lien avec les risques et le contrôle interne
Un objectif de performance non atteint est souvent le symptôme d’un **risque mal maîtrisé** : procédures absentes, effectifs insuffisants, système d’information défaillant. Le responsable de programme doit donc connaître les risques de son programme et les dispositifs qui les maîtrisent : c’est l’objet du **contrôle interne budgétaire**.

> Attention : la liberté de gestion ne supprime aucun contrôle de régularité. Un programme performant mais irrégulier reste une faute de gestion.

## Dans Egalyx
- **Structure** : programmes ou directions comme pôles et directions, directions régionales comme entités.
- **Indicateurs** avec seuils et cibles, alimentés chaque mois, comparables d’une direction à l’autre.
- **Cartographie des risques** par programme ou par direction, et **rapport au comité** pour la revue de performance.""",
         questions=[
             _q('Dans un budget-programme, comment sont votés les crédits ?',
                ['Par programme, avec des objectifs et des indicateurs', 'Uniquement par nature de dépense', 'Globalement, sans détail'], [0]),
             _q('Qui répond des résultats d’un programme ?', ['Le responsable de programme', 'Le comptable public', 'Le fournisseur'], [0]),
             _q('Quel document présente les résultats obtenus et les écarts ?',
                ['Le rapport annuel de performance', 'Le projet annuel de performance', 'Le bon de commande'], [0]),
             _q('Quelles sont les qualités d’un bon indicateur ?',
                ['Mesurable à partir d’une source fiable', 'Assorti d’une cible datée', 'Utile pour décider', 'Calculé une fois par an au jugé'], [0, 1, 2]),
             _q('La liberté de gestion du budget-programme dispense-t-elle des contrôles de régularité ?', ['Non', 'Oui'], [0],
                'Le contrôle financier et le contrôle du comptable restent applicables.'),
         ]),
    dict(code='fp_regies', parcours='metier', ordre=5, profil='uemoa', secteurs='public', categorie='finances_publiques',
         publics='agents,controle', duree_minutes=12,
         titre='Finances publiques : régies d’avances et de recettes',
         resume='Ce qu’un régisseur peut faire, ce qu’il ne peut pas faire, et comment contrôler une régie.',
         contenu="""## À quoi servent les régies
La règle est que seul le **comptable public** encaisse et paie. Mais certaines opérations sont trop petites ou trop urgentes pour suivre toute la chaîne : menues dépenses, frais de mission, encaissement de droits au guichet. Une **régie** permet à un agent, le **régisseur**, de les faire pour le compte du comptable, dans des limites précises.

- **Régie d’avances** : le régisseur reçoit une avance de fonds pour payer certaines dépenses, puis la justifie.
- **Régie de recettes** : le régisseur encaisse certaines recettes et les reverse au comptable.

> À retenir : la régie est une **exception** encadrée par un acte de création : nature des opérations, plafond, durée de justification. Tout ce qui sort de cet acte est irrégulier.

## Les règles du régisseur
- Il est **nommé** par un acte et, le plus souvent, constitue un **cautionnement**.
- Il ne fait que les opérations **prévues** par l’acte de création, dans la limite du **plafond**.
- Il tient une **comptabilité** à jour (journal de caisse, registre des quittances) et conserve chaque pièce.
- Il **justifie** ses dépenses ou **reverse** ses recettes dans les délais fixés.
- Il ne mélange jamais les fonds de la régie avec ses fonds personnels.
- Il est **personnellement responsable** des fonds qui lui sont confiés.

## Les risques
- Encaissements **sans quittance** ou quittances détruites.
- Recettes **conservées** au-delà du délai de reversement, voire utilisées temporairement.
- Dépenses **hors nomenclature** ou fractionnées pour passer sous le plafond.
- Caisse dont le solde réel ne correspond pas aux écritures.

> Exemple : à la fin du mois, la caisse d’une régie de recettes contient 180 000 F de moins que le total des quittances. Le régisseur explique qu’il a « avancé » de l’argent à un collègue. C’est un manquant, dont il répond personnellement.

## Contrôler une régie
1. **Contrôle inopiné** de la caisse : compter les fonds, les rapprocher du journal.
2. Vérifier la **continuité des numéros** de quittances.
3. Rapprocher les **reversements** des encaissements et des délais.
4. Vérifier que chaque dépense entre dans la **nomenclature** de la régie.
5. Consigner le contrôle dans un **procès-verbal** signé par le régisseur.

## Dans Egalyx
- **Contrôle de niveau 2** : planifiez le contrôle inopiné des régies, avec la preuve (procès-verbal) jointe.
- **Non-conformités** et **plans d’action** quand un écart est constaté.
- **Incidents** : tout manquant de caisse se déclare, avec son montant.""",
         questions=[
             _q('Que permet une régie d’avances ?',
                ['Payer certaines menues dépenses pour le compte du comptable', 'Payer n’importe quelle dépense sans limite', 'Encaisser les impôts'], [0]),
             _q('Le régisseur peut-il utiliser temporairement les fonds de la régie pour un usage personnel ?', ['Non, jamais', 'Oui s’il les rembourse dans le mois'], [0]),
             _q('Lors d’un contrôle inopiné, que vérifie-t-on ?',
                ['Que les fonds en caisse correspondent au journal', 'Que les numéros de quittances se suivent', 'Que les reversements sont faits dans les délais',
                 'La couleur du coffre-fort'], [0, 1, 2]),
             _q('Qui répond d’un manquant de caisse ?', ['Le régisseur, personnellement', 'Personne', 'L’usager'], [0]),
             _q('Une dépense non prévue par l’acte de création de la régie est…', ['Irrégulière', 'Régulière si elle est petite'], [0]),
         ]),
    dict(code='fp_pieces_justificatives', parcours='metier', ordre=6, profil='tous', secteurs='public,ong', categorie='finances_publiques',
         publics='agents', duree_minutes=12,
         titre='Pièces justificatives : constituer et conserver un dossier qui tient au contrôle',
         resume='Quelles pièces pour quelle dépense, les erreurs qui font rejeter un dossier, et comment archiver.',
         contenu="""## Une dépense sans pièce n’existe pas
Pour le comptable, l’inspection, l’auditeur ou le bailleur, une dépense est régulière si on peut **la prouver**. Un dossier incomplet fait rejeter le paiement, retarde le fournisseur et expose l’agent qui l’a monté.

> À retenir : la pièce justificative prouve trois choses : que la dépense était **autorisée**, que le service a été **fait**, et que le **bon créancier** a été payé.

## Le dossier type d’une dépense
| Étape | Pièces habituelles |
| Autorisation | Bon de commande, contrat ou marché signé, visa du contrôle financier |
| Service fait | Bon de livraison, procès-verbal de réception, attestation de service fait datée et signée |
| Montant | Facture originale conforme à la commande, décompte |
| Paiement | Mandat ou ordre de paiement, coordonnées bancaires vérifiées, preuve du virement |

Les listes exactes sont fixées par la **nomenclature des pièces justificatives** de l’État ou par les règles du bailleur : référez-vous à elles pour chaque type de dépense.

## Les erreurs qui font rejeter un dossier
- Facture **sans** les mentions obligatoires ou à un autre nom.
- **Écart** entre la commande, la livraison et la facture (quantité, prix).
- Attestation de service fait **non datée** ou signée par la personne qui a commandé et qui paie.
- **Photocopie** à la place d’un original exigé.
- Pièces **postérieures** au paiement (régularisation).

> Attention : ne jamais « reconstituer » une pièce après coup. Une pièce manquante se signale ; une pièce fabriquée est un faux.

## Classer et conserver
- Un dossier par dépense, avec une **référence** unique reprise sur chaque pièce.
- Un ordre constant : autorisation, service fait, montant, paiement.
- Une **numérisation** au fil de l’eau, l’original rangé dans un lieu sûr.
- Une **durée de conservation** conforme aux textes et aux conventions de financement.

## Dans Egalyx
- **Feuilles de travail** d’audit : les pièces justificatives jointes avec leur nom d’origine, horodatées.
- **Audit qualité** : la question « pièces complètes et classées » se vérifie sur échantillon dans chaque direction.
- **Non-conformités** pour suivre la correction des dossiers incomplets.""",
         questions=[
             _q('Que doit prouver la pièce justificative ?',
                ['Que la dépense était autorisée', 'Que le service a été fait', 'Que le bon créancier a été payé', 'Que le fournisseur est sympathique'], [0, 1, 2]),
             _q('La facture indique 120 unités, le bon de livraison 100. Que faites-vous ?',
                ['Je signale l’écart avant toute liquidation', 'Je liquide les 120 unités', 'Je modifie le bon de livraison'], [0]),
             _q('Une pièce manque dans un dossier déjà payé. Que faites-vous ?',
                ['Je le signale à mon responsable', 'Je reconstitue la pièce', 'Je laisse le dossier en l’état sans rien dire'], [0],
                'Une pièce reconstituée après coup est un faux.'),
             _q('Où trouver la liste des pièces exigées pour une dépense ?', ['Dans la nomenclature des pièces justificatives', 'Sur internet au hasard'], [0]),
         ]),
    dict(code='fp_accueil_usagers', parcours='metier', ordre=7, profil='tous', secteurs='public', categorie='qualite',
         publics='agents', duree_minutes=12,
         titre='Service public : accueillir les usagers et traiter leurs demandes',
         resume='Les engagements d’accueil, la gestion de l’attente, l’enregistrement des demandes et des réclamations.',
         contenu="""## L’usager juge l’administration sur son accueil
Pour la plupart des citoyens, l’administration, c’est le guichet, le téléphone et le délai de réponse. Un dossier bien traité mais après trois déplacements inutiles laisse une mauvaise image et entretient le soupçon de favoritisme.

> À retenir : un bon accueil est **égal pour tous**, **informé** et **traçable**.

## Les engagements de base
- Des **horaires** affichés et respectés.
- La **liste des pièces** à fournir affichée et remise, pour éviter les allers-retours.
- Une **file d’attente** organisée (ordre d’arrivée, tickets) : personne ne passe devant grâce à ses relations.
- Un **récépissé** pour chaque dossier déposé, avec un numéro et un délai indicatif.
- Une **réponse** dans le délai annoncé, ou une explication du retard.

## Ce qu’il ne faut jamais faire
- Demander ou accepter un **paiement** non prévu pour « accélérer » un dossier.
- Refuser un dossier **sans motif** écrit.
- Promettre un délai qu’on sait impossible.
- Divulguer des informations sur le dossier d’un autre usager.

> Attention : un « petit cadeau » pour aller plus vite est de la corruption, quel que soit le montant, pour celui qui le demande comme pour celui qui l’accepte.

## Enregistrer pour s’améliorer
Chaque demande et chaque **réclamation** s’enregistre : date, objet, réponse, délai. Ces données permettent de mesurer le **délai de traitement**, de repérer les étapes qui bloquent et de montrer les progrès.

## L’usager mécontent
1. Écouter jusqu’au bout, sans interrompre.
2. Reformuler la demande pour vérifier qu’on a compris.
3. Expliquer ce qui est possible et dans quel délai.
4. Enregistrer la réclamation et donner un numéro de suivi.
5. Remonter à son responsable si la réponse dépasse son niveau.

## Dans Egalyx
- **Plans qualité** par direction : objectifs de délai et de satisfaction des usagers.
- **Indicateurs** : délai moyen de traitement, réclamations traitées en moins de 15 jours, satisfaction.
- **Signaler un incident** depuis le téléphone, par exemple une réclamation restée sans réponse.""",
         questions=[
             _q('Pourquoi remettre un récépissé numéroté pour chaque dossier ?',
                ['Pour que l’usager puisse suivre sa demande et que le délai soit mesurable', 'Pour faire plus de papier', 'Ce n’est pas utile'], [0]),
             _q('Un usager propose une somme pour que son dossier passe en priorité. Que faites-vous ?',
                ['Je refuse et je traite le dossier dans l’ordre', 'J’accepte si la somme est petite', 'J’accepte et je partage avec mes collègues'], [0]),
             _q('Quelles pratiques font partie d’un bon accueil ?',
                ['Afficher la liste des pièces à fournir', 'Respecter l’ordre d’arrivée', 'Annoncer un délai de réponse', 'Servir d’abord les connaissances'], [0, 1, 2]),
             _q('Pourquoi enregistrer les réclamations ?', ['Pour mesurer, comprendre les causes et s’améliorer', 'Pour sanctionner les usagers'], [0]),
         ]),

    # ================================================================================================ BTP
    dict(code='btp_securite_chantier', parcours='metier', ordre=1, profil='tous', secteurs='btp', categorie='hse',
         publics='tous', duree_minutes=15,
         titre='BTP : la sécurité sur chantier au quotidien',
         resume='Les risques graves du chantier, les protections obligatoires, l’accueil sécurité et la remontée des presque-accidents.',
         contenu="""## Les accidents graves ont presque toujours les mêmes causes
Sur un chantier, la plupart des accidents mortels ou graves viennent de quelques situations bien connues. Les connaître et refuser de travailler sans protection sauve des vies.

> À retenir : aucune urgence de planning ne justifie de travailler sans protection. Chacun a le droit et le devoir d’arrêter une situation dangereuse.

## Les risques majeurs
| Risque | Protection principale |
| Chute de hauteur (toitures, échafaudages, trémies) | Garde-corps, filets, harnais attaché à un point d’ancrage |
| Ensevelissement en fouille | Blindage ou talutage, pas de travail seul en fouille |
| Engins et circulation | Plan de circulation, balisage, gilets, contact visuel avec le conducteur |
| Levage | Élingues vérifiées, zone interdite sous la charge, signaleur |
| Électricité | Repérage des réseaux, consignation, matériel en bon état |
| Chute d’objets | Casque, filets, rangement des postes en hauteur |

## Les équipements de protection individuelle
Casque, chaussures de sécurité, gilet haute visibilité, gants, lunettes et protections auditives selon la tâche. Un équipement **abîmé** se remplace ; un équipement **non porté** ne protège pas.

## L’organisation de la sécurité
- Un **plan de sécurité** du chantier (plan HSE ou plan particulier de sécurité selon les règles applicables) qui identifie les risques et les mesures.
- Un **accueil sécurité** pour chaque nouvel arrivant, y compris les intérimaires et les sous-traitants.
- Un **quart d’heure sécurité** régulier en début de poste.
- Des **permis de travail** pour les travaux dangereux (travail en hauteur, point chaud, espace confiné).
- Des **vérifications** périodiques des échafaudages, engins et appareils de levage.

## Déclarer, même quand il ne s’est rien passé
Un **presque-accident** (une charge qui tombe à côté de quelqu’un, un engin qui frôle un ouvrier) est un avertissement gratuit. Le déclarer permet de corriger avant le prochain, qui ne sera peut-être pas sans blessé.

> Exemple : un ouvrier signale qu’un garde-corps du 3e étage a été démonté pour passer du matériel et pas remis. Le chef de chantier le fait remettre dans l’heure et rappelle la règle au quart d’heure sécurité. Aucun accident n’aura lieu à cet endroit.

## Dans Egalyx
- **Signaler un incident** depuis le téléphone, avec photo, y compris les presque-accidents.
- **Indicateurs** : taux de fréquence et de gravité des accidents, presque-accidents déclarés, vérifications à jour.
- **Plans d’action** et **contrôles** périodiques des équipements, avec preuve.""",
         questions=[
             _q('Quelle est la protection principale contre les chutes de hauteur ?',
                ['Les protections collectives (garde-corps, filets) et le harnais attaché', 'Faire attention', 'Le casque seul'], [0]),
             _q('Le planning est en retard et le harnais est resté au bureau. Que faites-vous ?',
                ['Je ne monte pas sans protection', 'Je monte rapidement, ce n’est que pour 5 minutes'], [0]),
             _q('Pourquoi déclarer un presque-accident ?',
                ['Pour corriger la situation avant qu’un accident se produise', 'Ce n’est pas utile puisqu’il n’y a pas de blessé'], [0]),
             _q('Qui doit recevoir l’accueil sécurité ?',
                ['Les salariés de l’entreprise', 'Les intérimaires', 'Les sous-traitants', 'Uniquement le chef de chantier'], [0, 1, 2]),
             _q('Peut-on travailler seul au fond d’une fouille non blindée ?', ['Non', 'Oui si elle est peu profonde'], [0],
                'Le risque d’ensevelissement impose blindage ou talutage, et jamais de travail isolé.'),
         ]),
    dict(code='btp_sous_traitance', parcours='metier', ordre=2, profil='tous', secteurs='btp', categorie='metier',
         publics='encadrement', duree_minutes=12,
         titre='BTP : maîtriser la sous-traitance',
         resume='Choisir, faire accepter, contrôler et payer un sous-traitant sans exposer l’entreprise.',
         contenu="""## Le sous-traitant engage votre responsabilité
Vis-à-vis du maître d’ouvrage, l’entreprise titulaire du marché reste **responsable** de tout ce que fait son sous-traitant : qualité, délais, sécurité, respect du droit du travail. Une sous-traitance mal choisie ou cachée peut coûter un chantier entier.

> À retenir : un sous-traitant se **choisit**, se fait **accepter**, se **contrôle** et se **paie** selon des règles écrites.

## Choisir
- Vérifier l’**existence** et la situation de l’entreprise (immatriculation, attestations fiscales et sociales à jour).
- Vérifier sa **capacité** : références, moyens, personnel qualifié, assurances.
- Éviter la dépendance à un sous-traitant unique sur un lot critique.
- Vérifier l’absence de **conflit d’intérêts** avec la personne qui le propose.

## Faire accepter
Dans les marchés publics et dans beaucoup de marchés privés, le sous-traitant doit être **déclaré et accepté** par le maître d’ouvrage, avec ses conditions de paiement, avant de commencer. Les modalités exactes dépendent du marché et des textes applicables : vérifiez-les pour chaque contrat.

> Attention : une sous-traitance **non déclarée** expose l’entreprise à des pénalités, voire à la résiliation du marché, et prive le sous-traitant de ses garanties de paiement.

## Contrôler
- Un **contrat écrit** : prix, délais, pénalités, obligations de sécurité et de qualité.
- L’**accueil sécurité** de ses équipes et le respect du plan de sécurité.
- Des **réceptions** de ses travaux avant de les présenter au maître d’ouvrage.
- Le respect des règles sur le personnel (pas de travail dissimulé).

## Payer
- Payer sur la base de **situations vérifiées** (quantités réellement exécutées).
- Appliquer les **retenues de garantie** prévues.
- Ne jamais payer en espèces ou sur un compte au nom d’un tiers.

## Dans Egalyx
- **Fournisseurs et tiers** : fiche, évaluation et criblage de chaque sous-traitant.
- **Analyse de données** : tests sur les paiements aux fournisseurs (doublons, comptes modifiés).
- **Cartographie** : le risque de défaillance d’un sous-traitant par chantier.""",
         questions=[
             _q('Qui est responsable des travaux du sous-traitant vis-à-vis du maître d’ouvrage ?', ['L’entreprise titulaire du marché', 'Personne', 'Le sous-traitant seul'], [0]),
             _q('Que risque-t-on avec une sous-traitance non déclarée ?',
                ['Des pénalités ou la résiliation du marché', 'Rien du tout', 'Un bonus'], [0]),
             _q('Sur quelle base payer un sous-traitant ?',
                ['Sur des situations vérifiées des quantités exécutées', 'Sur sa demande, sans vérification', 'En espèces pour aller plus vite'], [0]),
             _q('Que vérifier avant de choisir un sous-traitant ?',
                ['Ses attestations fiscales et sociales', 'Ses assurances et ses références', 'L’absence de conflit d’intérêts', 'Sa couleur préférée'], [0, 1, 2]),
         ]),
    dict(code='btp_situations_travaux', parcours='metier', ordre=3, profil='tous', secteurs='btp', categorie='fraude',
         publics='encadrement,controle', duree_minutes=12,
         titre='BTP : attachements, situations de travaux et avances',
         resume='Mesurer contradictoirement ce qui est fait, facturer juste, suivre les avances et éviter la surfacturation.',
         contenu="""## Facturer ce qui est réellement exécuté
Sur un chantier, l’entreprise est payée au fur et à mesure de l’avancement. Les **attachements** constatent les quantités exécutées ; les **situations de travaux** (ou décomptes) les valorisent aux prix du marché. C’est là que se jouent la trésorerie de l’entreprise… et une grande partie des fraudes du secteur.

> À retenir : une quantité facturée doit pouvoir être **montrée** sur le terrain et **retrouvée** dans un attachement signé des deux parties.

## Les bonnes pratiques
- Établir les attachements de façon **contradictoire** : l’entreprise et le représentant du maître d’ouvrage (ou du maître d’œuvre) mesurent ensemble et signent.
- Appuyer les quantités sur des **métrés**, des plans de récolement, des bons de livraison, des photos datées.
- Comparer l’**avancement physique** (ce qui est construit) à l’**avancement financier** (ce qui est facturé).
- Tenir un **état cumulé** : chaque situation reprend les précédentes, sans double comptage.

## Les avances
L’**avance de démarrage** versée au début du marché se **rembourse** par retenues sur les situations suivantes, selon le calendrier du marché. Elle est souvent garantie par une caution bancaire.

> Attention : une avance non remboursée à temps, ou une caution expirée, est une perte possible pour le maître d’ouvrage et un risque de litige pour l’entreprise.

## Les signaux d’alerte
- Avancement financier **très supérieur** à l’avancement physique.
- Quantités facturées **au-delà** des quantités du marché sans avenant.
- Attestations signées **sans visite** du chantier.
- Travaux **cachés** (fondations, réseaux enterrés) facturés sans photos ni constat avant remblai.
- Même attachement présenté deux fois sous des numéros différents.

> Exemple : une situation affiche 85 % du lot gros œuvre payé alors que la visite montre une structure au 2e étage sur 5 prévus. L’écart doit être expliqué avant tout paiement.

## Dans Egalyx
- **Indicateurs** par chantier : écart entre avancement physique et financier, avances restant à rembourser, cautions arrivant à échéance.
- **Contrôles** de niveau 2 : revue des situations avec preuves jointes.
- **Audit** de chantier : programme de travail et constats.""",
         questions=[
             _q('Qu’est-ce qu’un attachement contradictoire ?',
                ['Un constat des quantités exécutées, mesuré et signé par les deux parties', 'Une facture de l’entreprise seule', 'Un contrat de sous-traitance'], [0]),
             _q('L’avancement financier est de 85 % et l’avancement physique de 40 %. Que faites-vous ?',
                ['Je fais expliquer l’écart avant de payer', 'Je paie, l’entreprise rattrapera', 'Je réduis l’avancement physique'], [0]),
             _q('Comment se rembourse l’avance de démarrage ?', ['Par retenues sur les situations suivantes', 'Elle ne se rembourse pas'], [0]),
             _q('Quels éléments doivent alerter ?',
                ['Des quantités au-delà du marché sans avenant', 'Des travaux enterrés facturés sans constat', 'Un même attachement présenté deux fois',
                 'Une situation accompagnée de photos datées'], [0, 1, 2]),
         ]),
    dict(code='btp_reception_reserves', parcours='metier', ordre=4, profil='tous', secteurs='btp', categorie='metier',
         publics='encadrement', duree_minutes=12,
         titre='BTP : réception des travaux, réserves et garanties',
         resume='Préparer la réception, lever les réserves, gérer les retenues et les garanties après livraison.',
         contenu="""## La réception, moment clé du chantier
La **réception** est l’acte par lequel le maître d’ouvrage accepte l’ouvrage, avec ou sans **réserves**. Elle déclenche la fin des pénalités de retard, le point de départ des **garanties** et souvent la libération de sommes retenues.

> À retenir : une réception bien préparée évite des réserves en série ; une réserve bien rédigée se lève vite.

## Préparer
- Faire des **pré-réceptions** internes, lot par lot, avant de convoquer le maître d’ouvrage.
- Réunir les documents : plans de récolement, notices, procès-verbaux d’essais, attestations.
- Vérifier que les travaux des **sous-traitants** ont été réceptionnés en interne.

## Les réserves
- Chaque réserve est **précise** (localisation, défaut constaté), **datée** et assortie d’un **délai** de levée.
- Les réserves se suivent dans une **liste** avec un responsable par réserve.
- La levée fait l’objet d’un **constat** signé.

> Attention : une réserve qui traîne bloque la libération des retenues de garantie et entretient le litige. Le suivi des réserves est un travail à part entière, pas une fin de chantier.

## Réception provisoire et définitive
Beaucoup de marchés, notamment publics en Afrique francophone, prévoient une **réception provisoire** puis, après un **délai de garantie** (souvent un an), une **réception définitive**. D’autres régimes prévoient une réception unique suivie de garanties légales. Les règles exactes dépendent du marché et du droit applicable.

## Les retenues et cautions
- La **retenue de garantie** prélevée sur les situations est restituée après la levée des réserves et la fin du délai de garantie, ou remplacée par une **caution**.
- Les **cautions** (avance, bonne fin, garantie) ont une date d’échéance : suivez-les pour les faire libérer ou prolonger à temps.

## Dans Egalyx
- **Plans d’action** : une action par réserve, avec responsable, échéance et preuve de levée.
- **Indicateurs** : réserves ouvertes, délai moyen de levée, cautions à échéance.
- **Non-conformités** pour les défauts répétés d’un même lot ou d’un même sous-traitant.""",
         questions=[
             _q('Que déclenche la réception ?', ['Le point de départ des garanties', 'La fin des pénalités de retard', 'Le début du chantier'], [0, 1]),
             _q('Comment rédiger une réserve ?', ['Précise, localisée, datée, avec un délai de levée', 'En une phrase générale : « finitions à reprendre »'], [0]),
             _q('Pourquoi faire des pré-réceptions internes ?', ['Pour corriger avant la visite du maître d’ouvrage', 'Ce n’est pas utile'], [0]),
             _q('Que se passe-t-il si les réserves ne sont pas levées ?', ['Les retenues de garantie restent bloquées', 'Rien'], [0]),
         ]),
    dict(code='btp_corruption_marches', parcours='metier', ordre=5, profil='tous', secteurs='btp', categorie='anticorruption',
         publics='tous', duree_minutes=12,
         titre='BTP : corruption et ententes dans les marchés de travaux',
         resume='Reconnaître les pratiques interdites à chaque étape du marché et savoir réagir.',
         contenu="""## Un secteur particulièrement exposé
Les marchés de travaux sont importants, techniques et difficiles à contrôler : ils attirent la corruption et les ententes. Les sanctions touchent l’entreprise (exclusion des marchés, amendes) et les personnes (poursuites pénales).

> À retenir : ni « commission », ni « frais de dossier », ni cadeau pour obtenir un marché, un attachement ou une réception.

## Les pratiques interdites, étape par étape
| Étape | Exemples |
| Appel d’offres | Obtenir le dossier ou les offres des concurrents avant les autres ; payer pour être retenu |
| Entente | Se répartir les marchés entre concurrents, déposer des offres de couverture |
| Exécution | Payer un contrôleur pour signer des quantités non exécutées |
| Avenants | Gonfler un avenant en échange d’une rétrocommission |
| Réception | Payer pour faire lever des réserves sans travaux |

## Les signaux d’alerte
- Un intermédiaire qui propose d’« arranger » un marché contre un pourcentage.
- Un concurrent qui propose de « ne pas répondre » cette fois.
- Des avenants à répétition sans justification technique.
- Une demande d’argent liquide pour signer un document.

> Exemple : un agent du maître d’ouvrage fait comprendre que l’attachement du mois sera signé plus vite « si on s’arrange ». La bonne réaction : ne rien promettre, en parler le jour même à sa direction et à la conformité.

## Que faire
1. Refuser clairement, sans négocier.
2. Noter les faits (date, personnes, propos).
3. Informer sa hiérarchie ou la conformité, ou utiliser le **dispositif d’alerte** de l’entreprise.
4. Ne jamais régler le problème seul en payant « pour cette fois ».

## Dans Egalyx
- **Dispositif d’alerte** : signalement confidentiel, suivi et réponse.
- **Cartographie des risques de corruption** par activité et par chantier.
- **Tiers** : évaluation des intermédiaires et des partenaires.""",
         questions=[
             _q('Un intermédiaire propose d’« arranger » l’attribution d’un marché contre 5 %. Que faites-vous ?',
                ['Je refuse et j’informe ma hiérarchie ou la conformité', 'J’accepte si le marché est important', 'Je négocie à 3 %'], [0]),
             _q('Qu’est-ce qu’une offre de couverture ?',
                ['Une offre volontairement non compétitive déposée pour laisser gagner un concurrent', 'Une offre avec une assurance'], [0],
                'C’est une forme d’entente, interdite.'),
             _q('Quels faits doivent alerter ?',
                ['Des avenants répétés sans justification', 'Une demande d’argent liquide pour signer', 'Un concurrent qui propose de se répartir les marchés',
                 'Une réunion de chantier ordinaire'], [0, 1, 2]),
             _q('Payer « pour cette fois » pour débloquer un attachement est-il acceptable ?', ['Non', 'Oui si le montant est faible'], [0]),
         ]),
    dict(code='btp_materiel_stocks', parcours='metier', ordre=6, profil='tous', secteurs='btp', categorie='fraude',
         publics='agents,encadrement', duree_minutes=12,
         titre='BTP : matériel, carburant et matériaux sur chantier',
         resume='Protéger les stocks de chantier, suivre les engins et le carburant, repérer les pertes anormales.',
         contenu="""## Un chantier, c’est beaucoup de valeur sans murs
Ciment, fer, carburant, petit outillage, engins : sur un chantier ouvert, les pertes peuvent dépasser la marge du lot. La plupart viennent de quelques failles simples.

> À retenir : tout ce qui entre sur le chantier est **réceptionné**, tout ce qui sort du magasin est **tracé**, tout ce qui est consommé est **comparé** à ce qui est construit.

## Les matériaux
- **Réception** des livraisons : compter, vérifier la qualité, signer le bon de livraison seulement pour ce qui est reçu.
- **Magasin** fermé, avec un responsable et des **bons de sortie** signés.
- **Inventaires** réguliers et rapprochement avec les consommations théoriques (ciment par m³ de béton coulé, fer par tonne posée).

## Le carburant et les engins
- Un **registre** par engin : heures de fonctionnement, pleins, pannes.
- Une **consommation** comparée à la norme du constructeur et aux heures travaillées.
- Des pleins faits par une personne désignée, jamais en libre-service.
- Les engins **loués** pointés chaque jour : pas de facture pour des jours non travaillés.

> Exemple : une pelle consomme 30 % de plus que la moyenne pour le même nombre d’heures, et les pleins ont lieu le samedi après-midi. Le rapprochement révèle des sorties de carburant revendu.

## Le petit outillage
- Attribution **nominative** des outils de valeur.
- Contrôle au retour, déclaration de toute perte.

## Les signaux d’alerte
- Écart entre consommation réelle et consommation théorique.
- Bons de livraison signés sans contrôle des quantités.
- Inventaires qui « tombent juste » à chaque fois sans recomptage.
- Heures d’engins facturées supérieures aux heures de présence du chantier.

## Dans Egalyx
- **Analyse de données** : tests sur les achats et les stocks (écarts, doublons, fournisseurs inhabituels).
- **Indicateurs** par chantier : écart de consommation de ciment ou de carburant.
- **Incidents** : déclaration des vols et pertes, avec leur montant.""",
         questions=[
             _q('Quand signer un bon de livraison ?', ['Après avoir compté et vérifié ce qui est reçu', 'Dès l’arrivée du camion, sans vérifier'], [0]),
             _q('Comment repérer une perte de ciment ?',
                ['En comparant la consommation réelle à la consommation théorique du béton coulé', 'En demandant au fournisseur'], [0]),
             _q('Quels faits doivent alerter ?',
                ['Une consommation de carburant très supérieure à la norme', 'Des inventaires toujours exacts sans recomptage', 'Des heures d’engins facturées un jour sans travail',
                 'Un magasin fermé à clé'], [0, 1, 2]),
             _q('Qui fait les pleins des engins ?', ['Une personne désignée qui les enregistre', 'Chaque conducteur librement'], [0]),
         ]),

    # ================================================================================================ parcours qualité
    dict(code='qu_demarche_qualite', parcours='qualite', ordre=1, profil='tous', secteurs='tous', categorie='qualite',
         publics='tous', duree_minutes=12,
         titre='La démarche qualité au quotidien',
         resume='Processus, procédures, enregistrements, non-conformités et amélioration continue : ce que la qualité attend de chacun.',
         contenu="""## La qualité, c’est tenir ses engagements
Une démarche qualité (par exemple selon la norme **ISO 9001**) vise une chose simple : donner au client ou à l’usager ce qui lui a été promis, **à chaque fois**, et s’améliorer en continu. Elle repose sur le travail de chacun, pas sur le seul service qualité.

> À retenir : dire ce qu’on fait, faire ce qu’on dit, le prouver, et s’améliorer.

## Les notions clés
- **Processus** : une suite d’activités qui transforme une demande en résultat (traiter un dossier, livrer une commande). Chaque processus a un pilote et des indicateurs.
- **Procédure** : la description écrite de la façon de faire, quand c’est nécessaire pour obtenir le bon résultat.
- **Enregistrement** : la preuve que l’activité a été faite (registre, formulaire, fiche de contrôle).
- **Non-conformité** : un écart par rapport à une exigence (procédure non suivie, délai dépassé, produit défectueux).
- **Action corrective** : ce qu’on fait pour supprimer la **cause** de l’écart, pas seulement ses effets.

## La roue de l’amélioration (PDCA)
1. **Planifier** : fixer les objectifs et les moyens.
2. **Faire** : appliquer.
3. **Vérifier** : mesurer les résultats, auditer.
4. **Agir** : corriger et améliorer, puis recommencer.

## Votre rôle
- Appliquer les procédures en vigueur, et **signaler** celles qui ne sont plus adaptées.
- Remplir les **enregistrements** au moment où l’activité est faite, pas après.
- **Déclarer** les non-conformités, même les vôtres : une erreur déclarée se corrige, une erreur cachée se répète.
- Participer aux **audits qualité** : l’auditeur évalue le système, pas la personne.

> Exemple : un agent constate que le formulaire de demande ne prévoit pas la pièce désormais exigée par un nouveau texte. Il le signale : le formulaire est mis à jour et les rejets de dossiers diminuent. C’est de l’amélioration continue.

## Chercher la cause, pas le coupable
Face à une non-conformité, la méthode des **5 pourquoi** aide à remonter à la cause : « pourquoi le dossier a-t-il été rejeté ? — pièce manquante ; pourquoi ? — l’usager ne savait pas ; pourquoi ? — la liste n’est pas affichée… ».

## Dans Egalyx
- **Plans qualité** : objectifs, indicateurs, revues et niveau de maturité.
- **Audits qualité** avec une grille commune, **non-conformités** (cause racine, action corrective, vérification de l’efficacité) et **actions d’amélioration**.""",
         questions=[
             _q('Que résume la formule « dire ce qu’on fait, faire ce qu’on dit, le prouver » ?', ['La démarche qualité', 'La comptabilité', 'Le recrutement'], [0]),
             _q('Qu’est-ce qu’une action corrective ?',
                ['Une action qui supprime la cause d’un écart', 'Une action qui cache l’écart', 'Une sanction de la personne'], [0]),
             _q('Dans quel ordre tourne la roue PDCA ?', ['Planifier, faire, vérifier, agir', 'Faire, agir, planifier, vérifier'], [0]),
             _q('Vous découvrez une erreur que vous avez faite. Que faites-vous ?',
                ['Je la déclare pour qu’elle soit corrigée', 'Je la corrige discrètement sans rien dire', 'Je l’ignore'], [0]),
             _q('Quand remplir un enregistrement ?', ['Au moment où l’activité est faite', 'En fin de mois, de mémoire'], [0]),
         ]),
    dict(code='qu_reclamations', parcours='qualite', ordre=2, profil='tous', secteurs='tous', categorie='qualite',
         publics='agents,encadrement', duree_minutes=12,
         titre='Traiter une réclamation et en tirer des leçons',
         resume='Accueillir, enregistrer, répondre dans les délais, analyser les causes : la réclamation comme source d’amélioration.',
         contenu="""## Une réclamation est une information précieuse
Un client ou un usager qui réclame prend le temps de dire ce qui ne va pas. Bien traitée, la réclamation rétablit la confiance ; analysée, elle révèle un défaut que d’autres ont subi sans le dire.

> À retenir : **toute** réclamation est enregistrée, reçoit une réponse dans le délai annoncé, et ses causes sont analysées.

## Les étapes
1. **Accueillir** : écouter, reformuler, remercier. Ne pas se justifier avant d’avoir compris.
2. **Enregistrer** : date, canal, personne, objet, numéro de suivi remis au réclamant.
3. **Accuser réception** et annoncer un délai de réponse.
4. **Instruire** : vérifier les faits, consulter le dossier et les personnes concernées.
5. **Répondre** par écrit : ce qui a été constaté, la solution, et ce qui sera fait pour éviter que cela se reproduise.
6. **Clore** et mesurer la satisfaction du réclamant si possible.

## Analyser pour s’améliorer
- Classer les réclamations par **motif** (délai, erreur, accueil, information).
- Repérer les motifs **répétés** : ils signalent un défaut de processus.
- Ouvrir une **non-conformité** pour les causes importantes, avec une action corrective.
- Présenter chaque trimestre les réclamations en **revue de direction**.

> Exemple : sur un trimestre, 40 % des réclamations portent sur des dossiers incomplets renvoyés à l’usager. La cause : la liste des pièces n’est pas remise au dépôt. Une fiche remise systématiquement fait chuter ce motif de moitié.

## Les erreurs à éviter
- Répondre oralement sans rien enregistrer.
- Laisser une réclamation sans réponse « parce qu’elle n’est pas fondée » : une réponse expliquant pourquoi est due.
- Traiter la réclamation sans chercher la cause.

## Dans Egalyx
- **Indicateurs** : réclamations reçues, traitées dans le délai, motifs principaux.
- **Non-conformités** et **actions d’amélioration** dans le plan qualité de la direction concernée.
- **Revues de direction** qualité avec le bilan des réclamations.""",
         questions=[
             _q('Faut-il enregistrer une réclamation jugée non fondée ?', ['Oui, et y répondre en expliquant pourquoi', 'Non, on l’ignore'], [0]),
             _q('Que révèle un motif de réclamation qui revient souvent ?', ['Un défaut de processus à corriger', 'Des usagers difficiles'], [0]),
             _q('Quelles étapes font partie du traitement d’une réclamation ?',
                ['Enregistrer et donner un numéro de suivi', 'Annoncer un délai de réponse', 'Répondre par écrit', 'Classer sans suite sans répondre'], [0, 1, 2]),
             _q('Où présenter le bilan des réclamations ?', ['En revue de direction qualité', 'Nulle part'], [0]),
         ]),
]
