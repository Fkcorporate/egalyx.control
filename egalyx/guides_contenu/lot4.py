"""Guides — lot 4 : conformité, LCB-FT, anticorruption, données (10 articles)."""

ARTICLES = [
    dict(
        slug='approche-par-les-risques-lcb-ft',
        theme='conformite',
        titre='Approche par les risques LCB-FT : classer ses clients',
        h1='L’approche par les risques en LCB-FT : classer ses clients et adapter la vigilance',
        description='Appliquer l’approche par les risques en lutte contre le blanchiment : facteurs de risque, notation des clients, vigilance simplifiée, standard et renforcée.',
        intro='La lutte contre le blanchiment et le financement du terrorisme (LCB-FT) repose, dans toutes les réglementations inspirées du GAFI, sur une approche par les risques : on concentre les efforts là où le risque est le plus élevé. Cela suppose de savoir classer ses clients de façon cohérente et justifiable.',
        sections=[
            ('Le principe', """Les obligations de vigilance (identification, connaissance de la relation, surveillance des opérations) s’appliquent à tous les clients, mais leur **intensité** varie selon le risque. Un client à risque faible peut bénéficier de mesures simplifiées ; un client à risque élevé exige des mesures renforcées et une validation à un niveau hiérarchique supérieur."""),
            ('Les facteurs de risque', """| Famille | Exemples de facteurs augmentant le risque |
| Client | Personne politiquement exposée, structure complexe, activité à forte intensité d’espèces |
| Pays | Pays sous surveillance du GAFI, pays sous sanctions, centres offshore |
| Produits et services | Opérations en espèces, transferts internationaux, produits anonymes |
| Canaux | Relation à distance sans rencontre, intermédiaires |
| Opérations | Montants inhabituels, absence de logique économique |

Voir aussi les fiches sur les [PPE](/guides/personne-politiquement-exposee-ppe) et le [bénéficiaire effectif](/guides/beneficiaire-effectif-identification)."""),
            ('Construire une notation', """1. Attribuez une note à chaque facteur (par exemple 1 à 3).
2. Combinez-les (somme pondérée ou règle du facteur le plus élevé pour certains facteurs dits « aggravants »).
3. Classez en trois niveaux : faible, moyen, élevé.
4. Prévoyez des **règles forçantes** : une PPE ou un pays à haut risque entraîne automatiquement le niveau élevé.

Documentez la méthode : le régulateur demandera de la justifier."""),
            ('Adapter les mesures', """| Niveau | Mesures |
| Faible | Vigilance simplifiée si la réglementation le permet, mise à jour espacée |
| Moyen | Vigilance standard, mise à jour périodique du dossier |
| Élevé | Vigilance renforcée : origine des fonds, validation par un responsable, surveillance accrue, mise à jour annuelle |

La notation doit être revue à chaque événement significatif : changement d’activité, opération atypique, [déclaration de soupçon](/guides/declaration-de-soupcon-blanchiment)."""),
            ('La classification de l’organisation elle-même', """Au-delà des clients, l’organisation doit établir sa propre **classification des risques** LCB-FT (ses produits, canaux, zones), inspirée de l’évaluation nationale des risques de son pays. C’est le socle de ses procédures et de ses contrôles."""),
        ],
        faq=[
            ('Qu’est-ce que l’approche par les risques en LCB-FT ?', 'C’est le principe d’adapter l’intensité des mesures de vigilance au niveau de risque de blanchiment ou de financement du terrorisme présenté par chaque client et chaque opération.'),
            ('Quels facteurs prendre en compte pour noter un client ?', 'Le profil du client, les pays concernés, les produits et services, les canaux de distribution et la nature des opérations.'),
            ('Une PPE est-elle automatiquement à risque élevé ?', 'Les réglementations imposent des mesures de vigilance renforcées pour les PPE, ce qui conduit en pratique à les classer à risque élevé.'),
        ],
        retenir='Notez chaque client selon le profil, le pays, le produit, le canal et les opérations ; appliquez des règles forçantes, documentez la méthode et adaptez la vigilance au niveau.',
        liens=['beneficiaire-effectif-identification', 'personne-politiquement-exposee-ppe', 'declaration-de-soupcon-blanchiment'],
        page_produit=('KYC et LCB-FT dans Egalyx', '/conformite-ohada-logiciel'),
    ),
    dict(
        slug='beneficiaire-effectif-identification',
        theme='conformite',
        titre='Bénéficiaire effectif : définition et identification',
        h1='Identifier le bénéficiaire effectif d’une société : méthode',
        description='Qui est le bénéficiaire effectif, comment l’identifier dans une structure de détention, les seuils usuels, les justificatifs et les cas difficiles.',
        intro='Derrière une société se trouvent des personnes physiques qui la possèdent ou la contrôlent. Les réglementations anti-blanchiment exigent de les identifier : c’est le bénéficiaire effectif. L’exercice est simple pour une SARL familiale, beaucoup moins pour une chaîne de holdings à l’étranger.',
        sections=[
            ('La définition', """Le bénéficiaire effectif est la ou les **personnes physiques** qui, en dernier lieu, possèdent ou contrôlent le client, ou pour le compte desquelles une opération est réalisée. Une société n’est jamais un bénéficiaire effectif : il faut remonter jusqu’aux personnes.

La plupart des réglementations retiennent un **seuil de détention**, souvent plus de 25 % du capital ou des droits de vote (c’est le cas en France). Vérifiez le seuil exact applicable dans votre pays et votre secteur."""),
            ('Les trois façons d’être bénéficiaire effectif', """1. **Par la détention** : posséder directement ou indirectement plus que le seuil du capital ou des droits de vote.
2. **Par le contrôle** : exercer un contrôle par d’autres moyens (pacte d’actionnaires, droit de nommer les dirigeants).
3. **Par défaut** : si personne ne remplit les deux premiers critères, on retient le ou les dirigeants légaux (représentant légal)."""),
            ('Remonter une chaîne de détention', """> Exemple : la société cliente A est détenue à 60 % par la holding B, elle-même détenue à 50 % par M. X et 50 % par Mme Y. M. X détient indirectement 60 % × 50 % = 30 % de A : il est bénéficiaire effectif. Mme Y aussi (30 %).

Multipliez les pourcentages à chaque niveau, et additionnez les détentions d’une même personne par plusieurs chemins."""),
            ('Les justificatifs', """- statuts et extrait du registre du commerce ;
- registre des bénéficiaires effectifs lorsqu’il existe et est accessible ;
- organigramme de détention signé par le client ;
- pièces d’identité des bénéficiaires effectifs.

Ne vous contentez pas d’une déclaration : vérifiez la cohérence avec les documents. Contrôlez aussi les bénéficiaires effectifs contre les [listes de sanctions](/guides/gel-des-avoirs-listes-sanctions) et les [PPE](/guides/personne-politiquement-exposee-ppe)."""),
            ('Les signaux d’alerte', """- structure complexe sans raison économique apparente ;
- holdings dans des juridictions opaques ;
- prête-noms, actionnaires « nominee » ;
- refus ou retard du client à fournir l’information.

Ces situations relèvent de la vigilance renforcée de l’[approche par les risques](/guides/approche-par-les-risques-lcb-ft)."""),
        ],
        faq=[
            ('Qu’est-ce qu’un bénéficiaire effectif ?', 'La ou les personnes physiques qui possèdent ou contrôlent en dernier lieu un client, ou pour le compte desquelles une opération est effectuée.'),
            ('Quel seuil retenir pour le bénéficiaire effectif ?', 'Souvent plus de 25 % du capital ou des droits de vote, mais le seuil exact dépend de la réglementation de votre pays et de votre secteur.'),
            ('Que faire si personne ne dépasse le seuil ?', 'Rechercher un contrôle par d’autres moyens ; à défaut, retenir le ou les dirigeants légaux comme bénéficiaires effectifs.'),
        ],
        retenir='Remontez toujours jusqu’aux personnes physiques, multipliez les pourcentages à chaque niveau, vérifiez avec des documents et traitez les structures opaques en vigilance renforcée.',
        liens=['approche-par-les-risques-lcb-ft', 'personne-politiquement-exposee-ppe', 'gel-des-avoirs-listes-sanctions'],
        page_produit=('Bénéficiaires effectifs dans Egalyx', '/conformite-ohada-logiciel'),
    ),
    dict(
        slug='personne-politiquement-exposee-ppe',
        theme='conformite',
        titre='Personne politiquement exposée (PPE) : obligations',
        h1='Personnes politiquement exposées (PPE) : identifier et appliquer la vigilance renforcée',
        description='Qui est une personne politiquement exposée, membres de la famille et proches, mesures de vigilance renforcée, origine des fonds et validation hiérarchique.',
        intro='Les personnes qui exercent ou ont exercé des fonctions publiques importantes sont plus exposées au risque de corruption. Les réglementations anti-blanchiment demandent de les identifier parmi les clients et d’appliquer des mesures de vigilance renforcées, y compris à leur famille et à leurs proches associés.',
        sections=[
            ('Qui est une PPE ?', """Selon les recommandations du GAFI reprises par les réglementations nationales, sont notamment concernés :

- chefs d’État ou de gouvernement, ministres ;
- parlementaires ;
- membres des cours suprêmes et cours constitutionnelles ;
- dirigeants des banques centrales, membres des cours des comptes ;
- ambassadeurs, officiers généraux ;
- dirigeants d’entreprises publiques ;
- dirigeants de partis politiques et d’organisations internationales.

Les listes précises dépendent de chaque réglementation."""),
            ('Famille et proches associés', """Les mesures s’étendent aux **membres de la famille** (conjoint, enfants et leurs conjoints, parents) et aux **personnes étroitement associées** (associés d’affaires, bénéficiaires effectifs conjoints d’une société). Une PPE peut agir par l’intermédiaire de proches : ne limitez pas la recherche au titulaire du compte."""),
            ('Les mesures de vigilance renforcée', """| Mesure | En pratique |
| Validation hiérarchique | L’entrée en relation est approuvée par un membre de la direction |
| Origine du patrimoine et des fonds | Justificatifs : revenus, ventes, héritages |
| Surveillance renforcée | Seuils d’alerte plus bas, revue annuelle du dossier |
| Mise à jour | Vérification périodique du statut et des opérations |"""),
            ('Identifier les PPE', """- Question systématique dans le formulaire d’entrée en relation ;
- consultation de bases de données spécialisées ou de listes publiques ;
- criblage périodique de tout le portefeuille, car un client peut **devenir** PPE après une nomination ;
- attention aux bénéficiaires effectifs des sociétés clientes ([voir la méthode](/guides/beneficiaire-effectif-identification))."""),
            ('Après la fin des fonctions', """Le statut ne disparaît pas le jour du départ. Les réglementations prévoient généralement une période (souvent au moins douze mois) pendant laquelle la vigilance renforcée se poursuit, puis une appréciation selon le risque. Vérifiez la règle applicable chez vous et documentez la décision de sortie du statut."""),
        ],
        faq=[
            ('Qu’est-ce qu’une personne politiquement exposée ?', 'Une personne qui exerce ou a exercé une fonction publique importante, comme ministre, parlementaire, haut magistrat ou dirigeant d’entreprise publique, ainsi que, par extension, sa famille et ses proches associés.'),
            ('Quelles mesures appliquer à une PPE ?', 'Une vigilance renforcée : validation par la direction, vérification de l’origine du patrimoine et des fonds, surveillance accrue et mise à jour régulière.'),
            ('Un client peut-il devenir PPE en cours de relation ?', 'Oui, après une nomination ; d’où l’intérêt de cribler régulièrement tout le portefeuille.'),
        ],
        retenir='Identifiez les PPE, leurs proches et les PPE derrière les sociétés clientes ; appliquez validation par la direction, contrôle de l’origine des fonds et surveillance renforcée.',
        liens=['approche-par-les-risques-lcb-ft', 'beneficiaire-effectif-identification', 'declaration-de-soupcon-blanchiment'],
        page_produit=('Criblage et KYC dans Egalyx', '/conformite-ohada-logiciel'),
    ),
    dict(
        slug='declaration-de-soupcon-blanchiment',
        theme='conformite',
        titre='Déclaration de soupçon : quand et comment la faire',
        h1='La déclaration de soupçon : du signal d’alerte à la transmission à la cellule de renseignement',
        description='Quand faire une déclaration de soupçon, signaux d’alerte, circuit interne, interdiction d’informer le client, conservation et suites. CENTIF, Tracfin.',
        intro='Lorsqu’une opération paraît liée au blanchiment ou au financement du terrorisme, les professionnels assujettis doivent la déclarer à la cellule de renseignement financier de leur pays : la CENTIF dans les États de l’UEMOA, Tracfin en France. La déclaration de soupçon est au cœur du dispositif ; elle obéit à des règles précises.',
        sections=[
            ('Soupçon, pas certitude', """Il n’est pas nécessaire de prouver une infraction. La déclaration est due lorsqu’on **sait, soupçonne ou a de bonnes raisons de soupçonner** que les fonds proviennent d’une infraction ou financent le terrorisme. L’analyse et l’enquête relèvent de la cellule de renseignement, pas du déclarant."""),
            ('Des signaux d’alerte typiques', """- dépôts en espèces fractionnés juste sous les seuils ;
- opérations sans rapport avec le profil ou l’activité déclarée ;
- compte qui sert de transit : les fonds entrent et repartent aussitôt ;
- refus du client d’expliquer l’origine des fonds ;
- structures complexes sans justification ;
- virements vers ou depuis des pays à risque sans logique économique.

Ces situations peuvent être repérées par des [tests d’analyse de données](/guides/analyse-de-donnees-audit-tests)."""),
            ('Le circuit interne', """1. Le collaborateur qui a un doute alerte le **responsable conformité** (déclarant désigné), sans attendre.
2. Le responsable analyse le dossier, recueille les éléments.
3. Il décide de déclarer ou non, et **documente** sa décision dans les deux cas.
4. La déclaration est transmise par le canal prévu par la cellule de renseignement.
5. La relation fait l’objet d’une vigilance renforcée ; certaines réglementations imposent de s’abstenir d’exécuter l’opération ou de la reporter."""),
            ('L’interdiction de divulgation', """> Attention : il est interdit d’informer le client, ou un tiers, de l’existence d’une déclaration de soupçon ou de ses suites. C’est souvent puni pénalement.

Les échanges internes sont limités aux personnes qui ont besoin d’en connaître. Les dossiers de déclaration sont conservés à part, avec un accès restreint."""),
            ('Protection et conservation', """La déclaration de bonne foi protège le déclarant contre les poursuites pour violation du secret professionnel. Les documents sont conservés pendant la durée fixée par la réglementation (souvent cinq ans au moins après la fin de la relation ou l’opération). Le nombre de déclarations et les délais de traitement sont des indicateurs suivis par le régulateur et par l’audit."""),
        ],
        faq=[
            ('À qui adresser une déclaration de soupçon ?', 'À la cellule de renseignement financier du pays : la CENTIF dans les États de l’UEMOA, Tracfin en France.'),
            ('Peut-on prévenir le client d’une déclaration de soupçon ?', 'Non. L’interdiction de divulgation s’applique au client comme aux tiers, et sa violation est généralement sanctionnée pénalement.'),
            ('Faut-il des preuves pour déclarer ?', 'Non, un soupçon fondé suffit ; l’enquête relève de la cellule de renseignement.'),
        ],
        retenir='Un soupçon fondé suffit : alertez le responsable conformité sans délai, documentez la décision, ne prévenez jamais le client et conservez le dossier à part.',
        liens=['approche-par-les-risques-lcb-ft', 'gel-des-avoirs-listes-sanctions', 'controle-interne-microfinance-sfd'],
        page_produit=('Conformité LCB-FT dans Egalyx', '/conformite-ohada-logiciel'),
    ),
    dict(
        slug='gel-des-avoirs-listes-sanctions',
        theme='conformite',
        titre='Gel des avoirs et listes de sanctions : le criblage',
        h1='Gel des avoirs et listes de sanctions : organiser le criblage',
        description='Organiser le criblage des clients et des opérations contre les listes de sanctions : listes à utiliser, fréquence, homonymies, mesures de gel et traçabilité.',
        intro='Les mesures de gel des avoirs interdisent de mettre des fonds à la disposition de personnes ou d’entités désignées, notamment pour lutter contre le terrorisme. Contrairement au reste de la LCB-FT, il n’y a pas d’approche par les risques : l’obligation est absolue. Le criblage doit donc être fiable et tracé.',
        sections=[
            ('Quelles listes ?', """- les listes du **Conseil de sécurité des Nations unies** ;
- les listes nationales ou régionales applicables (par exemple listes de l’Union européenne et registre national des gels en France ; listes adoptées au niveau de l’UEMOA et des États membres) ;
- selon l’activité et les correspondants bancaires, d’autres listes comme celles de l’OFAC américain.

Déterminez par écrit, avec le responsable conformité, les listes que vous appliquez et pourquoi."""),
            ('Que cribler et quand', """| Objet | Moment |
| Nouveaux clients et bénéficiaires effectifs | À l’entrée en relation |
| Portefeuille existant | À chaque mise à jour des listes |
| Virements émis et reçus | Avant exécution |
| Fournisseurs et partenaires | À la création, puis périodiquement |

Le criblage du portefeuille à chaque mise à jour des listes est souvent oublié : une personne peut être désignée après son entrée en relation."""),
            ('Gérer les résultats', """La plupart des alertes sont des **homonymies**. Pour les lever, comparez les éléments d’identification : date et lieu de naissance, nationalité, numéro de pièce. Documentez chaque levée de doute (qui, quand, sur quelle base). En cas de correspondance confirmée :

1. gel immédiat des fonds et refus de l’opération ;
2. information de l’autorité compétente selon la procédure nationale ;
3. aucune information du client."""),
            ('Les contrôles à prévoir', """- tests réguliers de l’outil de criblage avec des noms connus des listes, y compris avec des variantes d’orthographe ;
- vérification que les listes sont mises à jour dans les délais ;
- revue d’un échantillon d’alertes levées par un second niveau ;
- couverture complète : tous les canaux de paiement passent-ils par le filtre ?

Ces tests s’inscrivent dans le [contrôle permanent](/guides/controle-permanent-periodique-banque) et l’audit LCB-FT."""),
        ],
        faq=[
            ('Le gel des avoirs suit-il une approche par les risques ?', 'Non : l’obligation de gel est absolue, quel que soit le profil du client ; le criblage doit être exhaustif.'),
            ('Comment traiter une homonymie ?', 'En comparant date et lieu de naissance, nationalité et pièces d’identité, puis en documentant la levée de doute.'),
            ('Faut-il recribler les clients existants ?', 'Oui, à chaque mise à jour des listes, car une personne peut être désignée après son entrée en relation.'),
        ],
        retenir='Le gel des avoirs ne tolère pas d’exception : criblez clients, bénéficiaires, paiements et tiers, recriblez à chaque mise à jour des listes et tracez chaque levée de doute.',
        liens=['beneficiaire-effectif-identification', 'declaration-de-soupcon-blanchiment', 'controle-permanent-periodique-banque'],
        page_produit=('Listes de sanctions dans Egalyx', '/conformite-ohada-logiciel'),
    ),
    dict(
        slug='cartographie-risques-corruption-sapin-2',
        theme='conformite',
        titre='Cartographie des risques de corruption : méthode',
        h1='Cartographie des risques de corruption : méthode et liens avec Sapin II',
        description='Construire une cartographie des risques de corruption : processus exposés, scénarios, cotation, mesures, et les huit piliers de la loi Sapin II en France.',
        intro='La cartographie des risques de corruption identifie les situations où l’organisation pourrait être exposée à la corruption ou au trafic d’influence. En France, la loi Sapin II l’impose aux grandes entreprises ; partout ailleurs, c’est la base de tout programme anticorruption crédible.',
        sections=[
            ('Le cadre français en bref', """La loi Sapin II (2016) impose aux sociétés d’au moins 500 salariés et dont le chiffre d’affaires dépasse 100 millions d’euros un programme en **huit mesures** : code de conduite, dispositif d’alerte interne, cartographie des risques, évaluation des tiers, contrôles comptables, formation, régime disciplinaire, dispositif de contrôle et d’évaluation interne. L’Agence française anticorruption (AFA) en contrôle la mise en œuvre et publie des recommandations. La cartographie est la mesure dont découlent toutes les autres."""),
            ('Repérer les processus exposés', """Partez des interactions à risque :

- relations avec des **agents publics** : marchés publics, autorisations, douanes, impôts, contrôles ;
- recours à des **intermédiaires** : agents commerciaux, consultants, transitaires ;
- **cadeaux, invitations, dons, mécénat, sponsoring** ;
- **recrutement** et rémunérations variables ;
- fusions, acquisitions et partenariats."""),
            ('Écrire des scénarios', """Pour chaque processus, décrivez des scénarios concrets plutôt que des intitulés génériques :

> Exemple : « Un transitaire rémunéré au forfait verse une partie de sa commission à un agent des douanes pour accélérer le dédouanement de nos équipements. »

Cotez chaque scénario en risque brut, identifiez les mesures en place, puis cotez le risque net, comme pour le [registre des risques](/guides/registre-des-risques-modele)."""),
            ('Les mesures qui en découlent', """| Risque cartographié | Mesures typiques |
| Intermédiaires | Évaluation des tiers, clauses anticorruption, contrôle des paiements |
| Cadeaux et invitations | Règles et seuils, registre, autorisation préalable |
| Marchés publics | Procédure d’appel d’offres, séparation des rôles, traçabilité |
| Comptabilité | Contrôles comptables sur les comptes sensibles (commissions, frais de mission) |

L’[évaluation des tiers](/guides/evaluation-risque-fournisseur-tiers) et le [dispositif d’alerte](/guides/dispositif-d-alerte-lanceur) sont les compléments directs de la cartographie."""),
            ('Faire vivre la cartographie', """Impliquez les opérationnels (entretiens, ateliers), faites valider par la direction, mettez à jour au moins chaque année et après tout changement important : nouveau pays, nouvelle activité, incident. Conservez les versions successives : un contrôle de l’autorité porte aussi sur la méthode."""),
        ],
        faq=[
            ('La cartographie des risques de corruption est-elle obligatoire ?', 'En France, oui pour les sociétés visées par la loi Sapin II (au moins 500 salariés et plus de 100 millions d’euros de chiffre d’affaires) ; ailleurs, c’est une bonne pratique et souvent une attente des partenaires.'),
            ('Quelles sont les huit mesures de Sapin II ?', 'Code de conduite, dispositif d’alerte, cartographie des risques, évaluation des tiers, contrôles comptables, formation, régime disciplinaire, dispositif de contrôle et d’évaluation interne.'),
            ('Comment formuler un risque de corruption ?', 'Sous forme de scénario concret décrivant qui, avec quel intermédiaire, pour obtenir quel avantage.'),
        ],
        retenir='Partez des processus en contact avec des agents publics et des intermédiaires, écrivez des scénarios concrets, cotez brut et net, et déduisez-en les mesures du programme.',
        liens=['evaluation-risque-fournisseur-tiers', 'dispositif-d-alerte-lanceur', 'conflit-d-interets-declaration'],
        page_produit=('Anticorruption dans Egalyx', '/conformite-ohada-logiciel'),
    ),
    dict(
        slug='dispositif-d-alerte-lanceur',
        theme='conformite',
        titre='Dispositif d’alerte interne : mise en place',
        h1='Mettre en place un dispositif d’alerte interne efficace',
        description='Mettre en place un dispositif d’alerte (lanceurs d’alerte) : canaux, confidentialité, traitement, délais, protection contre les représailles et indicateurs.',
        intro='Une grande partie des fraudes et manquements graves est découverte grâce à un signalement. Un dispositif d’alerte permet aux salariés, et souvent aux tiers, de signaler un problème en sécurité. En France, la loi impose un canal interne aux entreprises d’au moins 50 salariés ; partout, c’est un outil de détection majeur.',
        sections=[
            ('Ce que l’on peut signaler', """Selon le cadre retenu : fraude, corruption, violation de la loi ou des règles internes, harcèlement, atteinte grave à la santé, à la sécurité ou à l’environnement. Précisez le champ dans une procédure écrite et diffusée."""),
            ('Les canaux', """- plateforme en ligne accessible en permanence, permettant l’anonymat ;
- adresse dédiée ou référent identifié ;
- possibilité d’un échange avec le lanceur d’alerte, même anonyme, pour compléter les informations.

La multiplicité des canaux augmente l’usage, à condition qu’ils aboutissent tous au même circuit de traitement."""),
            ('Le traitement', """1. Accusé de réception rapide (en France, sept jours ouvrés au plus).
2. Analyse de recevabilité.
3. Enquête par des personnes compétentes et sans conflit d’intérêts.
4. Retour à l’auteur sur les mesures prises (en France, dans un délai raisonnable n’excédant pas trois mois).
5. Clôture documentée et, le cas échéant, mesures disciplinaires ou correctives.

Ces délais correspondent au cadre français (loi Sapin II modifiée en 2022) ; adaptez-les à votre réglementation."""),
            ('Confidentialité et protection', """> Attention : l’identité du lanceur d’alerte, des personnes visées et les informations recueillies sont strictement confidentielles. Toute représaille contre un lanceur d’alerte de bonne foi doit être interdite et sanctionnée.

Limitez l’accès aux dossiers, tracez les consultations, et séparez les dossiers d’alerte des dossiers RH ordinaires."""),
            ('Mesurer l’efficacité', """- nombre d’alertes reçues et taux d’alertes recevables ;
- délais d’accusé de réception et de traitement ;
- proportion d’alertes ayant donné lieu à une action ;
- enquête de perception auprès du personnel : les salariés connaissent-ils le dispositif et lui font-ils confiance ?

Un dispositif qui ne reçoit **aucune** alerte n’est pas forcément le signe d’une organisation sans problème. Le [triangle de la fraude](/guides/triangle-de-la-fraude-cressey) rappelle combien la culture compte."""),
        ],
        faq=[
            ('Quelles entreprises doivent avoir un dispositif d’alerte en France ?', 'Les entreprises d’au moins 50 salariés doivent mettre en place une procédure interne de recueil et de traitement des signalements.'),
            ('Un lanceur d’alerte peut-il rester anonyme ?', 'Oui, si le dispositif le permet ; une plateforme permettant d’échanger anonymement facilite alors le traitement.'),
            ('Quels délais de traitement respecter ?', 'En France, accusé de réception sous sept jours ouvrés et retour sur les mesures prises dans un délai n’excédant pas trois mois.'),
        ],
        retenir='Des canaux accessibles, un traitement rapide et documenté, une confidentialité stricte et une protection réelle contre les représailles : c’est ce qui fait qu’on signale.',
        liens=['triangle-de-la-fraude-cressey', 'cartographie-risques-corruption-sapin-2', 'conflit-d-interets-declaration'],
        page_produit=('Signalements dans Egalyx', '/gouvernance-entreprise-logiciel'),
    ),
    dict(
        slug='analyse-impact-protection-donnees-aipd',
        theme='conformite',
        titre='AIPD : analyse d’impact sur la protection des données',
        h1='Analyse d’impact relative à la protection des données (AIPD) : quand et comment',
        description='Quand une AIPD est obligatoire sous le RGPD, critères de risque élevé, étapes, contenu attendu et lien avec les autres lois sur les données personnelles.',
        intro='Certains traitements de données personnelles présentent un risque élevé pour les personnes : surveillance, profilage, données sensibles à grande échelle. Le RGPD impose pour eux une analyse d’impact relative à la protection des données (AIPD, ou DPIA en anglais) avant leur mise en œuvre.',
        sections=[
            ('Quand faut-il une AIPD ?', """L’article 35 du RGPD l’exige lorsqu’un traitement est susceptible d’engendrer un **risque élevé** pour les droits et libertés des personnes. Les lignes directrices européennes donnent des critères ; si un traitement en remplit **au moins deux**, une AIPD est en principe nécessaire :

- évaluation ou notation (profilage, scoring) ;
- décision automatisée avec effet important ;
- surveillance systématique ;
- données sensibles ou hautement personnelles ;
- traitement à grande échelle ;
- croisement de données ;
- personnes vulnérables (salariés, patients, mineurs) ;
- usage innovant de technologies ;
- traitement qui empêche d’exercer un droit ou de bénéficier d’un service.

Les autorités (comme la CNIL en France) publient aussi des listes de traitements pour lesquels l’AIPD est obligatoire."""),
            ('Le contenu de l’AIPD', """1. Description du traitement : finalités, données, personnes, destinataires, durées.
2. Nécessité et proportionnalité : base légale, minimisation, information des personnes, exercice des droits.
3. Évaluation des risques pour les personnes : accès illégitime, modification non désirée, disparition des données — avec vraisemblance et gravité.
4. Mesures prévues pour traiter ces risques.
5. Avis du délégué à la protection des données et, le cas échéant, des personnes concernées."""),
            ('Et si le risque reste élevé ?', """Si, malgré les mesures, le risque résiduel reste élevé, le responsable de traitement doit **consulter l’autorité de contrôle** avant de mettre en œuvre le traitement. La logique est la même que celle du [risque résiduel](/guides/risque-inherent-risque-residuel) en gestion des risques."""),
            ('Hors de l’Union européenne', """D’autres lois sur les données personnelles prévoient des formalités préalables auprès de l’autorité de protection (en Côte d’Ivoire, l’ARTCI) pour certains traitements. Même lorsque l’AIPD n’est pas imposée sous ce nom, la démarche est une bonne pratique pour les traitements sensibles : elle montre que les risques ont été pesés avant le lancement."""),
        ],
        faq=[
            ('Qu’est-ce qu’une AIPD ?', 'L’analyse d’impact relative à la protection des données : une évaluation, avant sa mise en œuvre, des risques qu’un traitement fait peser sur les personnes et des mesures pour les réduire.'),
            ('Quand une AIPD est-elle obligatoire ?', 'Quand un traitement est susceptible d’engendrer un risque élevé ; en pratique, lorsqu’il remplit au moins deux critères des lignes directrices européennes ou figure sur la liste de l’autorité.'),
            ('Que faire si le risque reste élevé après les mesures ?', 'Consulter l’autorité de contrôle avant de mettre en œuvre le traitement.'),
        ],
        retenir='Avant tout traitement à risque élevé — profilage, surveillance, données sensibles, grande échelle — décrivez-le, évaluez les risques pour les personnes et documentez les mesures.',
        liens=['risque-inherent-risque-residuel', 'veille-reglementaire-organiser', 'evaluation-risque-fournisseur-tiers'],
        page_produit=('Protection des données dans Egalyx', '/conformite-rgpd-logiciel'),
    ),
    dict(
        slug='conflit-d-interets-declaration',
        theme='conformite',
        titre='Conflit d’intérêts : déclaration et gestion',
        h1='Conflits d’intérêts : les identifier, les déclarer, les gérer',
        description='Définition du conflit d’intérêts, exemples, déclaration annuelle et ponctuelle, mesures de gestion (déport, contrôle renforcé) et contrôles associés.',
        intro='Un conflit d’intérêts n’est pas une faute en soi : c’est une situation où un intérêt personnel pourrait influencer une décision professionnelle. Ce qui pose problème, c’est le conflit caché ou mal géré. Un dispositif de déclaration simple permet de les rendre visibles et de les traiter.',
        sections=[
            ('Reconnaître un conflit d’intérêts', """Il y a conflit lorsqu’un intérêt personnel — financier, familial, amical, associatif, politique — peut influencer, ou **sembler** influencer, l’exercice impartial d’une fonction. Exemples :

- un acheteur dont le beau-frère dirige un fournisseur candidat ;
- un chargé de crédit qui instruit le dossier d’un associé ;
- un administrateur actionnaire d’un concurrent ;
- un auditeur qui audite le service qu’il dirigeait l’an dernier."""),
            ('La déclaration', """Deux moments :

1. **Déclaration annuelle** (et à l’embauche) : chacun déclare ses intérêts susceptibles d’interférer (mandats, participations, liens familiaux dans l’entreprise ou chez ses partenaires), ou atteste qu’il n’en a pas.
2. **Déclaration ponctuelle** : dès qu’une situation nouvelle survient, avant de participer à une décision.

Ciblez en priorité les fonctions exposées : achats, crédit, recrutement, direction, administrateurs."""),
            ('Gérer le conflit déclaré', """| Situation | Mesure de gestion |
| Lien avec un fournisseur candidat | Déport : la personne ne participe pas au choix |
| Intérêt financier modeste | Information de la hiérarchie et contrôle renforcé des décisions |
| Conflit permanent et important | Changement d’attributions ou renonciation à l’intérêt |

Chaque décision de gestion est écrite et conservée."""),
            ('Les contrôles associés', """- vérifier que toutes les personnes ciblées ont rempli leur déclaration ;
- croiser les déclarations avec le fichier fournisseurs et clients (noms, adresses, comptes bancaires) : l’[analyse de données](/guides/analyse-de-donnees-audit-tests) révèle des liens non déclarés ;
- vérifier les procès-verbaux de comités : les déports ont-ils été respectés ?

La gestion des conflits d’intérêts fait partie du programme [anticorruption](/guides/cartographie-risques-corruption-sapin-2)."""),
        ],
        faq=[
            ('Qu’est-ce qu’un conflit d’intérêts ?', 'Une situation où un intérêt personnel peut influencer, ou sembler influencer, une décision prise dans le cadre de ses fonctions.'),
            ('Un conflit d’intérêts est-il interdit ?', 'Non, ce qui pose problème est le conflit non déclaré ou mal géré ; une fois déclaré, il est traité par déport, contrôle renforcé ou changement d’attributions.'),
            ('Comment détecter les conflits non déclarés ?', 'En croisant les déclarations et les fichiers RH avec les fichiers fournisseurs et clients : noms, adresses, coordonnées bancaires.'),
        ],
        retenir='Faites déclarer chaque année et à chaque situation nouvelle, gérez par déport ou contrôle renforcé, et croisez les fichiers pour repérer ce qui n’a pas été déclaré.',
        liens=['cartographie-risques-corruption-sapin-2', 'dispositif-d-alerte-lanceur', 'analyse-de-donnees-audit-tests'],
        page_produit=('Déontologie dans Egalyx', '/gouvernance-entreprise-logiciel'),
    ),
    dict(
        slug='veille-reglementaire-organiser',
        theme='conformite',
        titre='Veille réglementaire : l’organiser efficacement',
        h1='Organiser une veille réglementaire efficace et traçable',
        description='Organiser la veille réglementaire : sources, périmètre, analyse d’impact, plan de mise en conformité, responsabilités et preuves pour les contrôles.',
        intro='Les textes changent sans cesse : nouvelles instructions du régulateur, lois de finances, règles sur les données, normes comptables. Une veille réglementaire organisée évite de découvrir une obligation lors d’un contrôle. Elle repose sur un circuit simple : capter, analyser, décider, mettre en œuvre, tracer.',
        sections=[
            ('Définir le périmètre', """Listez les domaines qui vous concernent : réglementation sectorielle (banque, assurance, microfinance), fiscalité, droit social, protection des données, LCB-FT, normes comptables, environnement. Pour chacun, désignez un **responsable de veille** dans la direction compétente."""),
            ('Les sources', """- journaux officiels et sites des régulateurs (banque centrale, autorité des marchés, autorité de protection des données) ;
- associations professionnelles ;
- lettres d’information des cabinets ;
- autorités régionales selon la zone (par exemple pour l’UEMOA, la BCEAO et la Commission bancaire ; pour l’espace OHADA, les actes uniformes).

Notez les sources suivies et la fréquence de consultation : c’est une preuve de diligence."""),
            ('Du texte à l’action', """1. **Qualifier** : le texte nous concerne-t-il ? Date d’entrée en vigueur ?
2. **Analyser l’impact** : quels processus, procédures, systèmes, contrats sont touchés ?
3. **Décider** : plan de mise en conformité avec responsables et échéances.
4. **Mettre en œuvre** et **vérifier** : la conformité est-elle effective à la date d’entrée en vigueur ?

| Texte | Impact | Action | Responsable | Échéance | Statut |
| Nouvelle instruction LCB-FT | Procédure KYC, formulaire | Mise à jour et formation | Conformité | 31/03 | En cours |"""),
            ('Rendre la veille traçable', """Tenez un **registre de veille** : texte, date, analyse, décision, actions, preuve de clôture. Le régulateur et l’audit interne demandent souvent de montrer comment un texte donné a été traité. Rattachez les nouvelles obligations à votre [registre des risques](/guides/registre-des-risques-modele) et à vos [fiches de contrôle](/guides/fiche-de-controle-modele)."""),
        ],
        faq=[
            ('Qui doit faire la veille réglementaire ?', 'Un responsable par domaine, dans la direction compétente, coordonné par la conformité ou le juridique.'),
            ('Comment prouver qu’une veille est faite ?', 'Avec un registre de veille qui trace pour chaque texte l’analyse, la décision, les actions et la preuve de mise en conformité.'),
            ('Que faire d’un nouveau texte applicable ?', 'Qualifier son applicabilité, analyser son impact sur les processus, décider d’un plan d’action daté, le mettre en œuvre et vérifier la conformité effective.'),
        ],
        retenir='Capter, analyser, décider, mettre en œuvre, tracer : un responsable par domaine et un registre de veille font la différence lors d’un contrôle.',
        liens=['registre-des-risques-modele', 'fiche-de-controle-modele', 'analyse-impact-protection-donnees-aipd'],
        page_produit=('Veille réglementaire dans Egalyx', '/conformite-ohada-logiciel'),
    ),
]
