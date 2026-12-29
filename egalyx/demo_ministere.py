"""
egalyx/demo_ministere.py — démonstration « administration publique avec réseau régional ».

« Ministère du Budget (démonstration) » : administration fictive en Côte d'Ivoire, organisée en
administration centrale + 5 directions régionales (chacune avec 2 services). Elle montre :
  - la structure pays → pôle → direction régionale → service, et l'organigramme avec bloc de gouvernance ;
  - le cloisonnement : un directeur régional ne voit que sa région, un agent que son service ;
  - la QUALITÉ région par région : un plan qualité national + un plan par direction régionale
    (objectifs, indicateurs, maturité, revues), une même grille d'audit qualité appliquée à chaque région,
    des audits qualité, non-conformités, actions d'amélioration, revues de direction et formations ;
  - des indicateurs de performance par région (délai de traitement, satisfaction des usagers) sur 6 mois ;
  - les risques du secteur public par région (évaluations différentes d'une région à l'autre) ;
  - une inspection (audit) d'une direction régionale avec constatations et recommandations ;
  - l'e-learning : module ouvert, formations du secteur public installées, parcours finances publiques ciblé par fonction,
    une campagne en retard, une formation corrective lancée suite à une non-conformité ;
  - le contrôle budgétaire : module attribué, 3 programmes, export d'exécution fictif contrôlé (anomalies placées),
    indicateurs par programme, cartographie des risques budgétaires ;
  - le contrôle interne budgétaire : risques budgétaires évalués à partir des anomalies, dispositifs évalués,
    plans d’action et campagne de contrôle terminée.

Toutes les données (noms, chiffres, constats) sont fictives. Même mécanique que egalyx/demo.py :
chaque partie dans sa propre transaction imbriquée ; une partie qui échoue n'empêche pas les autres.
"""
import random
from datetime import date, datetime, timedelta

from egalyx.demo import _mot_de_passe
from egalyx.localisation import aujourdhui as _aujourdhui

NOM = 'Ministère du Budget (démonstration)'

# (nom de la région, profil) — le profil règle les chiffres pour que les régions se distinguent
REGIONS = [
    ('Direction régionale d’Abidjan-Nord', 'bon'),
    ('Direction régionale de Bouaké', 'moyen'),
    ('Direction régionale de Korhogo', 'faible'),
    ('Direction régionale de San-Pédro', 'excellent'),
    ('Direction régionale de Daloa', 'nouveau'),
]
SERVICES_REGION = ('Service des opérations budgétaires', 'Service accueil et relations usagers')
CENTRALES = ('Direction de la qualité et de la performance', 'Inspection générale', 'Direction des affaires financières')

# chiffres par profil : délai de traitement (jours) et satisfaction (%) sur 6 mois, maturité, taux de conformité
PROFILS = {
    'excellent': {'delai': [7, 7, 6, 6, 5, 5], 'satisf': [86, 88, 89, 90, 91, 92], 'maturite': '4', 'conf': 92, 'nc': 1, 'decalage': -1},
    'bon':       {'delai': [10, 9, 9, 8, 8, 7], 'satisf': [80, 81, 83, 84, 85, 86], 'maturite': '3', 'conf': 84, 'nc': 2, 'decalage': 0},
    'moyen':     {'delai': [12, 12, 11, 12, 11, 10], 'satisf': [75, 74, 77, 78, 78, 80], 'maturite': '3', 'conf': 71, 'nc': 3, 'decalage': 0},
    'faible':    {'delai': [14, 15, 16, 17, 18, 19], 'satisf': [72, 70, 68, 66, 65, 63], 'maturite': '2', 'conf': 58, 'nc': 4, 'decalage': 1},
    'nouveau':   {'delai': [13, 12, 12, 11, 11, 11], 'satisf': [74, 75, 76, 76, 77, 78], 'maturite': '2', 'conf': None, 'nc': 0, 'decalage': 0},
}

QUESTIONS_GRILLE = [
    ("Les procédures de traitement des dossiers sont-elles écrites, à jour et accessibles aux agents ?", "Procédures datées de moins de 2 ans", 2),
    ("Les délais de traitement sont-ils mesurés chaque mois ?", "Tableau de suivi mensuel", 2),
    ("Les réclamations des usagers sont-elles enregistrées et traitées dans les délais ?", "Registre des réclamations, délai ≤ 15 jours", 3),
    ("Une enquête de satisfaction des usagers est-elle réalisée au moins une fois par an ?", "Rapport d’enquête", 1),
    ("Les pièces justificatives des opérations budgétaires sont-elles complètes et classées ?", "Échantillon de 20 dossiers", 3),
    ("Les habilitations au système de gestion budgétaire sont-elles revues ?", "Revue semestrielle signée", 2),
    ("Les agents ont-ils été formés aux procédures en vigueur ?", "Feuilles de présence, plan de formation", 1),
    ("Les non-conformités des audits précédents sont-elles corrigées ?", "Actions closes avec vérification", 3),
    ("La revue de direction qualité a-t-elle été tenue dans les délais ?", "Compte rendu de revue", 2),
    ("L’accueil des usagers est-il organisé (affichage, horaires, file d’attente) ?", "Constat sur place", 1),
]

NC_TYPES = [
    ("Réclamations d’usagers non traitées dans le délai de 15 jours", 'majeure'),
    ("Dossiers de dépenses sans pièce justificative complète", 'majeure'),
    ("Procédure d’accueil des usagers non mise à jour", 'mineure'),
    ("Revue des habilitations au système budgétaire non réalisée", 'majeure'),
]


def _sur(m, nom):
    """Classe du modèle si elle existe dans cette version, sinon None."""
    return getattr(m, nom, None)


def creer_demo_ministere(db, graine=11):
    """Crée l'administration de démonstration. Retourne (client, identifiants, rapport)."""
    import models as M
    hasard = random.Random(graine)
    maintenant = datetime.utcnow()
    aujourd_hui = _aujourdhui()
    an = aujourd_hui.year
    rapport = []

    n = 1
    while M.Client.query.filter_by(reference=f'DEMO{n:02d}').first():
        n += 1
    ref = f'DEMO{n:02d}'
    client = M.Client(nom=NOM, reference=ref, contact_nom='Cellule qualité',
                      contact_email=f'contact.{ref.lower()}@exemple.invalid', is_active=True,
                      date_activation=maintenant, date_expiration=maintenant + timedelta(days=365))
    db.session.add(client)
    db.session.flush()
    cid = client.id
    ctx = {}

    def etape(nom, fonction):
        sp = db.session.begin_nested()
        try:
            res = fonction()
            sp.commit()
            rapport.append((nom, True, res))
        except Exception as e:  # noqa: BLE001
            sp.rollback()
            rapport.append((nom, False, f'{type(e).__name__} : {e}'[:300]))

    # ---------------------------------------------------------------- organisation
    def organisation():
        pays = M.Pays(nom="Côte d'Ivoire", code='CIV', client_id=cid)
        db.session.add(pays); db.session.flush()
        centrale = M.Pole(nom='Administration centrale', pays_id=pays.id, client_id=cid, couleur='#1A3C6B')
        reseau = M.Pole(nom='Réseau régional', pays_id=pays.id, client_id=cid, couleur='#0f766e')
        db.session.add_all([centrale, reseau]); db.session.flush()
        dirs_c = {}
        for nom in CENTRALES:
            d = M.Direction(nom=nom, pole_id=centrale.id, client_id=cid, is_active=True)
            db.session.add(d); db.session.flush(); dirs_c[nom] = d
        regions = []
        for nom, profil in REGIONS:
            d = M.Direction(nom=nom, pole_id=reseau.id, client_id=cid, is_active=True,
                            description='Direction régionale fictive (démonstration).')
            db.session.add(d); db.session.flush()
            svcs = []
            for s_nom in SERVICES_REGION:
                s = M.Service(nom=s_nom, direction_id=d.id, client_id=cid, is_active=True)
                db.session.add(s); db.session.flush(); svcs.append(s)
            regions.append({'nom': nom, 'court': nom.split(' de ')[-1].split(' d’')[-1], 'profil': profil,
                            'direction': d, 'services': svcs})
        ctx.update(pays=pays, centrale=centrale, reseau=reseau, dirs_c=dirs_c, regions=regions)
        return f'2 pôles, {len(CENTRALES)} directions centrales, {len(regions)} directions régionales, {2 * len(regions)} services'
    etape('Organisation', organisation)

    # ---------------------------------------------------------------- utilisateurs et périmètres
    identifiants = []
    QUAL = {'can_view_dashboard': True, 'can_view_notifications': True, 'can_view_departments': True,
            'can_view_quality': True, 'can_manage_quality': True, 'can_manage_quality_plans': True,
            'can_manage_quality_audits': True, 'can_view_action_plans': True, 'can_manage_kri': True,
            'can_view_tableau_bord_strategique': True, 'can_view_rapport_comite': True,
            'can_view_budget': True, 'can_manage_budget': True}
    REGION = {'can_view_dashboard': True, 'can_view_notifications': True, 'can_view_departments': True,
              'can_view_quality': True, 'can_manage_quality_plans': True, 'can_manage_risks': True,
              'can_manage_kri': True, 'can_manage_incidents': True, 'can_view_action_plans': True,
              'can_manage_action_plans': True, 'can_view_budget': True}
    AGENT = {'can_view_dashboard': True, 'can_view_notifications': True, 'can_view_quality': True,
             'can_manage_incidents': True, 'can_view_action_plans': True}

    def utilisateurs():
        from egalyx.structure import appliquer_affectation
        regs = {r['court']: r for r in ctx.get('regions', [])}
        dc = ctx.get('dirs_c', {})
        profils = [
            # code, libellé, rôle, admin ?, permissions explicites, direction, service, périmètre
            ('admin', 'Administrateur de la plateforme', 'admin', True, None, None, None, 'organisation'),
            ('qualite', 'Cellule qualité (vue nationale)', 'manager', False, QUAL,
             dc.get(CENTRALES[0]), None, 'organisation'),
            ('inspecteur', 'Inspection générale', 'auditeur', False,
             {'can_manage_quality_audits': True, 'can_view_quality': True, 'can_manage_audit': True,
              'can_view_budget': True, 'can_manage_budget': True},
             dc.get(CENTRALES[1]), None, 'organisation'),
            ('dr_bouake', 'Directeur régional de Bouaké', 'manager', False, REGION,
             regs.get('Bouaké', {}).get('direction'), None, 'direction'),
            ('dr_korhogo', 'Directeur régional de Korhogo', 'manager', False, REGION,
             regs.get('Korhogo', {}).get('direction'), None, 'direction'),
            ('agent_bouake', 'Agent d’accueil — Bouaké', 'utilisateur', False, AGENT,
             None, (regs.get('Bouaké', {}).get('services') or [None, None])[1], 'service'),
        ]
        for code, libelle, role, est_admin, perms, d, s, perimetre in profils:
            mdp = _mot_de_passe()
            u = M.User(username=f'{code}_{ref.lower()}', email=f'{code}.{ref.lower()}@exemple.invalid', role=role,
                       client_id=cid, is_client_admin=est_admin, is_active=True, department=libelle[:100])
            if perms:
                u.permissions = dict(perms)
            try:
                u.set_password(mdp, check_history=False)
            except TypeError:
                u.set_password(mdp)
            db.session.add(u); db.session.flush()
            erreur = appliquer_affectation(u, getattr(d, 'id', None), getattr(s, 'id', None), perimetre, cid)
            if erreur:
                raise ValueError(f'{code} : {erreur}')
            ctx['u_' + code] = u
            identifiants.append((u.username, mdp, f'{libelle} — voit : {perimetre}'))
        db.session.flush()
        return f'{len(profils)} comptes (vue nationale, 2 directeurs régionaux limités à leur région, 1 agent limité à son service)'
    etape('Utilisateurs et périmètres', utilisateurs)
    admin_id = getattr(ctx.get('u_admin'), 'id', None)
    qualite_id = getattr(ctx.get('u_qualite'), 'id', None) or admin_id
    insp_id = getattr(ctx.get('u_inspecteur'), 'id', None) or admin_id

    def responsable_region(r):
        u = ctx.get('u_dr_' + r['court'].lower().replace('é', 'e'))
        return getattr(u, 'id', None) or qualite_id

    # ---------------------------------------------------------------- réglages
    def reglages():
        from egalyx.profil_reglementaire import definir_secteur
        definir_secteur(cid, 'public')
        conf = M.ClientConfiguration.query.filter_by(client_id=cid).first()
        prefs = dict(conf.preferences or {})
        prefs['profil_reglementaire'] = 'uemoa'
        prefs['organigramme_gouvernance'] = {
            'actif': True,
            'niveaux': [{'intitule': 'Cabinet du Ministre', 'fonction': 'Ministre', 'responsable': '', 'style': 'plein'},
                        {'intitule': 'Secrétariat général', 'fonction': 'Coordination des services', 'responsable': '', 'style': 'contour'}],
            'gauche': [{'intitule': 'Comité qualité', 'responsable': ''}],
            'droite': [{'intitule': 'Cellule de communication', 'responsable': ''}],
            'rattache_a': 1, 'poles_en_rangee': True}
        conf.preferences = prefs
        try:
            from models import marquer_json_modifie
            marquer_json_modifie(conf, 'preferences')
        except Exception:  # noqa: BLE001
            pass
        if _sur(M, 'ParametresRisque'):
            db.session.add(M.ParametresRisque(
                client_id=cid, seuil_faible=4, seuil_moyen=10, seuil_eleve=16,
                taux_maitrise={'1': 0, '2': 0.1, '3': 0.25, '4': 0.4, '5': 0.6}, appetence_score_net=10,
                appetence_par_categorie={'Fraude': 6, 'Éthique': 6},
                appetence_declaration="Aucune tolérance pour la fraude et les manquements à l’éthique. "
                                      "Tolérance limitée pour les retards de service aux usagers.",
                updated_by=admin_id))
        db.session.flush()
        return 'secteur public, profil UEMOA/OHADA, organigramme avec cabinet et secrétariat général, appétence'
    etape('Réglages', reglages)

    # ---------------------------------------------------------------- risques par région
    def risques():
        from egalyx.bibliotheque import importer
        regions = ctx.get('regions', [])
        dc = ctx.get('dirs_c', {})
        par_region, nb = {}, 0
        cibles = [(r['direction'], r) for r in regions] + [(dc.get(CENTRALES[2]), None)]
        for d, r in cibles:
            if d is None:
                continue
            c = M.Cartographie(nom=f'Risques {an} — {d.nom}', description='Cartographie de démonstration.',
                               pays_id=ctx['pays'].id, pole_id=d.pole_id, direction_id=d.id,
                               type_cartographie='direction', client_id=cid, created_by=admin_id)
            db.session.add(c); db.session.flush()
            if r is not None:
                lst = importer(cid, c, 'secteur_public', {2, 4, 7, 9}, admin_id) + importer(cid, c, 'transverse', {10}, admin_id)
                par_region[r['court']] = lst
            else:
                lst = importer(cid, c, 'secteur_public', {0, 1, 3, 8}, admin_id)
                ctx['risques_centraux'] = lst
            nb += len(lst)
        db.session.flush()
        ctx['risques_region'] = par_region
        return f'{nb} risques du secteur public, mêmes risques dans chaque région pour comparer'
    etape('Risques par région', risques)

    def evaluations():
        regs = {r['court']: r for r in ctx.get('regions', [])}
        nb = 0
        for court, lst in ctx.get('risques_region', {}).items():
            dec = PROFILS[regs[court]['profil']]['decalage']
            for r in lst:
                base_i = {'negligeable': 1, 'mineur': 2, 'modere': 3, 'majeur': 4, 'critique': 5}.get(r.impact, 3)
                base_p = {'tres_rare': 1, 'rare': 2, 'possible': 3, 'probable': 4, 'frequente': 5}.get(r.probabilite, 3)
                for k, jours in enumerate((170, 10)):
                    p = max(1, min(5, base_p + (dec if k == 1 else 0)))
                    m = max(1, min(5, 3 - dec + hasard.choice([0, 0, 1]) * (k == 1)))
                    dt = maintenant - timedelta(days=jours)
                    db.session.add(M.EvaluationRisque(
                        risque_id=r.id, client_id=cid, impact_conf=base_i, probabilite_conf=p, niveau_maitrise_conf=m,
                        impact_pre=base_i, probabilite_pre=p, niveau_maitrise_pre=m, statut_validation='valide',
                        evaluateur_final_id=admin_id, referent_pre_evaluation_id=responsable_region(regs[court]),
                        date_pre_evaluation=dt, date_confirmation=dt, created_at=dt,
                        campagne_nom=f'Campagne {dt:%m/%Y}', type_evaluation='confirmation'))
                    nb += 1
        db.session.flush()
        return f'{nb} évaluations (2 campagnes) ; Korhogo se dégrade, San-Pédro s’améliore'
    etape('Évaluations des risques', evaluations)

    # ---------------------------------------------------------------- indicateurs par région
    def indicateurs():
        nb = 0
        for r in ctx.get('regions', []):
            p = PROFILS[r['profil']]
            risques_r = ctx.get('risques_region', {}).get(r['court']) or [None]
            defs = [(f'Délai moyen de traitement des dossiers — {r["court"]}', 'jours', 10, 15, 8, 'superieur', p['delai']),
                    (f'Satisfaction des usagers — {r["court"]}', '%', 80, 70, 85, 'inferieur', p['satisf'])]
            for nom, unite, alerte, critique, cible, sens, valeurs in defs:
                k = M.KRI(nom=nom, unite_mesure=unite, seuil_alerte=alerte, seuil_critique=critique, seuil_cible=cible,
                          sens_evaluation_seuil=sens, frequence_mesure='mensuelle', type_indicateur='kpi', est_actif=True,
                          client_id=cid, risque_id=getattr(risques_r[0], 'id', None),
                          responsable_mesure_id=responsable_region(r), created_by=admin_id)
                db.session.add(k); db.session.flush()
                for i, v in enumerate(valeurs):
                    db.session.add(M.MesureKRI(kri_id=k.id, valeur=v, client_id=cid, created_by=admin_id,
                                               date_mesure=maintenant - timedelta(days=30 * (len(valeurs) - 1 - i) + 2)))
                nb += 1
        db.session.flush()
        return f'{nb} indicateurs × 6 mois (délai de traitement et satisfaction, par région)'
    etape('Indicateurs par région', indicateurs)

    # ---------------------------------------------------------------- qualité
    def qualite():
        grille = M.GrilleAuditQualite(
            reference='GAQ-001', titre='Grille d’audit qualité des directions régionales', type_grille='processus',
            description='Même grille pour toutes les régions : les résultats sont comparables.',
            questions=[{'id': i + 1, 'question': q, 'critere': c, 'ponderation': w} for i, (q, c, w) in enumerate(QUESTIONS_GRILLE)],
            referentiel='ISO 9001:2015 et référentiel interne', version='1.0', est_active=True,
            client_id=cid, created_by=qualite_id)
        db.session.add(grille); db.session.flush()
        ctx['grille'] = grille

        def plan(numero, titre, description, objectifs, indicateurs_cles, maturite, revue_dans, valide, **lieu):
            pl = M.PlanQualiteFonction(
                reference=f'PAQ-{an}-{numero:03d}', titre=titre, description=description,
                date_debut=date(an, 1, 1), date_fin=date(an, 12, 31), annee_exercice=an, periode_revue='semestrielle',
                objectifs_qualite=[{'objectif': o} for o in objectifs],
                indicateurs_cles=[{'nom': nm, 'cible': cb, 'unite': un} for nm, cb, un in indicateurs_cles],
                procedures_applicables='Procédure de traitement des dossiers budgétaires ; procédure d’accueil et de réclamation des usagers.',
                controles_cles='Contrôle de complétude des pièces ; suivi mensuel des délais ; revue des habilitations.',
                documents_reference='Manuel qualité du ministère (fictif), version 2.',
                frequence_controles='mensuel', niveau_maturite=maturite,
                responsable_conformite_id=lieu.pop('responsable', qualite_id), responsable_revue_id=qualite_id,
                date_derniere_revue=aujourd_hui - timedelta(days=180 - revue_dans) if revue_dans is not None else None,
                date_prochaine_revue=aujourd_hui + timedelta(days=revue_dans) if revue_dans is not None else None,
                statut='actif' if valide else 'brouillon', statut_version='valide' if valide else 'brouillon',
                est_valide=valide, date_validation=maintenant - timedelta(days=200) if valide else None,
                valide_par_id=qualite_id if valide else None, created_by=qualite_id, client_id=cid, **lieu)
            db.session.add(pl); db.session.flush()
            return pl

        national = plan(1, 'Plan qualité national du réseau régional',
                        'Objectifs communs à toutes les directions régionales ; chaque région les décline dans son propre plan.',
                        ['Traiter 90 % des dossiers en moins de 10 jours dans chaque région',
                         'Atteindre 85 % d’usagers satisfaits',
                         'Auditer chaque direction régionale au moins une fois par an avec la grille commune'],
                        [('Délai moyen de traitement', '≤ 10', 'jours'), ('Satisfaction des usagers', '≥ 85', '%'),
                         ('Taux de conformité aux audits qualité', '≥ 80', '%')],
                        '3', 60, True, pole_id=ctx['reseau'].id)
        plans = {}
        for i, r in enumerate(ctx.get('regions', [])):
            p = PROFILS[r['profil']]
            revue = {'faible': -25, 'nouveau': None}.get(r['profil'], 40 + 10 * i)   # Korhogo : revue en retard
            plans[r['court']] = plan(
                i + 2, f'Plan qualité {an} — {r["nom"]}',
                f'Déclinaison régionale du plan national {national.reference}.',
                ['Réduire le délai moyen de traitement des dossiers',
                 'Traiter toutes les réclamations des usagers en moins de 15 jours',
                 'Corriger les non-conformités du dernier audit qualité'],
                [('Délai moyen de traitement', '≤ 10', 'jours'), ('Satisfaction des usagers', '≥ 85', '%'),
                 ('Réclamations traitées en moins de 15 jours', '≥ 95', '%')],
                p['maturite'], revue, r['profil'] != 'nouveau', direction_id=r['direction'].id,
                responsable=responsable_region(r))
        ctx['plans'] = plans
        return (f'1 grille commune ({len(QUESTIONS_GRILLE)} questions), 1 plan national, {len(plans)} plans régionaux '
                '(1 en brouillon, 1 revue en retard)')
    etape('Qualité : grille et plans', qualite)

    def audits_qualite():
        grille, plans = ctx.get('grille'), ctx.get('plans', {})
        if grille is None or not plans:
            return 'ignoré (pas de plan)'
        nb_a = nb_nc = nb_act = 0
        for i, r in enumerate(ctx.get('regions', [])):
            p, pl = PROFILS[r['profil']], plans.get(r['court'])
            if pl is None:
                continue
            fait = p['conf'] is not None
            jour = aujourd_hui - timedelta(days=30 + 12 * i) if fait else aujourd_hui + timedelta(days=21)
            a = M.AuditQualite(
                reference=f'AQ-{an}-{i + 1:03d}', plan_qualite_id=pl.id, titre=f'Audit qualité — {r["nom"]}',
                description='Audit avec la grille commune des directions régionales.', type_audit='interne',
                perimetre='Traitement des dossiers budgétaires, accueil et réclamations des usagers.',
                criteres=grille.referentiel, objectifs_audit='Mesurer la conformité au plan qualité national.',
                auditeur_principal_id=insp_id, grille_id=grille.id, date_prevue=jour,
                date_debut=jour if fait else None, date_fin=jour + timedelta(days=2) if fait else None,
                date_realise=jour + timedelta(days=2) if fait else None, duree_estimee=16,
                taux_conformite=p['conf'] or 0, nb_non_conformites=p['nc'],
                nb_points_forts=3 if (p['conf'] or 0) >= 80 else 1,
                conclusion=(f'Taux de conformité {p["conf"]} %. ' + ('Dispositif maîtrisé.' if (p['conf'] or 0) >= 80
                            else 'Plan d’actions correctives à suivre par la cellule qualité.')) if fait else None,
                statut='realise' if fait else 'planifie', created_by=insp_id, client_id=cid)
            db.session.add(a); db.session.flush(); nb_a += 1
            if fait:
                nb_conformes = round(len(QUESTIONS_GRILLE) * p['conf'] / 100)
                for k, (q, _c, _w) in enumerate(QUESTIONS_GRILLE):
                    db.session.add(M.ReponseAuditQualite(audit_qualite_id=a.id, question_id=k + 1, question=q,
                                                         conforme=k < nb_conformes,
                                                         reponse='Conforme' if k < nb_conformes else 'Non conforme',
                                                         commentaire=None if k < nb_conformes else 'Écart constaté sur échantillon.'))
            for k in range(p['nc']):
                titre, grav = NC_TYPES[k % len(NC_TYPES)]
                ouverte = k < 2 or r['profil'] == 'faible'
                nc = M.NonConformite(reference=f'NC-{an}-{i + 1}{k + 1:02d}', plan_qualite_id=pl.id, titre=titre,
                                     description=titre + ' (constat fictif de démonstration).', gravite=grav,
                                     cause_racine='Procédure non diffusée aux nouveaux agents ; absence de suivi mensuel.',
                                     action_corrective='Mettre à jour et diffuser la procédure ; suivi mensuel par le chef de service.',
                                     statut='ouverte' if ouverte else 'close', responsable_id=responsable_region(r),
                                     echeance_traitement=aujourd_hui + timedelta(days=[-10, 20, 35, 50][k % 4]),
                                     efficace=not ouverte, client_id=cid, created_by=insp_id)
                db.session.add(nc); db.session.flush(); nb_nc += 1
                if ouverte:
                    db.session.add(M.ActionAmeliorationQualite(
                        reference=f'AAQ-{an}-{i + 1}{k + 1:02d}', intitule='Corriger : ' + titre[0].lower() + titre[1:],
                        description='Action issue de l’audit qualité.', plan_qualite_id=pl.id,
                        date_echeance=aujourd_hui + timedelta(days=[-10, 20, 35, 50][k % 4]),
                        priorite='haute' if grav == 'majeure' else 'moyenne', statut='en_cours',
                        pourcentage_realisation=[20, 50, 10, 0][k % 4], responsable_id=responsable_region(r),
                        non_conformite_id=nc.id, audit_qualite_id=a.id, created_by=qualite_id, client_id=cid))
                    nb_act += 1
        db.session.flush()
        return f'{nb_a} audits qualité (4 réalisés, 1 planifié), {nb_nc} non-conformités, {nb_act} actions d’amélioration'
    etape('Qualité : audits, non-conformités, actions', audits_qualite)

    def reunions_formations():
        plans = ctx.get('plans', {})
        nb_r = nb_f = 0
        for r in ctx.get('regions', []):
            pl = plans.get(r['court'])
            if pl is None or r['profil'] == 'nouveau':
                continue
            if _sur(M, 'ReunionQualite'):
                reu = M.ReunionQualite(plan_qualite_id=pl.id, titre=f'Revue de direction qualité — {r["court"]}',
                                       type_reunion='revue_direction', date_reunion=maintenant - timedelta(days=150),
                                       duree_minutes=120, lieu=f'Siège de la {r["nom"][0].lower() + r["nom"][1:]}',
                                       animateur_id=responsable_region(r), participants=['Directeur régional', 'Chefs de service', 'Cellule qualité'],
                                       ordre_jour=['Résultats des indicateurs', 'Réclamations des usagers', 'Suivi des actions'],
                                       decisions=['Suivi mensuel des délais par service'], created_by=qualite_id, client_id=cid)
                if hasattr(type(reu), 'statut'):
                    reu.statut = 'realisee'
                db.session.add(reu); nb_r += 1
            if _sur(M, 'FormationQualite'):
                db.session.add(M.FormationQualite(
                    reference=f'FQ-{an}-{pl.id}', plan_qualite_id=pl.id, intitule='Accueil des usagers et traitement des réclamations',
                    description='Formation des agents d’accueil.', formateur='Cellule qualité', duree_heures=7,
                    participants=['Agents d’accueil', 'Chefs de service'], date_formation=aujourd_hui - timedelta(days=60),
                    satisfaction_moyenne=4.2, efficacite=3.8, client_id=cid, created_by=qualite_id))
                nb_f += 1
        db.session.flush()
        return f'{nb_r} revues de direction, {nb_f} formations'
    etape('Qualité : revues et formations', reunions_formations)

    # ---------------------------------------------------------------- incidents (réclamations, dysfonctionnements)
    def incidents():
        regs = {r['court']: r for r in ctx.get('regions', [])}
        cas = [('Korhogo', 'Réclamation d’un usager : dossier en attente depuis 45 jours', 'moyenne', 8),
               ('Korhogo', 'Panne du système de gestion budgétaire pendant 2 jours', 'elevee', 22),
               ('Bouaké', 'Pièces justificatives égarées pour 3 dossiers de dépenses', 'elevee', 30),
               ('Abidjan-Nord', 'File d’attente excessive à l’accueil (affluence de fin de trimestre)', 'faible', 12),
               ('Daloa', 'Retard de transmission du compte de gestion', 'moyenne', 40)]
        nb = 0
        for court, titre, grav, jours in cas:
            lst = ctx.get('risques_region', {}).get(court)
            if not lst or court not in regs:
                continue
            db.session.add(M.Incident(reference=f'INC-{an}-{nb + 1:03d}', titre=titre, description=titre + ' (fictif).',
                                      gravite=grav, statut='ouvert' if jours < 25 else 'resolu', type_incident='operationnel',
                                      cout_estime=0, date_occurrence=maintenant - timedelta(days=jours),
                                      date_detection=maintenant - timedelta(days=jours), risque_id=lst[nb % len(lst)].id,
                                      client_id=cid, created_by=responsable_region(regs[court])))
            nb += 1
        db.session.flush()
        return f'{nb} incidents et réclamations déclarés par les régions'
    etape('Incidents et réclamations', incidents)

    # ---------------------------------------------------------------- inspection d'une région
    def inspection():
        regs = {r['court']: r for r in ctx.get('regions', [])}
        r = regs.get('Korhogo')
        lst = ctx.get('risques_region', {}).get('Korhogo') or []
        if r is None:
            return 'ignoré'
        a = M.Audit(reference=f'AUD-{an}-001', titre='Inspection de la Direction régionale de Korhogo', type_audit='interne',
                    statut='en_cours', description='Mission de l’Inspection générale (fictive).',
                    objectifs='Évaluer le traitement des dossiers et la gestion des réclamations des usagers.',
                    date_debut_prevue=aujourd_hui - timedelta(days=20), date_fin_prevue=aujourd_hui + timedelta(days=25),
                    responsable_id=insp_id, created_by=insp_id, client_id=cid)
        if hasattr(type(a), 'direction_id'):
            a.direction_id = r['direction'].id
        db.session.add(a); db.session.flush()
        constats = [('Délai moyen de traitement de 19 jours contre un objectif de 10 jours', 'majeure'),
                    ('Registre des réclamations tenu de façon incomplète', 'moyenne')]
        for k, (texte, grav) in enumerate(constats):
            c = M.Constatation(reference=f'CST-1-{k + 1:02d}', description=texte, type_constatation='non_conformite',
                               gravite=grav, statut='valide', audit_id=a.id, client_id=cid, created_by=insp_id,
                               risque_id=lst[k % len(lst)].id if lst else None)
            db.session.add(c); db.session.flush()
            db.session.add(M.Recommandation(reference=f'REC-1-{k + 1:02d}', description='Corriger : ' + texte[0].lower() + texte[1:],
                                            type_recommandation='corrective', urgence=3 if grav == 'majeure' else 2,
                                            impact_operationnel=3 if grav == 'majeure' else 2,
                                            date_echeance=aujourd_hui + timedelta(days=60), statut='en_cours',
                                            taux_avancement=10, audit_id=a.id, constatation_id=c.id,
                                            responsable_id=responsable_region(r), created_by=insp_id, client_id=cid))
        db.session.flush()
        return '1 inspection en cours (Korhogo), 2 constatations, 2 recommandations'
    etape('Inspection d’une région', inspection)

    # ---------------------------------------------------------------- e-learning
    def elearning():
        from egalyx import formation_conformite as fc
        from egalyx import formation_conformite_lot2 as lot2
        from egalyx import formation_lot3 as lot3
        if not _sur(M, 'ModuleFormationConformite') or not M.ModuleBibliothequeFormation.query.first():
            return 'ignoré (bibliothèque de formation absente)'
        lot3.activer_module(client, True)
        db.session.flush()
        mods = {}
        for b in lot3.recommandes(cid):
            mod = M.ModuleFormationConformite(client_id=cid, statut='publie', version=1, created_by=qualite_id)
            lot2._copier(b, mod, cid)
            db.session.add(mod)
            mods[b.code] = mod
        db.session.flush()
        regs = {r['court']: r for r in ctx.get('regions', [])}
        limite = aujourd_hui + timedelta(days=30)
        camps = []

        def lancer(code, titre, cible, date_limite, origine=None):
            mod = mods.get(code)
            if mod is None:
                return None
            c = M.CampagneFormationConformite(client_id=cid, module_id=mod.id, titre=titre[:200], date_limite=date_limite, cible=cible,
                                              statut='active', relances_auto=True, inscription_auto=origine is None, created_by=qualite_id,
                                              origine_type=origine[0] if origine else None, origine_id=origine[1] if origine else None)
            db.session.add(c); db.session.flush()
            fc.synchroniser(c, notifier=False)
            camps.append(c)
            return c
        # parcours finances publiques, chaque module visant son public
        for code in ('fp_chaine_depense', 'fp_budget_programme', 'fp_regies', 'fp_pieces_justificatives', 'pu_deontologie'):
            mod = mods.get(code)
            if mod is None:
                continue
            pubs = sorted(lot3.fb.publics_du_module(mod))
            lancer(code, f'Parcours finances publiques — {mod.titre}',
                   {'type': 'publics', 'valeurs': pubs, 'directions': []} if pubs else {'type': 'tous', 'valeurs': []}, limite)
        # accueil des usagers : date dépassée, pour montrer les retards et les relances
        lancer('fp_accueil_usagers', 'Accueil des usagers — campagne du trimestre',
               {'type': 'publics', 'valeurs': ['agents'], 'directions': []}, aujourd_hui - timedelta(days=5))
        # formation corrective suite à la non-conformité de Korhogo sur les réclamations
        k = regs.get('Korhogo')
        nc = M.NonConformite.query.filter(M.NonConformite.client_id == cid, M.NonConformite.titre.ilike('%réclamations%')).first() \
            if k is not None else None
        if k is not None:
            lancer('qu_reclamations', f'Formation suite à la non-conformité {nc.reference}' if nc else 'Traiter les réclamations — Korhogo',
                   {'type': 'directions', 'valeurs': [str(k['direction'].id)]}, limite, ('non_conformite', nc.id) if nc else None)
        # validations : la vue nationale et l'inspection ont tout validé, Bouaké à moitié, l'agent en retard
        valides = {qualite_id, insp_id, getattr(ctx.get('u_admin'), 'id', None)}
        n_ok = 0
        for i, c in enumerate(camps):
            for a in M.AffectationFormationConformite.query.filter_by(campagne_id=c.id).all():
                bouake = a.user_id == getattr(ctx.get('u_dr_bouake'), 'id', None)
                if a.user_id in valides or (bouake and i % 2 == 0):
                    score = 80 + hasard.choice([0, 0, 20, 20, 40]) // 2
                    a.statut, a.tentatives, a.meilleur_score, a.dernier_score = 'reussi', 1, score, score
                    a.debut_le = a.reussi_le = maintenant - timedelta(days=hasard.randint(1, 20))
                    a.version_module, a.historique = 1, [{'le': a.reussi_le.isoformat(timespec='seconds'), 'score': score, 'reussi': True, 'version': 1}]
                    n_ok += 1
                elif bouake:
                    a.statut, a.tentatives, a.dernier_score, a.meilleur_score = 'en_cours', 1, 60, 60
                    a.debut_le = maintenant - timedelta(days=3)
        db.session.flush()
        return (f'e-learning ouvert, {len(mods)} formations installées (secteur public, UEMOA), {len(camps)} campagnes '
                f'(dont 1 corrective suite à une non-conformité), {n_ok} validations')
    etape('E-learning', elearning)

    # ---------------------------------------------------------------- contrôle budgétaire (module sur activation)
    def controle_budgetaire():
        if not _sur(M, 'ProgrammeBudgetaire'):
            return 'ignoré (module absent de cette version)'
        from egalyx import budget, budget_exemple as bx, budget_moteur as bm
        from egalyx.modules_client import activer_module
        activer_module(client, 'controle_budgetaire', True)
        regs = ctx.get('regions', [])
        dirs = [r['direction'].nom for r in regs][:4] or ['Direction régionale']
        dc = ctx.get('dirs_c', {})
        exo = an - 1                       # exercice clos : toutes les dates de l'export sont passées
        resp = [qualite_id, getattr(ctx.get('u_dr_bouake'), 'id', None), getattr(ctx.get('u_dr_korhogo'), 'id', None)]
        for i, (code, libelle, credits) in enumerate(bx.PROGRAMMES):
            db.session.add(M.ProgrammeBudgetaire(client_id=cid, code=code, libelle=libelle, credits=credits, exercice=exo,
                                                 responsable_id=resp[i] or qualite_id, indicateurs={}, actif=True, created_by=qualite_id,
                                                 direction_id=getattr(dc.get(CENTRALES[2]), 'id', None) if i < 2 else None))
        db.session.flush()
        octets = bx.en_csv(bx.lignes(exo, dirs))
        entetes, _l, _i = bm.lire(octets, f'execution_{exo}.csv')
        imp = M.ImportExecutionBudgetaire(client_id=cid, exercice=exo, nom_fichier=f'execution_budgetaire_{exo}.csv',
                                          empreinte=__import__('hashlib').sha256(octets).hexdigest(),
                                          date_extraction=date(exo, 12, 31),
                                          statut='a_associer', entetes=entetes, correspondance=bm.proposer(entetes), parametres={},
                                          brut=budget._chiffrer(octets), created_by=qualite_id)
        db.session.add(imp)
        db.session.flush()
        # option : chaque directeur régional ne voit que l'exécution de sa région (correspondance automatique par le nom)
        budget.enregistrer_reglages_org(cid, dict(budget.DEFAUT_REGLAGES, filtrage=True))
        budget.analyser(imp, qualite_id)
        crees, mesures = budget.alimenter_indicateurs(imp, qualite_id)
        _carto, n_risques = budget.creer_cartographie(cid, qualite_id)
        # options du super admin activées pour la démonstration (à retirer depuis « Options Egalyx » du client si besoin)
        from egalyx import options_client
        options_client.definir(cid, {'budget_pont_audit': True, 'budget_pilotage': True, 'budget_incidents': True,
                                     'budget_formation': True, 'budget_notifications': True, 'budget_assistant': True,
                                     'vocabulaire_inspection': True})
        db.session.flush()
        return (f'module attribué, {len(bx.PROGRAMMES)} programmes, {imp.nb_lignes} engagements contrôlés, {imp.nb_anomalies} anomalies, '
                f'{crees} indicateurs, {n_risques} risques budgétaires, vue limitée à sa région pour chaque directeur régional, '
                'options « budget → audit », pilotage, incidents, formation, notifications, assistant et vocabulaire « Inspection » activées')
    etape('Contrôle budgétaire', controle_budgetaire)

    # ---------------------------------------------------------------- contrôle interne budgétaire (risques évalués à partir des anomalies)
    def controle_interne_budgetaire():
        if not _sur(M, 'ImportExecutionBudgetaire') or not _sur(M, 'CampagneEvaluation'):
            return 'ignoré (module absent de cette version)'
        return evaluer_controle_interne_budgetaire(M, cid, qualite_id, insp_id,
                                                   direction_id=getattr(ctx.get('dirs_c', {}).get(CENTRALES[2]), 'id', None))
    etape('Contrôle interne budgétaire', controle_interne_budgetaire)

    # ---------------------------------------------------------------- campagnes des cartographies régionales
    def campagnes_cartographies():
        """Rattache la dernière évaluation de chaque risque à une campagne : sinon la page de la cartographie affiche « À évaluer »."""
        if not _sur(M, 'CampagneEvaluation'):
            return 'ignoré'
        nb_c = nb_e = 0
        for c in M.Cartographie.query.filter_by(client_id=cid).all():
            if (c.nom or '').lower().startswith('risques budgétaires'):
                continue
            camp = M.CampagneEvaluation(cartographie_id=c.id, nom=f'Campagne {maintenant:%m/%Y}', statut='en_cours', client_id=cid,
                                        description='Campagne de démonstration.', date_debut=(maintenant - timedelta(days=20)).date(),
                                        created_by=admin_id)
            db.session.add(camp); db.session.flush(); nb_c += 1
            for r in M.Risque.query.filter_by(cartographie_id=c.id).all():
                ev = M.EvaluationRisque.query.filter_by(risque_id=r.id).order_by(M.EvaluationRisque.created_at.desc()).first()
                if ev is not None and ev.campagne_id is None:
                    ev.campagne_id, ev.campagne_nom = camp.id, camp.nom
                    nb_e += 1
        db.session.flush()
        return f'{nb_c} campagnes en cours, {nb_e} évaluations rattachées'
    etape('Campagnes des cartographies', campagnes_cartographies)

    # ---------------------------------------------------------------- performance des programmes (option du super admin)
    def performance_programmes():
        if not _sur(M, 'ObjectifPerformance') or not _sur(M, 'ProgrammeBudgetaire'):
            return 'ignoré (module absent de cette version)'
        from egalyx import budget_performance as bp_, options_client
        options_client.definir(cid, dict(options_client.options(cid), budget_performance=True))
        n = bp_.charger_exemple(cid, an - 1, qualite_id)
        db.session.flush()
        t = bp_.tableau(cid, an - 1)
        return (f"option activée, {t['total']['objectifs']} objectifs et {n} indicateurs (référence, cible, réalisé) sur "
                f"{t['total']['programmes']} programmes, lecture croisée avec l’exécution, {t['total']['a_examiner']} programme(s) à examiner")
    etape('Performance des programmes', performance_programmes)

    db.session.commit()
    return client, identifiants, rapport


# ====================================================================== contrôle interne budgétaire (réutilisé par la démo supervision)
def evaluer_controle_interne_budgetaire(M, cid, evaluateur_id, valideur_id=None, direction_id=None, nb_plans=3, retard_plans=False,
                                        ecart_justifie=False):
    """Évalue les risques de la cartographie « Risques budgétaires » à partir des anomalies du dernier contrôle de l'exécution :
    un risque touché par des anomalies voit sa probabilité monter et sa maîtrise baisser. Évalue les dispositifs, ouvre des
    plans d'action sur les risques les plus touchés et enregistre une campagne de contrôle terminée. Renvoie le résumé."""
    from egalyx import budget_donnees as bd
    db = M.db
    imp = M.ImportExecutionBudgetaire.query.filter_by(client_id=cid, statut='analyse').order_by(M.ImportExecutionBudgetaire.id.desc()).first()
    carto = M.Cartographie.query.filter(M.Cartographie.client_id == cid, M.Cartographie.nom.ilike('Risques budgétaires%')).first()
    if imp is None or carto is None:
        return 'ignoré (pas d’exécution analysée ou pas de cartographie budgétaire)'
    exo = imp.exercice or (date.today().year - 1)
    anomalies = {code: int((v or {}).get('nb') or 0) for code, v in (imp.resultats or {}).items()}
    tests_du_risque = {code: set(tests) for code, _c, _i, _ca, _cs, _im, _p, _ct, tests in bd.RISQUES}
    for code_t, v in (imp.resultats or {}).items():           # chaque test déclare aussi le risque qu'il couvre
        if (v or {}).get('risque'):
            tests_du_risque.setdefault(v['risque'], set()).add(code_t)
    cree_le = datetime.combine(date(exo, 12, 31), datetime.min.time())
    camp = M.CampagneEvaluation(cartographie_id=carto.id, nom=f'Contrôle interne budgétaire {exo}', statut='en_cours', client_id=cid,
                                description=f'Évaluation des risques de la chaîne de la dépense, éclairée par le contrôle de l’exécution {exo}.',
                                date_debut=date(exo, 12, 1), created_by=evaluateur_id)
    db.session.add(camp)
    db.session.flush()
    progs = M.ProgrammeBudgetaire.query.filter_by(client_id=cid).order_by(M.ProgrammeBudgetaire.code).all()
    resp = [p.responsable_id for p in progs if p.responsable_id] or [evaluateur_id]
    risques = M.Risque.query.filter_by(cartographie_id=carto.id).order_by(M.Risque.reference).all()
    TXT_I = {'negligeable': 1, 'mineur': 2, 'modere': 3, 'majeur': 4, 'critique': 5}
    TXT_P = {'tres_rare': 1, 'rare': 2, 'possible': 3, 'probable': 4, 'frequente': 5}
    touches = []
    ecart_fait = False
    for k, r in enumerate(risques):
        code = (r.reference or '').split('-' + str(cid))[0]
        n = sum(anomalies.get(t, 0) for t in tests_du_risque.get(code, []))
        i_ = TXT_I.get(r.impact, 3)
        p_ = min(5, TXT_P.get(r.probabilite, 3) + (2 if n >= 5 else 1 if n else 0))
        qui = resp[k % len(resp)]
        for d in M.DispositifMaitrise.query.filter_by(risque_id=r.id).all():
            d.responsable_id = qui
            d.efficacite_attendue = 4
            d.efficacite_reelle = 2 if n >= 5 else 3 if n else 4
            d.couverture = 2 if n >= 5 else 3 if n else 5                # échelle 1 à 5, comme l’efficacité
            d.date_derniere_verification = date(exo, 12, 15)
            d.prochaine_verification = date(exo + 1, 6, 30)
            d.commentaire_evaluation = (f'{n} anomalie(s) relevée(s) par le contrôle automatique de l’exécution {exo} : '
                                        'le dispositif ne fonctionne pas comme prévu.' if n else
                                        f'Aucune anomalie relevée sur l’exécution {exo}.')
        db.session.flush()
        maitrise = 2 if n >= 5 else 3 if n else 4
        trace = None
        try:                                   # même règle que la proposition de note de maîtrise (egalyx/maitrise_proposee.py)
            from egalyx.maitrise_proposee import calculer
            prop = calculer(r, aujourdhui=datetime.combine(date(exo + 1, 1, 10), datetime.min.time()), forcer=True)
            if prop and prop.get('note'):
                maitrise = prop['note']
                trace = {'phase': 'conf', 'proposee': prop['note'], 'retenue': prop['note'], 'justification': None,
                         'motif': prop['motif'], 'import_id': prop.get('import_id'), 'par': 'démonstration',
                         'le': cree_le.isoformat(timespec='seconds')}
        except Exception:  # noqa: BLE001
            pass
        if trace and ecart_justifie and not ecart_fait and maitrise < 4:
            ecart_fait = True
            maitrise = trace['proposee'] + 1
            trace.update(retenue=maitrise, justification='Contrôle de second niveau renforcé en janvier : 30 dossiers revus sans écart.')
        db.session.add(M.EvaluationRisque(
            risque_id=r.id, client_id=cid, campagne_id=camp.id, campagne_nom=camp.nom,
            impact_pre=i_, probabilite_pre=p_, niveau_maitrise_pre=maitrise,
            impact_conf=i_, probabilite_conf=p_, niveau_maitrise_conf=maitrise, statut_validation='valide',
            evaluateur_final_id=evaluateur_id, referent_pre_evaluation_id=qui, date_pre_evaluation=cree_le, date_confirmation=cree_le,
            created_at=cree_le, type_evaluation='confirmation', metadonnees={'maitrise_proposee': [trace]} if trace else {}))
        if n:
            touches.append((n, r))
    db.session.flush()
    touches.sort(key=lambda x: -x[0])
    avancements = [(35, 'en_cours', 'haute'), (10, 'en_cours', 'haute'), (0, 'en_attente', 'moyenne'), (0, 'en_attente', 'moyenne')]
    nb_pa = 0
    for j, (n, r) in enumerate(touches[:nb_plans]):
        pct, statut, prio = avancements[j % len(avancements)]
        disp = M.DispositifMaitrise.query.filter_by(risque_id=r.id).order_by(M.DispositifMaitrise.id).first()
        echeance = max(date(exo + 1, 6, 30), date.today() + timedelta(days=45 + 15 * j)) if not retard_plans else (date.today() - timedelta(days=20 + 15 * j))
        db.session.add(M.PlanAction(
            reference=f'PA-CIB-{exo}-{j + 1:02d}', nom=f'Renforcer la maîtrise : {r.intitule}'[:200],
            description=(f'{n} anomalie(s) relevée(s) sur l’exécution {exo}. Actions : rappel des règles aux gestionnaires de crédits, '
                         'contrôle de second niveau mensuel par le responsable de la fonction financière, revue trimestrielle en comité.'),
            date_debut=date(exo + 1, 1, 15), date_fin_prevue=echeance, statut=statut, pourcentage_realisation=pct,
            priorite=prio, risque_id=r.id, dispositif_id=getattr(disp, 'id', None), responsable_id=resp[j % len(resp)],
            created_by=evaluateur_id, client_id=cid))
        nb_pa += 1
    nb_cc = 0
    if _sur(M, 'CampagneControle'):
        ctrl = int(imp.nb_lignes or 0)
        ano = int(imp.nb_anomalies or 0)
        motifs = [f'{v.get("titre") or c} : {v.get("nb")}' for c, v in sorted((imp.resultats or {}).items(), key=lambda x: -int((x[1] or {}).get('nb') or 0))
                  if int((v or {}).get('nb') or 0)][:8]
        c = M.CampagneControle(
            reference=f'CCB-{exo}-01', nom=f'Contrôle interne budgétaire — engagements {exo}', statut='termine',
            description='Contrôle de 100 % des engagements de l’exercice à partir de l’export du système d’exécution budgétaire.',
            date_debut=date(exo + 1, 1, 5), date_fin=date(exo + 1, 1, 20), volume_previsionnel=ctrl, nb_dossiers_prevus=ctrl,
            nb_dossiers_controles=ctrl, nb_anomalies=ano, nb_conformes=max(0, ctrl - ano), motifs_anomalie=motifs,
            createur_id=evaluateur_id, valideur_id=valideur_id or evaluateur_id, client_id=cid, direction_id=direction_id)
        for champ, val in (('taux_conformite', round(100 * (ctrl - ano) / ctrl, 2) if ctrl else 0),
                           ('conclusion', f'Les anomalies relevées sont rattachées aux risques budgétaires ; {nb_pa} plan(s) d’action ouvert(s).')):
            if hasattr(c, champ):
                setattr(c, champ, val)
        db.session.add(c)
        nb_cc = 1
    db.session.flush()
    return (f'{len(risques)} risques budgétaires évalués (campagne « {camp.nom} »), dispositifs évalués selon les anomalies, '
            f'{nb_pa} plans d’action, {nb_cc} campagne de contrôle terminée')
