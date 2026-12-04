"""
egalyx/formation_bibliotheque_metiers.py — parcours métier de la bibliothèque Egalyx : les risques propres à chaque secteur
d'activité (banque, assurance, mines, secteur public, industrie, télécoms, santé, ONG).

Mêmes règles que formation_bibliotheque.py (dont ce fichier complète la liste MODULES). Champ « secteurs » : codes de
profil_reglementaire.SECTEURS séparés par des virgules ; le module est proposé en premier aux organisations de ces secteurs.
Les textes restent valables en zone UEMOA / CIMA / OHADA comme en France : les références des deux sont citées quand elles diffèrent.
"""


def _q(texte, choix, bonnes, explication=''):
    return {'texte': texte, 'choix': choix, 'bonnes': bonnes, 'explication': explication}


MODULES_METIERS = [
    # ================================================================================================ banque et microfinance
    dict(code='bq_kyc_agence', parcours='metier', ordre=1, profil='tous', secteurs='banque', categorie='lcb_ft', duree_minutes=15,
         titre='Banque : connaissance client et opérations atypiques au guichet',
         resume='Les bons réflexes à l’ouverture de compte et au guichet pour repérer une opération qui doit alerter.',
         contenu="""## Pourquoi le guichet est en première ligne
Le chargé de clientèle et le guichetier sont les seuls à voir le client, ses pièces et son comportement. Un dossier incomplet à l’ouverture ou une opération acceptée sans question peut faire de la banque un instrument de blanchiment, avec des sanctions lourdes pour l’établissement et parfois pour la personne.

> À retenir : la connaissance du client n’est pas une formalité d’ouverture de compte, c’est une vigilance qui dure toute la relation.

## À l’ouverture du compte
- Vérifier l’**identité** sur un document officiel en cours de validité et conserver une copie lisible.
- Pour une société, identifier le **bénéficiaire effectif** : la ou les personnes physiques qui la contrôlent réellement.
- Recueillir l’**objet de la relation** : activité, revenus ou chiffre d’affaires attendus, opérations prévues.
- Vérifier si le client est une **personne politiquement exposée** (PPE) ou figure sur une **liste de sanctions** ; dans ce cas, l’accord d’un responsable est nécessaire.

> Attention : un client pressé qui refuse de fournir une pièce, ou une société dont personne ne sait dire qui la dirige, sont des signaux d’alerte, pas des clients « difficiles ».

## Au guichet : les opérations qui doivent alerter
- Des **dépôts en espèces fractionnés** juste sous le seuil de déclaration ou de contrôle.
- Des montants **sans rapport** avec le profil déclaré (un étudiant qui dépose de grosses sommes chaque semaine).
- Un compte qui sert de **transit** : les fonds arrivent et repartent aussitôt, souvent vers l’étranger.
- Des **tiers différents** qui alimentent le même compte, ou un client qui agit manifestement pour quelqu’un d’autre.
- Un compte **dormant** qui se réveille brutalement avec des mouvements importants.
- En microfinance et monnaie électronique : de nombreux comptes ouverts avec les mêmes pièces ou le même téléphone.

> Exemple : une commerçante déclare un chiffre d’affaires de 2 millions par mois. En trois semaines, son compte reçoit 40 millions en dépôts d’espèces de 4,9 millions chacun, déposés dans trois agences. Le fractionnement et le décalage avec le profil justifient une remontée immédiate.

## Que faire en cas de doute
1. Ne pas alerter le client : l’informer d’un soupçon est interdit.
2. Demander les justificatifs habituels (origine des fonds) sans commentaire.
3. Remonter les faits au **responsable conformité** par le canal prévu, le jour même.
4. C’est la conformité qui décide d’une **déclaration de soupçon** à la cellule de renseignement financier (CENTIF en zone UEMOA, Tracfin en France).

## Dans Egalyx
- **Tiers et KYC** : fiches clients, bénéficiaires effectifs, PPE et notation du risque.
- **Analyse de données** : les tests LCB-FT (fractionnement, comptes de transit, comptes dormants réactivés) repèrent ces situations sur toute la population.""",
         questions=[
             _q('Un client dépose chaque jour des espèces juste sous le seuil de contrôle. De quoi s’agit-il probablement ?',
                ['De fractionnement pour éviter les contrôles', 'D’une gestion de trésorerie normale', 'D’une erreur de saisie'], [0],
                'Le fractionnement juste sous un seuil est un signal classique de blanchiment.'),
             _q('Qui est le bénéficiaire effectif d’une société ?', ['La ou les personnes physiques qui la contrôlent réellement', 'Le comptable de la société', 'La banque teneuse du compte'], [0]),
             _q('Vous avez un doute sur une opération. Que faites-vous ?',
                ['Je remonte les faits à la conformité le jour même', 'Je préviens le client qu’il fait l’objet d’un soupçon', 'Je refuse le client sans rien dire à personne'], [0],
                'Informer le client d’un soupçon est interdit ; la décision de déclarer appartient à la conformité.'),
             _q('Quels éléments doivent alerter ?', ['Un compte qui sert de transit vers l’étranger', 'Un compte dormant qui se réveille avec de gros montants',
                                                     'Plusieurs tiers qui alimentent le même compte', 'Un salaire versé chaque mois par l’employeur'], [0, 1, 2]),
         ]),
    dict(code='bq_fraude_paiements', parcours='metier', ordre=2, profil='tous', secteurs='banque', categorie='fraude', duree_minutes=12,
         titre='Banque : fraude aux moyens de paiement et ingénierie sociale',
         resume='Faux ordres de virement, chèques falsifiés, usurpation au téléphone : reconnaître les scénarios et bloquer à temps.',
         contenu="""## Les fraudeurs visent les personnes, pas les systèmes
La plupart des fraudes aux paiements réussissent parce qu’un collaborateur, pressé ou mis en confiance, contourne une étape de contrôle. Les fraudeurs préparent leur scénario : ils connaissent les noms des dirigeants, le jargon de la banque et les heures de rush.

> À retenir : l’urgence et la confidentialité demandées par l’interlocuteur sont les deux signaux les plus fréquents d’une fraude.

## Les scénarios les plus courants
- **Faux ordre de virement** : un « client » ou un « dirigeant » demande par courriel ou téléphone un virement urgent vers un nouveau bénéficiaire.
- **Changement de coordonnées bancaires** : un fournisseur ou un client annonce un nouveau RIB ; les paiements suivants partent chez le fraudeur.
- **Chèques** : chèques volés, falsifiés (montant ou bénéficiaire modifiés) ou émis sans provision et encaissés rapidement.
- **Usurpation au téléphone** : un faux conseiller ou faux technicien obtient un code, un mot de passe ou une validation.
- **Échange de carte SIM** : le fraudeur récupère le numéro du client pour recevoir ses codes de validation.
- **Comptes « mules »** : des comptes ouverts ou prêtés pour recevoir puis retirer les fonds détournés.

## Les contrôles qui arrêtent la fraude
1. **Contre-appel** systématique au numéro déjà connu (jamais celui donné dans le message) pour tout ordre inhabituel ou changement de RIB.
2. **Double validation** au-delà des seuils définis, sans exception « parce que c’est le directeur ».
3. Vérification des **signatures et mentions** des chèques, et vigilance sur les chèques de montant élevé remis sur un compte récent.
4. Ne jamais communiquer un **code, mot de passe ou OTP**, même à un collègue.

> Exemple : un vendredi à 17 h, un appel « du siège » demande d’exécuter un virement de 85 millions pour un « dossier confidentiel ». Le contre-appel au standard du siège révèle que personne n’a appelé. Deux minutes de vérification ont évité la perte.

## Si la fraude est en cours
Prévenez immédiatement votre responsable et le service fraude : un virement peut parfois être rappelé dans les premières heures. Conservez les courriels, numéros et pièces.

## Dans Egalyx
- **Incidents** : déclarer l’incident et sa perte, pour alimenter la base des incidents et les indicateurs de risque.
- **Analyse de données** : les tests sur les changements de RIB et les paiements en double repèrent des fraudes déjà passées.""",
         questions=[
             _q('Un fournisseur annonce un nouveau RIB par courriel. Que faites-vous ?', ['Je l’appelle au numéro déjà connu pour confirmer', 'J’applique le changement', 'Je réponds au courriel pour confirmer'], [0],
                'Le contre-appel se fait toujours à un numéro déjà connu, jamais à celui du message.'),
             _q('Quels signaux sont typiques d’une tentative de fraude ?', ['L’urgence', 'La demande de confidentialité', 'Un nouveau bénéficiaire', 'Un ordre passé par le canal habituel et validé'], [0, 1, 2]),
             _q('Un collègue vous demande votre code de validation pour aller plus vite. Vous…', ['Refusez', 'Le donnez si c’est un collègue de confiance'], [0]),
             _q('Une fraude vient d’avoir lieu. Quand prévenir ?', ['Immédiatement', 'En fin de semaine', 'Lors de l’audit suivant'], [0], 'Un virement peut parfois être rappelé dans les premières heures.'),
         ]),

    # ================================================================================================ assurance
    dict(code='as_fraude', parcours='metier', ordre=1, profil='tous', secteurs='assurance', categorie='fraude', duree_minutes=15,
         titre='Assurance : prévenir la fraude à la souscription et aux sinistres',
         resume='Sinistres fictifs ou gonflés, contrats antidatés, détournement de primes : les schémas et les contrôles.',
         contenu="""## Une fraude qui coûte à tous les assurés
La fraude à l’assurance augmente le coût des sinistres, donc les primes de tous les assurés, et fragilise la solvabilité de la compagnie. Elle peut venir de l’assuré, d’un tiers (garage, clinique, expert) ou de l’intérieur (gestionnaire, intermédiaire).

> À retenir : la fraude n’est pas une affaire réservée au service fraude. Chaque gestionnaire de contrat ou de sinistre est le premier à pouvoir la repérer.

## À la souscription
- **Fausse déclaration** du risque : antécédents cachés, usage du véhicule ou de l’activité mal déclaré.
- **Contrat antidaté** ou souscrit juste après le sinistre, parfois avec la complicité d’un intermédiaire.
- **Primes encaissées et non reversées** par un intermédiaire, ou attestations d’assurance délivrées sans contrat.

## Aux sinistres
- **Sinistre fictif** ou mise en scène (vol déclaré d’un véhicule vendu, incendie volontaire).
- **Sinistre gonflé** : dommages anciens ajoutés, factures surévaluées, frais médicaux fictifs.
- **Collusion** avec un garage, un médecin, une clinique ou un expert qui facture plus que la réalité.
- **Fraude interne** : dossier ouvert pour un proche, règlement à un bénéficiaire fictif, modification du RIB de l’assuré.

> Exemple : trois sinistres automobiles en deux mois, chez le même garage, avec le même expert, pour des véhicules assurés depuis moins de 30 jours. Chaque dossier paraît normal ; c’est leur rapprochement qui alerte.

## Les contrôles qui fonctionnent
1. Vérifier la **date d’effet** et le **paiement de la prime** avant toute indemnisation (en zone CIMA, la garantie n’est acquise qu’après paiement de la prime).
2. Séparer les rôles : celui qui **évalue** le sinistre n’est pas celui qui **paie**.
3. Contre-appel avant tout **changement de RIB** d’un bénéficiaire.
4. Rapprocher les dossiers : mêmes garages, experts, adresses, téléphones ou bénéficiaires.
5. Rapprocher régulièrement les **primes encaissées** par les intermédiaires et celles reversées.

## Le cadre
En zone CIMA, le Code CIMA et les règlements de la CRCA (Commission régionale de contrôle des assurances) encadrent la gestion des contrats et la lutte contre le blanchiment. En France, le Code des assurances et l’ACPR ; l’ALFA coordonne la lutte contre la fraude entre assureurs.

## Dans Egalyx
- **Incidents** et **Signalements** : déclarer une fraude suspectée, en interne ou par le lien public.
- **Analyse de données** : rapprocher sinistres, bénéficiaires et paiements pour repérer doublons et schémas répétitifs.""",
         questions=[
             _q('Quels éléments doivent alerter sur un sinistre ?', ['Un contrat souscrit quelques jours avant', 'Le même garage et le même expert sur plusieurs dossiers récents',
                                                                     'Des factures sans rapport avec les dommages constatés', 'Un assuré client depuis dix ans sans sinistre'], [0, 1, 2]),
             _q('Avant d’indemniser, que faut-il vérifier ?', ['La date d’effet du contrat et le paiement de la prime', 'Seulement le montant demandé'], [0]),
             _q('Pourquoi séparer l’évaluation et le paiement d’un sinistre ?', ['Pour qu’une seule personne ne puisse pas créer et payer un faux sinistre', 'Pour aller plus vite'], [0]),
             _q('Un intermédiaire délivre des attestations mais reverse peu de primes. C’est…', ['Un signal possible de détournement de primes', 'Normal en fin d’année'], [0]),
         ]),
    dict(code='as_conformite_client', parcours='metier', ordre=2, profil='tous', secteurs='assurance', categorie='metier', duree_minutes=12,
         titre='Assurance : devoir de conseil, réclamations et vigilance sur l’assurance vie',
         resume='Vendre le bon contrat, traiter les réclamations et repérer les opérations d’assurance vie qui doivent alerter.',
         contenu="""## Le devoir de conseil
Avant de proposer un contrat, l’assureur ou l’intermédiaire doit comprendre les **besoins** du client et lui proposer un contrat **adapté**, en lui remettant une information claire : garanties, exclusions, franchises, prix, durée et conditions de résiliation.

> À retenir : un contrat inadapté ou mal expliqué se retourne contre la compagnie lors du premier sinistre : litige, réclamation, voire sanction du régulateur.

## Les pratiques interdites ou risquées
- Vendre une garantie dont le client n’a pas besoin, ou qui fait double emploi avec un contrat existant.
- Taire une exclusion importante.
- Faire signer un document incomplet ou non lu.
- Modifier un contrat sans l’accord écrit du client.

## Les réclamations
Une réclamation est une **information précieuse** : elle révèle un défaut de produit, de vente ou de gestion. Elle doit être enregistrée, traitée dans les délais annoncés et analysée.

> Astuce : si plusieurs clients se plaignent de la même exclusion, c’est le produit ou sa présentation qu’il faut revoir, pas seulement les clients qu’il faut convaincre.

## Assurance vie et capitalisation : la vigilance anti-blanchiment
L’assurance vie peut servir à blanchir de l’argent. Doivent alerter :
- un **versement important en espèces** ou d’origine inexpliquée ;
- un **rachat anticipé** peu après le versement, en acceptant une pénalité ;
- un **changement de bénéficiaire** au profit d’un tiers sans lien apparent ;
- un paiement par un **tiers** ou depuis un pays à risque.

Dans ce cas, demandez l’origine des fonds et remontez les faits à la conformité, sans en informer le client.

## Le cadre
En zone CIMA, le Code CIMA et les règlements de la CIMA sur la lutte contre le blanchiment ; en France, le Code des assurances, la directive sur la distribution d’assurances et l’ACPR.

## Dans Egalyx
- **Réclamations clients** : enregistrer, suivre les délais et analyser les causes.
- **Tiers et KYC** : connaissance du souscripteur et des bénéficiaires.""",
         questions=[
             _q('Le devoir de conseil consiste à…', ['Proposer un contrat adapté aux besoins du client et l’expliquer clairement', 'Vendre le contrat le plus cher', 'Faire signer rapidement'], [0]),
             _q('Quelles opérations d’assurance vie doivent alerter ?', ['Un rachat juste après un gros versement', 'Un versement important en espèces', 'Un changement de bénéficiaire sans lien apparent', 'Un versement mensuel modeste par prélèvement'], [0, 1, 2]),
             _q('Plusieurs clients se plaignent de la même exclusion. Que faut-il en conclure ?', ['Le produit ou sa présentation est à revoir', 'Rien, les clients n’ont pas lu le contrat'], [0]),
             _q('Peut-on prévenir le client qu’une déclaration de soupçon est envisagée ?', ['Non', 'Oui'], [0]),
         ]),

    # ================================================================================================ mines, pétrole et énergie
    dict(code='mi_securite', parcours='metier', ordre=1, profil='tous', secteurs='mines', categorie='hse', duree_minutes=15,
         titre='Mines et énergie : santé et sécurité sur site',
         resume='Les risques majeurs d’un site, les règles qui sauvent des vies et le réflexe de signaler les presque-accidents.',
         contenu="""## Les risques majeurs
Sur un site minier, pétrolier ou énergétique, quelques risques concentrent la plupart des accidents graves :
- **Engins et véhicules** : collisions, renversements, piétons dans les angles morts.
- **Chutes** de hauteur et chutes d’objets.
- **Énergies dangereuses** : électricité, pression, pièces en mouvement lors d’une maintenance.
- **Explosifs** et tirs de mine.
- **Produits chimiques** et atmosphères dangereuses : cyanure, acides, gaz, poussières de silice.
- **Fatigue**, chaleur, alcool et drogues.

> À retenir : aucun objectif de production ne justifie de contourner une règle de sécurité.

## Les règles qui sauvent des vies
1. **Permis de travail** pour les travaux dangereux (en hauteur, à chaud, en espace confiné).
2. **Consignation** : avant d’intervenir, couper et cadenasser l’énergie, vérifier l’absence d’énergie, puis seulement travailler.
3. **Équipements de protection** adaptés et en bon état.
4. **Plan de circulation** respecté : distances avec les engins, contact visuel avec le conducteur.
5. **Tolérance zéro** pour l’alcool et les drogues au poste.

> Exemple : un mécanicien intervient sur un convoyeur sans le cadenasser « pour cinq minutes ». Un collègue le redémarre depuis la salle de contrôle. La consignation existe précisément pour ces cinq minutes-là.

## Le droit d’arrêter le travail
Chacun peut et doit **arrêter un travail** qu’il juge dangereux, sans craindre de sanction, et prévenir son responsable.

## Signaler les presque-accidents
Pour un accident grave, on compte des dizaines d’incidents sans blessure. Les signaler permet de corriger **avant** l’accident : un garde-corps manquant, un engin sans avertisseur, une procédure inapplicable.

## Dans Egalyx
- **Incidents** : déclarer un accident ou un presque-accident et suivre les actions.
- **Plans d’action** : les corrections décidées, avec responsable et échéance.
- **Cartographie risques** : les risques HSE du site et leurs contrôles.""",
         questions=[
             _q('Avant une maintenance sur une machine, que faut-il faire ?', ['Couper, cadenasser et vérifier l’absence d’énergie', 'Prévenir oralement un collègue', 'Travailler vite'], [0]),
             _q('Un travail vous paraît dangereux. Vous…', ['L’arrêtez et prévenez votre responsable', 'Continuez pour tenir l’objectif'], [0]),
             _q('Pourquoi signaler un presque-accident ?', ['Pour corriger la cause avant un accident grave', 'Ce n’est pas utile s’il n’y a pas de blessé'], [0]),
             _q('Quels travaux exigent en général un permis de travail ?', ['Travaux en hauteur', 'Travaux à chaud', 'Travaux en espace confiné', 'Saisie d’un rapport au bureau'], [0, 1, 2]),
         ]),
    dict(code='mi_transparence', parcours='metier', ordre=2, profil='tous', secteurs='mines', categorie='anticorruption', duree_minutes=15,
         titre='Mines et énergie : corruption, transparence et communautés',
         resume='Permis, douanes, sous-traitants et communautés locales : les situations à risque et les bons réflexes.',
         contenu="""## Un secteur particulièrement exposé
Les industries extractives dépendent de **permis**, de **contrats avec l’État**, de passages en **douane** et de nombreux **sous-traitants** locaux. Chacune de ces interactions peut donner lieu à une sollicitation. Les sanctions sont lourdes, y compris à l’étranger (lois américaine, britannique et française contre la corruption d’agents publics étrangers).

> À retenir : un paiement de « facilitation » pour accélérer un permis ou un dédouanement est un acte de corruption, même s’il est d’usage.

## Les situations à risque
- Obtention ou renouvellement d’un **permis**, d’une autorisation environnementale ou d’un visa.
- **Dédouanement** des équipements, des intrants ou de la production.
- Choix d’un **sous-traitant** ou d’un fournisseur recommandé par un responsable public.
- **Dons et projets communautaires** qui profitent en réalité à un décideur ou à ses proches.
- **Agents et intermédiaires** rémunérés pour « faciliter » les démarches.

> Exemple : un agent propose d’obtenir un permis en deux semaines au lieu de six mois, moyennant une « commission de dossier » en espèces, sans facture. C’est un refus, et un signalement.

## Les bons réflexes
1. Refuser toute demande de paiement non prévu par un texte, et la **signaler**.
2. **Vérifier** les intermédiaires et sous-traitants avant de contracter (propriétaires, liens avec des agents publics).
3. Exiger des **factures** et des contrats pour tout paiement.
4. Inscrire les **cadeaux et invitations** au registre prévu.

## Transparence et communautés
L’**ITIE** (Initiative pour la transparence dans les industries extractives) demande la publication des paiements des entreprises aux États et des recettes reçues : vos chiffres doivent être exacts et justifiables.

Les relations avec les **communautés locales** (indemnisations, emplois, projets sociaux) et les engagements **environnementaux** (étude d’impact, plan de gestion, réhabilitation) doivent être documentés et respectés : un engagement non tenu devient vite un conflit et un risque de réputation.

## Dans Egalyx
- **Anticorruption** : cartographie des risques de corruption, registre des cadeaux, évaluation des tiers.
- **Tiers et KYC** : évaluation des intermédiaires et sous-traitants.
- **Signalements** : signaler une sollicitation.""",
         questions=[
             _q('Un paiement de « facilitation » pour accélérer un dédouanement est…', ['Un acte de corruption', 'Un usage acceptable'], [0]),
             _q('Quelles situations sont à risque ?', ['Le renouvellement d’un permis', 'Un sous-traitant recommandé par un responsable public', 'Un intermédiaire payé pour « faciliter »', 'L’achat de fournitures de bureau sur catalogue'], [0, 1, 2]),
             _q('Que demande l’ITIE ?', ['La publication des paiements des entreprises aux États', 'La suppression des impôts miniers'], [0]),
             _q('Avant de contracter avec un intermédiaire, il faut…', ['Le vérifier (propriétaires, liens avec des agents publics)', 'Le payer d’avance'], [0]),
         ]),

    # ================================================================================================ secteur public
    dict(code='pu_marches_publics', parcours='metier', ordre=1, profil='tous', secteurs='public', categorie='anticorruption', duree_minutes=15,
         titre='Secteur public : marchés publics, principes et risques',
         resume='Les principes de la commande publique, les étapes d’un marché et les manœuvres à repérer.',
         contenu="""## Les trois principes
Toute commande publique respecte trois principes :
1. **Liberté d’accès** à la commande publique.
2. **Égalité de traitement** des candidats.
3. **Transparence** des procédures.

Ils garantissent le meilleur usage de l’argent public. Ils sont fixés en zone UEMOA par les directives communautaires sur les marchés publics et les codes nationaux (avec une autorité de régulation dans chaque pays), en France par le Code de la commande publique.

> À retenir : la procédure n’est pas une formalité. C’est elle qui protège l’agent public contre le soupçon.

## Les étapes d’un marché
1. **Définir le besoin** de façon neutre, sans viser un produit ou un fournisseur.
2. Choisir la **procédure** selon le montant (appel d’offres ouvert par défaut ; les procédures restreintes et l’entente directe sont des exceptions encadrées).
3. **Publier** l’avis et laisser un délai suffisant.
4. **Évaluer** les offres selon les critères annoncés, en commission.
5. **Attribuer**, notifier et informer les candidats non retenus.
6. **Exécuter** : réception, contrôle du service fait, paiement.

## Les manœuvres à repérer
- **Fractionnement** d’un achat pour rester sous les seuils de publicité.
- **Cahier des charges taillé** pour un seul fournisseur.
- **Offres concertées** : prix proches, mêmes erreurs, candidats liés entre eux.
- **Avenants** qui augmentent fortement le montant après l’attribution.
- **Réception fictive** ou partielle : paiement d’un service non fait.
- **Conflit d’intérêts** d’un membre de la commission.

> Exemple : trois bons de commande de 9,5 millions passés le même mois au même fournisseur pour le même besoin, alors que le seuil d’appel d’offres est de 10 millions. C’est un fractionnement.

## Dans Egalyx
- **Analyse de données** : tests de fractionnement et de doublons sur les achats.
- **Campagnes de contrôle** : contrôles de la chaîne d’achat (besoin, procédure, réception, paiement).""",
         questions=[
             _q('Quels sont les trois principes de la commande publique ?', ['Liberté d’accès, égalité de traitement, transparence', 'Rapidité, discrétion, prix le plus bas'], [0]),
             _q('Découper un achat pour rester sous le seuil de publicité, c’est…', ['Un fractionnement irrégulier', 'Une bonne gestion'], [0]),
             _q('Quels indices font penser à des offres concertées ?', ['Des prix très proches', 'Les mêmes erreurs dans plusieurs offres', 'Des candidats liés entre eux', 'Des offres reçues dans les délais'], [0, 1, 2]),
             _q('Payer avant d’avoir constaté le service fait expose à…', ['Un paiement indu ou une réception fictive', 'Aucun risque'], [0]),
         ]),
    dict(code='pu_deontologie', parcours='metier', ordre=2, profil='tous', secteurs='public', categorie='ethique', duree_minutes=12,
         titre='Secteur public : déontologie, conflits d’intérêts et deniers publics',
         resume='Les devoirs de l’agent public, les conflits d’intérêts à déclarer et les règles de base de la dépense publique.',
         contenu="""## Les devoirs de l’agent public
L’agent public sert l’**intérêt général** : il agit avec probité, impartialité, neutralité et discrétion. Il ne tire aucun avantage personnel de ses fonctions.

## Les conflits d’intérêts
Il y a conflit d’intérêts quand un intérêt personnel (familial, financier, associatif, politique) peut influencer, ou **paraître influencer**, une décision.

> Attention : l’apparence suffit. Un agent qui note l’offre de la société de son beau-frère est en conflit d’intérêts, même s’il est de bonne foi.

Le bon réflexe : **déclarer** la situation à sa hiérarchie et **se retirer** du dossier (déport).

## Cadeaux et invitations
Un cadeau d’un usager ou d’un fournisseur peut créer une dette morale. Refusez tout cadeau qui dépasse un usage modeste et ponctuel, et tout cadeau en lien avec une décision en cours. En cas de doute, déclarez-le.

## Les deniers publics
- **Séparation de l’ordonnateur et du comptable** : celui qui décide la dépense n’est pas celui qui paie.
- Les étapes de la dépense : **engagement, liquidation (service fait), ordonnancement, paiement**.
- Les **régies** d’avances et de recettes : fonds limités, justifiés et contrôlés régulièrement.

> Exemple : un régisseur conserve des espèces dans un tiroir sans registre « pour gagner du temps ». En cas d’écart, il en répond personnellement.

## Patrimoine et contrôle
Certaines fonctions imposent une **déclaration de patrimoine** (auprès de la Haute Autorité pour la Bonne Gouvernance en Côte d’Ivoire, de la HATVP en France). Les juridictions financières (Cour des comptes) contrôlent les comptables et les ordonnateurs.

## Dans Egalyx
- **Déontologie** : déclarations de conflits d’intérêts et registre des cadeaux.
- **Signalements** : signaler un manquement, y compris par le lien public.""",
         questions=[
             _q('Quand y a-t-il conflit d’intérêts ?', ['Quand un intérêt personnel peut influencer ou paraître influencer une décision', 'Seulement si l’agent reçoit de l’argent'], [0]),
             _q('Que faire en situation de conflit d’intérêts ?', ['Déclarer et se retirer du dossier', 'Continuer en restant objectif'], [0]),
             _q('Pourquoi séparer ordonnateur et comptable ?', ['Pour qu’une même personne ne puisse pas décider et payer une dépense', 'Pour répartir la charge de travail'], [0]),
             _q('Quelles sont les étapes de la dépense publique ?', ['Engagement, liquidation, ordonnancement, paiement', 'Paiement, puis justification'], [0]),
         ]),

    # ================================================================================================ industrie, commerce et distribution
    dict(code='ic_achats_stocks', parcours='metier', ordre=1, profil='tous', secteurs='industrie,mines,btp', categorie='fraude', duree_minutes=15,
         titre='Industrie et commerce : achats, stocks et fraude fournisseurs',
         resume='Fournisseurs fictifs, surfacturation, écarts de stock et ventes sans facture : les schémas et les contrôles.',
         contenu="""## Là où se perd la marge
Dans une entreprise industrielle ou commerciale, les pertes les plus fréquentes viennent des **achats** (payer trop, payer deux fois, payer un fournisseur qui n’existe pas) et des **stocks** (vol, casse, erreurs, ventes non facturées).

> À retenir : une seule personne ne doit jamais pouvoir commander, réceptionner et payer.

## La chaîne d’achat
1. **Demande d’achat** par le service qui a le besoin.
2. **Commande** par les achats, après mise en concurrence au-delà du seuil fixé.
3. **Réception** par le magasin, qui constate les quantités et la qualité.
4. **Facture** rapprochée de la commande et de la réception (rapprochement à trois).
5. **Paiement** par la trésorerie, au fournisseur référencé.

## Les schémas de fraude
- **Fournisseur fictif** créé dans le système, souvent avec un compte bancaire d’un salarié.
- **Surfacturation** ou rétrocommission entre un acheteur et un fournisseur.
- **Factures en double** ou payées sans réception.
- **Modification des coordonnées bancaires** d’un vrai fournisseur.
- **Vol et sorties non enregistrées**, ventes sans facture, remises non autorisées.

> Exemple : un fournisseur de pièces détachées, créé il y a six mois, n’a ni site, ni téléphone fixe, et son RIB est celui d’un compte personnel. Il a reçu 30 millions sans bon de réception.

## Les contrôles sur les stocks
- **Inventaires** tournants et inventaire annuel, comptés par une personne qui ne gère pas le stock.
- Analyse des **écarts** et des articles à forte valeur.
- Accès au magasin **limité** et sorties toujours documentées.
- Suivi des **produits périmés, cassés ou déclassés**, qui servent parfois à masquer des vols.

## Dans Egalyx
- **Analyse de données** : factures en double, fournisseurs sans commande, paiements sans réception, changements de RIB.
- **Campagnes de contrôle** : contrôles de premier niveau sur les achats et les inventaires.""",
         questions=[
             _q('Pourquoi rapprocher commande, réception et facture ?', ['Pour ne payer que ce qui a été commandé et reçu', 'Pour classer les documents'], [0]),
             _q('Quels indices font penser à un fournisseur fictif ?', ['Création récente sans historique', 'RIB d’un compte personnel', 'Paiements sans bon de réception', 'Un fournisseur historique avec contrat signé'], [0, 1, 2]),
             _q('Qui doit compter un inventaire ?', ['Une personne qui ne gère pas ce stock', 'Le magasinier seul'], [0]),
             _q('Une même personne peut-elle commander, réceptionner et payer ?', ['Non', 'Oui, si elle est expérimentée'], [0]),
         ]),

    # ================================================================================================ télécoms et numérique
    dict(code='tn_fraude_abonnes', parcours='metier', ordre=1, profil='tous', secteurs='telecom', categorie='fraude', duree_minutes=12,
         titre='Télécoms : fraude, identification des abonnés et données clients',
         resume='SIM box, échange de SIM, fraude interne et protection des données de trafic : les risques propres à un opérateur.',
         contenu="""## Des risques propres aux opérateurs
Un opérateur gère des millions d’abonnés, des flux d’interconnexion et souvent un service de monnaie électronique. Les fraudes y sont rapides et massives : quelques heures suffisent à causer des pertes importantes.

## Les fraudes les plus fréquentes
- **SIM box** : des appels internationaux détournés vers des cartes SIM locales pour éviter les tarifs d’interconnexion.
- **Échange de SIM** frauduleux : un fraudeur obtient un duplicata de la carte d’un client pour capter ses codes et vider son compte mobile.
- **Fraude à la souscription** : lignes ouvertes avec de fausses pièces, utilisées puis abandonnées.
- **Fraude interne** : activation de cartes ou de crédit sans paiement, modification de forfaits, accès aux données de clients.
- **Revenus non facturés** : services fournis mais non facturés à la suite d’erreurs de paramétrage.

> À retenir : un duplicata de SIM ne se délivre qu’au titulaire, après vérification de son identité. C’est la porte d’entrée de nombreuses fraudes au mobile money.

## L’identification des abonnés
L’identification des abonnés est une obligation légale dans la plupart des pays : une ligne doit être rattachée à une personne identifiée sur pièce. Une ligne mal identifiée sert à la fraude, aux escroqueries et parfois au financement d’activités criminelles.

## Les données des clients
Les **données de trafic** (qui appelle qui, quand, où) et les données d’identité sont très sensibles. Leur consultation est limitée au besoin du service, tracée, et leur communication à un tiers (y compris une autorité) suit une procédure. En Côte d’Ivoire, l’ARTCI régule les télécoms et la protection des données ; en France, l’ARCEP et la CNIL.

> Exemple : un agent consulte l’historique d’appels d’une personnalité « par curiosité ». C’est une violation des données personnelles, traçable et sanctionnable.

## Dans Egalyx
- **Incidents** : déclarer une fraude et sa perte.
- **Analyse de données** : rapprocher activations, paiements et usages pour repérer les anomalies.
- **Protection des données** : registre des traitements et violations de données.""",
         questions=[
             _q('Qu’est-ce qu’une SIM box ?', ['Un dispositif qui détourne des appels internationaux sur des SIM locales', 'Un coffret de vente de cartes SIM'], [0]),
             _q('À qui peut-on délivrer un duplicata de SIM ?', ['Au titulaire, après vérification de son identité', 'À toute personne qui connaît le numéro'], [0]),
             _q('Consulter l’historique d’appels d’un client sans besoin de service est…', ['Une violation des données personnelles', 'Acceptable si on ne le divulgue pas'], [0]),
             _q('Quels sont des risques de fraude interne ?', ['Activation de crédit sans paiement', 'Modification de forfaits', 'Accès non justifié aux données clients', 'Traitement normal d’une réclamation'], [0, 1, 2]),
         ]),

    # ================================================================================================ santé
    dict(code='sa_facturation_pharmacie', parcours='metier', ordre=1, profil='tous', secteurs='sante', categorie='fraude', duree_minutes=12,
         titre='Santé : facturation, pharmacie et secret médical',
         resume='Actes non facturés ou fictifs, stocks de médicaments et confidentialité des données de santé.',
         contenu="""## Trois risques majeurs
Dans un établissement de santé, les risques de contrôle interne se concentrent sur la **facturation** des actes, la **pharmacie** et les **données de santé**.

## La facturation
- **Actes non facturés** : soins réalisés mais jamais facturés, faute de saisie.
- **Actes fictifs ou surfacturés** auprès des assureurs, mutuelles ou du tiers payant.
- **Encaissements** en espèces non reversés à la caisse.

> À retenir : chaque acte réalisé doit être tracé et facturé ; chaque encaissement doit donner lieu à un reçu.

## La pharmacie
- Les médicaments sont des biens de valeur, faciles à revendre : **inventaires** réguliers, accès limité, sorties justifiées par une prescription.
- Les **stupéfiants** et produits sensibles sont suivis sur un registre et rangés sous clé.
- Les **périmés** et produits détruits sont documentés (procès-verbal), sinon ils peuvent masquer des détournements.

> Exemple : la consommation d’un antibiotique coûteux double dans un service, sans hausse du nombre de patients. Le rapprochement avec les prescriptions montre des sorties sans ordonnance.

## Le secret médical et les données de santé
Les données de santé sont parmi les plus sensibles. Ne consultez un dossier que si vous participez à la prise en charge du patient ; ne transmettez rien par messagerie personnelle ; verrouillez votre poste. Toute consultation est tracée.

## Dans Egalyx
- **Analyse de données** : rapprocher actes, factures et encaissements.
- **Incidents** : déclarer une perte, un écart de stock ou une violation de données.""",
         questions=[
             _q('Quels sont des risques liés à la facturation ?', ['Actes réalisés mais non facturés', 'Actes fictifs facturés à un assureur', 'Encaissements non reversés', 'Facture remise au patient avec reçu'], [0, 1, 2]),
             _q('Comment sécuriser les stupéfiants ?', ['Registre et rangement sous clé', 'Rangement en libre accès dans le service'], [0]),
             _q('Peut-on consulter le dossier d’un patient que l’on ne soigne pas ?', ['Non', 'Oui, si c’est un proche'], [0]),
             _q('Pourquoi documenter la destruction des périmés ?', ['Pour éviter qu’elle ne masque des détournements', 'Ce n’est pas utile'], [0]),
         ]),

    # ================================================================================================ ONG et projets
    dict(code='ong_fonds_bailleurs', parcours='metier', ordre=1, profil='tous', secteurs='ong', categorie='fraude', duree_minutes=15,
         titre='ONG et projets : bien gérer les fonds des bailleurs',
         resume='Éligibilité des dépenses, pièces justificatives, achats et criblage des partenaires : les règles que les bailleurs vérifient.',
         contenu="""## L’argent d’un bailleur n’est pas à l’organisation
Un financement est accordé pour un **projet** et selon une **convention**. Chaque dépense doit être prévue au budget, réelle, justifiée et conforme aux règles du bailleur. Une dépense jugée **inéligible** lors d’un audit doit être remboursée, sur les fonds propres de l’organisation.

> À retenir : une dépense sans pièce justificative complète est, pour un bailleur, une dépense qui n’a pas eu lieu.

## Les pièces justificatives
- Facture originale au nom de l’organisation, preuve de paiement, preuve de réception ou du service fait.
- Pour les **missions** : ordre de mission, rapport, liste de présence, justificatifs de transport et d’hébergement.
- Pour les **per diem** et paiements en espèces : feuille d’émargement signée, pièce d’identité, montants conformes au barème.

## Les achats
Les bailleurs imposent des **seuils** : un devis en dessous d’un montant, trois devis au-delà, un appel d’offres pour les montants élevés. Le choix doit être documenté et le comité d’achat sans conflit d’intérêts.

## Les risques de fraude
- **Double financement** : la même dépense présentée à deux bailleurs.
- **Bénéficiaires fictifs** sur les listes de distribution ou d’émargement.
- **Factures de complaisance**, fournisseurs liés à un employé.
- **Détournement** de biens (carburant, véhicules, vivres).

> Exemple : deux feuilles de présence d’un atelier, présentées à deux bailleurs différents, portent les mêmes signatures et les mêmes dates. C’est un double financement.

## Le criblage des partenaires
Avant de payer un partenaire, un fournisseur ou un bénéficiaire important, il faut vérifier qu’il ne figure pas sur les **listes de sanctions** (Nations unies, Union européenne, et selon le bailleur, États-Unis). Les bailleurs exigent aussi un dispositif de **protection contre l’exploitation et les abus sexuels** et un canal de signalement.

## Dans Egalyx
- **Tiers et KYC** : évaluation et criblage des partenaires.
- **Analyse de données** : doublons de factures et de bénéficiaires.
- **Signalements** : canal d’alerte ouvert aux bénéficiaires et partenaires.""",
         questions=[
             _q('Une dépense jugée inéligible par l’audit du bailleur…', ['Doit être remboursée sur les fonds propres', 'Est oubliée si le projet est terminé'], [0]),
             _q('Présenter la même dépense à deux bailleurs, c’est…', ['Un double financement', 'Une optimisation autorisée'], [0]),
             _q('Que faut-il vérifier avant de payer un partenaire important ?', ['Qu’il ne figure pas sur les listes de sanctions', 'Seulement son numéro de téléphone'], [0]),
             _q('Quelles pièces justifient un per diem payé en espèces ?', ['Feuille d’émargement signée', 'Copie de pièce d’identité', 'Montant conforme au barème', 'Un simple message vocal'], [0, 1, 2]),
         ]),
]
