"""
Diagnostic express (module « diagnostic_express », sur activation du super admin) — pour les petites organisations.

Une quinzaine de questions en langage simple. À partir des réponses, l'outil prépare en un clic :
  - une NOUVELLE cartographie « Diagnostic express » (aucune cartographie existante n'est modifiée) ;
  - les risques pertinents, tirés de la bibliothèque sectorielle d'Egalyx (et quelques risques propres aux PME),
    cotés selon les réponses ;
  - les contrôles types de chaque risque (à adapter) ;
  - un plan d'action pour les 5 risques prioritaires ;
  - 3 à 5 indicateurs de risque (KRI) avec seuils ;
  - une synthèse d'une page pour le dirigeant.
Tout reste modifiable ensuite dans les modules habituels.
"""
from datetime import date, datetime, timedelta

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user

from egalyx.commun import journaliser
from egalyx.excellence import enregistrer_preferences, preferences, requis

CODE = 'diagnostic_express'
DROIT = 'can_use_diagnostic'
bp = Blueprint('diagnostic', __name__, url_prefix='/risques/diagnostic-express')

SECTEURS_CHOIX = [('transverse', 'Services, conseil ou autre activité'), ('industrie_commerce', 'Industrie, distribution ou commerce'),
                  ('banque', 'Banque'), ('microfinance', 'Microfinance (SFD)'), ('assurance', 'Assurance'),
                  ('mines_energie', 'Mines, pétrole ou énergie'), ('telecoms', 'Télécoms ou numérique'),
                  ('secteur_public', 'Administration ou établissement public')]
QUESTIONS = [
    ('secteur', 'Quelle est votre activité principale ?', SECTEURS_CHOIX),
    ('effectif', 'Combien de personnes travaillent dans l’organisation ?',
     [('1-9', 'Moins de 10'), ('10-49', '10 à 49'), ('50-249', '50 à 249'), ('250+', '250 ou plus')]),
    ('especes', 'Encaissez-vous ou payez-vous en espèces ?', [('non', 'Jamais ou presque'), ('un_peu', 'Un peu'), ('beaucoup', 'Beaucoup')]),
    ('validation', 'Qui valide les paiements (virements, chèques) ?', [('une', 'Une seule personne'), ('deux', 'Deux personnes au-delà d’un montant')]),
    ('contre_appel', 'Quand un fournisseur change de RIB, rappelez-vous le fournisseur à un numéro connu avant de payer ?', [('oui', 'Oui, toujours'), ('non', 'Non ou pas toujours')]),
    ('clients_publics', 'L’État ou des entreprises publiques font-ils partie de vos clients importants ?', [('non', 'Non'), ('oui', 'Oui')]),
    ('dependance', 'Un seul client représente-t-il plus de 30 % de votre chiffre d’affaires ?', [('non', 'Non'), ('oui', 'Oui')]),
    ('marches_publics', 'Répondez-vous à des marchés publics ou traitez-vous avec des agents publics (autorisations, douane…) ?', [('non', 'Non'), ('oui', 'Oui')]),
    ('sauvegardes', 'Vos données sont-elles sauvegardées hors de vos locaux, et la restauration a-t-elle été testée ?', [('oui', 'Oui'), ('partiel', 'Sauvegardées mais jamais testées'), ('non', 'Non')]),
    ('donnees_perso', 'Conservez-vous des données personnelles de clients ou de patients (noms, téléphones, pièces d’identité, santé) ?', [('non', 'Non ou très peu'), ('oui', 'Oui')]),
    ('personne_cle', 'L’activité dépend-elle d’une ou deux personnes sans remplaçant (dirigeant, comptable, technicien) ?', [('non', 'Non'), ('oui', 'Oui')]),
    ('procedures', 'Les règles importantes (achats, paiements, caisse) sont-elles écrites ?', [('oui', 'Oui'), ('non', 'Non')]),
    ('comptable', 'Vos comptes sont-ils tenus ou revus par un expert-comptable ou un commissaire aux comptes ?', [('oui', 'Oui'), ('non', 'Non')]),
    ('physique', 'Votre activité comporte-t-elle des risques physiques (atelier, chantier, entrepôt, véhicules) ?', [('non', 'Non'), ('oui', 'Oui')]),
    ('stocks', 'Avez-vous des stocks importants (marchandises, matières, carburant) ?', [('non', 'Non'), ('oui', 'Oui')]),
    ('reputation', 'Vos clients donnent-ils leur avis en ligne ou sur les réseaux sociaux ?', [('non', 'Peu'), ('oui', 'Oui, souvent')]),
]
REPONSES_VALIDES = {q: {v for v, _ in opts} for q, _, opts in QUESTIONS}

# Risques propres aux petites organisations, absents de la bibliothèque sectorielle
RISQUES_PME = {
    'clients_publics': ("Retards de paiement des clients publics", 'Financier',
                        "Procédures de liquidation et de paiement longues, arriérés de l'État",
                        "Tensions de trésorerie, recours au découvert, retards de salaires", 4, 4),
    'dependance': ("Dépendance à un grand client", 'Stratégique', "Un client concentre plus de 30 % du chiffre d'affaires",
                   "Chute brutale de l'activité en cas de départ du client", 4, 3),
    'stocks': ("Écarts d'inventaire et vols de stock", 'Fraude', "Inventaires rares, accès aux stocks non contrôlé",
               "Pertes de marchandises, marges faussées", 3, 3),
}
CONTROLES_PME = {
    'clients_publics': [("Suivi mensuel des créances publiques par ancienneté", 'Détectif', 'Mensuel'),
                        ("Dossier de facturation complet avant dépôt (bon de commande, PV de réception)", 'Préventif', 'Par opération')],
    'dependance': [("Revue annuelle de la part des principaux clients et plan de diversification", 'Détectif', 'Annuel')],
    'stocks': [("Inventaire tournant mensuel des articles sensibles", 'Détectif', 'Mensuel'),
               ("Accès aux stocks limité et sorties sur bon signé", 'Préventif', 'Permanent')],
}
# indicateurs proposés : (clé de risque, nom, unité, seuil d'alerte, seuil critique, sens)
KRI_PROPOSES = [
    (('transverse', 1), "Modifications de RIB fournisseurs sans contre-appel", 'nb/mois', 1, 2, 'superieur'),
    (('pme', 'clients_publics'), "Créances clients échues depuis plus de 90 jours", '% du total', 20, 35, 'superieur'),
    (('transverse', 3), "Jours depuis le dernier test de restauration des sauvegardes", 'jours', 90, 180, 'superieur'),
    (('transverse', 0), "Écarts de caisse constatés", 'nb/mois', 1, 3, 'superieur'),
    (('transverse', 6), "Postes clés sans remplaçant désigné", 'nb', 1, 2, 'superieur'),
    (('pme', 'stocks'), "Écart d'inventaire", '% de la valeur', 1, 3, 'superieur'),
]


def _borne(x):
    return max(1, min(5, x))


def proposer(rep):
    """Réponses → liste de risques proposés : {'cle', 'intitule', 'categorie', 'impact', 'probabilite', 'raison', ...}.
    Fonction pure (testée) : mêmes réponses, même proposition."""
    from egalyx.bibliotheque_donnees import risques_du_secteur
    rep = {k: v for k, v in (rep or {}).items() if v in REPONSES_VALIDES.get(k, ())}
    taille = rep.get('effectif', '10-49')
    grand = taille in ('50-249', '250+')
    trans = {r['index']: r for r in risques_du_secteur('transverse')}
    out = []

    def ajouter(cle, base, impact, proba, raison):
        out.append({'cle': cle, 'intitule': base['intitule'], 'categorie': base['categorie'], 'cause': base['cause'],
                    'consequences': base['consequences'], 'referentiel': base.get('referentiel', ''),
                    'impact': _borne(impact), 'probabilite': _borne(proba), 'raison': raison})

    t = trans
    # fraude interne / espèces
    esp = rep.get('especes', 'un_peu')
    p = t[0]['probabilite'] + {'non': -1, 'un_peu': 0, 'beaucoup': 1}[esp] + (1 if rep.get('procedures') == 'non' else 0)
    ajouter(('transverse', 0), t[0], t[0]['impact'], p, "Maniement d'espèces" if esp != 'non' else 'Risque présent dans toute organisation')
    # fraude aux paiements
    p = t[1]['probabilite'] + (1 if rep.get('validation') == 'une' else -1) + (1 if rep.get('contre_appel') == 'non' else -1)
    ajouter(('transverse', 1), t[1], t[1]['impact'], p, 'Validation des paiements et contre-appel des RIB')
    if rep.get('marches_publics') == 'oui':
        ajouter(('transverse', 2), t[2], t[2]['impact'], t[2]['probabilite'] + 1, 'Relations avec des agents publics')
    sv = rep.get('sauvegardes', 'partiel')
    ajouter(('transverse', 3), t[3], t[3]['impact'], t[3]['probabilite'] + {'oui': -1, 'partiel': 0, 'non': 1}[sv],
            'Sauvegardes et restauration')
    if rep.get('donnees_perso') == 'oui':
        ajouter(('transverse', 4), t[4], t[4]['impact'], t[4]['probabilite'], 'Données personnelles conservées')
    if sv != 'oui':
        ajouter(('transverse', 5), t[5], t[5]['impact'], t[5]['probabilite'] + (1 if sv == 'non' else 0), 'Continuité informatique')
    if rep.get('personne_cle') == 'oui':
        ajouter(('transverse', 6), t[6], t[6]['impact'] + 1, t[6]['probabilite'], 'Dépendance à des personnes clés')
    ajouter(('transverse', 7), t[7], t[7]['impact'], t[7]['probabilite'] - (0 if grand else 1), 'Obligations réglementaires')
    if rep.get('comptable') == 'non' or rep.get('procedures') == 'non':
        ajouter(('transverse', 8), t[8], t[8]['impact'], t[8]['probabilite'] + (1 if rep.get('comptable') == 'non' else 0),
                'Fiabilité des comptes')
    if rep.get('physique') == 'oui':
        ajouter(('transverse', 9), t[9], t[9]['impact'], t[9]['probabilite'] + 1, 'Activité physique (atelier, chantier, véhicules)')
    if rep.get('reputation') == 'oui':
        ajouter(('transverse', 10), t[10], t[10]['impact'], t[10]['probabilite'], 'Avis clients en ligne')
    # risques PME
    for cle in ('clients_publics', 'dependance', 'stocks'):
        if rep.get(cle) == 'oui':
            i, c, cause, cons, imp, pro = RISQUES_PME[cle]
            out.append({'cle': ('pme', cle), 'intitule': i, 'categorie': c, 'cause': cause, 'consequences': cons,
                        'referentiel': 'Diagnostic express Egalyx', 'impact': imp, 'probabilite': pro,
                        'raison': 'Réponse au diagnostic'})
    # risques du secteur (les plus critiques de la bibliothèque, 3 pour une petite structure, 5 au-delà)
    secteur = rep.get('secteur', 'transverse')
    if secteur != 'transverse':
        sect = sorted(risques_du_secteur(secteur), key=lambda r: -(r['impact'] * r['probabilite']))
        deja = {o['intitule'].lower() for o in out}
        for r in sect[:5 if grand else 3]:
            if r['intitule'].lower() not in deja:
                ajouter((secteur, r['index']), r, r['impact'], r['probabilite'], 'Risque majeur du secteur')
    for o in out:
        o['score'] = o['impact'] * o['probabilite']
    out.sort(key=lambda o: -o['score'])
    return out


def actions_prioritaires(proposition, n=5):
    """Une action concrète par risque prioritaire (texte court pour le dirigeant)."""
    textes = {
        ('transverse', 0): "Mettre en place un inventaire de caisse inopiné mensuel par une personne autre que le caissier",
        ('transverse', 1): "Exiger un contre-appel à un numéro connu avant toute modification de RIB, et une double validation des paiements au-delà d'un seuil",
        ('transverse', 2): "Adopter un code de conduite anticorruption et une règle d'acceptation des cadeaux",
        ('transverse', 3): "Mettre en place une sauvegarde hors ligne et tester une restauration ce trimestre",
        ('transverse', 4): "Recenser les fichiers de données personnelles et limiter les accès",
        ('transverse', 5): "Prévoir une solution de secours (onduleur, sauvegarde, poste de remplacement)",
        ('transverse', 6): "Désigner et former un remplaçant pour chaque poste clé",
        ('transverse', 7): "Tenir un calendrier des obligations fiscales, sociales et réglementaires",
        ('transverse', 8): "Faire revoir les rapprochements bancaires chaque mois par le dirigeant",
        ('transverse', 9): "Former le personnel à la sécurité et fournir les équipements de protection",
        ('transverse', 10): "Répondre aux avis négatifs sous 48 heures et suivre les réclamations",
        ('pme', 'clients_publics'): "Suivre chaque mois les créances publiques par ancienneté et relancer avec un dossier complet",
        ('pme', 'dependance'): "Fixer un objectif de diversification de la clientèle pour l'année",
        ('pme', 'stocks'): "Lancer un inventaire tournant mensuel des articles sensibles",
    }
    out = []
    for o in proposition[:n]:
        out.append({'risque': o['intitule'], 'action': textes.get(o['cle'], f"Définir et mettre en œuvre une mesure de réduction pour : {o['intitule']}")})
    return out


def appliquer(cid, rep, auteur_id, aujourdhui=None):
    """Crée la cartographie, les risques, les contrôles, le plan d'action et les KRI (sans commit). Renvoie un résumé."""
    import models as m
    from egalyx.bibliotheque import CODES, creer_controles, prochaine_reference
    from egalyx.bibliotheque_donnees import IMPACT_TXT, PROBA_TXT
    auj = aujourdhui or date.today()
    prop = proposer(rep)
    auteur = m.db.session.get(m.User, auteur_id) if auteur_id else None
    responsable = auteur_id if auteur is not None and getattr(auteur, 'client_id', None) == cid else None   # pas le super admin
    carto = m.Cartographie(nom=f"Diagnostic express du {auj.strftime('%d/%m/%Y')}", client_id=cid, created_by=auteur_id,
                           description="Cartographie préparée par le diagnostic express à partir des réponses du "
                                       "questionnaire. Les cotations sont des valeurs de départ, à ajuster.")
    m.db.session.add(carto)
    m.db.session.flush()
    refs, crees = set(), {}
    for o in prop:
        prefixe = CODES.get(o['cle'][0], 'PME') if o['cle'][0] != 'pme' else 'PME'
        ref = prochaine_reference(cid, prefixe, refs)
        refs.add(ref)
        r = m.Risque(reference=ref, intitule=o['intitule'], categorie=o['categorie'],
                     description=f"Proposé par le diagnostic express ({o['raison']}). Référentiel : {o['referentiel']}.",
                     cause_racine=o['cause'], consequences=o['consequences'], impact=IMPACT_TXT[o['impact']],
                     probabilite=PROBA_TXT[o['probabilite']], cartographie_id=carto.id, client_id=cid,
                     created_by=auteur_id, statut='actif')
        try:
            r.metadonnees = {'source': 'diagnostic_express', 'cle': list(o['cle']), 'importe_le': datetime.utcnow().isoformat()}
        except Exception:  # noqa: BLE001
            pass
        for meth in ('calculer_score_risque', 'calculer_niveau_criticite'):
            try:
                getattr(r, meth)()
            except Exception:  # noqa: BLE001
                pass
        m.db.session.add(r)
        m.db.session.flush()
        crees[o['cle']] = r
        if o['cle'][0] == 'pme':
            for n, (nom, type_, freq) in enumerate(CONTROLES_PME[o['cle'][1]], 1):
                m.db.session.add(m.DispositifMaitrise(reference=f'DM-{ref}-{n:03d}', nom=nom, type_dispositif=type_,
                                                      nature='Manuel', frequence=freq, statut='actif', risque_id=r.id,
                                                      client_id=cid, created_by=auteur_id,
                                                      description="Contrôle proposé par le diagnostic express : adaptez-le "
                                                                  "et désignez un responsable."))
        else:
            creer_controles(cid, r, o['intitule'], auteur_id)
    # plan d'action : les 5 risques prioritaires
    plans = []
    for i, a in enumerate(actions_prioritaires(prop), 1):
        risque = crees[prop[i - 1]['cle']]
        pa = m.PlanAction(reference=f"PA-DX{carto.id}-{i:02d}", nom=a['action'][:200], description=a['action'],
                          date_debut=auj, date_fin_prevue=auj + timedelta(days=90 if i <= 3 else 180), statut='en_attente',
                          pourcentage_realisation=0, priorite='haute' if i <= 3 else 'moyenne', risque_id=risque.id,
                          responsable_id=responsable, created_by=auteur_id, client_id=cid)
        m.db.session.add(pa)
        plans.append(pa)
    # indicateurs
    kris = []
    for cle, nom, unite, alerte, critique, sens in KRI_PROPOSES:
        r = crees.get(cle)
        if r is None or len(kris) >= 5:
            continue
        k = m.KRI(nom=nom, unite_mesure=unite, seuil_alerte=alerte, seuil_critique=critique, sens_evaluation_seuil=sens,
                  frequence_mesure='mensuelle', type_indicateur='kri', est_actif=True, client_id=cid, risque_id=r.id,
                  responsable_mesure_id=responsable, created_by=auteur_id,
                  description='Indicateur proposé par le diagnostic express.')
        m.db.session.add(k)
        kris.append(k)
    m.db.session.flush()
    return {'cartographie': carto, 'risques': list(crees.values()), 'plans': plans, 'kris': kris, 'proposition': prop}


@bp.route('/', methods=['GET', 'POST'])
@requis(CODE, DROIT)
def questionnaire(cid):
    import models as m
    historique = preferences(cid, 'diagnostic_express', {'executions': []}).get('executions') or []
    if request.method == 'POST':
        rep = {q: request.form.get(q) for q, _, _ in QUESTIONS}
        manquantes = [q for q, v in rep.items() if v not in REPONSES_VALIDES[q]]
        if manquantes:
            flash('Merci de répondre à toutes les questions.', 'warning')
            return render_template('egalyx/exc_diagnostic.html', questions=QUESTIONS, rep=rep, historique=historique,
                                   manquantes=manquantes)
        if request.form.get('etape') != 'creer':
            prop = proposer(rep)
            return render_template('egalyx/exc_diagnostic_apercu.html', rep=rep, prop=prop,
                                   actions=actions_prioritaires(prop), questions=QUESTIONS)
        res = appliquer(cid, rep, current_user.id)
        historique = (historique + [{'le': datetime.utcnow().isoformat(timespec='minutes'),
                                     'cartographie_id': res['cartographie'].id, 'reponses': rep,
                                     'nb_risques': len(res['risques'])}])[-20:]
        enregistrer_preferences(cid, 'diagnostic_express', {'executions': historique})
        journaliser('diagnostic_express', {'cartographie_id': res['cartographie'].id, 'risques': len(res['risques'])},
                    client_id=cid)
        m.db.session.commit()
        flash('Diagnostic terminé : cartographie, contrôles, plan d’action et indicateurs créés.', 'success')
        return redirect(url_for('diagnostic.synthese', carto_id=res['cartographie'].id))
    return render_template('egalyx/exc_diagnostic.html', questions=QUESTIONS, rep={}, historique=historique, manquantes=[])


@bp.route('/synthese/<int:carto_id>')
@requis(CODE, DROIT)
def synthese(cid, carto_id):
    import models as m
    hist = [h for h in (preferences(cid, 'diagnostic_express', {'executions': []}).get('executions') or [])
            if h.get('cartographie_id') == carto_id]
    carto = m.db.session.get(m.Cartographie, carto_id)
    if carto is None or carto.client_id != cid or not hist:
        abort(404)
    prop = proposer(hist[-1]['reponses'])
    risques = [r for r in m.Risque.query.filter_by(cartographie_id=carto_id).all() if r.client_id == cid]
    return render_template('egalyx/exc_diagnostic_synthese.html', carto=carto, prop=prop, actions=actions_prioritaires(prop),
                           risques=risques, nb_plans=len([p for p in m.PlanAction.query.filter_by(client_id=cid).all()
                                                          if (p.reference or '').startswith(f'PA-DX{carto_id}-')]),
                           date=hist[-1]['le'])


def enregistrer(app):
    app.register_blueprint(bp)
