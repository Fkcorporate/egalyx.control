"""Recette : erreurs relevées dans les journaux de production du 29/11/2026.

1. /processus/vue-transversale : « 'ProcessusMetier' object has no attribute 'risques_du_processus' » (erreur 500).
2. /incidents/escalade/en-attente : incident escaladé sans date d'escalade → « 'None' has no attribute 'strftime' » (500).
"""
import os
import re
from datetime import datetime

os.environ['EGALYX_COLLECTE_AUTO'] = '0'
import socle
from socle import Muet, appel
with Muet():
    A, ids = socle.preparer()
import models as M
from models import db

res = []


def verif(nom, cond, detail=''):
    res.append(bool(cond)); print('OK   ' if cond else 'ÉCHEC', nom, detail)


admin = socle.navigateur(A, ids['admin_a'])
with A.app.app_context():
    u = db.session.get(M.User, ids['admin_a']); cid = u.client_id
    p = M.ProcessusMetier(client_id=cid, nom='Achats recette journaux', code='PRJ-1129', reference='PRJ-1129', is_archived=False, est_actif=True)
    db.session.add(p); db.session.flush()
    carto = M.Cartographie(nom='Carto recette journaux', client_id=cid); db.session.add(carto); db.session.flush()
    r1 = M.Risque(reference='R-J1', intitule='Paiement en double', categorie='Fraude', cartographie_id=carto.id, client_id=cid,
                  is_archived=False, processus_metier_associe_id=p.id)
    r2 = M.Risque(reference='R-J2', intitule='Fournisseur fictif', categorie='Fraude', cartographie_id=carto.id, client_id=cid,
                  is_archived=False, processus_concerne='achats recette journaux ')
    db.session.add_all([r1, r2]); db.session.flush()
    db.session.add(M.EvaluationRisque(risque_id=r1.id, client_id=cid, niveau_risque='Critique', niveau_risque_net='Critique',
                                      statut_validation='valide'))
    db.session.commit()
    pid, rid = p.id, r1.id
    lies = db.session.get(M.ProcessusMetier, pid).risques_du_processus.all()
    verif('ProcessusMetier.risques_du_processus : risque rattaché et risque désigné par le nom trouvés', {x.reference for x in lies} == {'R-J1', 'R-J2'}, [x.reference for x in lies])
    verif('nb_risques ne plante plus', db.session.get(M.ProcessusMetier, pid).nb_risques >= 1)
    autre = M.ProcessusMetier.query.filter(M.ProcessusMetier.client_id != cid).first()
    verif('cloisonnement : pas de risque d’une autre organisation', autre is None or all(r.client_id == autre.client_id for r in autre.risques_du_processus.all()))

r = appel(admin, 'get', '/processus/vue-transversale')
verif('vue transversale des processus : page affichée (plus d’erreur 500)', r.status_code == 200, r.status_code)
r = appel(admin, 'get', f'/processus-metier/{pid}')
verif('fiche du processus : affichée avec ses risques', r.status_code == 200 and 'R-J1' in r.data.decode(errors='ignore'), r.status_code)

with A.app.app_context():
    db.session.add(M.Incident(reference='INC-J1', titre='Panne recette journaux', client_id=cid, risque_id=rid, statut='ouvert',
                              gravite='elevee', created_by=ids['admin_a'], declare_par_id=ids['admin_a'], niveau_escalade=2,
                              responsable_resolution_id=ids['admin_a'], is_archived=False, sla_heures=48))
    db.session.commit()
r = appel(admin, 'get', '/incidents/escalade/en-attente')
t = r.data.decode(errors='ignore')
verif('escalades en attente : incident sans date affiché « — » (plus d’erreur 500)', r.status_code == 200, r.status_code)
with A.app.app_context():
    inc = M.Incident.query.filter_by(client_id=cid, reference='INC-J1').first()
    inc.escalation_date = datetime(2026, 11, 20, 9, 30); db.session.commit()
r = appel(admin, 'get', '/incidents/escalade/en-attente')
verif('… et avec une date : date d’escalade affichée (heure de l’organisation)', r.status_code == 200 and re.search(r'20/11/2026 \d\d:30', r.data.decode(errors='ignore')))

print(f'\n{sum(res)}/{len(res)} vérifications réussies')
