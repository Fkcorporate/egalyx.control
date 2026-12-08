"""
Moteur du diagnostic express (version 2) — fonctions pures, partagées par le module client et le diagnostic public.

27 questions en 6 sections, chacune avec une ligne d'aide. Les réponses donnent :
  - des risques tirés de la bibliothèque sectorielle et des risques propres aux petites organisations, cotés selon les
    réponses (le pays adapte les textes cités ; la taille et le chiffre d'affaires ajustent les cotations) ;
  - un responsable proposé (fonction) par risque ;
  - une action prioritaire par risque ;
  - un indicateur (KRI) par risque quand c'est pertinent, y compris pour les risques du secteur.
Les réponses des diagnostics faits avec la première version restent lisibles (valeurs par défaut).
"""

SECTEURS_CHOIX = [('transverse', 'Services, conseil ou autre activité'), ('industrie_commerce', 'Industrie, distribution ou commerce'),
                  ('banque', 'Banque'), ('microfinance', 'Microfinance (SFD)'), ('assurance', 'Assurance'),
                  ('mines_energie', 'Mines, pétrole ou énergie'), ('telecoms', 'Télécoms ou numérique'),
                  ('secteur_public', 'Administration ou établissement public')]
ON = [('non', 'Non'), ('oui', 'Oui')]

# (code, section, question, options, aide)
QUESTIONS = [
    ('pays', 'Votre organisation', 'Où êtes-vous principalement établi ?',
     [('ci', "Côte d'Ivoire"), ('uemoa', "Autre pays de l'UEMOA"), ('cemac', 'Pays de la CEMAC'), ('france', 'France'), ('autre', 'Autre pays')],
     'Les obligations (données personnelles, blanchiment, anticorruption) dépendent du pays.'),
    ('secteur', 'Votre organisation', 'Quelle est votre activité principale ?', SECTEURS_CHOIX,
     'Ajoute les risques majeurs propres à votre secteur.'),
    ('effectif', 'Votre organisation', 'Combien de personnes travaillent dans l’organisation ?',
     [('1-9', 'Moins de 10'), ('10-49', '10 à 49'), ('50-249', '50 à 249'), ('250+', '250 ou plus')],
     'Plus l’équipe est grande, plus les risques internes augmentent ; plus elle est petite, plus on dépend de chacun.'),
    ('chiffre_affaires', 'Votre organisation', 'Quel est votre chiffre d’affaires annuel (ou budget) ?',
     [('petit', 'Moins de 150 millions FCFA (≈ 230 000 €)'), ('moyen', '150 millions à 3 milliards FCFA'), ('grand', 'Plus de 3 milliards FCFA (≈ 4,6 M€)')],
     'Une petite structure encaisse moins bien un choc financier : l’impact de certains risques est relevé.'),
    ('especes', 'Argent et paiements', 'Encaissez-vous ou payez-vous en espèces ?',
     [('non', 'Jamais ou presque'), ('un_peu', 'Un peu'), ('beaucoup', 'Beaucoup')], 'Les espèces sont la première cible des détournements.'),
    ('validation', 'Argent et paiements', 'Qui valide les paiements (virements, chèques) ?',
     [('une', 'Une seule personne'), ('deux', 'Deux personnes au-delà d’un montant')], 'Une double validation empêche une seule personne de payer seule.'),
    ('contre_appel', 'Argent et paiements', 'Quand un fournisseur change de RIB, le rappelez-vous à un numéro connu avant de payer ?',
     [('oui', 'Oui, toujours'), ('non', 'Non ou pas toujours')], 'La fraude au faux changement de RIB est très fréquente.'),
    ('devises', 'Argent et paiements', 'Achetez-vous ou vendez-vous dans une autre monnaie que la vôtre (dollar, naira, cedi…) ?', ON,
     'Une variation de change peut effacer une marge.'),
    ('clients_publics', 'Clients et fournisseurs', 'L’État ou des entreprises publiques font-ils partie de vos clients importants ?', ON,
     'Les délais de paiement publics pèsent sur la trésorerie.'),
    ('impayes', 'Clients et fournisseurs', 'Vos clients privés vous paient-ils en retard ?',
     [('rarement', 'Rarement'), ('parfois', 'Parfois'), ('souvent', 'Souvent')], 'Les retards de paiement sont la première cause de difficulté des PME.'),
    ('dependance', 'Clients et fournisseurs', 'Un seul client représente-t-il plus de 30 % de votre chiffre d’affaires ?', ON,
     'Perdre ce client mettrait l’activité en danger.'),
    ('fournisseur_unique', 'Clients et fournisseurs', 'Dépendez-vous d’un seul fournisseur pour un produit ou un service indispensable ?', ON,
     'Une défaillance de ce fournisseur arrêterait l’activité.'),
    ('marches_publics', 'Clients et fournisseurs', 'Répondez-vous à des marchés publics ou traitez-vous avec des agents publics (autorisations, douane…) ?', ON,
     'Exposition aux sollicitations et aux règles anticorruption.'),
    ('stocks', 'Clients et fournisseurs', 'Avez-vous des stocks importants (marchandises, matières, carburant) ?', ON,
     'Les stocks se perdent, se volent ou se périment.'),
    ('sauvegardes', 'Informatique et données', 'Vos données sont-elles sauvegardées hors de vos locaux, et la restauration a-t-elle été testée ?',
     [('oui', 'Oui'), ('partiel', 'Sauvegardées mais jamais testées'), ('non', 'Non')], 'Sans sauvegarde testée, une panne ou un rançongiciel peut tout effacer.'),
    ('securite_it', 'Informatique et données', 'Les accès sensibles sont-ils protégés (mots de passe forts, double authentification, antivirus à jour) ?',
     [('oui', 'Oui'), ('partiel', 'En partie'), ('non', 'Non')], 'La plupart des attaques passent par un mot de passe volé ou un poste non protégé.'),
    ('donnees_perso', 'Informatique et données', 'Conservez-vous des données personnelles de clients ou de patients (identité, téléphone, santé…) ?', ON,
     'Ces données sont protégées par la loi ; leur fuite expose à des sanctions.'),
    ('personne_cle', 'Personnes et activité', 'L’activité dépend-elle d’une ou deux personnes sans remplaçant ?', ON,
     'Dirigeant, comptable, technicien : que se passe-t-il s’ils sont absents ?'),
    ('procedures', 'Personnes et activité', 'Les règles importantes (achats, paiements, caisse) sont-elles écrites ?',
     [('oui', 'Oui'), ('non', 'Non')], 'Des règles écrites évitent les erreurs et facilitent les remplacements.'),
    ('physique', 'Personnes et activité', 'Votre activité comporte-t-elle des risques physiques (atelier, chantier, entrepôt) ?', ON,
     'Accidents du travail, incendie.'),
    ('vehicules', 'Personnes et activité', 'Utilisez-vous des véhicules pour l’activité ?', ON, 'Accidents, carburant, usage personnel.'),
    ('reputation', 'Personnes et activité', 'Vos clients donnent-ils leur avis en ligne ou sur les réseaux sociaux ?',
     [('non', 'Peu'), ('oui', 'Oui, souvent')], 'Un mécontentement peut vite devenir public.'),
    ('comptable', 'Conformité', 'Vos comptes sont-ils tenus ou revus par un expert-comptable ou un commissaire aux comptes ?',
     [('oui', 'Oui'), ('non', 'Non')], 'Un regard extérieur réduit les erreurs dans les comptes.'),
    ('echeances', 'Conformité', 'Suivez-vous un calendrier des déclarations fiscales et sociales ?',
     [('oui', 'Oui'), ('non', 'Non')], 'Un retard de déclaration entraîne des pénalités.'),
    ('assurances', 'Conformité', 'Êtes-vous assuré (locaux, matériel, responsabilité civile) ?',
     [('oui', 'Oui, bien couvert'), ('partiel', 'En partie'), ('non', 'Non')], 'Un sinistre non assuré peut être fatal.'),
    ('litiges', 'Conformité', 'Avez-vous eu des litiges (clients, salariés, administration) ces deux dernières années ?', ON,
     'Les litiges passés révèlent souvent une fragilité contractuelle ou sociale.'),
    ('assujetti', 'Conformité', 'Votre activité est-elle soumise à la lutte contre le blanchiment (finance, assurance, immobilier, comptable, avocat, notaire, métaux précieux…) ?',
     [('non', 'Non'), ('oui', 'Oui'), ('ne_sais_pas', 'Je ne sais pas')], 'Ces métiers doivent identifier leurs clients et déclarer les opérations suspectes.'),
]
REPONSES_VALIDES = {q[0]: {v for v, _ in q[3]} for q in QUESTIONS}
DEFAUTS = {'pays': 'autre', 'chiffre_affaires': 'moyen', 'impayes': 'parfois', 'fournisseur_unique': 'non', 'devises': 'non',
           'vehicules': 'non', 'securite_it': 'partiel', 'echeances': 'oui', 'assurances': 'oui', 'litiges': 'non', 'assujetti': 'non'}


def sections():
    out = []
    for q in QUESTIONS:
        if not out or out[-1][0] != q[1]:
            out.append((q[1], []))
        out[-1][1].append(q)
    return out


TEXTES_PAYS = {
    'donnees': {'ci': "loi n° 2013-450 relative à la protection des données personnelles (ARTCI)",
                'france': 'RGPD et loi Informatique et libertés (CNIL)',
                'uemoa': 'loi nationale sur les données personnelles et son autorité de contrôle',
                'cemac': 'loi nationale sur les données personnelles et son autorité de contrôle',
                'autre': 'loi applicable sur les données personnelles'},
    'lbc': {'ci': "ordonnance n° 2023-875 relative à la LBC/FT (CENTIF)",
            'uemoa': "loi uniforme de l'UEMOA relative à la LBC/FT (CENTIF)",
            'cemac': 'règlement CEMAC relatif à la LBC/FT (agence nationale d’investigation financière)',
            'france': 'code monétaire et financier, articles L. 561-1 et suivants (Tracfin)',
            'autre': 'réglementation LBC/FT applicable'},
    'corruption': {'ci': 'code pénal et dispositions anticorruption ivoiriennes (HABG)', 'france': 'code pénal ; loi Sapin II pour les plus grandes entreprises',
                   'uemoa': 'dispositions anticorruption nationales', 'cemac': 'dispositions anticorruption nationales', 'autre': 'dispositions anticorruption applicables'},
}

# Risques propres aux petites organisations : (intitulé, catégorie, cause, conséquences, impact, probabilité)
RISQUES_PME = {
    'clients_publics': ("Retards de paiement des clients publics", 'Financier', "Procédures de liquidation et de paiement longues, arriérés",
                        "Tensions de trésorerie, recours au découvert, retards de salaires", 4, 4),
    'dependance': ("Dépendance à un grand client", 'Stratégique', "Un client concentre plus de 30 % du chiffre d'affaires",
                   "Chute brutale de l'activité en cas de départ du client", 4, 3),
    'stocks': ("Écarts d'inventaire et vols de stock", 'Fraude', "Inventaires rares, accès aux stocks non contrôlé", "Pertes de marchandises, marges faussées", 3, 3),
    'impayes': ("Impayés et retards de paiement des clients", 'Financier', "Analyse insuffisante des clients, relances tardives",
                "Trésorerie tendue, pertes sur créances", 4, 3),
    'fournisseur': ("Dépendance à un fournisseur clé", 'Opérationnel', "Fournisseur unique pour un produit ou service indispensable",
                    "Arrêt d'activité en cas de défaillance, hausse de prix subie", 4, 2),
    'fiscal': ("Redressement fiscal ou social et pénalités", 'Conformité', "Échéances non suivies, déclarations en retard ou erronées",
               "Pénalités, majorations, contentieux avec l'administration", 3, 3),
    'assurance': ("Sinistre non ou mal assuré", 'Financier', "Couverture absente ou insuffisante (locaux, matériel, responsabilité)",
                  "Perte totale à la charge de l'entreprise après un incendie, un vol ou une réclamation", 5, 2),
    'change': ("Pertes de change", 'Financier', "Achats ou ventes en devises sans couverture", "Marge réduite ou négative", 3, 3),
    'litiges': ("Litiges et contentieux", 'Juridique', "Contrats non écrits ou imprécis, relations sociales tendues",
                "Condamnations, frais d'avocat, temps perdu", 3, 3),
    'vehicules': ("Accidents et mauvais usage des véhicules", 'Opérationnel', "Entretien irrégulier, conduite non encadrée, carburant non suivi",
                  "Accidents, immobilisation, surconsommation de carburant", 3, 3),
    'lbc': ("Manquement aux obligations de lutte contre le blanchiment", 'Conformité',
            "Clients mal identifiés, opérations suspectes non détectées ni déclarées", "Sanctions de l'autorité, poursuites, atteinte à la réputation", 5, 3),
}
CONTROLES_PME = {
    'clients_publics': [("Suivi mensuel des créances publiques par ancienneté", 'Détectif', 'Mensuel'),
                        ("Dossier de facturation complet avant dépôt (bon de commande, PV de réception)", 'Préventif', 'Par opération')],
    'dependance': [("Revue annuelle de la part des principaux clients et plan de diversification", 'Détectif', 'Annuel')],
    'stocks': [("Inventaire tournant mensuel des articles sensibles", 'Détectif', 'Mensuel'),
               ("Accès aux stocks limité et sorties sur bon signé", 'Préventif', 'Permanent')],
    'impayes': [("Vérification du client et limite de crédit avant toute vente à crédit", 'Préventif', 'Par opération'),
                ("Relances graduées et revue mensuelle des créances échues", 'Détectif', 'Mensuel')],
    'fournisseur': [("Identification d'un fournisseur de secours pour chaque achat critique", 'Préventif', 'Annuel')],
    'fiscal': [("Calendrier des obligations fiscales et sociales, vérifié chaque mois", 'Préventif', 'Mensuel')],
    'assurance': [("Revue annuelle des contrats d'assurance avec l'assureur ou le courtier", 'Préventif', 'Annuel')],
    'change': [("Suivi des positions en devises et couverture des montants importants", 'Détectif', 'Mensuel')],
    'litiges': [("Contrats écrits validés avant signature au-delà d'un seuil", 'Préventif', 'Par opération')],
    'vehicules': [("Carnet de bord et suivi du carburant par véhicule", 'Détectif', 'Mensuel'),
                  ("Entretien planifié et vérification des permis", 'Préventif', 'Annuel')],
    'lbc': [("Identification et vérification de chaque client avant la relation", 'Préventif', 'Par opération'),
            ("Revue des opérations inhabituelles et décision de déclaration", 'Détectif', 'Mensuel')],
}
ACTIONS = {
    ('transverse', 0): "Mettre en place un inventaire de caisse inopiné mensuel par une personne autre que le caissier",
    ('transverse', 1): "Exiger un contre-appel à un numéro connu avant toute modification de RIB, et une double validation des paiements au-delà d'un seuil",
    ('transverse', 2): "Adopter un code de conduite anticorruption et une règle sur les cadeaux et invitations",
    ('transverse', 3): "Activer la double authentification, mettre en place une sauvegarde hors ligne et tester une restauration ce trimestre",
    ('transverse', 4): "Recenser les fichiers de données personnelles, limiter les accès et vérifier les formalités auprès de l'autorité",
    ('transverse', 5): "Prévoir une solution de secours (onduleur, sauvegarde, poste de remplacement)",
    ('transverse', 6): "Désigner et former un remplaçant pour chaque poste clé",
    ('transverse', 7): "Tenir un calendrier des obligations réglementaires et vérifier chaque mois qu'il est respecté",
    ('transverse', 8): "Faire revoir les rapprochements bancaires chaque mois par le dirigeant",
    ('transverse', 9): "Former le personnel à la sécurité et fournir les équipements de protection",
    ('transverse', 10): "Répondre aux avis négatifs sous 48 heures et suivre les réclamations",
    ('pme', 'clients_publics'): "Suivre chaque mois les créances publiques par ancienneté et relancer avec un dossier complet",
    ('pme', 'dependance'): "Fixer un objectif de diversification de la clientèle pour l'année",
    ('pme', 'stocks'): "Lancer un inventaire tournant mensuel des articles sensibles",
    ('pme', 'impayes'): "Fixer une limite de crédit par client et relancer dès le lendemain de l'échéance",
    ('pme', 'fournisseur'): "Identifier et référencer un fournisseur de secours pour chaque achat indispensable",
    ('pme', 'fiscal'): "Établir le calendrier fiscal et social de l'année avec l'expert-comptable",
    ('pme', 'assurance'): "Faire le point avec un assureur sur les locaux, le matériel et la responsabilité civile",
    ('pme', 'change'): "Suivre chaque mois les montants en devises et étudier une couverture avec la banque",
    ('pme', 'litiges'): "Utiliser des contrats types écrits et les faire valider au-delà d'un montant",
    ('pme', 'vehicules'): "Mettre en place un carnet de bord et un suivi du carburant par véhicule",
    ('pme', 'lbc'): "Rédiger la procédure d'identification des clients et désigner un responsable de la déclaration de soupçon",
}
# indicateur proposé par risque : (nom, unité, seuil d'alerte, seuil critique)
KRI_RISQUE = {
    ('transverse', 0): ("Écarts de caisse constatés", 'nb/mois', 1, 3),
    ('transverse', 1): ("Modifications de RIB fournisseurs sans contre-appel", 'nb/mois', 1, 2),
    ('transverse', 3): ("Jours depuis le dernier test de restauration des sauvegardes", 'jours', 90, 180),
    ('transverse', 6): ("Postes clés sans remplaçant désigné", 'nb', 1, 2),
    ('transverse', 9): ("Accidents du travail", 'nb/mois', 1, 2),
    ('pme', 'clients_publics'): ("Créances publiques échues depuis plus de 90 jours", '% du total', 20, 35),
    ('pme', 'impayes'): ("Créances clients échues depuis plus de 60 jours", '% du total', 15, 30),
    ('pme', 'stocks'): ("Écart d'inventaire", '% de la valeur', 1, 3),
    ('pme', 'fiscal'): ("Déclarations déposées en retard", 'nb/trimestre', 1, 2),
    ('pme', 'vehicules'): ("Consommation de carburant au-delà de la normale", '%', 10, 20),
    ('pme', 'lbc'): ("Dossiers clients incomplets", '% des dossiers', 5, 10),
    ('pme', 'dependance'): ("Part du premier client dans le chiffre d'affaires", '%', 30, 45),
    ('pme', 'litiges'): ("Litiges en cours", 'nb', 1, 3),
}
KRI_CATEGORIE = {   # pour les risques du secteur (bibliothèque)
    'Crédit': ("Créances en retard de plus de 30 jours", '% de l’encours', 5, 10),
    'Fraude': ("Anomalies ou écarts détectés", 'nb/mois', 1, 3),
    'Conformité': ("Obligations réglementaires en retard", 'nb', 1, 3),
    'Opérationnel': ("Incidents opérationnels", 'nb/mois', 2, 5),
    "Systèmes d'information": ("Incidents informatiques", 'nb/mois', 1, 3),
    'Financier': ("Écart au budget", '%', 10, 20),
    'Sécurité': ("Incidents de sécurité", 'nb/mois', 1, 2),
    'Environnement': ("Incidents environnementaux", 'nb/trimestre', 1, 2),
    'Stratégique': ("Écart à l’objectif commercial", '%', 10, 25),
}
RESPONSABLES = [(('Financier', 'Crédit', 'Trésorerie', 'Fraude'), 'Responsable administratif et financier'),
                (("Systèmes d'information", 'Cyber', 'Informatique'), 'Responsable informatique'),
                (('Conformité', 'Juridique', 'Réglementaire'), 'Responsable conformité ou juridique'),
                (('Ressources humaines', 'RH', 'Sécurité', 'Santé'), 'Responsable des ressources humaines'),
                (('Stratégique', 'Réputation', 'Gouvernance'), 'Dirigeant'),
                (('Opérationnel', 'Environnement', 'Production', 'Logistique'), 'Responsable des opérations')]


def responsable_propose(categorie):
    c = (categorie or '').lower()
    for mots, fonction in RESPONSABLES:
        if any(m.lower() in c for m in mots):
            return fonction
    return 'Dirigeant'


def completer(rep):
    """Réponses valides seulement, complétées par les valeurs par défaut (diagnostics de la première version)."""
    r = {k: v for k, v in (rep or {}).items() if v in REPONSES_VALIDES.get(k, ())}
    for k, v in DEFAUTS.items():
        r.setdefault(k, v)
    return r


def _borne(x):
    return max(1, min(5, x))


def _action_bibliotheque(intitule):
    """Pour un risque du secteur : le premier contrôle préventif type de la bibliothèque, formulé comme une action."""
    try:
        from egalyx.bibliotheque_donnees import controles_du_risque
    except ImportError:
        try:
            from egalyx.bibliotheque import controles_du_risque
        except ImportError:
            controles_du_risque = None
    try:
        cs = controles_du_risque(intitule) if controles_du_risque else []
    except Exception:  # noqa: BLE001
        cs = []
    c = next((c for c in cs if 'prév' in (c.get('type') or '').lower()), cs[0] if cs else None)
    if c and c.get('nom'):
        return f"Mettre en place : {c['nom'][0].lower()}{c['nom'][1:]}"
    return f"Définir et mettre en œuvre une mesure de réduction pour : {intitule}"


def proposer(rep):
    """Réponses → risques proposés, triés du plus critique au moins critique. Fonction pure : mêmes réponses, même résultat."""
    from egalyx.bibliotheque_donnees import risques_du_secteur
    rep = completer(rep)
    pays = rep['pays']
    grand = rep.get('effectif') in ('50-249', '250+')
    fragile = rep['chiffre_affaires'] == 'petit'
    t = {r['index']: r for r in risques_du_secteur('transverse')}
    out = []

    def ajouter(cle, base, impact, proba, raison, referentiel=None, financier=False):
        out.append({'cle': cle, 'intitule': base[0] if isinstance(base, tuple) else base['intitule'],
                    'categorie': base[1] if isinstance(base, tuple) else base['categorie'],
                    'cause': base[2] if isinstance(base, tuple) else base['cause'],
                    'consequences': base[3] if isinstance(base, tuple) else base['consequences'],
                    'referentiel': referentiel or ('' if isinstance(base, tuple) else base.get('referentiel', '')),
                    'impact': _borne(impact + (1 if fragile and financier else 0)), 'probabilite': _borne(proba), 'raison': raison})

    esp = rep.get('especes', 'un_peu')
    p = t[0]['probabilite'] + {'non': -1, 'un_peu': 0, 'beaucoup': 1}.get(esp, 0) + (1 if rep.get('procedures') == 'non' else 0) + (1 if grand else 0)
    ajouter(('transverse', 0), t[0], t[0]['impact'], p, "Maniement d'espèces" if esp != 'non' else 'Risque présent dans toute organisation', financier=True)
    p = t[1]['probabilite'] + (1 if rep.get('validation') == 'une' else -1) + (1 if rep.get('contre_appel') == 'non' else -1)
    ajouter(('transverse', 1), t[1], t[1]['impact'], p, 'Validation des paiements et contre-appel des RIB', financier=True)
    if rep.get('marches_publics') == 'oui':
        ajouter(('transverse', 2), t[2], t[2]['impact'], t[2]['probabilite'] + 1, 'Relations avec des agents publics', TEXTES_PAYS['corruption'][pays])
    sv, si = rep.get('sauvegardes', 'partiel'), rep['securite_it']
    ajouter(('transverse', 3), t[3], t[3]['impact'], t[3]['probabilite'] + {'oui': -1, 'partiel': 0, 'non': 1}[sv] + {'oui': -1, 'partiel': 0, 'non': 1}[si],
            'Sauvegardes et protection des accès')
    if rep.get('donnees_perso') == 'oui':
        ajouter(('transverse', 4), t[4], t[4]['impact'], t[4]['probabilite'] + (1 if si == 'non' else 0), 'Données personnelles conservées',
                TEXTES_PAYS['donnees'][pays])
    if sv != 'oui':
        ajouter(('transverse', 5), t[5], t[5]['impact'], t[5]['probabilite'] + (1 if sv == 'non' else 0), 'Continuité informatique')
    if rep.get('personne_cle') == 'oui':
        ajouter(('transverse', 6), t[6], t[6]['impact'] + (0 if grand else 1), t[6]['probabilite'], 'Dépendance à des personnes clés')
    ajouter(('transverse', 7), t[7], t[7]['impact'], t[7]['probabilite'] - (0 if grand else 1), 'Obligations réglementaires')
    if rep.get('comptable') == 'non' or rep.get('procedures') == 'non':
        ajouter(('transverse', 8), t[8], t[8]['impact'], t[8]['probabilite'] + (1 if rep.get('comptable') == 'non' else 0), 'Fiabilité des comptes')
    if rep.get('physique') == 'oui':
        ajouter(('transverse', 9), t[9], t[9]['impact'], t[9]['probabilite'] + 1, 'Activité physique (atelier, chantier, entrepôt)')
    if rep.get('reputation') == 'oui':
        ajouter(('transverse', 10), t[10], t[10]['impact'], t[10]['probabilite'], 'Avis clients en ligne')

    def pme(cle, raison, d_imp=0, d_pro=0, financier=False, referentiel='Diagnostic express Egalyx'):
        i, c, cause, cons, imp, pro = RISQUES_PME[cle]
        ajouter(('pme', cle), (i, c, cause, cons), imp + d_imp, pro + d_pro, raison, referentiel, financier)

    if rep.get('clients_publics') == 'oui':
        pme('clients_publics', 'Clients publics importants', financier=True)
    if rep['impayes'] in ('parfois', 'souvent'):
        pme('impayes', 'Retards de paiement des clients', d_pro=1 if rep['impayes'] == 'souvent' else 0, financier=True)
    if rep.get('dependance') == 'oui':
        pme('dependance', 'Un client fait plus de 30 % du chiffre d’affaires', financier=True)
    if rep['fournisseur_unique'] == 'oui':
        pme('fournisseur', 'Fournisseur unique pour un besoin indispensable')
    if rep.get('stocks') == 'oui':
        pme('stocks', 'Stocks importants', d_pro=1 if rep.get('procedures') == 'non' else 0)
    if rep['echeances'] == 'non':
        pme('fiscal', 'Échéances fiscales et sociales non suivies', d_pro=1)
    if rep['assurances'] != 'oui':
        pme('assurance', 'Couverture d’assurance incomplète', d_pro=1 if rep['assurances'] == 'non' else 0, financier=True)
    if rep['devises'] == 'oui':
        pme('change', 'Opérations en devises', financier=True)
    if rep['litiges'] == 'oui':
        pme('litiges', 'Litiges récents', d_pro=1)
    if rep['vehicules'] == 'oui':
        pme('vehicules', 'Véhicules utilisés pour l’activité', d_pro=1 if grand else 0)
    if rep['assujetti'] in ('oui', 'ne_sais_pas') or rep.get('secteur') in ('banque', 'microfinance', 'assurance'):
        pme('lbc', 'Activité soumise (ou peut-être soumise) à la LBC/FT', d_pro=1 if rep['assujetti'] == 'ne_sais_pas' else 0,
            referentiel=TEXTES_PAYS['lbc'][pays])

    secteur = rep.get('secteur', 'transverse')
    if secteur != 'transverse':
        sect = sorted(risques_du_secteur(secteur), key=lambda r: -(r['impact'] * r['probabilite']))
        deja = {o['intitule'].lower() for o in out}
        for r in sect[:5 if grand or rep['chiffre_affaires'] == 'grand' else 3]:
            if r['intitule'].lower() not in deja:
                ajouter((secteur, r['index']), r, r['impact'], r['probabilite'], 'Risque majeur du secteur')
    for o in out:
        o['score'] = o['impact'] * o['probabilite']
        o['responsable'] = responsable_propose(o['categorie'])
        o['action'] = ACTIONS.get(o['cle']) or _action_bibliotheque(o['intitule'])
        o['kri'] = KRI_RISQUE.get(o['cle']) or (KRI_CATEGORIE.get(o['categorie']) if o['cle'][0] not in ('transverse', 'pme') else None)
    out.sort(key=lambda o: (-o['score'], o['intitule']))
    return out


def actions_prioritaires(proposition, n=5):
    return [{'risque': o['intitule'], 'action': o['action'], 'responsable': o['responsable']} for o in proposition[:n]]


def comparer(avant, apres):
    """Deux propositions (diagnostic précédent, diagnostic actuel) → évolution lisible par le dirigeant."""
    a = {tuple(o['cle']): o for o in avant}
    b = {tuple(o['cle']): o for o in apres}
    baisses = [(b[k], a[k]['score']) for k in a.keys() & b.keys() if b[k]['score'] < a[k]['score']]
    hausses = [(b[k], a[k]['score']) for k in a.keys() & b.keys() if b[k]['score'] > a[k]['score']]
    disparus = [a[k] for k in a.keys() - b.keys()]
    nouveaux = [b[k] for k in b.keys() - a.keys()]
    moy = lambda l: round(sum(o['score'] for o in l) / len(l), 1) if l else 0  # noqa: E731
    return {'baisses': sorted(baisses, key=lambda x: x[0]['score'] - x[1]), 'hausses': sorted(hausses, key=lambda x: x[1] - x[0]['score']),
            'disparus': disparus, 'nouveaux': nouveaux, 'moyenne_avant': moy(avant), 'moyenne_apres': moy(apres),
            'prioritaires_avant': sum(1 for o in avant if o['score'] >= 12), 'prioritaires_apres': sum(1 for o in apres if o['score'] >= 12)}
