"""Exécute creer_demo_ministere sur le faux ORM strict (colonnes lues dans le vrai models.py), bibliothèque de formation
amorcée. Lancé par test_demo_ministere.py ; affiche le rapport et se termine par « KO <n> »."""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faux_models_stricts as F  # noqa: E402

M = F.installer()
db = M.db
from flask import Flask  # noqa: E402

app = Flask('demo')
app.secret_key = 'x'
from egalyx import formation_conformite as fc  # noqa: E402
from egalyx import formation_conformite_lot2 as lot2  # noqa: E402
from egalyx import formation_lot3  # noqa: E402,F401
app.register_blueprint(fc.bp)
lot2.amorcer(app)

import egalyx.bibliotheque as B  # noqa: E402
from egalyx.bibliotheque_donnees import IMPACT_TXT, PROBA_TXT, risques_du_secteur  # noqa: E402


def faux_importer(cid, carto, secteur, indices, auteur_id=None, avec_controles=False):
    """Remplace l'import de la bibliothèque de risques (code existant, testé ailleurs)."""
    out = []
    for r in risques_du_secteur(secteur):
        if r['index'] in indices:
            x = M.Risque(reference=f"R-{secteur}-{r['index']}", intitule=r['intitule'], categorie=r['categorie'],
                         impact=IMPACT_TXT[r['impact']], probabilite=PROBA_TXT[r['probabilite']],
                         cartographie_id=carto.id, client_id=cid, created_by=auteur_id, statut='actif')
            db.session.add(x)
            out.append(x)
    return out


B.importer = faux_importer
import egalyx.demo_ministere as D  # noqa: E402
D._aujourdhui = lambda *a: date.today()
with app.test_request_context('/'):
    client, ids, rapport = D.creer_demo_ministere(db)
ko = 0
for nom, ok, det in rapport:
    print('OK ' if ok else 'KO ', nom, ':', det)
    ko += not ok
for i in ids:
    print('  ', i[0], i[2])
for code in ('dr_bouake', 'agent_bouake', 'qualite'):
    u = next(x for x in M.User._registre if x.username.startswith(code + '_'))
    d = M.Direction.query.get(u.direction_id)
    sv = M.Service.query.get(u.service_id)
    print(code, u.perimetre_acces, getattr(d, 'nom', None), getattr(sv, 'nom', None))
print('plans', [(p.reference, p.direction_id, p.pole_id, p.statut) for p in M.PlanQualiteFonction._registre])
camps = M.CampagneFormationConformite.query.filter_by(client_id=client.id).all()
print('campagnes', len(camps), 'corrective', sum(1 for c in camps if c.origine_type == 'non_conformite'),
      'affectations', M.AffectationFormationConformite.query.filter_by(client_id=client.id).count())
assert fc.module_actif(client.id), 'e-learning ouvert'
from egalyx import budget  # noqa: E402
imp = M.ImportExecutionBudgetaire.query.filter_by(client_id=client.id).first()
drb = next(x for x in M.User._registre if x.username.startswith('dr_bouake_'))
with app.test_request_context('/'):
    from flask import session
    session['_uid'] = drb.id
    _r, s_v, perim = budget.vue(imp, client.id)
print('budget vu par le DR de Bouaké :', sorted(perim['valeurs']), s_v['total']['lignes'], 'lignes sur', imp.nb_lignes)
assert sorted(perim['valeurs']) == ['Direction régionale de Bouaké'] and 0 < s_v['total']['lignes'] < imp.nb_lignes
print('KO', ko)

# ---- performance des programmes : lecture croisée et exports (rendus pour les tests de page)
import pickle  # noqa: E402
from egalyx import budget_performance as BP  # noqa: E402
ex = date.today().year - 1
assert BP.option_active(client.id), 'option budget_performance activée par la démonstration'
T = BP.tableau(client.id, ex)
for l in T['lignes']:
    print('PERF', l['programme'].code, 'exec', l['execution'], 'perf', l['perf'], 'atteints', l['nb_atteints'], '/', l['nb_ind'],
          'anomalies', l['anomalies'], l['ton'], '|', l['diagnostic'][:90])
print('PERF total', T['total'])
assert {l['programme'].code: l['ton'] for l in T['lignes']}['P02'] == 'rouge', 'P02 : dépense sans résultat (scénario de démonstration)'
assert BP.charger_exemple(client.id, ex) == 0, 'pas de doublon si on recharge l’exemple'
docx = BP.document_rap(T, client.nom, 'FCFA')
assert docx[:2] == b'PK' and len(docx) > 20000
SORTIE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rendu')
os.makedirs(SORTIE, exist_ok=True)
open(os.path.join(SORTIE, 'rapport_annuel_performance_demo.docx'), 'wb').write(docx)
svg = BP.svg_croise(T['lignes'])
assert svg.count('<circle') == 3
lignes = []
for l in T['lignes']:
    p = l['programme']
    objs = [{'objectif': {'id': b['objectif'].id, 'numero': b['objectif'].numero, 'libelle': b['objectif'].libelle},
             'indicateurs': [{'ind': {k: getattr(x['ind'], k) for k in ('id', 'code', 'libelle', 'unite', 'sens', 'annee_reference', 'valeur_reference',
                                                                       'cible', 'realise', 'source', 'commentaire')},
                              'progression': x['progression'], 'statut': x['statut']} for x in b['indicateurs']]} for b in l['objectifs']]
    lignes.append(dict({k: v for k, v in l.items() if k not in ('programme', 'objectifs')},
                       programme={'id': p.id, 'code': p.code, 'libelle': p.libelle}, objectifs=objs))
imp = T['import']
pickle.dump({'lignes': lignes, 'total': T['total'], 'exercice': ex, 'svg': svg,
             'import': {'id': imp.id, 'nom_fichier': imp.nom_fichier, 'date_extraction': imp.date_extraction} if imp else None},
            open(os.path.join(SORTIE, 'budget_performance_demo.pkl'), 'wb'))
print('PERF OK')
