"""
egalyx/budget_missions.py — les contrôles budgétaires dans l'analyse de données des missions d'audit
(option du super admin « budget_tests_missions », en plus des modules « Contrôle budgétaire » et « Analyse de données »).

brancher() ajoute au moteur de l'analyse de données (analyse_moteur) les 12 contrôles budgétaires, sous le domaine
« Exécution budgétaire », sur le jeu « execution_budgetaire ». Ils restent invisibles pour toute organisation qui n'a pas
l'option : profil_reglementaire.tests() les retire, analyse_donnees n'affiche pas le jeu et refuse son import.
"""
from datetime import date

from egalyx import analyse_moteur as am
from egalyx import budget_donnees as bd
from egalyx import budget_moteur as bm

OPTION = 'budget_tests_missions'
DOMAINE = 'Exécution budgétaire'
CYCLE = ('budget', 'Exécution budgétaire (finances publiques)', [bm.CODE_JEU])
CODES = {t['code'] for t in bm.TESTS}
_branche = {'fait': False}


def option_active(cid):
    """Option cochée par le super admin, modules « Contrôle budgétaire » et « Analyse de données » attribués."""
    from egalyx.options_client import active
    return active(cid, OPTION)


def _requis(t):
    obligatoires = tuple(c[0] for c in bm.champs() if c[2])
    autres = tuple(t['requis'])
    un = ('|'.join(t['requis_un']),) if t['requis_un'] else ()
    return [(bm.CODE_JEU, obligatoires + autres + un)]


def _adaptateur(t):
    def f(c, p):
        df = c.d.get(bm.CODE_JEU)
        if df is None or not len(df):
            return None, 'Importez l’exécution budgétaire.'
        for col in ('programme', 'engagement', 'beneficiaire', 'ligne', 'direction', 'facture', 'mandat', 'rib'):
            if col in df.columns:
                df[col] = df[col].fillna('').astype(str).str.strip()
        colonnes = [ch[0] for ch in bm.champs() if c.a(bm.CODE_JEU, ch[0])]
        ctx = {'colonnes': set(colonnes), 'credits': {}, 'exercice': None, 'date_extraction': c.cloture or date.today()}
        anomalies = t['f'](df, p, ctx)
        dates = dict(zip(df['_ligne'], df['date_engagement']))
        return [{'jeu': bm.CODE_JEU, 'ligne': int(a['ligne']), 'ref': a['engagement'] or '', 'tiers': a['beneficiaire'] or '',
                 'date': am._d(dates.get(a['ligne'])), 'montant': a['montant'], 'motif': a['detail'], 'groupe': None}
                for a in anomalies], len(df)
    return f


def _test_analyse(t):
    from egalyx.budget_audit import CRITERES
    risque = next((x for x in bd.RISQUES if x[0] == t['risque']), None)
    return dict(code=t['code'], titre=t['titre'], domaine=DOMAINE, f=_adaptateur(t), requis=_requis(t),
                params=[(code, lib, defaut, '') for code, lib, defaut in t['params']], niveau=t['niveau'],
                description=t['description'], critere=CRITERES.get(t['code'], ''),
                consequence=risque[4] if risque else '',
                recommandation=('Mettre en place ou renforcer : ' + ' ; '.join(x[0] for x in risque[7]) + '.') if risque and risque[7] else '')


def brancher():
    """Ajoute (une seule fois) les contrôles budgétaires au moteur de l'analyse de données."""
    if _branche['fait']:
        return
    for t in bm.TESTS:
        if t['code'] not in am.TESTS_PAR_CODE:
            x = _test_analyse(t)
            am.TESTS.append(x)
            am.TESTS_PAR_CODE[x['code']] = x
    if DOMAINE not in am.DOMAINES:
        am.DOMAINES.append(DOMAINE)
    try:
        from egalyx import analyse_donnees
        analyse_donnees.PROCESSUS_DU_DOMAINE.setdefault(DOMAINE, 'Exécution budgétaire (chaîne de la dépense)')
    except Exception:  # noqa: BLE001
        pass
    _branche['fait'] = True


def cycles(cid):
    """Cycles de l'analyse de données pour cette organisation (avec l'exécution budgétaire si l'option est active)."""
    return list(am.CYCLES) + ([CYCLE] if option_active(cid) else [])


def jeu_autorise(cid, jeu):
    return jeu != bm.CODE_JEU or option_active(cid)


def filtrer_tests(cid, tests):
    return tests if option_active(cid) else [t for t in tests if t['code'] not in CODES]
