"""Guides — lot 28 : logiciels GRC par pays et zone (10 articles).

Profils réglementaires intégrés à Egalyx : « Côte d’Ivoire / UEMOA (OHADA) » et « France / Union européenne ».
Pour les autres pays : devise, heure et paramètres réglables, références à saisir dans la veille.
Rester prudent : renvoyer aux textes en vigueur, ne pas citer de date ou de numéro incertain.
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')

ARTICLES = [
    dict(
        slug='logiciel-grc-cote-d-ivoire',
        theme='logiciels',
        titre='Logiciel GRC en Côte d’Ivoire',
        h1='Logiciel GRC en Côte d’Ivoire : risques, contrôle interne, audit et conformité',
        description='Choisir un logiciel GRC en Côte d’Ivoire : cadre BCEAO et UEMOA, SYSCOHADA, CENTIF, ARTCI, paiement Mobile Money, accompagnement local, cloud ou sur site.',
        intro='Banques, microfinances, assurances, sociétés d’État, industriels et groupes ivoiriens structurent de plus en plus leur gestion des risques, leur contrôle interne et leur audit. Un logiciel GRC utilisé en Côte d’Ivoire doit parler le même langage que leurs régulateurs, leurs comptables et leurs équipes.',
        sections=[
            ('Le cadre à prendre en compte', """| Domaine | Référence |
| Banque et microfinance | BCEAO, Commission bancaire de l’UMOA |
| Assurance | CIMA |
| Comptabilité | SYSCOHADA révisé |
| LCB-FT | Loi uniforme, CENTIF de Côte d’Ivoire |
| Données personnelles | Loi n° 2013-450, ARTCI |
| Monnaie | Franc CFA (XOF) |"""),
            ('Ce que fait Egalyx', """Egalyx propose un **profil réglementaire « Côte d’Ivoire / UEMOA (OHADA) »** : FCFA, SYSCOHADA révisé, CENTIF et loi uniforme LBC/FT, BCEAO, ARTCI dans les références ; jours fériés et comptes sensibles du pays dans l’analyse de données. L’outil couvre cartographie des risques, contrôle interne de niveau 2, audit interne, conformité (veille, tiers LCB-FT, criblage, alerte), continuité et pilotage. L’abonnement se paie par **Mobile Money** ou carte selon les moyens activés."""),
            ('Accompagnement local', """Egalyx est représenté à Abidjan, ce qui facilite démonstrations, formation et suivi. L’outil est en français, avec un centre d’aide et un assistant intégrés. Une **installation sur site** est possible pour les organisations qui doivent garder leurs données dans leur infrastructure."""),
            ('Aller plus loin', """Voir [LCB-FT dans l’UEMOA](/guides/loi-uniforme-lcb-ft-uemoa), [protection des données en Côte d’Ivoire](/guides/protection-donnees-personnelles-cote-d-ivoire-artci) et [grand livre SYSCOHADA](/guides/analyse-grand-livre-syscohada-audit)."""),
        ],
        faq=[
            ('Le logiciel est-il adapté au SYSCOHADA ?', 'Oui, le profil Côte d’Ivoire / UEMOA utilise le SYSCOHADA révisé et accepte l’export du grand livre.'),
            ('Peut-on payer en FCFA par Mobile Money ?', 'Oui, selon les moyens de paiement activés.'),
            ('Les données peuvent-elles rester en Côte d’Ivoire ?', 'Une installation sur site permet d’héberger l’outil sur votre propre infrastructure.'),
        ],
        retenir='En Côte d’Ivoire, choisissez un outil qui intègre le cadre UEMOA (BCEAO, SYSCOHADA, CENTIF, ARTCI), accepte le Mobile Money et offre un accompagnement local.',
        liens=['loi-uniforme-lcb-ft-uemoa', 'protection-donnees-personnelles-cote-d-ivoire-artci', 'logiciel-grc-uemoa-afrique-de-l-ouest'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-senegal',
        theme='logiciels',
        titre='Logiciel GRC au Sénégal',
        h1='Logiciel GRC au Sénégal : gestion des risques, audit et conformité',
        description='Logiciel GRC au Sénégal : cadre BCEAO et UEMOA, SYSCOHADA, CENTIF, protection des données personnelles, Mobile Money, cloud ou sur site.',
        intro='Au Sénégal, les établissements financiers, assurances, sociétés publiques et grandes entreprises doivent répondre aux exigences de l’UEMOA et de leurs régulateurs sectoriels. Le Sénégal partageant le cadre communautaire de la Côte d’Ivoire, un outil conçu pour l’UEMOA s’y applique directement.',
        sections=[
            ('Le cadre à prendre en compte', """| Domaine | Référence |
| Banque et microfinance | BCEAO, Commission bancaire de l’UMOA |
| Assurance | CIMA |
| Comptabilité | SYSCOHADA révisé |
| LCB-FT | Loi uniforme transposée, CENTIF du Sénégal |
| Données personnelles | Loi nationale et autorité de protection des données (CDP) |
| Monnaie | Franc CFA (XOF) |"""),
            ('Ce que fait Egalyx', """Le **profil UEMOA** (FCFA, SYSCOHADA, loi uniforme LBC/FT, BCEAO) s’applique aux organisations sénégalaises ; les jours fériés et références nationales se règlent, et la veille réglementaire permet d’enregistrer les textes sénégalais. Toutes les fonctions sont disponibles : cartographie, contrôle interne, audit, conformité, continuité. Paiement par Mobile Money ou carte selon les moyens activés."""),
            ('Points d’attention', """Vérifiez que les références propres au Sénégal (autorité de protection des données, textes sectoriels) sont saisies dans la veille, et que les jours fériés nationaux sont bien paramétrés pour l’analyse de données."""),
            ('Aller plus loin', """Voir [logiciel GRC pour l’UEMOA](/guides/logiciel-grc-uemoa-afrique-de-l-ouest) et [LCB-FT dans l’UEMOA](/guides/loi-uniforme-lcb-ft-uemoa)."""),
        ],
        faq=[
            ('Le profil UEMOA convient-il au Sénégal ?', 'Oui pour le cadre communautaire ; les références nationales se complètent dans la veille et les paramètres.'),
            ('Le logiciel est-il en français ?', 'Oui, interface, centre d’aide et assistant.'),
            ('Peut-on l’essayer à distance ?', 'Oui, la démonstration et le déploiement peuvent se faire à distance.'),
        ],
        retenir='Au Sénégal, un outil conçu pour l’UEMOA couvre le cadre communautaire ; complétez les références nationales dans la veille et les paramètres.',
        liens=['logiciel-grc-uemoa-afrique-de-l-ouest', 'loi-uniforme-lcb-ft-uemoa', 'logiciel-grc-afrique-francophone'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-cameroun',
        theme='logiciels',
        titre='Logiciel GRC au Cameroun',
        h1='Logiciel GRC au Cameroun et en zone CEMAC',
        description='Logiciel GRC au Cameroun : cadre CEMAC (BEAC, COBAC), SYSCOHADA, ANIF, devise XAF, ce qui est intégré et ce qui se paramètre.',
        intro='Au Cameroun, banques, microfinances, assurances et grandes entreprises relèvent du cadre de la CEMAC et de l’OHADA. Le logiciel GRC doit s’adapter à ce cadre, distinct de celui de l’UEMOA sur le plan bancaire.',
        sections=[
            ('Le cadre à prendre en compte', """| Domaine | Référence |
| Banque et microfinance | BEAC, COBAC |
| Assurance | CIMA |
| Comptabilité | SYSCOHADA révisé |
| LCB-FT | Règlement CEMAC, ANIF |
| Monnaie | Franc CFA (XAF) |"""),
            ('Ce que fait Egalyx', """Egalyx intègre deux profils réglementaires : **UEMOA** et **France / UE**. Pour une organisation camerounaise, le référentiel comptable **SYSCOHADA** est commun avec l’UEMOA ; la **devise** et l’**heure** se règlent pour l’organisation, et les références **CEMAC** (BEAC, COBAC, ANIF) s’enregistrent dans la **veille réglementaire**. Les fonctions de gestion des risques, contrôle interne, audit et conformité s’utilisent de la même manière."""),
            ('À vérifier lors de la démonstration', """- seuils de l’analyse de données exprimés dans votre devise ;
- jours fériés camerounais ;
- références de vos régulateurs dans la veille ;
- moyens de paiement disponibles pour l’abonnement."""),
            ('Aller plus loin', """Voir [logiciel GRC pour la CEMAC](/guides/logiciel-grc-cemac-afrique-centrale) et [logiciel GRC pour l’Afrique francophone](/guides/logiciel-grc-afrique-francophone)."""),
        ],
        faq=[
            ('Le logiciel a-t-il un profil CEMAC ?', 'Les profils intégrés sont UEMOA et France / UE ; pour la CEMAC, devise, heure et références se paramètrent.'),
            ('Le SYSCOHADA est-il pris en charge ?', 'Oui, c’est le même référentiel comptable que dans l’UEMOA.'),
            ('Peut-on suivre les textes de la COBAC ?', 'Oui, dans la veille réglementaire.'),
        ],
        retenir='Au Cameroun, le SYSCOHADA est commun à l’UEMOA ; devise, jours fériés et références CEMAC se paramètrent et se suivent dans la veille.',
        liens=['logiciel-grc-cemac-afrique-centrale', 'logiciel-grc-afrique-francophone', 'analyse-grand-livre-syscohada-audit'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-uemoa-afrique-de-l-ouest',
        theme='logiciels',
        titre='Logiciel GRC pour l’UEMOA et l’Afrique de l’Ouest',
        h1='Logiciel GRC pour les huit pays de l’UEMOA',
        description='Logiciel GRC pour l’UEMOA : cadre BCEAO, Commission bancaire, SYSCOHADA, loi uniforme LBC/FT, CENTIF, Mobile Money, déploiement multi-pays.',
        intro='Les huit États de l’UEMOA — Bénin, Burkina Faso, Côte d’Ivoire, Guinée-Bissau, Mali, Niger, Sénégal, Togo — partagent une banque centrale, une monnaie, un régulateur bancaire et un cadre LCB-FT communautaire. Un logiciel GRC qui intègre ce cadre peut être déployé d’un pays à l’autre.',
        sections=[
            ('Le cadre commun', """| Domaine | Référence commune |
| Banque centrale | BCEAO |
| Supervision bancaire | Commission bancaire de l’UMOA |
| Comptabilité | SYSCOHADA révisé (OHADA) |
| LCB-FT | Loi uniforme, CENTIF de chaque État |
| Monnaie | Franc CFA (XOF) |"""),
            ('Ce que fait Egalyx', """Le **profil « Côte d’Ivoire / UEMOA (OHADA) »** applique ce cadre : FCFA, SYSCOHADA révisé, loi uniforme LBC/FT, BCEAO ; les jours fériés et références nationales s’ajustent. Pour un **groupe présent dans plusieurs pays**, la structure décrit pays, pôles et filiales, et le tableau de bord stratégique consolide les risques avec des filtres par pays."""),
            ('Les usages typiques', """- banques et SFD : contrôle de niveau 2, LCB-FT, audit ;
- groupes régionaux : cartographie consolidée par pays ;
- assurances : cadre CIMA ;
- entreprises publiques : audit et recommandations des corps de contrôle."""),
            ('Aller plus loin', """Voir [LCB-FT dans l’UEMOA](/guides/loi-uniforme-lcb-ft-uemoa), [logiciel GRC banque et microfinance](/guides/logiciel-grc-banque-microfinance) et [Côte d’Ivoire](/guides/logiciel-grc-cote-d-ivoire)."""),
        ],
        faq=[
            ('Le même logiciel peut-il servir dans plusieurs pays de l’UEMOA ?', 'Oui, le cadre communautaire est commun et la structure gère plusieurs pays.'),
            ('Les CENTIF nationales sont-elles prises en compte ?', 'La loi uniforme et la CENTIF figurent dans les références ; chaque pays a sa CENTIF.'),
            ('Peut-on payer en FCFA ?', 'Oui, par Mobile Money ou carte selon les moyens activés.'),
        ],
        retenir='Dans l’UEMOA, un outil qui intègre BCEAO, SYSCOHADA et loi uniforme se déploie d’un pays à l’autre et consolide les risques d’un groupe régional.',
        liens=['loi-uniforme-lcb-ft-uemoa', 'logiciel-grc-cote-d-ivoire', 'logiciel-grc-banque-microfinance'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-cemac-afrique-centrale',
        theme='logiciels',
        titre='Logiciel GRC pour la CEMAC et l’Afrique centrale',
        h1='Logiciel GRC en Afrique centrale (CEMAC)',
        description='Logiciel GRC pour les pays de la CEMAC : BEAC, COBAC, GABAC, SYSCOHADA, devise XAF ; ce qu’un outil doit permettre de paramétrer.',
        intro='Les six États de la CEMAC — Cameroun, Centrafrique, Congo, Gabon, Guinée équatoriale, Tchad — partagent une banque centrale (BEAC), un superviseur bancaire (COBAC) et un organisme régional de lutte contre le blanchiment (GABAC). Leurs entreprises appliquent aussi le SYSCOHADA.',
        sections=[
            ('Le cadre commun', """| Domaine | Référence |
| Banque centrale | BEAC |
| Supervision bancaire | COBAC |
| LCB-FT régional | GABAC, cellules nationales |
| Comptabilité | SYSCOHADA révisé |
| Assurance | CIMA |
| Monnaie | Franc CFA (XAF) |"""),
            ('Ce que fait Egalyx', """Les profils intégrés sont **UEMOA** et **France / UE**. Pour la CEMAC : référentiel comptable **SYSCOHADA** commun, **devise** et **heure** réglables pour l’organisation, références **BEAC, COBAC, GABAC** et textes nationaux à enregistrer dans la **veille réglementaire**. Les modules de risques, contrôle interne, audit, conformité et continuité s’utilisent sans différence."""),
            ('Ce qu’il faut paramétrer', """- devise de l’organisation ;
- jours fériés nationaux et comptes sensibles pour l’analyse de données ;
- organismes régulateurs dans le référentiel de la veille ;
- seuils adaptés à la taille de l’organisation."""),
            ('Aller plus loin', """Voir [Cameroun](/guides/logiciel-grc-cameroun) et [Afrique francophone](/guides/logiciel-grc-afrique-francophone)."""),
        ],
        faq=[
            ('Existe-t-il un profil CEMAC intégré ?', 'Non à ce jour : les profils intégrés sont UEMOA et France / UE ; la CEMAC se paramètre.'),
            ('Le SYSCOHADA est-il le même qu’en UEMOA ?', 'Oui, c’est le référentiel comptable de l’OHADA, commun aux deux zones.'),
            ('Peut-on enregistrer la COBAC comme régulateur ?', 'Oui, dans les organismes régulateurs de la veille.'),
        ],
        retenir='En CEMAC, le SYSCOHADA est commun ; devise, jours fériés et références BEAC, COBAC et GABAC se paramètrent et se suivent dans la veille.',
        liens=['logiciel-grc-cameroun', 'logiciel-grc-afrique-francophone', 'gafi-40-recommandations'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-maroc',
        theme='logiciels',
        titre='Logiciel GRC au Maroc',
        h1='Logiciel GRC au Maroc : gestion des risques, contrôle interne et audit',
        description='Logiciel GRC pour les organisations marocaines : cadre Bank Al-Maghrib, ACAPS, AMMC, protection des données (CNDP), dirham, ce qui se paramètre.',
        intro='Le Maroc dispose d’un secteur financier et d’entreprises structurés, avec des régulateurs actifs : Bank Al-Maghrib pour les banques, l’ACAPS pour les assurances, l’AMMC pour les marchés. La gestion des risques, le contrôle interne et l’audit y sont attendus par les régulateurs comme par les conseils d’administration.',
        sections=[
            ('Le cadre à prendre en compte', """| Domaine | Référence |
| Banque | Bank Al-Maghrib |
| Assurance | ACAPS |
| Marchés de capitaux | AMMC |
| Données personnelles | CNDP |
| Monnaie | Dirham (MAD) |"""),
            ('Ce que fait Egalyx', """Egalyx est utilisable au Maroc en français, avec toutes ses fonctions : cartographie, contrôle interne de niveau 2, audit interne, conformité, continuité, pilotage. Les profils réglementaires intégrés étant **UEMOA** et **France / UE**, la **devise**, l’**heure** et les **références marocaines** (régulateurs, textes) se paramètrent et s’enregistrent dans la **veille réglementaire**. L’analyse de données accepte des exports Excel et CSV de tout logiciel comptable."""),
            ('À vérifier en démonstration', """- seuils et devise de l’analyse de données ;
- référentiel comptable de vos exports ;
- régulateurs et textes dans la veille ;
- hébergement souhaité (cloud ou sur site)."""),
            ('Aller plus loin', """Voir [logiciel GRC pour l’Afrique francophone](/guides/logiciel-grc-afrique-francophone) et [grille de comparaison](/guides/logiciel-grc-comparatif-criteres)."""),
        ],
        faq=[
            ('Le logiciel est-il disponible en français au Maroc ?', 'Oui, interface, centre d’aide et assistant sont en français.'),
            ('Existe-t-il un profil marocain intégré ?', 'Non : devise, heure et références se paramètrent ; les profils intégrés sont UEMOA et France / UE.'),
            ('Peut-on héberger les données au Maroc ?', 'Une installation sur site permet d’héberger l’outil sur votre infrastructure.'),
        ],
        retenir='Au Maroc, toutes les fonctions GRC s’utilisent en français ; devise, jours fériés et références des régulateurs marocains se paramètrent et se suivent dans la veille.',
        liens=['logiciel-grc-afrique-francophone', 'logiciel-grc-comparatif-criteres', 'logiciel-grc-tunisie'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-tunisie',
        theme='logiciels',
        titre='Logiciel GRC en Tunisie',
        h1='Logiciel GRC en Tunisie : risques, contrôle interne, audit et conformité',
        description='Logiciel GRC pour les organisations tunisiennes : cadre BCT, CMF, CGA, CTAF, protection des données (INPDP), dinar, ce qui se paramètre.',
        intro='En Tunisie, banques, assurances, établissements financiers et entreprises publiques renforcent leur gestion des risques et leur contrôle interne sous l’impulsion de leurs régulateurs. Les appels d’offres pour des solutions GRC se multiplient.',
        sections=[
            ('Le cadre à prendre en compte', """| Domaine | Référence |
| Banque | Banque centrale de Tunisie (BCT) |
| Marchés financiers | Conseil du marché financier (CMF) |
| Assurance | Comité général des assurances (CGA) |
| LCB-FT | CTAF |
| Données personnelles | INPDP |
| Monnaie | Dinar (TND) |"""),
            ('Ce que fait Egalyx', """Egalyx s’utilise en français avec toutes ses fonctions. Les profils intégrés étant **UEMOA** et **France / UE**, la **devise**, l’**heure** et les **références tunisiennes** se paramètrent et s’enregistrent dans la **veille**. Egalyx répond aux appels d’offres GRC en Tunisie, en SaaS ou en installation sur site, avec démonstration sur les scénarios du cahier des charges."""),
            ('Répondre à un cahier des charges', """Les cahiers des charges tunisiens demandent souvent : cartographie des risques, contrôle permanent, audit interne, conformité, tableaux de bord, sécurité, hébergement et formation. Voir [appel d’offres GRC](/guides/appel-d-offres-logiciel-grc) et [cahier des charges](/guides/modele-cahier-des-charges-logiciel-grc)."""),
            ('Aller plus loin', """Voir [Afrique francophone](/guides/logiciel-grc-afrique-francophone) et [sécurité et hébergement](/guides/logiciel-grc-hebergement-securite-donnees)."""),
        ],
        faq=[
            ('Egalyx répond-il aux appels d’offres en Tunisie ?', 'Oui, en SaaS ou sur site, avec démonstration sur les scénarios demandés.'),
            ('Existe-t-il un profil tunisien intégré ?', 'Non : devise, heure et références se paramètrent.'),
            ('Peut-on installer le logiciel sur nos serveurs ?', 'Oui, une installation sur site est proposée.'),
        ],
        retenir='En Tunisie, toutes les fonctions GRC s’utilisent en français ; devise et références se paramètrent, et l’installation sur site répond aux exigences d’hébergement.',
        liens=['appel-d-offres-logiciel-grc', 'logiciel-grc-afrique-francophone', 'logiciel-grc-hebergement-securite-donnees'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-france',
        theme='logiciels',
        titre='Logiciel GRC en France',
        h1='Logiciel GRC français : gestion des risques, contrôle interne, audit et conformité',
        description='Logiciel GRC pour les organisations françaises : profil France / UE, plan comptable et FEC, Tracfin, ACPR, RGPD, Sapin 2, collectivités et entreprises.',
        intro='Entreprises, collectivités, établissements publics et acteurs financiers français doivent répondre à des exigences variées : Sapin 2, RGPD, LCB-FT, attentes de l’ACPR ou des chambres régionales des comptes. Un outil GRC unique évite de multiplier les fichiers par sujet.',
        sections=[
            ('Le cadre à prendre en compte', """| Domaine | Référence |
| Comptabilité | Plan comptable général, FEC |
| LCB-FT | Code monétaire et financier, Tracfin |
| Banque et assurance | ACPR |
| Données personnelles | RGPD, CNIL |
| Anticorruption | Loi Sapin 2, AFA |
| Monnaie | Euro |"""),
            ('Ce que fait Egalyx', """Le **profil « France / Union européenne »** applique ce cadre : euro, plan comptable général et **FEC**, Tracfin et Code monétaire et financier, ACPR, RGPD dans les références ; jours fériés et comptes sensibles français pour l’analyse de données. Les modules couvrent cartographie (y compris **anticorruption**), contrôle interne, audit, conformité, continuité et pilotage. Egalyx est édité depuis Paris."""),
            ('Usages en France', """- collectivités : cartographie par direction, audit, recommandations de la chambre régionale des comptes ;
- entreprises : Sapin 2, contrôle interne, audit ;
- acteurs financiers : contrôle permanent, LCB-FT."""),
            ('Aller plus loin', """Voir [cartographie des risques de corruption](/guides/logiciel-cartographie-risques-corruption), [analyse du FEC](/guides/analyse-fec-audit-logiciel) et [contrôle interne en collectivité](/guides/logiciel-controle-interne-collectivite)."""),
        ],
        faq=[
            ('Le logiciel analyse-t-il le FEC ?', 'Oui, le FEC s’importe directement dans l’analyse de données.'),
            ('Le profil France intègre-t-il le RGPD ?', 'Oui, dans les références réglementaires utilisées par l’outil.'),
            ('Egalyx convient-il à une collectivité ?', 'Oui, avec cartographie par direction, audit et suivi des recommandations externes.'),
        ],
        retenir='En France, un outil GRC avec profil France / UE couvre FEC, Sapin 2, RGPD et LCB-FT dans une seule plateforme, pour entreprises comme pour collectivités.',
        liens=['logiciel-cartographie-risques-corruption', 'analyse-fec-audit-logiciel', 'logiciel-controle-interne-collectivite'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-afrique-francophone',
        theme='logiciels',
        titre='Logiciel GRC pour l’Afrique francophone',
        h1='Logiciel GRC pour l’Afrique francophone : ce qui compte vraiment',
        description='Choisir un logiciel GRC en Afrique francophone : langue, cadre OHADA, UEMOA, CEMAC, Mobile Money, connexion, hébergement, accompagnement local, coût.',
        intro='Beaucoup de logiciels GRC sont conçus pour l’Europe ou l’Amérique du Nord : en anglais, chers, éloignés des réalités locales. En Afrique francophone, d’autres critères comptent : langue, référentiels OHADA, moyens de paiement, qualité de connexion et accompagnement de proximité.',
        sections=[
            ('Les critères propres à la région', """| Critère | Pourquoi |
| Français partout | Adoption par les opérationnels |
| SYSCOHADA, UEMOA, CEMAC | Tests et références adaptés |
| Mobile Money | Paiement simple de l’abonnement |
| Légèreté | Connexions parfois lentes |
| Hébergement | Cloud ou sur site selon les exigences |
| Accompagnement local | Formation et suivi |
| Coût | Adapté au marché |"""),
            ('Ce que fait Egalyx', """- Interface, centre d’aide et assistant **en français**.
- **Profil UEMOA (OHADA)** intégré, SYSCOHADA pris en charge, paramétrage pour les autres pays.
- **Paiement** par Mobile Money et cartes via un prestataire régional, ou par virement.
- **Application installable** sur téléphone sans magasin d’applications.
- **SaaS** ou **installation sur site**.
- **Bibliothèque de risques** par secteur (banque, microfinance, assurance, télécoms, secteur public…)."""),
            ('Les pays couverts', """Côte d’Ivoire, Sénégal, Bénin, Togo, Burkina Faso, Mali, Niger, Cameroun, Gabon, Congo, et au-delà : le Maghreb francophone. Voir les pages [Côte d’Ivoire](/guides/logiciel-grc-cote-d-ivoire), [UEMOA](/guides/logiciel-grc-uemoa-afrique-de-l-ouest) et [CEMAC](/guides/logiciel-grc-cemac-afrique-centrale)."""),
            ('Aller plus loin', """Voir [SaaS en Afrique](/guides/logiciel-grc-saas-afrique) et [prix d’un logiciel GRC](/guides/prix-logiciel-grc)."""),
        ],
        faq=[
            ('Pourquoi un logiciel conçu pour l’Afrique ?', 'Pour la langue, les référentiels OHADA, les moyens de paiement, la légèreté et l’accompagnement local.'),
            ('Peut-on payer sans carte bancaire ?', 'Oui, par Mobile Money ou virement selon les moyens activés.'),
            ('Le logiciel fonctionne-t-il avec une connexion lente ?', 'Il fonctionne dans le navigateur et s’installe comme une application ; une connexion stable reste nécessaire.'),
        ],
        retenir='En Afrique francophone, privilégiez un outil en français, adapté à l’OHADA, payable par Mobile Money, léger, hébergeable sur site et accompagné localement.',
        liens=['logiciel-grc-uemoa-afrique-de-l-ouest', 'logiciel-grc-cemac-afrique-centrale', 'logiciel-grc-saas-afrique'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-benin-togo-burkina',
        theme='logiciels',
        titre='Logiciel GRC au Bénin, au Togo et au Burkina Faso',
        h1='Logiciel GRC au Bénin, au Togo et au Burkina Faso',
        description='Logiciel GRC pour les organisations du Bénin, du Togo et du Burkina Faso : cadre UEMOA, BCEAO, SYSCOHADA, CENTIF nationales, Mobile Money.',
        intro='Le Bénin, le Togo et le Burkina Faso appartiennent à l’UEMOA : même banque centrale, même monnaie, même référentiel comptable et même loi uniforme de lutte contre le blanchiment. Leurs banques, SFD, assurances et entreprises publiques peuvent s’appuyer sur un outil conçu pour ce cadre.',
        sections=[
            ('Le cadre commun', """| Domaine | Référence |
| Banque et microfinance | BCEAO, Commission bancaire de l’UMOA |
| Assurance | CIMA |
| Comptabilité | SYSCOHADA révisé |
| LCB-FT | Loi uniforme, CENTIF nationale |
| Données personnelles | Autorité nationale de protection des données |
| Monnaie | Franc CFA (XOF) |"""),
            ('Ce que fait Egalyx', """Le **profil UEMOA** s’applique directement ; les jours fériés et références nationales (autorité de protection des données, textes sectoriels) se complètent dans les paramètres et la veille. Les **microfinances** trouvent le contrôle de niveau 2, les tests crédit et LCB-FT, et la bibliothèque de risques du secteur. Paiement par Mobile Money ou carte selon les moyens activés."""),
            ('Les priorités fréquentes', """- SFD : contrôle des agents de crédit, impayés, LCB-FT ;
- banques : contrôle permanent, reporting ;
- entreprises publiques : audit interne et recommandations des corps de contrôle."""),
            ('Aller plus loin', """Voir [microfinance](/guides/controle-interne-microfinance-sfd), [UEMOA](/guides/logiciel-grc-uemoa-afrique-de-l-ouest) et [banque et microfinance](/guides/logiciel-grc-banque-microfinance)."""),
        ],
        faq=[
            ('Le profil UEMOA s’applique-t-il au Bénin et au Togo ?', 'Oui pour le cadre communautaire ; les références nationales se complètent.'),
            ('Le logiciel convient-il aux SFD ?', 'Oui : contrôle de niveau 2, tests crédit et LCB-FT, bibliothèque de risques microfinance.'),
            ('Peut-on payer par Mobile Money ?', 'Oui, selon les moyens de paiement activés.'),
        ],
        retenir='Au Bénin, au Togo et au Burkina Faso, le cadre UEMOA intégré s’applique directement ; complétez les références nationales et démarrez par vos priorités sectorielles.',
        liens=['logiciel-grc-uemoa-afrique-de-l-ouest', 'controle-interne-microfinance-sfd', 'logiciel-grc-banque-microfinance'],
        page_produit=_DEMO,
    ),
]
