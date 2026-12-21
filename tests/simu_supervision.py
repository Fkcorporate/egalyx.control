"""Exécute creer_demo_supervision sur le faux ORM strict (colonnes lues dans le vrai models.py), puis la consolidation.
Lancé par test_supervision.py ; affiche le rapport, les diagnostics et se termine par « KO <n> »."""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faux_models_stricts as F  # noqa: E402

M = F.installer()
db = M.db
from flask import Flask  # noqa: E402

app = Flask('demo_supervision')
app.secret_key = 'x'

from egalyx import supervision as S  # noqa: E402
from egalyx.demo_supervision import MINISTERES, creer_demo_supervision  # noqa: E402

with app.test_request_context('/'):
    sup, ids, rapport = creer_demo_supervision(db)
ko = 0
for nom, ok, det in rapport:
    print('OK ' if ok else 'KO ', nom, ':', str(det)[:400])
    ko += not ok
assert sup is not None
print('comptes', sorted(i[0].split('_')[0] for i in ids))
ex = date.today().year - 1
with app.test_request_context('/'):
    assert S.module_actif(sup.id), 'module activé chez le superviseur'
    g = S.groupes_supervises(sup.id)[0]
    mbs = S.membres(g)
    print('membres', len(mbs), [mb.niveau for mb, _c in mbs])
    c = S.consolider(g, ex)
    for mb, cl, s in c['lignes']:
        print('DIAG', mb.libelle, s['categorie'], s['rap'], 'exec', s['execution'], 'atteints', s['taux_atteints'],
              'cib', s['cib']['evalues'], '/', s['cib']['total'], 'retard', s['plans_retard'], 'alerte_anomalies', s['anomalies_elevees'])
    print('TOTAL', c['total'])
    print('POINTS', [p[3] for p in c['points']])
    # cloisonnement : une organisation hors groupe n'est jamais autorisée
    autre = M.Client(nom='Hors groupe', reference='HORS', is_active=True)
    db.session.add(autre)
    db.session.flush()
    assert S.membre_autorise(sup.id, autre.id) is None
    assert S.membre_autorise(mbs[0][1].id, mbs[1][1].id) is None, 'un membre ne voit pas les autres membres'
    assert S.superviseurs_de(mbs[0][1].id)[0][1].id == sup.id
    assert S.superviseurs_de(autre.id) == []
print('KO', ko)
