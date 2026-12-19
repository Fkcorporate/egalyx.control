"""
Rapports et analyses (/rapports) — tableau de bord consolidé de tous les modules, avec exports PDF et Excel.

Avant : bouton « Exporter PDF » qui affichait « en cours de développement », courbe d'évolution aux valeurs
inventées (12, 19, 15…), risques presque tous « Sans direction », et seulement risques / KRI / processus.

Maintenant :
  - une section par module que l'utilisateur peut voir (risques, KRI/KPI, incidents, plans d'action, audit et
    recommandations, contrôle interne, veille réglementaire) ; un module sans droit n'apparaît ni à l'écran ni
    dans les exports ;
  - uniquement des chiffres calculés sur les données de l'organisation (aucune valeur écrite en dur) ;
  - le même contenu à l'écran, en PDF (ReportLab, toujours disponible) et en Excel (une feuille par module) ;
  - chaque bloc est calculé à part : si une table manque ou qu'un calcul échoue, ce bloc l'indique et le reste
    du rapport s'affiche.
"""
import base64
import io
import unicodedata
from collections import Counter, OrderedDict
from datetime import date, datetime, timedelta

NIVEAUX = ('Critique', 'Élevé', 'Moyen', 'Faible')
COULEURS_NIVEAU = {'Critique': '#C53030', 'Élevé': '#DD6B20', 'Moyen': '#D69E2E', 'Faible': '#2F855A', 'Non évalué': '#A0AEC0'}
TERMINES = ('termine', 'terminee', 'cloture', 'cloturee', 'clos', 'close', 'realise', 'realisee', 'ferme', 'fermee',
            'resolu', 'resolue', 'valide', 'validee', 'mis_en_oeuvre', 'implemente')
ANNULES = ('annule', 'annulee', 'rejete', 'rejetee', 'abandonne', 'abandonnee')


def _norm(v):
    return unicodedata.normalize('NFKD', str(v or '')).encode('ascii', 'ignore').decode().lower().strip().replace(' ', '_')


def _jour(v):
    if v is None:
        return None
    return v.date() if isinstance(v, datetime) else v


def _fmt_date(v):
    v = _jour(v)
    return v.strftime('%d/%m/%Y') if v else '—'


def _mois(n=12, aujourdhui=None):
    """Les n derniers mois, du plus ancien au plus récent : [(annee, mois, 'janv. 26'), …]."""
    noms = ('janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.')
    a = aujourdhui or date.today()
    out = []
    y, m = a.year, a.month
    for _ in range(n):
        out.append((y, m, f'{noms[m - 1]} {str(y)[2:]}'))
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    return list(reversed(out))


def _par_mois(dates, mois):
    c = Counter((d.year, d.month) for d in (_jour(x) for x in dates) if d)
    return [c.get((y, m), 0) for y, m, _ in mois]


def _nom(u):
    if u is None:
        return '—'
    from egalyx.commun import nom_personne
    return nom_personne(u, '—')


def _responsable(obj, M):
    u = getattr(obj, 'responsable', None)
    if u is None and getattr(obj, 'responsable_id', None):
        try:
            u = M.db.session.get(M.User, obj.responsable_id)
        except Exception:  # noqa: BLE001
            u = None
    return _nom(u)


def _ref_risque(k, M):
    r = getattr(k, 'risque', None)
    if r is None and getattr(k, 'risque_id', None):
        try:
            r = M.db.session.get(M.Risque, k.risque_id)
        except Exception:  # noqa: BLE001
            r = None
    return getattr(r, 'reference', None) or '—'


def _section(cle, titre, icone):
    return OrderedDict(cle=cle, titre=titre, icone=icone, kpis=[], tableaux=[], graphiques=[], notes=[], erreur=None)


# ------------------------------------------------------------------------------------------------ calculs par module
def _risques(q, M, mois, auj):
    import cotation as cotation_regle
    from utils import generer_matrice_risques
    s = _section('risques', 'Risques', 'fa-triangle-exclamation')
    risques = q(M.Risque).filter_by(is_archived=False).all()
    ids = [r.id for r in risques]
    derniere = {}
    dates_eval = []
    if ids:
        for e in M.EvaluationRisque.query.filter(M.EvaluationRisque.risque_id.in_(ids)) \
                .order_by(M.EvaluationRisque.created_at.asc()).all():
            derniere[e.risque_id] = e
            dates_eval.append(e.created_at)
    cot = {rid: cotation_regle.depuis_evaluation(e) for rid, e in derniere.items()}
    niveaux = Counter()
    for r in risques:
        c = cot.get(r.id)
        niveaux[c['niveau_net'] if c and c['evalue'] else 'Non évalué'] += 1
    evalues = sum(v for k, v in niveaux.items() if k != 'Non évalué')
    s['kpis'] = [('Risques suivis', len(risques), None),
                 ('Risques évalués', f"{evalues} / {len(risques)}", None),
                 ('Élevés ou critiques (net)', niveaux['Élevé'] + niveaux['Critique'], 'danger' if niveaux['Critique'] else 'warning'),
                 ('Évaluations sur 30 jours', sum(1 for d in dates_eval if d and d >= datetime.now() - timedelta(days=30)), None)]
    s['graphiques'].append(dict(id='g_niveaux', type='doughnut', titre='Niveau de risque net',
                                libelles=[n for n in NIVEAUX + ('Non évalué',) if niveaux.get(n)],
                                valeurs=[niveaux[n] for n in NIVEAUX + ('Non évalué',) if niveaux.get(n)],
                                couleurs=[COULEURS_NIVEAU[n] for n in NIVEAUX + ('Non évalué',) if niveaux.get(n)]))
    s['graphiques'].append(dict(id='g_evaluations', type='bar', titre='Évaluations réalisées par mois',
                                libelles=[m[2] for m in mois], valeurs=_par_mois(dates_eval, mois), couleurs=['#2B6CB0']))
    lignes = []
    for r in risques:
        c = cot.get(r.id)
        if c and c['evalue']:
            lignes.append((c['score_net'] or 0, [r.reference or '', r.intitule or '', r.categorie or '—',
                                                  getattr(r, 'direction_nom', None) or '—', c['score_brut'] if c['score_brut'] is not None else '—',
                                                  c['score_net'] if c['score_net'] is not None else '—', c['niveau_net']]))
    lignes.sort(key=lambda x: -x[0])
    s['tableaux'].append(dict(titre='Les 10 risques les plus élevés (après contrôles)',
                              entetes=['Réf.', 'Risque', 'Catégorie', 'Direction', 'Score brut', 'Score net', 'Niveau net'],
                              lignes=[l for _, l in lignes[:10]], vide='Aucun risque évalué.', niveau_col=6))
    par_cat = {}
    for r in risques:
        d = par_cat.setdefault(r.categorie or 'Non classé', Counter())
        c = cot.get(r.id)
        d['total'] += 1
        d[c['niveau_net'] if c and c['evalue'] else 'Non évalué'] += 1
    s['tableaux'].append(dict(titre='Répartition par catégorie', entetes=['Catégorie', 'Risques', 'Critiques', 'Élevés', 'Moyens', 'Faibles', 'Non évalués'],
                              lignes=[[k, v['total'], v['Critique'], v['Élevé'], v['Moyen'], v['Faible'], v['Non évalué']]
                                      for k, v in sorted(par_cat.items(), key=lambda x: -x[1]['total'])], vide='Aucun risque.'))
    par_dir = {}
    for r in risques:
        d = par_dir.setdefault(getattr(r, 'direction_nom', None) or 'Sans direction', {'n': 0, 'scores': [], 'crit': 0})
        d['n'] += 1
        c = cot.get(r.id)
        if c and c['evalue']:
            d['scores'].append(c['score_net'] or 0)
            d['crit'] += c['niveau_net'] in ('Élevé', 'Critique')
    s['tableaux'].append(dict(titre='Synthèse par direction', entetes=['Direction', 'Risques', 'Score net moyen', 'Élevés ou critiques'],
                              lignes=[[k, v['n'], round(sum(v['scores']) / len(v['scores']), 1) if v['scores'] else '—', v['crit']]
                                      for k, v in sorted(par_dir.items(), key=lambda x: (-x[1]['crit'], -x[1]['n']))], vide='Aucun risque.'))
    s['matrice'] = None
    if derniere:
        try:
            s['matrice'] = generer_matrice_risques(list(derniere.values()), 'classique')
        except Exception:  # noqa: BLE001
            s['notes'].append("La matrice n'a pas pu être dessinée.")
    s['_ids_risques'] = set(ids)
    return s


def etat_indicateur(k, valeur):
    """Même règle que KRI.get_etat_alerte (models.py) : seuils, sens d'évaluation, libellés KRI ou KPI."""
    if valeur is None:
        return 'inconnu'
    kpi = k.type_indicateur == 'kpi'
    bas = k.sens_evaluation_seuil == 'inferieur'
    depasse = (lambda seuil: valeur <= seuil) if bas else (lambda seuil: valeur >= seuil)
    if k.seuil_critique is not None and depasse(k.seuil_critique):
        return 'hors_cible' if kpi else 'critique'
    if k.seuil_alerte is not None and depasse(k.seuil_alerte):
        return 'sous_performance' if kpi else 'alerte'
    return 'dans_cible' if kpi else 'normal'


def _kri(q, M, mois, auj, ids_risques):
    s = _section('kri', 'Indicateurs (KRI et KPI)', 'fa-chart-line')
    kris = q(M.KRI).filter_by(est_actif=True).all()
    dernieres = {}
    if kris:
        for m in M.MesureKRI.query.filter(M.MesureKRI.kri_id.in_([k.id for k in kris])).all():
            if m.date_mesure and (m.kri_id not in dernieres or m.date_mesure > dernieres[m.kri_id].date_mesure):
                dernieres[m.kri_id] = m
    etats = Counter()
    alertes = []
    for k in kris:
        m = dernieres.get(k.id)
        etat = etat_indicateur(k, m.valeur) if m else 'sans_mesure'
        etats[etat] += 1
        if etat in ('alerte', 'critique', 'sous_performance', 'hors_cible'):
            alertes.append([k.nom or '', 'KPI' if k.type_indicateur == 'kpi' else 'KRI',
                            _ref_risque(k, M) if ids_risques is not None else '—',
                            f"{m.valeur:g} {k.unite_mesure or ''}".strip(),
                            '—' if k.seuil_alerte is None else f"{k.seuil_alerte:g}", '—' if k.seuil_critique is None else f"{k.seuil_critique:g}",
                            {'critique': 'Critique', 'alerte': 'Alerte', 'hors_cible': 'Hors cible', 'sous_performance': 'Sous la cible'}[etat],
                            _fmt_date(m.date_mesure)])
    anciens = sum(1 for k in kris if dernieres.get(k.id) and _jour(dernieres[k.id].date_mesure) < auj - timedelta(days=95))
    couverts = {k.risque_id for k in kris if k.risque_id and k.type_indicateur != 'kpi'} & (ids_risques or set())
    s['kpis'] = [('Indicateurs actifs', len(kris), None),
                 ('En alerte ou critiques', etats['alerte'] + etats['critique'] + etats['hors_cible'] + etats['sous_performance'],
                  'danger' if etats['critique'] or etats['hors_cible'] else None),
                 ('Sans aucune mesure', etats['sans_mesure'], 'warning' if etats['sans_mesure'] else None),
                 ('Risques couverts par un KRI', f"{round(100 * len(couverts) / len(ids_risques)) if ids_risques else 0} %", None)]
    if ids_risques is None:
        s['kpis'].pop()
    if anciens:
        s['notes'].append(f"{anciens} indicateur(s) n'ont pas été mesurés depuis plus de 3 mois.")
    alertes.sort(key=lambda l: (l[6] not in ('Critique', 'Hors cible'), l[0]))
    s['tableaux'].append(dict(titre='Indicateurs en alerte', entetes=['Indicateur', 'Type', 'Risque', 'Dernière valeur', "Seuil d'alerte",
                                                                        'Seuil critique', 'État', 'Mesuré le'],
                              lignes=alertes, vide='Aucun indicateur en alerte.'))
    return s


def _incidents(q, M, mois, auj):
    s = _section('incidents', 'Incidents', 'fa-bolt')
    debut = datetime.combine(auj.replace(day=1), datetime.min.time()) - timedelta(days=335)
    tous = q(M.Incident).all()
    recents = [i for i in tous if (i.date_occurrence or i.created_at) and (i.date_occurrence or i.created_at) >= debut]
    ouverts = [i for i in tous if _norm(i.statut) in ('ouvert', 'en_cours', 'en_attente_approbation', 'nouveau')]
    cout = sum((i.impact_financier_reel if i.impact_financier_reel is not None else (i.cout_estime or 0)) for i in recents)
    grav = Counter(_norm(i.gravite) or 'non_renseignee' for i in recents)
    graves = [i for i in recents if _norm(i.gravite) in ('critique', 'majeure', 'elevee', 'haute', 'grave')]
    s['kpis'] = [('Incidents sur 12 mois', len(recents), None), ('Incidents ouverts', len(ouverts), 'warning' if ouverts else None),
                 ('Graves ou critiques (12 mois)', len(graves), 'danger' if graves else None),
                 ('Coût sur 12 mois', f"{cout:,.0f}".replace(',', ' ') if cout else '0', None)]
    s['graphiques'].append(dict(id='g_incidents', type='bar', titre='Incidents déclarés par mois', libelles=[m[2] for m in mois],
                                valeurs=_par_mois([i.date_occurrence or i.created_at for i in recents], mois), couleurs=['#C53030']))
    s['tableaux'].append(dict(titre='Répartition par gravité (12 mois)', entetes=['Gravité', 'Incidents'],
                              lignes=[[k.replace('_', ' ').capitalize(), v] for k, v in grav.most_common()], vide='Aucun incident.'))
    ouverts.sort(key=lambda i: (i.date_occurrence or i.created_at or datetime.min))
    s['tableaux'].append(dict(titre='Incidents encore ouverts', entetes=['Réf.', 'Incident', 'Gravité', 'Statut', 'Survenu le'],
                              lignes=[[i.reference or '', i.titre or '', (i.gravite or '—').capitalize(), (i.statut or '').replace('_', ' '),
                                       _fmt_date(i.date_occurrence or i.created_at)] for i in ouverts[:15]],
                              vide='Aucun incident ouvert.'))
    return s


def _plans(q, M, mois, auj):
    s = _section('plans', "Plans d'action", 'fa-list-check')
    plans = q(M.PlanAction).filter(M.PlanAction.is_archived == False).all()  # noqa: E712
    termines = [p for p in plans if _norm(p.statut) in TERMINES]
    actifs = [p for p in plans if _norm(p.statut) not in TERMINES + ANNULES]
    retard = [p for p in actifs if _jour(p.date_fin_prevue) and _jour(p.date_fin_prevue) < auj]
    base = len(plans) - sum(1 for p in plans if _norm(p.statut) in ANNULES)
    avancement = [p.pourcentage_realisation or 0 for p in actifs]
    s['kpis'] = [('Actions en cours', len(actifs), None), ('Actions en retard', len(retard), 'danger' if retard else None),
                 ('Taux de réalisation', f"{round(100 * len(termines) / base) if base else 0} %", None),
                 ('Avancement moyen des actions en cours', f"{round(sum(avancement) / len(avancement)) if avancement else 0} %", None)]
    retard.sort(key=lambda p: _jour(p.date_fin_prevue))
    s['tableaux'].append(dict(titre='Actions en retard', entetes=['Réf.', 'Action', 'Responsable', 'Échéance', 'Retard (jours)', 'Avancement'],
                              lignes=[[p.reference or '', p.nom or '', _responsable(p, M), _fmt_date(p.date_fin_prevue),
                                       (auj - _jour(p.date_fin_prevue)).days, f"{p.pourcentage_realisation or 0} %"] for p in retard[:20]],
                              vide='Aucune action en retard.'))
    return s


def _audit(q, M, mois, auj):
    """Missions d'audit : réservé aux auditeurs (can_manage_audit)."""
    s = _section('audit', "Missions d'audit interne", 'fa-magnifying-glass-chart')
    audits = q(M.Audit).filter(M.Audit.is_archived == False).all()  # noqa: E712
    an = auj.year
    statuts = Counter((a.statut or 'non renseigné').replace('_', ' ') for a in audits)
    termines_annee = [a for a in audits if _norm(a.statut) in TERMINES and (_jour(a.date_fin_reelle) or _jour(a.date_fin_prevue) or date.min).year == an]
    prevus_annee = [a for a in audits if (_jour(a.date_debut_prevue) or _jour(a.date_fin_prevue) or date.min).year == an]
    en_cours = [a for a in audits if _norm(a.statut) not in TERMINES + ANNULES]
    s['kpis'] = [(f'Missions prévues en {an}', len(prevus_annee), None), (f'Missions terminées en {an}', len(termines_annee), None),
                 ('Missions non clôturées', len(en_cours), None)]
    s['tableaux'].append(dict(titre='Missions par statut', entetes=['Statut', 'Missions'],
                              lignes=[[k.capitalize(), v] for k, v in statuts.most_common()], vide='Aucune mission.'))
    return s


def _recommandations(q, M, mois, auj):
    """Suivi des recommandations : auditeurs et personnes habilitées au registre des recommandations."""
    s = _section('recommandations', 'Recommandations', 'fa-clipboard-check')
    recos = q(M.Recommandation).all()
    recos_utiles = [r for r in recos if _norm(r.statut) not in ANNULES]
    recos_closes = [r for r in recos_utiles if _norm(r.statut) in TERMINES]
    recos_retard = [r for r in recos_utiles if r not in recos_closes and _jour(r.date_echeance) and _jour(r.date_echeance) < auj]
    s['kpis'] = [('Recommandations ouvertes', len(recos_utiles) - len(recos_closes), None),
                 ('Recommandations en retard', len(recos_retard), 'danger' if recos_retard else None),
                 ('Taux de mise en œuvre', f"{round(100 * len(recos_closes) / len(recos_utiles)) if recos_utiles else 0} %", None)]
    recos_retard.sort(key=lambda r: _jour(r.date_echeance))
    s['tableaux'].append(dict(titre='Recommandations en retard', entetes=['Réf.', 'Recommandation', 'Responsable', 'Échéance', 'Retard (jours)'],
                              lignes=[[r.reference or '', (getattr(r, 'titre', None) or r.description or '')[:160],
                                       _responsable(r, M), _fmt_date(r.date_echeance), (auj - _jour(r.date_echeance)).days]
                                      for r in recos_retard[:20]], vide='Aucune recommandation en retard.'))
    return s


def _controle(q, M, mois, auj):
    s = _section('controle', 'Contrôle interne', 'fa-shield-halved')
    disp = q(M.DispositifMaitrise).filter(M.DispositifMaitrise.is_archived == False).all()  # noqa: E712
    actifs = [d for d in disp if _norm(d.statut) in ('', 'actif', 'en_place', 'operationnel', 'en_vigueur')]
    eff = [d.efficacite_reelle for d in disp if d.efficacite_reelle is not None]
    a_verifier = [d for d in actifs if not d.date_derniere_verification or _jour(d.date_derniere_verification) < auj - timedelta(days=365)]
    camp = []
    try:
        camp = q(M.CampagneControle).filter(M.CampagneControle.is_archived == False).all()  # noqa: E712
    except Exception:  # noqa: BLE001
        M.db.session.rollback()
    s['kpis'] = [('Contrôles (dispositifs) actifs', len(actifs), None),
                 ('Efficacité réelle moyenne', f"{round(sum(eff) / len(eff))} %" if eff else '—', None),
                 ('Non vérifiés depuis plus d’un an', len(a_verifier), 'warning' if a_verifier else None),
                 ('Campagnes de contrôle', len(camp), None)]
    st = Counter((c.statut or 'non renseigné').replace('_', ' ') for c in camp)
    s['tableaux'].append(dict(titre='Campagnes de contrôle par statut', entetes=['Statut', 'Campagnes'],
                              lignes=[[k.capitalize(), v] for k, v in st.most_common()], vide='Aucune campagne de contrôle.'))
    return s


def _veille(q, M, mois, auj):
    s = _section('veille', 'Veille réglementaire', 'fa-scale-balanced')
    textes = q(M.VeilleReglementaire).filter(M.VeilleReglementaire.is_archived == False).all()  # noqa: E712
    prochains = sorted([t for t in textes if _jour(t.date_application) and auj <= _jour(t.date_application) <= auj + timedelta(days=90)],
                       key=lambda t: _jour(t.date_application))
    st = Counter((t.statut or 'non renseigné').replace('_', ' ') for t in textes)
    s['kpis'] = [('Textes suivis', len(textes), None), ("Entrent en application sous 90 jours", len(prochains), 'warning' if prochains else None)]
    s['tableaux'].append(dict(titre='Textes par statut', entetes=['Statut', 'Textes'], lignes=[[k.capitalize(), v] for k, v in st.most_common()],
                              vide='Aucun texte suivi.'))
    s['tableaux'].append(dict(titre='Textes qui entrent en application sous 90 jours', entetes=['Réf.', 'Texte', "Date d'application"],
                              lignes=[[t.reference or '', (t.titre or '')[:160], _fmt_date(t.date_application)] for t in prochains],
                              vide='Aucun texte dans les 90 prochains jours.'))
    return s


# (clé, permissions qui donnent accès au module — une seule suffit —, fonction).
# Ce sont les MÊMES permissions que celles qui ouvrent le module dans le menu : le rapport ne montre jamais plus que ce
# que l'utilisateur voit déjà ailleurs (séparation audit interne / contrôle interne / risques).
PERM_RISQUES = ('can_manage_risks',)
PERM_CONTROLE = ('can_manage_campaigns', 'can_view_campaigns', 'can_conduct_campaigns',
                 'can_manage_controle_interne_n2', 'can_view_controle_interne_n2')
MODULES = [('risques', PERM_RISQUES, _risques),
           ('kri', ('can_manage_kri',), _kri),
           ('incidents', ('can_manage_incidents', 'can_view_incidents'), _incidents),
           ('plans', ('can_manage_action_plans', 'can_view_action_plans'), _plans),
           ('audit', ('can_manage_audit',), _audit),
           ('recommandations', ('can_manage_audit', 'can_view_recommandations', 'can_manage_recommandations'), _recommandations),
           ('controle', PERM_CONTROLE, _controle),
           ('veille', ('can_manage_regulatory',), _veille)]
TITRES = {'risques': 'Risques', 'kri': 'Indicateurs (KRI et KPI)', 'incidents': 'Incidents', 'plans': "Plans d'action",
          'audit': "Missions d'audit interne", 'recommandations': 'Recommandations', 'controle': 'Contrôle interne',
          'veille': 'Veille réglementaire'}


def _autorise(user, perms):
    """Vrai si l'utilisateur a au moins une des permissions. Aucune permission = refusé (jamais d'accès par défaut)."""
    if getattr(user, 'role', None) == 'super_admin':
        return True
    if not perms:
        return False
    if isinstance(perms, str):
        perms = (perms,)
    for p in perms:
        try:
            if user.has_permission(p):
                return True
        except Exception:  # noqa: BLE001
            continue
    return False


def peut_exporter(user):
    """Les exports PDF / Excel font sortir les données de l'outil : permission d'export requise."""
    return _autorise(user, ('can_export_data',))


def collecter(user, filtre, aujourdhui=None):
    """filtre(Modele) -> requête limitée à l'organisation (get_client_filter d'app.py, ou équivalent en test)."""
    import models as M
    auj = aujourdhui or date.today()
    mois = _mois(12, auj)
    sections = []
    # Sans droit sur les risques, les KRI ne montrent ni le risque rattaché ni le taux de couverture.
    ids_risques = set() if _autorise(user, PERM_RISQUES) else None
    for cle, perm, f in MODULES:
        if not _autorise(user, perm):
            continue
        try:
            s = f(filtre, M, mois, auj, ids_risques) if cle == 'kri' else f(filtre, M, mois, auj)
            if cle == 'risques':
                ids_risques = s.pop('_ids_risques', set())
            s.pop('_ids_risques', None)
        except Exception as e:  # noqa: BLE001 — un module en panne n'empêche pas le reste du rapport
            try:
                M.db.session.rollback()
            except Exception:  # noqa: BLE001
                pass
            s = _section(cle, TITRES[cle], 'fa-circle-exclamation')
            s['erreur'] = "Ce module n'a pas pu être calculé."
            import logging
            logging.getLogger('egalyx.rapports').exception('rapport %s : %s', cle, e)
        sections.append(s)
    return {'sections': sections, 'genere_le': datetime.now(), 'periode': f"{mois[0][2]} – {mois[-1][2]}"}


# ------------------------------------------------------------------------------------------------ exports
def excel(rapport, organisation=''):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    wb = Workbook()
    ws = wb.active
    ws.title = 'Synthèse'
    gras, titre = Font(bold=True), Font(bold=True, size=14)
    entete = PatternFill('solid', fgColor='1E3A5F')
    ws['A1'] = f"Rapports et analyses{(' — ' + organisation) if organisation else ''}"
    ws['A1'].font = titre
    ws['A2'] = f"Généré le {rapport['genere_le']:%d/%m/%Y à %H:%M} · flux sur 12 mois : {rapport['periode']}"
    r = 4
    for s in rapport['sections']:
        ws.cell(r, 1, s['titre']).font = Font(bold=True, size=12)
        r += 1
        if s['erreur']:
            ws.cell(r, 1, s['erreur'])
            r += 2
            continue
        for lib, val, _ton in s['kpis']:
            ws.cell(r, 1, lib)
            ws.cell(r, 2, val).font = gras
            r += 1
        r += 1
    ws.column_dimensions['A'].width = 44
    ws.column_dimensions['B'].width = 18
    for s in rapport['sections']:
        if s['erreur']:
            continue
        f = wb.create_sheet(s['titre'][:31].replace("'", ' ').replace('/', '-'))
        ligne = 1
        f.cell(ligne, 1, s['titre']).font = titre
        ligne += 2
        for note in s['notes']:
            f.cell(ligne, 1, note).font = Font(italic=True)
            ligne += 1
        largeurs = {}
        for t in s['tableaux']:
            f.cell(ligne, 1, t['titre']).font = Font(bold=True, size=12)
            ligne += 1
            for j, e in enumerate(t['entetes'], 1):
                c = f.cell(ligne, j, e)
                c.font = Font(bold=True, color='FFFFFF')
                c.fill = entete
                largeurs[j] = max(largeurs.get(j, 0), len(str(e)))
            ligne += 1
            if not t['lignes']:
                f.cell(ligne, 1, t['vide']).font = Font(italic=True, color='666666')
                ligne += 1
            for row in t['lignes']:
                for j, v in enumerate(row, 1):
                    c = f.cell(ligne, j, v)
                    c.alignment = Alignment(wrap_text=True, vertical='top')
                    largeurs[j] = max(largeurs.get(j, 0), min(len(str(v)), 60))
                ligne += 1
            ligne += 1
        for j, w in largeurs.items():
            f.column_dimensions[get_column_letter(j)].width = max(10, w + 2)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def pdf(rapport, organisation=''):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.platypus import Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    from xml.sax.saxutils import escape
    from egalyx.pdf_tableaux import tableau_pdf

    taille = landscape(A4)
    largeur = taille[0] - 30 * mm
    st = getSampleStyleSheet()
    h1 = ParagraphStyle('h1', parent=st['Title'], fontSize=20, leading=24, alignment=0, textColor=colors.HexColor('#0F172A'))
    h2 = ParagraphStyle('h2', parent=st['Heading2'], fontSize=14, textColor=colors.HexColor('#1E3A5F'), spaceBefore=4, spaceAfter=6)
    h3 = ParagraphStyle('h3', parent=st['Heading4'], fontSize=10.5, textColor=colors.HexColor('#334155'), spaceBefore=8, spaceAfter=4)
    petit = ParagraphStyle('petit', parent=st['Normal'], fontSize=9, textColor=colors.HexColor('#64748B'))
    normal = ParagraphStyle('n', parent=st['Normal'], fontSize=9.5)
    libelle_kpi = ParagraphStyle('lk', parent=normal, fontSize=8, leading=10, textColor=colors.HexColor('#64748B'))
    valeur_kpi = ParagraphStyle('vk', parent=normal, fontSize=16, leading=20, spaceBefore=2)
    tons = {'danger': '#C53030', 'warning': '#B7791F', None: '#0F172A'}

    def pied(c, doc):
        c.saveState()
        c.setFont('Helvetica', 8)
        c.setFillColor(colors.HexColor('#64748B'))
        c.drawString(15 * mm, 8 * mm, f"Rapports et analyses{(' — ' + organisation) if organisation else ''} · {rapport['genere_le']:%d/%m/%Y}")
        c.drawRightString(taille[0] - 15 * mm, 8 * mm, f"Page {doc.page}")
        c.restoreState()

    elements = [Paragraph('Rapports et analyses', h1),
                Paragraph(escape(organisation or ''), h2) if organisation else Spacer(1, 2),
                Paragraph(f"Généré le {rapport['genere_le']:%d/%m/%Y à %H:%M} · flux sur 12 mois : {escape(rapport['periode'])}", petit),
                Spacer(1, 8)]
    # page de synthèse : tous les indicateurs clés
    for s in rapport['sections']:
        if s['erreur']:
            elements.append(Paragraph(f"<b>{escape(s['titre'])}</b> : {escape(s['erreur'])}", normal))
            continue
        cellules = [[[Paragraph(escape(l), libelle_kpi),
                      Paragraph(f'<font color="{tons.get(t, "#0F172A")}"><b>{escape(str(v))}</b></font>', valeur_kpi)]
                     for l, v, t in s['kpis']]]
        n = max(len(cellules[0]), 1)
        t = Table(cellules, colWidths=[largeur / n] * n)
        t.setStyle(TableStyle([('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
                               ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
                               ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
                               ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
        elements.append(KeepTogether([Paragraph(escape(s['titre']), h3), t]))
    # détail par module
    for s in rapport['sections']:
        if s['erreur']:
            continue
        elements += [PageBreak(), Paragraph(escape(s['titre']), h2)]
        for note in s['notes']:
            elements.append(Paragraph(escape(note), petit))
        if s.get('matrice'):
            img = Image(io.BytesIO(base64.b64decode(s['matrice'])))
            ratio = img.imageHeight / float(img.imageWidth)
            w = min(largeur, 158 * mm / ratio)
            img.drawWidth, img.drawHeight = w, w * ratio
            elements += [Paragraph('Matrice des risques (niveau net)', h3), img, PageBreak()]
        for tab in s['tableaux']:
            bloc = [Paragraph(escape(tab['titre']), h3)]
            if tab['lignes']:
                tt = tableau_pdf([tab['entetes']] + [[str(v) for v in l] for l in tab['lignes']], largeur=largeur, taille=8.5)
                style = [('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E2E8F0')),
                         ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CBD5E1')), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                         ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')])]
                tt.setStyle(TableStyle(style))
                bloc.append(tt)
            else:
                bloc.append(Paragraph(escape(tab['vide']), petit))
            elements += bloc if tab['lignes'] else [KeepTogether(bloc)]
            elements.append(Spacer(1, 6))
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=taille, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=14 * mm, bottomMargin=14 * mm,
                            title='Rapports et analyses', author='Egalyx')
    doc.build(elements, onFirstPage=pied, onLaterPages=pied)
    return buf.getvalue()
