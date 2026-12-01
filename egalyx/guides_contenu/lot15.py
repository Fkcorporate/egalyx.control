"""Guides — lot 15 : gestion des risques (2) et conformité (8)."""

_CONF = ('Logiciel de gestion de la conformité', '/guides/logiciel-gestion-conformite')
_KYC = ('Logiciel KYC et LCB-FT', '/guides/logiciel-kyc-lcb-ft')

ARTICLES = [
    dict(
        slug='culture-du-risque-diffuser',
        theme='gestion-des-risques',
        titre='Culture du risque : comment la diffuser dans l’organisation',
        h1='Diffuser une culture du risque : leviers concrets et mesure',
        description='Développer la culture du risque : exemplarité de la direction, communication, formation, droit à l’erreur, remontée des incidents, incitations et mesure par enquête.',
        intro='Les procédures et les contrôles ne suffisent pas si les collaborateurs ne signalent pas les problèmes, contournent les règles sous la pression ou pensent que « le risque, c’est l’affaire du risk manager ». La culture du risque est ce qui fait fonctionner le dispositif au quotidien.',
        sections=[
            ('Les signes d’une culture faible', """- les incidents ne sont découverts que par l’audit ;
- les mauvaises nouvelles remontent tard ou jamais ;
- les objectifs commerciaux priment systématiquement sur les règles ;
- les dérogations sont nombreuses et peu tracées ;
- la cartographie des risques est vue comme un exercice administratif."""),
            ('Les leviers', """| Levier | Action concrète |
| Exemplarité | La direction parle des risques en réunion, respecte elle-même les règles |
| Communication | Partage des incidents et des leçons tirées, sans désigner de coupable |
| Formation | Modules courts par métier, cas réels de l’entreprise |
| Remontée | Déclaration d’incident simple, [dispositif d’alerte](/guides/dispositif-d-alerte-lanceur) protégé |
| Incitations | Critères de gestion des risques dans l’évaluation annuelle des managers |
| Responsabilité | Un propriétaire nommé pour chaque risque majeur |"""),
            ('Le droit à l’erreur', """Une organisation qui sanctionne chaque erreur déclarée obtient des erreurs cachées. Distinguez clairement l’erreur de bonne foi, déclarée et corrigée, de la faute délibérée. La [base des incidents](/guides/base-incidents-pertes-operationnelles) se nourrit de cette confiance."""),
            ('Mesurer la culture', """Une enquête anonyme annuelle de quelques questions (« je peux signaler un problème sans crainte », « mon responsable parle des risques ») donne une tendance. Complétez par des indicateurs : nombre d’incidents déclarés (une hausse est souvent bon signe au début), délai de déclaration, taux de formation, dérogations."""),
        ],
        faq=[
            ('Qu’est-ce que la culture du risque ?', 'L’ensemble des comportements et attitudes face au risque : la façon dont chacun identifie, signale et gère les risques au quotidien.'),
            ('Comment mesurer la culture du risque ?', 'Par une enquête anonyme régulière et des indicateurs comme le nombre et le délai des déclarations d’incidents.'),
            ('Une hausse des incidents déclarés est-elle mauvaise ?', 'Pas nécessairement : au début, elle traduit souvent une meilleure transparence.'),
        ],
        retenir='La culture du risque se construit par l’exemple de la direction, le partage des incidents sans recherche de coupable, la formation et des incitations ; mesurez-la par enquête.',
        liens=['base-incidents-pertes-operationnelles', 'environnement-de-controle-tone-at-the-top', 'formation-conformite-e-learning-entreprise'],
        page_produit=('Logiciel de gestion des risques', '/guides/logiciel-gestion-des-risques'),
    ),
    dict(
        slug='gestion-de-crise-cellule-de-crise',
        theme='gestion-des-risques',
        titre='Gestion de crise : organiser une cellule de crise',
        h1='Gestion de crise : préparer et activer une cellule de crise',
        description='Organiser la gestion de crise : composition de la cellule, critères d’activation, rôles, main courante, communication, exercices et retour d’expérience.',
        intro='Une crise ne se gère pas en improvisant. Les organisations qui traversent le mieux un incendie, une cyberattaque ou un scandale sont celles qui ont décidé à froid qui fait quoi, où se réunir et comment communiquer.',
        sections=[
            ('Composition de la cellule', """| Rôle | Mission |
| Directeur de crise | Décide, arbitre, rend compte au conseil |
| Coordinateur | Anime la cellule, tient le tableau des actions |
| Main courante | Note chaque information et décision avec l’heure |
| Communication | Prépare les messages internes et externes |
| Experts | Informatique, juridique, RH, opérations selon la crise |

Chaque rôle a un suppléant ; les coordonnées sont tenues à jour et accessibles hors des systèmes habituels."""),
            ('Activer la cellule', """Définissez des **critères d’activation** (arrêt d’un site, indisponibilité d’un système critique au-delà de quelques heures, atteinte grave à une personne, mise en cause publique) et qui peut déclencher. Mieux vaut activer et désactiver rapidement qu’attendre trop longtemps."""),
            ('Pendant la crise', """1. Établir la situation : faits établis, inconnues, évolution possible.
2. Protéger les personnes, puis les actifs et les données.
3. Décider des actions prioritaires et des responsables.
4. Communiquer tôt, de façon factuelle, avec un porte-parole unique.
5. Faire un point de situation à intervalles réguliers.
6. Activer si besoin le [plan de continuité](/guides/plan-continuite-activite-bia)."""),
            ('Après la crise', """Le retour d’expérience, dans les semaines qui suivent, analyse ce qui a fonctionné et ce qui doit changer. Il alimente la [base des incidents](/guides/base-incidents-pertes-operationnelles) et le plan d’action. Un exercice annuel sur table garde la cellule opérationnelle."""),
        ],
        faq=[
            ('Qui fait partie d’une cellule de crise ?', 'Un directeur de crise, un coordinateur, une personne chargée de la main courante, un responsable communication et des experts selon la nature de la crise.'),
            ('Qu’est-ce qu’une main courante ?', 'Un journal chronologique de toutes les informations reçues et décisions prises pendant la crise.'),
            ('Quelle différence entre gestion de crise et PCA ?', 'La gestion de crise organise la décision et la communication ; le PCA organise la reprise des activités essentielles.'),
        ],
        retenir='Désignez à froid les rôles et suppléants, fixez des critères d’activation, tenez une main courante, communiquez tôt et faites un retour d’expérience après chaque crise.',
        liens=['plan-continuite-activite-bia', 'checklist-audit-plan-continuite', 'risque-reputation-gestion'],
        page_produit=('Logiciel de plan de continuité d’activité', '/guides/logiciel-plan-de-continuite-activite'),
    ),
    dict(
        slug='fonction-conformite-organiser',
        theme='conformite',
        titre='Organiser la fonction conformité',
        h1='Organiser la fonction conformité : missions, rattachement et outils',
        description='Mettre en place une fonction conformité : missions, rattachement, indépendance, effectifs, plan de conformité annuel, outils, reporting et relation avec l’audit interne.',
        intro='Imposée aux banques, assurances et établissements de paiement, la fonction conformité se développe dans tous les secteurs exposés à la corruption, aux sanctions ou à la protection des données. Sa mission : éviter que l’organisation ne soit sanctionnée ou mise en cause pour non-respect des règles.',
        sections=[
            ('Les missions', """- assurer la [veille réglementaire](/guides/veille-reglementaire-organiser) et diffuser les évolutions ;
- établir la [cartographie des risques de non-conformité](/guides/cartographie-des-risques-de-non-conformite) ;
- rédiger ou valider les politiques et procédures ;
- conseiller les métiers (nouveaux produits, opérations sensibles) ;
- réaliser des contrôles de deuxième niveau ;
- former et sensibiliser ;
- rendre compte à la direction et au conseil ;
- être l’interlocuteur des régulateurs."""),
            ('Rattachement et indépendance', """Le responsable de la conformité est rattaché à la direction générale, avec un accès direct au conseil ou au comité des risques. Il ne doit pas avoir de responsabilités commerciales ou opérationnelles susceptibles de créer un conflit. Il dispose d’un accès à toutes les informations nécessaires."""),
            ('Le plan de conformité annuel', """| Rubrique | Contenu |
| Priorités | Risques de non-conformité majeurs de l’année |
| Contrôles | Programme de contrôles permanents par thème |
| Formation | Populations cibles et modules |
| Projets | Nouvelles réglementations à mettre en œuvre |
| Reporting | Calendrier des rapports à la direction, au conseil, au régulateur |"""),
            ('Relation avec l’audit interne', """La conformité (deuxième ligne) contrôle au quotidien ; l’audit interne (troisième ligne) évalue périodiquement l’efficacité du dispositif, y compris la fonction conformité. Partagez les plans pour éviter les doublons, selon le modèle des [trois lignes](/guides/trois-lignes-de-maitrise-modele-iia)."""),
        ],
        faq=[
            ('À qui est rattaché le responsable de la conformité ?', 'En général à la direction générale, avec un accès direct au conseil d’administration ou au comité des risques.'),
            ('Quelle différence entre conformité et audit interne ?', 'La conformité surveille en continu le respect des règles (deuxième ligne) ; l’audit interne évalue périodiquement et en toute indépendance l’ensemble du dispositif (troisième ligne).'),
            ('Une PME a-t-elle besoin d’une fonction conformité ?', 'Pas nécessairement d’un service, mais d’un responsable désigné dès qu’elle est exposée à des risques réglementaires significatifs.'),
        ],
        retenir='Donnez à la conformité un rattachement à la direction générale avec accès au conseil, un plan annuel fondé sur la cartographie et une coordination claire avec l’audit interne.',
        liens=['cartographie-des-risques-de-non-conformite', 'veille-reglementaire-organiser', 'tableau-de-bord-conformite'],
        page_produit=_CONF,
    ),
    dict(
        slug='cartographie-des-risques-de-non-conformite',
        theme='conformite',
        titre='Cartographie des risques de non-conformité',
        h1='Construire la cartographie des risques de non-conformité',
        description='Construire une cartographie des risques de non-conformité : inventaire des obligations, domaines, cotation, contrôles, risque résiduel et plan de conformité.',
        intro='La cartographie des risques de non-conformité est le point de départ du plan de la fonction conformité. Elle répond à une question simple : parmi toutes les règles qui s’appliquent à nous, lesquelles risquons-nous de ne pas respecter, et avec quelles conséquences ?',
        sections=[
            ('Inventorier les domaines', """| Domaine | Exemples d’obligations |
| LCB-FT | Connaissance client, déclaration de soupçon, gel des avoirs |
| Anticorruption | Cadeaux, tiers, conflits d’intérêts |
| Protection des données | Registre des traitements, droits des personnes, sécurité |
| Protection de la clientèle | Information, réclamations, tarification |
| Droit du travail | Durée du travail, santé et sécurité |
| Fiscalité | Déclarations, retenues à la source |
| Réglementation sectorielle | Ratios prudentiels, agréments, reporting au régulateur |"""),
            ('Coter le risque', """Pour chaque obligation ou groupe d’obligations, évaluez la **probabilité** de manquement (complexité, volume d’opérations, historique d’écarts) et l’**impact** (sanction financière, retrait d’agrément, réputation, responsabilité pénale des dirigeants). Utilisez les mêmes [échelles](/guides/echelle-probabilite-impact-cotation) que la cartographie générale pour pouvoir consolider."""),
            ('Évaluer les contrôles', """Recensez les contrôles en place (procédures, outils de [criblage](/guides/outil-criblage-listes-sanctions), contrôles de deuxième niveau, formation) et leur efficacité observée. Le risque résiduel oriente les priorités : renforcement des contrôles, formation, projets."""),
            ('Faire vivre la cartographie', """Mettez-la à jour à chaque nouvelle réglementation significative, après chaque sanction ou inspection, et au moins une fois par an. Elle sert de base au plan de conformité et à l’[audit de conformité](/guides/audit-de-conformite-methode)."""),
        ],
        faq=[
            ('Qu’est-ce qu’un risque de non-conformité ?', 'Le risque de sanction, de perte financière ou d’atteinte à la réputation résultant du non-respect des lois, règlements, normes ou règles internes.'),
            ('Faut-il une cartographie séparée de la cartographie générale ?', 'Elle peut être détaillée séparément, mais avec les mêmes échelles, pour que les risques majeurs remontent dans la cartographie générale.'),
            ('À quelle fréquence la mettre à jour ?', 'Au moins une fois par an et à chaque évolution réglementaire ou incident significatif.'),
        ],
        retenir='Inventoriez les obligations par domaine, cotez-les avec les échelles de l’entreprise, évaluez les contrôles et faites de la cartographie le socle du plan de conformité.',
        liens=['fonction-conformite-organiser', 'audit-de-conformite-methode', 'cartographie-risques-corruption-sapin-2'],
        page_produit=_CONF,
    ),
    dict(
        slug='kyc-connaissance-client-procedure',
        theme='conformite',
        titre='KYC : la procédure de connaissance client pas à pas',
        h1='KYC (Know Your Customer) : la procédure de connaissance client',
        description='Mettre en place une procédure KYC : identification, vérification, bénéficiaire effectif, objet de la relation, profil de risque, mise à jour et conservation.',
        intro='Le KYC (« Know Your Customer », connaissance du client) est le socle de la lutte contre le blanchiment. Une banque, une assurance, un établissement de monnaie électronique ou toute autre entité assujettie doit savoir qui est son client, pour le compte de qui il agit et ce qu’il compte faire.',
        sections=[
            ('Les étapes', """1. **Identifier** le client : nom, date de naissance, adresse, ou dénomination, forme juridique, siège pour une personne morale.
2. **Vérifier** l’identité sur document probant (pièce d’identité, registre du commerce).
3. Identifier le [bénéficiaire effectif](/guides/beneficiaire-effectif-identification) des personnes morales.
4. Recueillir l’**objet et la nature** de la relation d’affaires, l’origine des fonds si nécessaire.
5. Vérifier les listes : [PPE](/guides/personne-politiquement-exposee-ppe) et [sanctions](/guides/gel-des-avoirs-listes-sanctions).
6. Attribuer un **profil de risque** (faible, moyen, élevé).
7. Appliquer les [mesures de vigilance](/guides/mesures-de-vigilance-simplifiee-renforcee) correspondantes."""),
            ('Mettre à jour', """| Profil de risque | Fréquence de revue indicative |
| Élevé | Annuelle |
| Moyen | Tous les 2 à 3 ans |
| Faible | Tous les 3 à 5 ans |

Une revue est aussi déclenchée par un événement : changement d’actionnaire, opération inhabituelle, alerte de la [surveillance des transactions](/guides/surveillance-des-transactions-scenarios)."""),
            ('Conserver', """Les documents d’identification et les pièces relatives aux opérations sont conservés pendant la durée fixée par la réglementation applicable (en général au moins cinq ans après la fin de la relation). Ils doivent pouvoir être produits rapidement à l’autorité de contrôle ou à la cellule de renseignement financier."""),
            ('Les contrôles à prévoir', """- dossier complet avant entrée en relation (blocage du compte sinon) ;
- revue par échantillon des dossiers ouverts par la conformité ;
- suivi des dossiers à mettre à jour en retard ;
- tests de l’[audit interne](/guides/audit-de-conformite-methode)."""),
        ],
        faq=[
            ('Que signifie KYC ?', 'Know Your Customer : l’ensemble des mesures pour identifier un client, vérifier son identité et comprendre sa relation d’affaires.'),
            ('Le KYC s’arrête-t-il à l’ouverture du compte ?', 'Non : il comprend une mise à jour périodique selon le profil de risque et une vigilance continue sur les opérations.'),
            ('Combien de temps conserver les documents KYC ?', 'Au moins la durée fixée par la réglementation applicable, en général cinq ans après la fin de la relation.'),
        ],
        retenir='Identifiez et vérifiez le client et son bénéficiaire effectif, comprenez l’objet de la relation, attribuez un profil de risque et mettez le dossier à jour selon ce profil.',
        liens=['beneficiaire-effectif-identification', 'mesures-de-vigilance-simplifiee-renforcee', 'modele-procedure-lcb-ft'],
        page_produit=_KYC,
    ),
    dict(
        slug='mesures-de-vigilance-simplifiee-renforcee',
        theme='conformite',
        titre='Vigilance simplifiée, standard et renforcée en LCB-FT',
        h1='Les niveaux de vigilance LCB-FT : simplifiée, standard, renforcée',
        description='Comprendre les niveaux de vigilance LCB-FT : critères, mesures applicables, cas de vigilance renforcée obligatoire (PPE, pays à risque), documentation et contrôles.',
        intro='L’approche par les risques impose d’adapter l’effort de vigilance au risque présenté par chaque client. Trois niveaux sont généralement prévus : simplifié, standard et renforcé. Le plus important est de documenter pourquoi un client relève de l’un ou de l’autre.',
        sections=[
            ('Les trois niveaux', """| Niveau | Quand | Mesures |
| Simplifiée | Risque faible avéré : administration publique, produit à faible plafond | Identification allégée, revue moins fréquente |
| Standard | Cas général | KYC complet, surveillance des opérations |
| Renforcée | Risque élevé | Informations complémentaires, origine des fonds, validation hiérarchique, surveillance accrue |

La vigilance simplifiée n’est jamais une absence de vigilance : en cas de soupçon, elle ne s’applique plus."""),
            ('Les cas de vigilance renforcée', """- [personnes politiquement exposées](/guides/personne-politiquement-exposee-ppe) ;
- clients ou opérations liés à des pays identifiés comme à haut risque par le GAFI ;
- relations à distance sans vérification physique, selon les textes ;
- montages complexes ou opérations inhabituelles sans justification économique apparente ;
- clients dont le profil de risque interne est élevé."""),
            ('Les mesures renforcées concrètes', """1. Obtenir des informations sur l’origine du patrimoine et des fonds.
2. Faire valider l’entrée en relation par un niveau hiérarchique supérieur.
3. Mettre à jour le dossier au moins chaque année.
4. Appliquer des seuils d’alerte plus bas dans la [surveillance des transactions](/guides/surveillance-des-transactions-scenarios)."""),
            ('Documenter le choix', """Le classement de chaque client et la justification du niveau de vigilance doivent figurer au dossier. Lors d’une inspection, le régulateur vérifie que la méthode de classement est cohérente avec la [classification des risques](/guides/approche-par-les-risques-lcb-ft) de l’établissement et effectivement appliquée."""),
        ],
        faq=[
            ('Quand appliquer la vigilance renforcée ?', 'Pour les PPE, les relations avec des pays à haut risque, les opérations complexes ou inhabituelles et les clients classés à risque élevé.'),
            ('La vigilance simplifiée dispense-t-elle du KYC ?', 'Non : elle allège certaines mesures mais l’identification reste obligatoire, et elle cesse en cas de soupçon.'),
            ('Qui valide une relation sous vigilance renforcée ?', 'Un niveau hiérarchique supérieur, souvent avec avis de la conformité.'),
        ],
        retenir='Adaptez la vigilance au risque, appliquez la vigilance renforcée aux PPE et pays à haut risque, et documentez systématiquement la justification du niveau retenu.',
        liens=['approche-par-les-risques-lcb-ft', 'personne-politiquement-exposee-ppe', 'kyc-connaissance-client-procedure'],
        page_produit=_KYC,
    ),
    dict(
        slug='surveillance-des-transactions-scenarios',
        theme='conformite',
        titre='Surveillance des transactions : scénarios et alertes LCB-FT',
        h1='Surveillance des transactions LCB-FT : concevoir des scénarios et traiter les alertes',
        description='Concevoir la surveillance des transactions LCB-FT : scénarios types, seuils, calibrage, traitement des alertes, faux positifs et déclaration de soupçon.',
        intro='Connaître son client à l’entrée ne suffit pas : il faut détecter les opérations incohérentes avec ce qu’on sait de lui. C’est le rôle de la surveillance des transactions, qui génère des alertes à analyser par la conformité.',
        sections=[
            ('Des scénarios types', """| Scénario | Ce qu’il détecte |
| Dépôts en espèces fractionnés juste sous le seuil | Structuration pour éviter une déclaration |
| Entrées et sorties rapides de montants proches | Compte de passage |
| Opérations avec des pays à haut risque | Exposition géographique |
| Volume sans rapport avec le profil déclaré | Incohérence économique |
| Nombreux émetteurs vers un même bénéficiaire | Collecte suspecte, mules |
| Réactivation soudaine d’un compte dormant | Utilisation détournée |"""),
            ('Calibrer les seuils', """Des seuils trop bas noient l’équipe sous les faux positifs ; trop hauts, ils laissent passer les opérations suspectes. Calibrez à partir des données historiques, distinguez les segments de clientèle (particuliers, entreprises, [monnaie électronique](/guides/controle-interne-monnaie-electronique)) et revoyez le calibrage au moins une fois par an, en le documentant."""),
            ('Traiter les alertes', """1. Analyser l’opération au regard du dossier KYC.
2. Demander si besoin des justificatifs au client.
3. Conclure : classement motivé ou suspicion.
4. En cas de soupçon, transmettre au responsable LCB-FT pour la [déclaration de soupçon](/guides/declaration-de-soupcon-blanchiment).
5. Tracer chaque étape et la décision finale.

Suivez le stock d’alertes et leur ancienneté : des alertes non traitées depuis des mois sont un constat fréquent des inspections."""),
            ('Tester le dispositif', """L’audit interne vérifie que tous les flux sont couverts, que les scénarios correspondent aux risques identifiés, que les alertes sont traitées dans les délais et que les classements sont motivés. L’[analyse de données](/guides/analyse-de-donnees-audit-tests) permet de rejouer certains scénarios sur l’historique."""),
        ],
        faq=[
            ('Qu’est-ce qu’un faux positif ?', 'Une alerte générée par un scénario qui, après analyse, ne correspond pas à une opération suspecte.'),
            ('Combien de temps pour traiter une alerte ?', 'Le délai doit être fixé par la procédure interne et suivi ; une alerte ancienne non traitée est un manquement fréquent.'),
            ('Qui décide de déclarer un soupçon ?', 'Le déclarant désigné auprès de la cellule de renseignement financier, généralement le responsable LCB-FT.'),
        ],
        retenir='Concevez des scénarios reliés à vos risques, calibrez les seuils sur vos données, traitez les alertes dans les délais avec une décision motivée et suivez le stock.',
        liens=['declaration-de-soupcon-blanchiment', 'kyc-connaissance-client-procedure', 'approche-par-les-risques-lcb-ft'],
        page_produit=_KYC,
    ),
    dict(
        slug='gafi-40-recommandations',
        theme='conformite',
        titre='Les 40 recommandations du GAFI expliquées',
        h1='Les 40 recommandations du GAFI : ce qu’il faut retenir',
        description='Comprendre les 40 recommandations du GAFI : organisation en sept groupes, approche par les risques, obligations des assujettis, évaluations mutuelles et listes de pays.',
        intro='Le Groupe d’action financière (GAFI) fixe les standards internationaux de lutte contre le blanchiment de capitaux, le financement du terrorisme et de la prolifération. Ses 40 recommandations inspirent les lois nationales et régionales, dont celles des pays de l’UEMOA et de l’Union européenne.',
        sections=[
            ('L’organisation des recommandations', """| Groupe | Thèmes principaux |
| Politiques et coordination | Approche par les risques, coopération nationale |
| Blanchiment et confiscation | Incrimination, saisie des avoirs |
| Financement du terrorisme et prolifération | Incrimination, sanctions financières ciblées |
| Mesures préventives | Vigilance clientèle, PPE, correspondance bancaire, virements, déclaration de soupçon |
| Transparence | Bénéficiaires effectifs des personnes morales et constructions juridiques |
| Autorités | Supervision, cellules de renseignement financier, enquêtes |
| Coopération internationale | Entraide judiciaire, extradition |"""),
            ('Ce qui concerne directement les entreprises assujetties', """- la [vigilance à l’égard de la clientèle](/guides/kyc-connaissance-client-procedure) ;
- le traitement des [PPE](/guides/personne-politiquement-exposee-ppe) ;
- la conservation des documents ;
- la [déclaration des opérations suspectes](/guides/declaration-de-soupcon-blanchiment) ;
- les contrôles internes et la formation ;
- l’identification des [bénéficiaires effectifs](/guides/beneficiaire-effectif-identification)."""),
            ('L’approche par les risques', """La première recommandation demande aux pays et aux assujettis d’identifier et d’évaluer leurs risques, puis d’adapter leurs mesures. C’est la base de la [classification des risques LCB-FT](/guides/approche-par-les-risques-lcb-ft) que chaque établissement doit tenir."""),
            ('Évaluations et listes', """Le GAFI et ses organismes régionaux (le GIABA pour l’Afrique de l’Ouest) évaluent les pays lors d’évaluations mutuelles. Les pays présentant des défaillances stratégiques peuvent être placés sous surveillance renforcée (« liste grise ») ou faire l’objet d’un appel à contre-mesures. Ces listes évoluent plusieurs fois par an : consultez la publication en vigueur sur le site du GAFI."""),
        ],
        faq=[
            ('Qu’est-ce que le GAFI ?', 'Un organisme intergouvernemental qui fixe les normes internationales de lutte contre le blanchiment et le financement du terrorisme.'),
            ('Les recommandations du GAFI sont-elles obligatoires ?', 'Elles ne s’appliquent pas directement aux entreprises, mais sont transposées dans les lois nationales et régionales qui, elles, s’imposent.'),
            ('Qu’est-ce que la liste grise du GAFI ?', 'La liste des juridictions sous surveillance renforcée en raison de défaillances stratégiques de leur dispositif.'),
        ],
        retenir='Les 40 recommandations du GAFI fondent les lois LCB-FT ; pour une entreprise assujettie, elles se traduisent par la vigilance clientèle, la déclaration de soupçon, la conservation et l’approche par les risques.',
        liens=['loi-uniforme-lcb-ft-uemoa', 'approche-par-les-risques-lcb-ft', 'kyc-connaissance-client-procedure'],
        page_produit=_KYC,
    ),
    dict(
        slug='loi-uniforme-lcb-ft-uemoa',
        theme='conformite',
        titre='LCB-FT dans l’UEMOA : la loi uniforme et ses obligations',
        h1='LCB-FT dans l’UEMOA : comprendre la loi uniforme et les obligations des assujettis',
        description='Le cadre LCB-FT dans l’UEMOA : loi uniforme transposée dans chaque État, assujettis, CENTIF, rôle de la BCEAO et de la Commission bancaire, obligations pratiques.',
        intro='Dans les huit États de l’UEMOA, la lutte contre le blanchiment de capitaux et le financement du terrorisme repose sur une loi uniforme adoptée au niveau communautaire et transposée par chaque État. Elle s’inspire directement des recommandations du GAFI.',
        sections=[
            ('Les acteurs', """| Acteur | Rôle |
| BCEAO | Réglementation et instructions d’application pour les établissements qu’elle supervise |
| Commission bancaire de l’UMOA | Supervision et sanctions des banques et établissements financiers |
| CENTIF de chaque État | Cellule de renseignement financier, reçoit les déclarations de soupçon |
| CIMA, CREPMF et autres autorités | Supervision des assurances et des marchés financiers selon leur domaine |
| GIABA | Organisme régional de type GAFI, conduit les évaluations mutuelles |"""),
            ('Qui est assujetti ?', """Les institutions financières (banques, établissements de monnaie électronique, SFD, assurances, intervenants des marchés), mais aussi de nombreuses entreprises et professions non financières : notaires, avocats dans certaines activités, agents immobiliers, commissaires aux comptes, casinos, négociants en métaux et pierres précieuses, selon la liste fixée par la loi de chaque État."""),
            ('Les obligations pratiques', """1. Évaluer et documenter ses risques ([classification des risques](/guides/approche-par-les-risques-lcb-ft)).
2. Identifier et vérifier les clients et [bénéficiaires effectifs](/guides/beneficiaire-effectif-identification).
3. Appliquer des [vigilances adaptées](/guides/mesures-de-vigilance-simplifiee-renforcee).
4. Surveiller les opérations et [déclarer les soupçons](/guides/declaration-de-soupcon-blanchiment) à la CENTIF.
5. Appliquer les mesures de [gel des avoirs](/guides/gel-des-avoirs-listes-sanctions).
6. Conserver les documents et former le personnel.
7. Désigner un responsable et mettre en place des contrôles internes."""),
            ('Rester à jour', """Les textes communautaires, les instructions de la BCEAO et les listes de pays à haut risque évoluent. Consultez les textes en vigueur dans votre pays (journal officiel, sites de la BCEAO et de la CENTIF) et intégrez-les à votre [veille réglementaire](/guides/veille-reglementaire-organiser). Ce guide présente les grands principes et ne remplace pas la lecture des textes applicables."""),
        ],
        faq=[
            ('Qu’est-ce que la CENTIF ?', 'La Cellule nationale de traitement des informations financières, cellule de renseignement financier de chaque État de l’UEMOA, qui reçoit les déclarations de soupçon.'),
            ('Les entreprises non financières sont-elles concernées ?', 'Oui, certaines professions et activités non financières sont assujetties selon la liste fixée par la loi de chaque État.'),
            ('Où trouver les textes applicables ?', 'Au journal officiel de chaque État et sur les sites de la BCEAO, de la Commission bancaire et de la CENTIF.'),
        ],
        retenir='La loi uniforme LCB-FT, transposée dans chaque État de l’UEMOA, impose aux assujettis une approche par les risques, la vigilance clientèle, la déclaration à la CENTIF et des contrôles internes.',
        liens=['gafi-40-recommandations', 'declaration-de-soupcon-blanchiment', 'modele-procedure-lcb-ft'],
        page_produit=_KYC,
    ),
    dict(
        slug='rgpd-registre-des-traitements',
        theme='conformite',
        titre='Registre des traitements RGPD : contenu et méthode',
        h1='Le registre des activités de traitement (RGPD) : quoi y mettre et comment le tenir',
        description='Tenir le registre des activités de traitement exigé par l’article 30 du RGPD : contenu obligatoire, méthode de recensement, exemples, mise à jour et contrôles.',
        intro='Le registre des activités de traitement est la pièce maîtresse de la conformité au RGPD. Il recense les traitements de données personnelles de l’organisation et permet de démontrer qu’elle sait ce qu’elle fait des données qu’elle détient.',
        sections=[
            ('Le contenu obligatoire', """Pour chaque traitement, le registre du responsable de traitement indique notamment :

- le nom et les coordonnées du responsable et, le cas échéant, du délégué à la protection des données ;
- les **finalités** du traitement ;
- les catégories de personnes concernées et de données ;
- les catégories de destinataires ;
- les transferts hors de l’Union européenne et les garanties ;
- les **délais d’effacement** prévus ;
- une description générale des mesures de sécurité."""),
            ('Recenser les traitements', """| Service | Traitements fréquents |
| Ressources humaines | Paie, recrutement, gestion des carrières, badges |
| Commercial | Fichier clients, prospection, programme de fidélité |
| Achats | Fichier fournisseurs |
| Informatique | Journaux de connexion, messagerie |
| Sécurité | Vidéoprotection, contrôle d’accès |
| Conformité | [Dispositif d’alerte](/guides/dispositif-d-alerte-lanceur), KYC |

Procédez par entretiens avec chaque service à l’aide d’une fiche type ; un traitement correspond à une finalité, pas à un logiciel."""),
            ('Le tenir à jour', """Tout nouveau projet impliquant des données personnelles doit être signalé au délégué à la protection des données avant sa mise en œuvre. Les traitements à risque élevé nécessitent une [analyse d’impact](/guides/analyse-impact-protection-donnees-aipd). Une revue annuelle avec chaque service permet de supprimer les traitements abandonnés et d’ajouter les nouveaux."""),
            ('Hors de l’Union européenne', """Le RGPD s’applique aussi à des organisations établies hors de l’Union lorsqu’elles ciblent des personnes situées dans l’Union. Dans les pays africains, les lois nationales prévoient des obligations proches, comme en Côte d’Ivoire avec l’[ARTCI](/guides/protection-donnees-personnelles-cote-d-ivoire-artci)."""),
        ],
        faq=[
            ('Le registre des traitements est-il obligatoire ?', 'Oui en principe ; une exemption limitée existe pour les structures de moins de 250 salariés, mais elle ne joue pas pour les traitements réguliers ou sensibles, ce qui la rend rare en pratique.'),
            ('Qui tient le registre ?', 'Le responsable de traitement, en pratique souvent le délégué à la protection des données ; les sous-traitants tiennent leur propre registre.'),
            ('Faut-il un tableur ou un logiciel ?', 'Le format est libre ; l’essentiel est qu’il soit complet, à jour et puisse être produit sur demande de l’autorité.'),
        ],
        retenir='Recensez les traitements par finalité avec chaque service, renseignez les rubriques de l’article 30, signalez chaque nouveau projet et revoyez le registre chaque année.',
        liens=['analyse-impact-protection-donnees-aipd', 'protection-donnees-personnelles-cote-d-ivoire-artci', 'fonction-conformite-organiser'],
        page_produit=_CONF,
    ),
]
