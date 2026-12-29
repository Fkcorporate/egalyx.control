"""
egalyx/demo_supervision.py — démonstration « supervision consolidée de la réforme budgétaire ».

Crée une organisation superviseur (direction de la réforme budgétaire, fictive) et cinq ministères fictifs (A à E) aux
profils contrastés, chacun avec : contrôle budgétaire (programmes, exécution de l'exercice précédent contrôlée), performance
des programmes (objectifs, indicateurs, réalisés), contrôle interne budgétaire (risques évalués à partir des anomalies,
dispositifs, plans d'action), état du rapport annuel de performance. Puis le groupe de supervision qui les relie.

Profils (lecture croisée exécution × performance, mêmes seuils que la page « Performance des programmes ») :
  A Économie et finances  → efficient            RAP validé
  B Santé                 → dépense sans résultat RAP en cours, plans d'action en retard
  C Éducation             → intermédiaire         RAP soumis (à valider par le superviseur)
  D Équipement et routes  → retard global         RAP en cours, plans d'action en retard
  E Agriculture           → sous-consommation     RAP renvoyé avec un commentaire

Toutes les données sont fictives. Une étape qui échoue n'empêche pas les autres (transactions imbriquées).
"""
import hashlib
import random
from datetime import date, datetime, timedelta

from egalyx.demo import _mot_de_passe
from egalyx.demo_ministere import _sur, evaluer_controle_interne_budgetaire

NOM_SUPERVISEUR = 'Direction de la réforme budgétaire (démonstration)'
NOM_GROUPE = 'Ministères pilotes — budget-programmes'

# (lettre, secteur, part des paiements retirés, facteur d'atteinte des cibles, plans, plans en retard, partage, état du RAP)
MINISTERES = [
    ('A', 'Économie et finances', 0.00, 1.12, 1, False, 'synthese', 'valide'),
    ('B', 'Santé', 0.00, 0.10, 4, True, 'detail', None),
    ('C', 'Éducation', 0.02, 0.60, 2, False, 'detail', 'soumis'),
    ('D', 'Équipement et routes', 0.55, 0.20, 3, True, 'detail', None),
    ('E', 'Agriculture', 0.55, 1.10, 1, False, 'detail', 'renvoye'),
]

# programmes P02 et P03 par secteur (P01 « Administration générale » est commun) : (libellé, objectif, [(code, libellé, unité, sens, réf, cible)])
SECTEURS = {
    'Économie et finances': [
        ('Politique économique et financière', 'Améliorer la qualité des prévisions macroéconomiques',
         [('1.1', 'Écart entre croissance prévue et réalisée', 'points', 'baisse', 1.8, 0.8),
          ('1.2', 'Notes de conjoncture publiées dans les délais', 'nb', 'hausse', 2, 4)]),
        ('Gestion des finances publiques', 'Accélérer le paiement de la dépense',
         [('1.1', 'Délai moyen de paiement des fournisseurs', 'jours', 'baisse', 70, 45),
          ('1.2', 'Part des dépenses sans anomalie au contrôle', '%', 'hausse', 85, 97)])],
    'Santé': [
        ('Offre de soins', 'Rapprocher les soins de qualité des populations',
         [('1.1', 'Taux de couverture vaccinale (pentavalent 3)', '%', 'hausse', 82, 92),
          ('1.2', 'Taux de disponibilité des médicaments traceurs', '%', 'hausse', 68, 90)]),
        ('Santé communautaire et prévention', 'Renforcer la prévention',
         [('1.1', 'Accouchements assistés par un personnel qualifié', '%', 'hausse', 74, 85),
          ('1.2', 'Délai moyen de rupture de stock en centre de santé', 'jours', 'baisse', 21, 7)])],
    'Éducation': [
        ('Enseignement primaire', 'Améliorer l’accès et la réussite au primaire',
         [('1.1', 'Taux d’achèvement du primaire', '%', 'hausse', 78, 86),
          ('1.2', 'Ratio élèves par enseignant', 'élèves', 'baisse', 48, 42)]),
        ('Enseignement secondaire', 'Renforcer la qualité du secondaire',
         [('1.1', 'Taux de réussite au BEPC', '%', 'hausse', 55, 65),
          ('1.2', 'Salles de classe construites', 'nb', 'hausse', 0, 600)])],
    'Équipement et routes': [
        ('Infrastructures routières', 'Développer le réseau routier bitumé',
         [('1.1', 'Kilomètres de routes bitumées livrés', 'km', 'hausse', 0, 450),
          ('1.2', 'Délai moyen de passation des marchés', 'jours', 'baisse', 160, 90)]),
        ('Entretien du réseau', 'Préserver le patrimoine routier',
         [('1.1', 'Part du réseau en bon état', '%', 'hausse', 42, 55),
          ('1.2', 'Kilomètres de pistes rurales entretenues', 'km', 'hausse', 0, 3000)])],
    'Agriculture': [
        ('Production agricole', 'Accroître la production vivrière',
         [('1.1', 'Production de riz paddy', 'milliers t', 'hausse', 1650, 1900),
          ('1.2', 'Producteurs encadrés', 'milliers', 'hausse', 180, 240)]),
        ('Développement rural', 'Améliorer les revenus en milieu rural',
         [('1.1', 'Kilomètres de pistes agricoles réhabilitées', 'km', 'hausse', 0, 1200),
          ('1.2', 'Coopératives accompagnées', 'nb', 'hausse', 300, 420)])],
}
P01 = ('Administration générale', 'Améliorer le pilotage et la gestion des ressources',
       [('1.1', 'Taux de réalisation du plan de travail annuel', '%', 'hausse', 72, 85),
        ('1.2', 'Part des agents formés dans l’année', '%', 'hausse', 40, 60)])


def _realise(ref, cible, k):
    v = ref + (cible - ref) * k
    return round(v, 1) if isinstance(cible, float) or isinstance(ref, float) or abs(v) < 100 else round(v)


def creer_demo_supervision(db, graine=21):
    """Crée le superviseur, les 5 ministères et le groupe. Retourne (client superviseur, identifiants, rapport)."""
    import models as M
    from egalyx import budget, budget_exemple as bx, budget_moteur as bm, options_client, supervision
    from egalyx.modules_client import activer_module
    hasard = random.Random(graine)
    maintenant = datetime.utcnow()
    exo = date.today().year - 1
    rapport, identifiants = [], []

    def nouvelle_ref():
        n = 1
        while M.Client.query.filter_by(reference=f'DEMO{n:02d}').first():
            n += 1
        return f'DEMO{n:02d}'

    def organisation(nom, contact):
        ref = nouvelle_ref()
        c = M.Client(nom=nom, reference=ref, contact_nom=contact, contact_email=f'contact.{ref.lower()}@exemple.invalid', is_active=True,
                     date_activation=maintenant, date_expiration=maintenant + timedelta(days=365))
        db.session.add(c)
        db.session.flush()
        return c, ref

    def utilisateur(c, ref, code, libelle, admin, perms=None):
        mdp = _mot_de_passe()
        u = M.User(username=f'{code}_{ref.lower()}', email=f'{code}.{ref.lower()}@exemple.invalid', role='admin' if admin else 'manager',
                   client_id=c.id, is_client_admin=admin, is_active=True, department=libelle[:100])
        if perms:
            u.permissions = dict(perms)
        try:
            u.set_password(mdp, check_history=False)
        except TypeError:
            u.set_password(mdp)
        db.session.add(u)
        db.session.flush()
        identifiants.append((u.username, mdp, f'{c.nom} — {libelle}'))
        return u

    def etape(nom, fonction):
        sp = db.session.begin_nested()
        try:
            res = fonction()
            sp.commit()
            rapport.append((nom, True, res))
            return True
        except Exception as e:  # noqa: BLE001
            sp.rollback()
            rapport.append((nom, False, f'{type(e).__name__} : {e}'[:300]))
            return False

    # ---------------------------------------------------------------- superviseur
    ctx = {}

    def superviseur():
        c, ref = organisation(NOM_SUPERVISEUR, 'Direction de la réforme budgétaire')
        u = utilisateur(c, ref, 'superviseur', 'Directeur (supervision consolidée)', True)
        activer_module(c, supervision.CODE_MODULE, True)
        u.permissions = dict(u.permissions or {}, can_view_supervision=True, can_manage_supervision=True, can_export_data=True)
        try:
            M.marquer_json_modifie(u, 'permissions')
        except Exception:  # noqa: BLE001
            pass
        g = M.GroupeSupervision(nom=NOM_GROUPE, client_superviseur_id=c.id, actif=True, created_by=u.id,
                                description='Groupe de démonstration : cinq ministères fictifs aux profils contrastés.')
        db.session.add(g)
        db.session.flush()
        ctx.update(sup=c, sup_user=u, groupe=g)
        return f'« {c.nom} » ({ref}), module « Supervision consolidée » activé, groupe « {g.nom} » créé'
    etape('Organisation superviseur', superviseur)
    if 'groupe' not in ctx:
        db.session.commit()
        return None, identifiants, rapport

    # ---------------------------------------------------------------- ministères
    for lettre, secteur, retrait, k, nb_plans, retard, niveau, rap in MINISTERES:
        def ministere(lettre=lettre, secteur=secteur, retrait=retrait, k=k, nb_plans=nb_plans, retard=retard, niveau=niveau, rap=rap):
            c, ref = organisation(f'Ministère {lettre} — {secteur} (démonstration)', 'Responsable de la fonction financière')
            cid = c.id
            try:
                from egalyx.profil_reglementaire import definir_secteur
                definir_secteur(cid, 'public')
            except Exception:  # noqa: BLE001
                pass
            admin = utilisateur(c, ref, 'admin', 'Administrateur', True)
            rffim = utilisateur(c, ref, 'rffim', 'Responsable de la fonction financière', False,
                                {'can_view_dashboard': True, 'can_view_budget': True, 'can_manage_budget': True,
                                 'can_view_action_plans': True, 'can_manage_action_plans': True, 'can_manage_risks': True})
            activer_module(c, 'controle_budgetaire', True)
            options_client.definir(cid, dict(options_client.options(cid), budget_performance=True, budget_maitrise_proposee=True))
            # programmes (mêmes codes que l'export d'exemple), libellés du secteur
            libelles = [P01[0]] + [x[0] for x in SECTEURS[secteur]]
            progs = []
            for i, (code, _lib, credits) in enumerate(bx.PROGRAMMES):
                p = M.ProgrammeBudgetaire(client_id=cid, code=code, libelle=libelles[i], credits=credits, exercice=exo,
                                          responsable_id=rffim.id if i else admin.id, indicateurs={}, actif=True, created_by=admin.id)
                db.session.add(p)
                progs.append(p)
            db.session.flush()
            # exécution : export d'exemple, une part des paiements retirée pour les profils en retard d'exécution
            lignes = bx.lignes(exo, ['Direction des affaires financières', 'Direction des services déconcentrés'], graine=hasard.randint(1, 9999))
            h = random.Random(hasard.randint(1, 9999))
            for x in lignes:
                if retrait and h.random() < retrait:
                    for col in ('Date paiement', 'Montant payé'):
                        x[col] = ''
            octets = bx.en_csv(lignes)
            entetes, _l, _i = bm.lire(octets, f'execution_{exo}.csv')
            imp = M.ImportExecutionBudgetaire(client_id=cid, exercice=exo, nom_fichier=f'execution_budgetaire_{exo}.csv',
                                              empreinte=hashlib.sha256(octets).hexdigest(), date_extraction=date(exo, 12, 31),
                                              statut='a_associer', entetes=entetes, correspondance=bm.proposer(entetes), parametres={},
                                              brut=budget._chiffrer(octets), created_by=admin.id)
            db.session.add(imp)
            db.session.flush()
            budget.analyser(imp, admin.id)
            budget.alimenter_indicateurs(imp, admin.id)
            budget.creer_cartographie(cid, admin.id)
            # performance : un objectif et deux indicateurs par programme, réalisés selon le profil
            blocs = [P01] + SECTEURS[secteur]
            n_ind = 0
            for p, (_lib, objectif, inds) in zip(progs, blocs):
                o = M.ObjectifPerformance(client_id=cid, programme_id=p.id, exercice=exo, numero='OS 1', libelle=objectif, ordre=1,
                                          created_by=admin.id)
                db.session.add(o)
                db.session.flush()
                for j, (code, lib, unite, sens, ref_, cible) in enumerate(inds, 1):
                    kk = max(0.0, k + (-.08, .08)[j % 2])
                    db.session.add(M.IndicateurPerformance(
                        client_id=cid, objectif_id=o.id, programme_id=p.id, code=code, libelle=lib, unite=unite, sens=sens,
                        annee_reference=exo - 1, valeur_reference=ref_, cible=cible, realise=_realise(ref_, cible, kk),
                        realise_le=date(exo, 12, 31), source='Rapports d’activité', ordre=j, created_by=rffim.id))
                    n_ind += 1
            db.session.flush()
            # contrôle interne budgétaire
            if lettre == 'A':                 # appétence au risque déclarée par la direction (Paramètres > Risques)
                M.db.session.add(M.ParametresRisque(client_id=cid, appetence_score_net=10,
                                                    appetence_declaration='Risque net accepté jusqu’à 10/25 sur la chaîne de la dépense.'))
                M.db.session.flush()
            res_cib = evaluer_controle_interne_budgetaire(M, cid, rffim.id, admin.id, nb_plans=nb_plans, retard_plans=retard,
                                                          ecart_justifie=(lettre == 'C'))
            # incidents déclarés depuis les anomalies graves (ministères en difficulté)
            if retard:
                from egalyx import budget_suites, budget_donnees as bd
                carto_b = M.Cartographie.query.filter(M.Cartographie.client_id == cid, M.Cartographie.nom.ilike('Risques budgétaires%')).first()
                par_intitule = {r.intitule: r.id for r in M.Risque.query.filter_by(cartographie_id=carto_b.id).all()} if carto_b else {}
                risques_ids = {x[0]: par_intitule.get(x[2]) for x in bd.RISQUES}
                n_inc = 0
                for code_t in ('BUD_DOUBLE_PAIEMENT', 'BUD_RIB_MULTIPLES', 'BUD_DEPASSEMENT'):
                    r_t = (imp.resultats or {}).get(code_t) or {}
                    for a in (r_t.get('anomalies') or [])[:1]:
                        if budget_suites.creer_incident(imp, r_t, a, risques_ids, rffim.id) is not None:
                            n_inc += 1
                res_cib += f' ; {n_inc} incident(s) déclaré(s)'
            # circuit du RAP
            if rap in ('valide', 'soumis', 'renvoye'):
                supervision.changer_etat_rap(cid, exo, 'soumis', rffim.id)
            if rap == 'valide':
                supervision.changer_etat_rap(cid, exo, 'valide', ctx['sup_user'].id, 'Rapport complet et conforme au canevas.')
            if rap == 'renvoye':
                supervision.changer_etat_rap(cid, exo, 'renvoye', ctx['sup_user'].id,
                                             'Expliquer l’écart sur les pistes agricoles et joindre la source des données de production.')
            db.session.add(M.MembreSupervision(groupe_id=ctx['groupe'].id, client_id=cid, libelle=f'Ministère {lettre} · {secteur}',
                                               niveau=niveau, actif=True, ajoute_par=ctx['sup_user'].id))
            db.session.flush()
            s = supervision.synthese(cid, exo)
            lib = supervision.DIAGNOSTICS[s['categorie']][0]
            return (f'{imp.nb_lignes} engagements contrôlés, {imp.nb_anomalies} anomalies, {n_ind} indicateurs, '
                    f'{(s["execution"] or 0):.0f} % payé, {(s["taux_atteints"] or 0):.0f} % des cibles atteintes → {lib} ; {res_cib} ; '
                    f'RAP : {supervision.STATUTS_RAP[s["rap"]][0]}')
        etape(f'Ministère {lettre} — {secteur}', ministere)

    db.session.commit()
    return ctx['sup'], identifiants, rapport
