"""Rapports et analyses sur le faux ORM strict : tous les modules, droits, exports PDF et Excel. Finit par FIN."""
import io
import os
import sys
import types
from datetime import date, datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faux_models_stricts as F  # noqa: E402

M = F.installer()
from egalyx import rapports_analyses as ra  # noqa: E402

db = M.db
AUJ = date(2026, 12, 18)
NOW = datetime(2026, 12, 18, 10, 0)
cl = M.Client(nom='Sahel Finance', reference='SAH')
autre = M.Client(nom='Autre', reference='AUT')
db.session.add_all([cl, autre])
db.session.flush()
d1 = M.Direction(nom='Finances', client_id=cl.id)
db.session.add(d1)
db.session.flush()
carto = M.Cartographie(nom='Carto 2026', client_id=cl.id, direction_id=d1.id)
db.session.add(carto)
db.session.flush()
resp = M.User(username='awa', email='a@x', client_id=cl.id, role='utilisateur')
db.session.add(resp)
db.session.flush()
risques = []
for i, (imp, pro, cat) in enumerate([(5, 5, 'Fraude'), (4, 4, 'Financier'), (2, 2, 'Opérationnel'), (1, 1, 'Fraude'), (3, 3, None)]):
    r = M.Risque(reference=f'R-{i + 1:03d}', intitule=f'Risque {i + 1}', categorie=cat, cartographie_id=carto.id,
                 client_id=cl.id, is_archived=False, statut='actif')
    db.session.add(r)
    db.session.flush()
    risques.append(r)
    if i < 4:
        db.session.add(M.EvaluationRisque(risque_id=r.id, impact_conf=imp, probabilite_conf=pro, niveau_maitrise_conf=2,
                                          created_at=NOW - timedelta(days=10 + 40 * i)))
db.session.add(M.Risque(reference='X-1', intitule='Autre client', client_id=autre.id, is_archived=False))
k1 = M.KRI(nom='Écarts de caisse', type_indicateur='kri', risque_id=risques[0].id, seuil_alerte=1, seuil_critique=3,
           sens_evaluation_seuil='superieur', est_actif=True, client_id=cl.id, unite_mesure='nb')
k2 = M.KRI(nom='Taux de recouvrement', type_indicateur='kpi', seuil_alerte=90, seuil_critique=80, sens_evaluation_seuil='inferieur',
           est_actif=True, client_id=cl.id)
k3 = M.KRI(nom='Sans mesure', type_indicateur='kri', est_actif=True, client_id=cl.id)
db.session.add_all([k1, k2, k3])
db.session.flush()
db.session.add_all([M.MesureKRI(kri_id=k1.id, valeur=1, date_mesure=NOW - timedelta(days=60)),
                    M.MesureKRI(kri_id=k1.id, valeur=4, date_mesure=NOW - timedelta(days=5)),
                    M.MesureKRI(kri_id=k2.id, valeur=95, date_mesure=NOW - timedelta(days=200))])
db.session.add_all([M.Incident(reference='INC-1', titre='Vol en caisse', gravite='critique', statut='ouvert', client_id=cl.id,
                               date_occurrence=NOW - timedelta(days=20), impact_financier_reel=500000),
                    M.Incident(reference='INC-2', titre='Panne', gravite='moyenne', statut='resolu', client_id=cl.id,
                               date_occurrence=NOW - timedelta(days=100), cout_estime=100000),
                    M.Incident(reference='INC-3', titre='Ancien', gravite='faible', statut='ferme', client_id=cl.id,
                               date_occurrence=NOW - timedelta(days=500))])
db.session.add_all([M.PlanAction(reference='PA-1', nom='Double validation', statut='en_cours', date_fin_prevue=AUJ - timedelta(days=12),
                                 pourcentage_realisation=40, responsable_id=resp.id, client_id=cl.id, is_archived=False),
                    M.PlanAction(reference='PA-2', nom='Inventaire', statut='termine', date_fin_prevue=AUJ, pourcentage_realisation=100,
                                 client_id=cl.id, is_archived=False),
                    M.PlanAction(reference='PA-3', nom='Annulée', statut='annule', client_id=cl.id, is_archived=False)])
a1 = M.Audit(reference='AUD-1', titre='Audit achats', statut='termine', date_debut_prevue=date(2026, 3, 1),
             date_fin_reelle=date(2026, 5, 1), client_id=cl.id, is_archived=False)
db.session.add(a1)
db.session.flush()
db.session.add_all([M.Recommandation(reference='REC-1', description='Contre-appel des RIB', statut='a_traiter', audit_id=a1.id,
                                     date_echeance=AUJ - timedelta(days=30), client_id=cl.id, responsable_id=resp.id),
                    M.Recommandation(reference='REC-2', description='Séparer les tâches', statut='termine', audit_id=a1.id, client_id=cl.id)])
db.session.add_all([M.DispositifMaitrise(reference='DM-1', nom='Rapprochement', statut='actif', efficacite_reelle=70, client_id=cl.id,
                                         is_archived=False, date_derniere_verification=AUJ - timedelta(days=400)),
                    M.VeilleReglementaire(reference='CIRC-01', titre='Nouvelle circulaire', statut='a_analyser', client_id=cl.id,
                                          is_archived=False, date_application=AUJ + timedelta(days=30))])
db.session.commit()


def filtre(modele):
    return modele.query.filter_by(client_id=cl.id)


class U:
    role, is_authenticated = 'admin', True

    def __init__(self, perms):
        self.perms = perms

    def has_permission(self, p):
        return p in self.perms


tous = U({'can_manage_kri', 'can_manage_incidents', 'can_manage_action_plans', 'can_manage_audit', 'can_manage_risks', 'can_manage_regulatory',
          'can_manage_campaigns', 'can_export_data'})
rap = ra.collecter(tous, filtre, AUJ)
S = {s['cle']: s for s in rap['sections']}
assert list(S) == ['risques', 'kri', 'incidents', 'plans', 'audit', 'recommandations', 'controle', 'veille'], list(S)
assert not any(s['erreur'] for s in S.values()), [(k, s['erreur']) for k, s in S.items()]
kp = {k: {l: v for l, v, _ in s['kpis']} for k, s in S.items()}
print(kp)
assert kp['risques']['Risques suivis'] == 5 and kp['risques']['Risques évalués'] == '4 / 5'
top = S['risques']['tableaux'][0]['lignes']
assert top[0][0] == 'R-001' and len(top) == 4, top
assert S['risques']['matrice'] and len(S['risques']['tableaux'][2]['lignes']) >= 1
assert sum(S['risques']['graphiques'][1]['valeurs']) == 4, 'évaluations réelles, plus de valeurs inventées'
assert kp['kri']['Indicateurs actifs'] == 3 and kp['kri']['Sans aucune mesure'] == 1 and kp['kri']['En alerte ou critiques'] == 1
assert S['kri']['tableaux'][0]['lignes'][0][0] == 'Écarts de caisse' and S['kri']['tableaux'][0]['lignes'][0][6] == 'Critique'
assert any('3 mois' in n for n in S['kri']['notes'])
assert kp['incidents']['Incidents sur 12 mois'] == 2 and kp['incidents']['Incidents ouverts'] == 1 and kp['incidents']['Coût sur 12 mois'] == '600 000'
assert kp['plans']['Actions en retard'] == 1 and kp['plans']['Taux de réalisation'] == '50 %'
assert S['plans']['tableaux'][0]['lignes'][0][2] == 'awa' and S['plans']['tableaux'][0]['lignes'][0][4] == 12
assert kp['recommandations']['Recommandations en retard'] == 1 and kp['recommandations']['Taux de mise en œuvre'] == '50 %'
assert kp['audit']['Missions terminées en 2026'] == 1
assert kp['controle']['Non vérifiés depuis plus d’un an'] == 1 and kp['veille']['Entrent en application sous 90 jours'] == 1

# droits : un module sans droit n'apparaît nulle part
def cles(u):
    return [s['cle'] for s in ra.collecter(u, filtre, AUJ)['sections']]


lecteur = U({'can_view_reports'})
assert cles(lecteur) == [], 'lecteur sans module : rapport vide, rien par défaut'
assert not ra.peut_exporter(lecteur) and ra.peut_exporter(tous)

# séparation des activités : auditeur interne ≠ contrôleur interne
auditeur = U({'can_view_reports', 'can_manage_audit', 'can_view_action_plans'})
assert cles(auditeur) == ['plans', 'audit', 'recommandations'], cles(auditeur)
controleur = U({'can_view_reports', 'can_conduct_campaigns', 'can_view_controle_interne_n2'})
assert cles(controleur) == ['controle'], cles(controleur)
suivi_reco = U({'can_view_reports', 'can_view_recommandations'})
assert cles(suivi_reco) == ['recommandations'], 'registre des recommandations sans accès aux missions'
gestion_risques = U({'can_view_reports', 'can_manage_risks'})
assert cles(gestion_risques) == ['risques'], 'le gestionnaire des risques ne voit plus le contrôle interne'

# KRI sans droit sur les risques : ni risque rattaché, ni taux de couverture
kri_seul = U({'can_manage_kri'})
sk = ra.collecter(kri_seul, filtre, AUJ)['sections'][0]
assert sk['cle'] == 'kri' and 'Risques couverts par un KRI' not in [l for l, _, _ in sk['kpis']]
assert all(l[2] == '—' for l in sk['tableaux'][0]['lignes']), sk['tableaux'][0]['lignes']

# un module en panne n'empêche pas le reste
orig = ra.MODULES[2]
ra.MODULES[2] = ('incidents', ('can_manage_incidents',), lambda *a: 1 / 0)
r2 = ra.collecter(tous, filtre, AUJ)
ra.MODULES[2] = orig
assert [s['cle'] for s in r2['sections'] if s['erreur']] == ['incidents'] and len(r2['sections']) == 8

# exports
x = ra.excel(rap, 'Sahel Finance')
from openpyxl import load_workbook  # noqa: E402
wb = load_workbook(io.BytesIO(x))
assert wb.sheetnames[0] == 'Synthèse' and len(wb.sheetnames) == 9, wb.sheetnames
assert any('Écarts de caisse' == c.value for row in wb['Indicateurs (KRI et KPI)'].iter_rows() for c in row)
p = ra.pdf(rap, 'Sahel Finance')
assert p[:5] == b'%PDF-' and len(p) > 20000
open(os.path.join(os.path.dirname(__file__), 'rendu', 'rapports_analyses.pdf'), 'wb').write(p)
open(os.path.join(os.path.dirname(__file__), 'rendu', 'rapports_analyses.xlsx'), 'wb').write(x)
p2 = ra.pdf(ra.collecter(U(set()), lambda m: m.query.filter_by(client_id=-1), AUJ))
assert p2[:5] == b'%PDF-', 'rapport vide : PDF quand même'
import json  # noqa: E402
import pickle  # noqa: E402
json.dumps([s['graphiques'] for s in rap['sections']])          # sérialisable pour les graphiques
pickle.dump({'rapport': rap, 'avec_erreur': r2}, open(os.path.join(os.path.dirname(__file__), 'rendu', 'rapports_analyses.pkl'), 'wb'))
print('FIN')
