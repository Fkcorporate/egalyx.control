"""
egalyx/budget_moteur.py — moteur du contrôle budgétaire : lecture de l'export d'exécution, tests sur la chaîne de la dépense,
synthèse par programme et par direction. Sans Flask ni base de données ; déterministe (même fichier + mêmes réglages =
même résultat). Lecture et correspondance des colonnes : celles de l'analyse de données (analyse_moteur), avec le jeu
« execution_budgetaire » (déclaré ici, absent des cycles de l'analyse de données : il n'apparaît que dans ce module).

Chaque anomalie renvoie à la ligne du fichier d'origine. Un test dont une colonne manque est « non applicable » et dit
laquelle importer. Une valeur illisible n'est jamais devinée : la ligne est écartée du test qui en a besoin.
"""
import unicodedata
from datetime import date, datetime, timedelta

import pandas as pd

from egalyx import analyse_moteur as am
from egalyx.budget_donnees import JEU

CODE_JEU = 'execution_budgetaire'
am.JEUX.setdefault(CODE_JEU, JEU)
MAX_ANOMALIES = 300
NIVEAUX = {'eleve': 'Élevé', 'moyen': 'Moyen', 'faible': 'Faible'}


# ====================================================================== lecture
def lire(octets, nom_fichier):
    return am.lire_fichier(octets, nom_fichier)


def proposer(entetes):
    return am.proposer_correspondance(CODE_JEU, entetes)


def manquants(correspondance):
    return am.obligatoires_manquants(CODE_JEU, correspondance)


def normaliser(entetes, lignes_brutes, correspondance, premiere_ligne=2):
    df, qualite = am.normaliser(CODE_JEU, entetes, lignes_brutes, correspondance, premiere_ligne)
    for c in ('programme', 'engagement', 'beneficiaire', 'ligne', 'direction', 'facture', 'mandat', 'rib'):
        df[c] = df[c].fillna('').astype(str).str.strip()
    return df, qualite


def vers_octets(df):
    return am.vers_octets(df)


def depuis_octets(octets):
    df = am.depuis_octets(CODE_JEU, octets)
    for c in ('programme', 'engagement', 'beneficiaire', 'ligne', 'direction', 'facture', 'mandat', 'rib'):
        df[c] = df[c].fillna('').astype(str).str.strip()
    return df


def champs():
    return JEU['champs']


# ====================================================================== outils
def _cle(v):
    s = unicodedata.normalize('NFKD', str(v or '')).encode('ascii', 'ignore').decode().lower()
    return ''.join(ch for ch in s if ch.isalnum())


def _f(x):
    try:
        if x is None or pd.isna(x):
            return None
        return float(x)
    except (TypeError, ValueError):
        return None


def _d(x):
    if x is None:
        return None
    try:
        if pd.isna(x):                      # None, NaN et NaT (NaT passe pour une date : on le teste d'abord)
            return None
    except (TypeError, ValueError):
        pass
    if isinstance(x, datetime):
        return x.date()
    return x if isinstance(x, date) else None


def _fr(x):
    return am._fr(x)


def _anomalie(r, detail, montant=None):
    return {'ligne': int(r['_ligne']), 'programme': r.get('programme') or '', 'engagement': r.get('engagement') or '',
            'beneficiaire': r.get('beneficiaire') or '', 'direction': r.get('direction') or '',
            'montant': _f(montant if montant is not None else r.get('montant_engage')), 'detail': detail}


def _lignes(df):
    return df.to_dict('records')


def _feries(texte):
    jours = set()
    for x in (texte or '').replace(',', ' ').split():
        try:
            j, m = x.split('/')[:2]
            jours.add((int(j), int(m)))
        except ValueError:
            continue
    return jours


# ====================================================================== tests
def t_paiement_avant_engagement(df, p, ctx):
    res = []
    for r in _lignes(df):
        de = _d(r['date_engagement'])
        for champ, lib in (('date_paiement', 'payé'), ('date_mandat', 'mandaté'), ('date_liquidation', 'liquidé')):
            dx = _d(r.get(champ))
            if de and dx and dx < de:
                res.append(_anomalie(r, f'{lib.capitalize()} le {dx:%d/%m/%Y}, avant l’engagement du {de:%d/%m/%Y} '
                                        f'({(de - dx).days} jour(s) plus tôt).', r.get('montant_paye') if champ == 'date_paiement' else None))
                break
    return res


def t_avant_service_fait(df, p, ctx):
    res = []
    for r in _lignes(df):
        sf = _d(r.get('service_fait'))
        paye = _f(r.get('montant_paye')) or (1 if _d(r.get('date_paiement')) else 0)
        if sf is None:
            if paye and (_d(r.get('date_paiement')) or _d(r.get('date_liquidation'))):
                res.append(_anomalie(r, 'Dépense liquidée ou payée sans date de service fait.', r.get('montant_paye') or r.get('montant_liquide')))
            continue
        for champ, lib in (('date_liquidation', 'Liquidée'), ('date_mandat', 'Mandatée'), ('date_paiement', 'Payée')):
            dx = _d(r.get(champ))
            if dx and dx < sf:
                res.append(_anomalie(r, f'{lib} le {dx:%d/%m/%Y}, avant le service fait du {sf:%d/%m/%Y}.',
                                     r.get('montant_liquide') or r.get('montant_engage')))
                break
    return res


def t_visa_tardif(df, p, ctx):
    res = []
    for r in _lignes(df):
        visa, sf, liq = _d(r.get('visa_cf')), _d(r.get('service_fait')), _d(r.get('date_liquidation'))
        if visa is None:
            if liq or _d(r.get('date_paiement')):
                res.append(_anomalie(r, 'Dépense liquidée ou payée sans visa du contrôle financier.'))
            continue
        ref = sf or liq
        if ref and visa > ref:
            quoi = 'service fait' if sf else 'liquidation'
            res.append(_anomalie(r, f'Visa du contrôle financier le {visa:%d/%m/%Y}, après le {quoi} du {ref:%d/%m/%Y} : '
                                    'engagement de régularisation.'))
    return res


def t_depassement(df, p, ctx):
    """Engagements cumulés supérieurs aux crédits : par ligne (colonne « crédit » du fichier), sinon par programme
    (crédits saisis dans la fiche du programme)."""
    res = []
    tol = float(p.get('tolerance') or 0)
    if 'credit' in ctx['colonnes'] and df['credit'].notna().any():
        cle = ['programme', 'ligne'] if 'ligne' in ctx['colonnes'] else ['programme']
        for k, g in df.groupby(cle, sort=True):
            credit = g['credit'].max(skipna=True)
            engage = g['montant_engage'].sum(skipna=True)
            if pd.notna(credit) and engage > credit + tol:
                r = g.sort_values('date_engagement').iloc[-1].to_dict()
                nom = ' / '.join(str(x) for x in (k if isinstance(k, tuple) else (k,)))
                res.append(_anomalie(r, f'{nom} : {_fr(engage)} engagés pour {_fr(credit)} de crédits ({_fr(engage - credit)} de dépassement).',
                                     engage - credit))
        return res
    credits = ctx.get('credits') or {}
    for prog, g in df.groupby('programme', sort=True):
        credit = credits.get(_cle(prog))
        engage = g['montant_engage'].sum(skipna=True)
        if credit and engage > credit + tol:
            r = g.sort_values('date_engagement').iloc[-1].to_dict()
            res.append(_anomalie(r, f'Programme {prog} : {_fr(engage)} engagés pour {_fr(credit)} de crédits '
                                    f'({_fr(engage - credit)} de dépassement).', engage - credit))
    return res


def t_double_paiement(df, p, ctx):
    jours = int(p.get('jours') or 30)
    res, vus = [], set()
    base = df[df['beneficiaire'] != ''].copy()
    base['_b'] = base['beneficiaire'].map(_cle)
    base['_mt'] = base['montant_paye'].where(base['montant_paye'].notna() & (base['montant_paye'] > 0), base['montant_engage'])
    base['_dt'] = base['date_paiement'].where(base['date_paiement'].notna(), base['date_engagement'])
    if 'facture' in ctx['colonnes']:
        f = base[base['facture'] != ''].copy()
        f['_f'] = f['facture'].map(_cle)
        for (_b, _ff), g in f.groupby(['_b', '_f']):
            if g['engagement'].nunique() > 1:
                g = g.sort_values('_dt')
                for r in g.iloc[1:].to_dict('records'):
                    vus.add(r['_ligne'])
                    res.append(_anomalie(r, f'Facture {r["facture"]} déjà imputée sur l’engagement {g.iloc[0]["engagement"]} '
                                            f'(ligne {int(g.iloc[0]["_ligne"])}).', r['_mt']))
    for (_b, _m), g in base[base['_mt'] > 0].groupby(['_b', '_mt']):
        if len(g) < 2:
            continue
        g = g.sort_values('_dt')
        prec = None
        for r in g.to_dict('records'):
            if prec is not None and r['_ligne'] not in vus and r['engagement'] != prec['engagement']:
                d1, d2 = _d(prec['_dt']), _d(r['_dt'])
                if d1 and d2 and (d2 - d1).days <= jours:
                    res.append(_anomalie(r, f'Même bénéficiaire et même montant que l’engagement {prec["engagement"]} '
                                            f'(ligne {int(prec["_ligne"])}), {(d2 - d1).days} jour(s) d’écart.', r['_mt']))
            prec = r
    return res


def t_fractionnement(df, p, ctx):
    seuil, jours = float(p.get('seuil') or 10_000_000), int(p.get('jours') or 30)
    res = []
    base = df[(df['beneficiaire'] != '') & df['montant_engage'].notna() & (df['montant_engage'] < seuil) & df['date_engagement'].notna()].copy()
    base['_b'] = base['beneficiaire'].map(_cle)
    for _b, g in base.groupby('_b'):
        g = g.sort_values('date_engagement').to_dict('records')
        i = 0
        while i < len(g):
            j, total = i, 0.0
            groupe = []
            while j < len(g) and (_d(g[j]['date_engagement']) - _d(g[i]['date_engagement'])).days <= jours:
                total += g[j]['montant_engage']
                groupe.append(g[j])
                j += 1
            if len(groupe) >= 2 and total >= seuil:
                r = groupe[0]
                res.append(_anomalie(r, f'{len(groupe)} engagements de moins de {_fr(seuil)} pour {r["beneficiaire"]} en '
                                        f'{(_d(groupe[-1]["date_engagement"]) - _d(r["date_engagement"])).days} jour(s), '
                                        f'{_fr(total)} au total (engagements {", ".join(x["engagement"] for x in groupe[:6])}'
                                        f'{"…" if len(groupe) > 6 else ""}).', total))
                i = j
            else:
                i += 1
    return res


def t_rib_multiples(df, p, ctx):
    res = []
    base = df[(df['beneficiaire'] != '') & (df['rib'] != '')].copy()
    base['_b'] = base['beneficiaire'].map(_cle)
    base['_r'] = base['rib'].map(am.norm_rib)
    for _b, g in base.groupby('_b'):
        ribs = sorted(x for x in g['_r'].unique() if x)
        if len(ribs) > 1:
            r = g.iloc[0].to_dict()
            res.append(_anomalie(r, f'{r["beneficiaire"]} payé sur {len(ribs)} comptes différents : '
                                    + ', '.join('…' + x[-6:] for x in ribs[:5]) + '.', g['montant_paye'].sum(skipna=True) or None))
    return res


def t_arrieres(df, p, ctx):
    jours = int(p.get('jours') or 90)
    ref = ctx.get('date_extraction') or date.today()
    res = []
    for r in _lignes(df):
        liq = _d(r.get('date_liquidation'))
        if not liq:
            continue
        reste = (_f(r.get('montant_liquide')) or _f(r.get('montant_engage')) or 0) - (_f(r.get('montant_paye')) or 0)
        if _d(r.get('date_paiement')) and reste <= 0:
            continue
        if reste > 0 and (ref - liq).days > jours:
            res.append(_anomalie(r, f'Liquidé le {liq:%d/%m/%Y}, non payé depuis {(ref - liq).days} jours ({_fr(reste)} restant dus).', reste))
    return res


def t_delai_paiement(df, p, ctx):
    jours = int(p.get('jours') or 90)
    res = []
    for r in _lignes(df):
        liq, pay = _d(r.get('date_liquidation')), _d(r.get('date_paiement'))
        if liq and pay and (pay - liq).days > jours:
            res.append(_anomalie(r, f'Payé {(pay - liq).days} jours après la liquidation (le {pay:%d/%m/%Y}).', r.get('montant_paye')))
    return res


def t_paye_sup_engage(df, p, ctx):
    tol = float(p.get('tolerance') or 1)
    res = []
    for r in _lignes(df):
        eng, liq, man, pay = (_f(r.get(c)) for c in ('montant_engage', 'montant_liquide', 'montant_mandate', 'montant_paye'))
        for (a, la), (b, lb) in (((pay, 'payé'), (eng, 'engagé')), ((liq, 'liquidé'), (eng, 'engagé')), ((man, 'mandaté'), (liq, 'liquidé'))):
            if a is not None and b is not None and a > b + tol:
                res.append(_anomalie(r, f'Montant {la} ({_fr(a)}) supérieur au montant {lb} ({_fr(b)}).', a - b))
                break
    return res


def t_fin_exercice(df, p, ctx):
    jours, seuil = int(p.get('jours') or 15), float(p.get('seuil') or 0)
    an = ctx.get('exercice') or (int(df['date_engagement'].dt.year.mode().iloc[0]) if df['date_engagement'].notna().any() else None)
    if not an:
        return []
    debut = date(an, 12, 31) - timedelta(days=jours - 1)
    res = []
    for r in _lignes(df):
        de = _d(r['date_engagement'])
        if de and debut <= de <= date(an, 12, 31) and (_f(r['montant_engage']) or 0) >= seuil:
            res.append(_anomalie(r, f'Engagé le {de:%d/%m/%Y}, dans les {jours} derniers jours de l’exercice {an}.'))
    return res


def t_weekend(df, p, ctx):
    feries = _feries(p.get('feries'))
    res = []
    for r in _lignes(df):
        for champ, lib in (('date_paiement', 'Paiement'), ('date_mandat', 'Mandatement')):
            dx = _d(r.get(champ))
            if dx and (dx.weekday() >= 5 or (dx.day, dx.month) in feries):
                quand = 'un samedi' if dx.weekday() == 5 else 'un dimanche' if dx.weekday() == 6 else 'un jour férié'
                res.append(_anomalie(r, f'{lib} le {dx:%d/%m/%Y}, {quand}.', r.get('montant_paye') if champ == 'date_paiement' else r.get('montant_mandate')))
                break
    return res


FERIES = '01/01 01/05 07/08 15/08 01/11 15/11 25/12'
# requis : colonnes nécessaires (en plus des obligatoires) ; params : (code, libellé, défaut)
TESTS = [
    dict(code='BUD_PAIEMENT_AVANT_ENGAGEMENT', titre='Paiement ou liquidation avant l’engagement', f=t_paiement_avant_engagement, niveau='eleve',
         risque='BUD-04', requis=[], requis_un=['date_paiement', 'date_mandat', 'date_liquidation'], params=[],
         description='La dépense est liquidée, mandatée ou payée avant d’avoir été engagée : la chaîne de la dépense n’a pas été respectée.'),
    dict(code='BUD_AVANT_SERVICE_FAIT', titre='Liquidation ou paiement avant le service fait', f=t_avant_service_fait, niveau='eleve',
         risque='BUD-03', requis=['service_fait'], requis_un=['date_liquidation', 'date_paiement', 'date_mandat'], params=[],
         description='Dépense liquidée ou payée avant la date du service fait, ou sans date de service fait.'),
    dict(code='BUD_VISA_TARDIF', titre='Visa du contrôle financier tardif ou absent', f=t_visa_tardif, niveau='eleve',
         risque='BUD-02', requis=['visa_cf'], requis_un=[], params=[],
         description='Visa donné après le service fait ou la liquidation (engagement de régularisation), ou dépense payée sans visa.'),
    dict(code='BUD_DEPASSEMENT', titre='Engagements supérieurs aux crédits', f=t_depassement, niveau='eleve',
         risque='BUD-01', requis=[], requis_un=[], params=[('tolerance', 'Tolérance (montant)', 0)],
         description='Le cumul des engagements dépasse les crédits de la ligne (colonne « crédit » du fichier) ou du programme '
                     '(crédits saisis dans la fiche du programme).'),
    dict(code='BUD_DOUBLE_PAIEMENT', titre='Doubles paiements probables', f=t_double_paiement, niveau='eleve',
         risque='BUD-05', requis=[], requis_un=[], params=[('jours', 'Écart maximal entre deux dates (jours)', 30)],
         description='Même facture sur deux engagements, ou même bénéficiaire et même montant à quelques jours d’écart.'),
    dict(code='BUD_FRACTIONNEMENT', titre='Fractionnement sous le seuil de mise en concurrence', f=t_fractionnement, niveau='eleve',
         risque='BUD-06', requis=[], requis_un=[], params=[('seuil', 'Seuil de mise en concurrence', 10_000_000), ('jours', 'Période (jours)', 30)],
         description='Plusieurs engagements sous le seuil pour un même bénéficiaire, rapprochés dans le temps, dont le total dépasse le seuil. '
                     'Réglez le seuil selon votre code des marchés publics.'),
    dict(code='BUD_RIB_MULTIPLES', titre='Bénéficiaire payé sur plusieurs comptes', f=t_rib_multiples, niveau='eleve',
         risque='BUD-07', requis=['rib'], requis_un=[], params=[],
         description='Un même bénéficiaire reçoit des paiements sur des comptes bancaires différents.'),
    dict(code='BUD_ARRIERES', titre='Dépenses liquidées non payées (arriérés)', f=t_arrieres, niveau='moyen',
         risque='BUD-08', requis=['date_liquidation'], requis_un=[], params=[('jours', 'Délai au-delà duquel on parle d’arriéré (jours)', 90)],
         description='Dépenses liquidées et toujours non payées à la date de l’extraction, au-delà du délai choisi.'),
    dict(code='BUD_DELAI_PAIEMENT', titre='Paiements tardifs', f=t_delai_paiement, niveau='moyen',
         risque='BUD-08', requis=['date_liquidation', 'date_paiement'], requis_un=[], params=[('jours', 'Délai maximal (jours)', 90)],
         description='Paiements intervenus longtemps après la liquidation : risque d’intérêts moratoires.'),
    dict(code='BUD_PAYE_SUP_ENGAGE', titre='Montant payé ou liquidé supérieur à l’engagement', f=t_paye_sup_engage, niveau='moyen',
         risque='BUD-09', requis=[], requis_un=['montant_paye', 'montant_liquide', 'montant_mandate'], params=[('tolerance', 'Tolérance (montant)', 1)],
         description='Le montant payé dépasse l’engagé, le liquidé dépasse l’engagé, ou le mandaté dépasse le liquidé.'),
    dict(code='BUD_FIN_EXERCICE', titre='Engagements de fin d’exercice', f=t_fin_exercice, niveau='faible',
         risque='BUD-10', requis=[], requis_un=[], params=[('jours', 'Derniers jours de l’exercice', 15), ('seuil', 'Montant minimal', 0)],
         description='Engagements pris dans les derniers jours de l’exercice, souvent pour consommer les crédits.'),
    dict(code='BUD_WEEKEND', titre='Paiements le week-end ou un jour férié', f=t_weekend, niveau='faible',
         risque='BUD-13', requis=[], requis_un=['date_paiement', 'date_mandat'], params=[('feries', 'Jours fériés fixes (jj/mm)', FERIES)],
         description='Mandatements ou paiements datés d’un samedi, d’un dimanche ou d’un jour férié.'),
]
TESTS_PAR_CODE = {t['code']: t for t in TESTS}


def manque(t, colonnes):
    """Colonnes à importer pour que le test s'applique (liste vide = applicable)."""
    lib = {c[0]: c[1] for c in champs()}
    absent = [lib[c] for c in t['requis'] if c not in colonnes]
    if t['requis_un'] and not any(c in colonnes for c in t['requis_un']):
        absent.append(' ou '.join(lib[c] for c in t['requis_un']))
    return absent


def executer(df, colonnes, parametres=None, credits=None, exercice=None, date_extraction=None, actifs=None):
    """Lance les tests. colonnes : champs présents dans le fichier ; credits : {clé programme: crédits} (fiches programme) ;
    actifs : codes des contrôles choisis par l'organisation (None = tous ; ensemble vide = aucun).
    Renvoie {code: {...}} dans l'ordre de TESTS ; un contrôle non choisi est marqué « desactive »."""
    ctx = {'colonnes': set(colonnes), 'credits': {_cle(k): v for k, v in (credits or {}).items() if v},
           'exercice': exercice, 'date_extraction': date_extraction or date.today()}
    out = {}
    for t in TESTS:
        p = {code: defaut for code, _lib, defaut in t['params']}
        p.update({k: v for k, v in ((parametres or {}).get(t['code']) or {}).items() if v not in (None, '')})
        absent = manque(t, ctx['colonnes'])
        base = {'code': t['code'], 'titre': t['titre'], 'niveau': t['niveau'], 'risque': t['risque'], 'description': t['description'],
                'parametres': p, 'desactive': False}
        if actifs is not None and t['code'] not in actifs:
            out[t['code']] = dict(base, applicable=False, desactive=True, manque=[], nb=0, montant=0, anomalies=[])
            continue
        if absent:
            out[t['code']] = dict(base, applicable=False, manque=absent, nb=0, montant=0, anomalies=[])
            continue
        try:
            anomalies = t['f'](df, p, ctx)
            erreur = None
        except Exception as e:  # noqa: BLE001  — un test en échec ne bloque pas les autres
            anomalies, erreur = [], f'{type(e).__name__} : {e}'[:200]
        anomalies.sort(key=lambda a: (-(a['montant'] or 0), a['ligne']))
        out[t['code']] = dict(base, applicable=True, manque=[], nb=len(anomalies), erreur=erreur,
                              montant=float(sum(a['montant'] or 0 for a in anomalies)), anomalies=anomalies[:MAX_ANOMALIES])
    return out


# ====================================================================== synthèse
def _agreger(g, credits=None):
    eng = float(g['montant_engage'].sum(skipna=True))
    liq = float(g['montant_liquide'].sum(skipna=True)) if g['montant_liquide'].notna().any() else None
    man = float(g['montant_mandate'].sum(skipna=True)) if g['montant_mandate'].notna().any() else None
    pay = float(g['montant_paye'].sum(skipna=True)) if g['montant_paye'].notna().any() else None
    delais = (g['date_paiement'] - g['date_liquidation']).dt.days.dropna()
    delai = round(float(delais.mean()), 1) if len(delais) else None
    return {'engage': eng, 'liquide': liq, 'mandate': man, 'paye': pay, 'credits': credits,
            'taux_engagement': round(100 * eng / credits, 1) if credits else None,
            'taux_execution': round(100 * pay / credits, 1) if credits and pay is not None else None,
            'delai_paiement': delai, 'lignes': int(len(g))}


def synthese(df, resultats, credits=None, colonnes=(), date_extraction=None, jours_arrieres=90):
    """Par programme, par direction et au total : crédits, engagé, liquidé, mandaté, payé, taux, délai, arriérés, anomalies."""
    credits_cle = {_cle(k): v for k, v in (credits or {}).items() if v}
    ref = date_extraction or date.today()
    # arriérés : liquidé non payé depuis plus de jours_arrieres
    reste = (df['montant_liquide'].fillna(df['montant_engage']) - df['montant_paye'].fillna(0)).clip(lower=0)
    age = (pd.Timestamp(ref) - df['date_liquidation']).dt.days
    df = df.assign(_arriere=reste.where(df['date_liquidation'].notna() & (age > jours_arrieres), 0).fillna(0))
    par_ligne_credit = {}
    if 'credit' in colonnes and df['credit'].notna().any():
        cle = ['programme', 'ligne'] if 'ligne' in colonnes else ['programme']
        for k, g in df.groupby(cle):
            prog = k[0] if isinstance(k, tuple) else k
            par_ligne_credit[prog] = par_ligne_credit.get(prog, 0) + float(g['credit'].max(skipna=True) or 0)
    anomalies_prog, anomalies_dir = {}, {}
    for r in resultats.values():
        for a in r.get('anomalies') or []:
            anomalies_prog[a['programme']] = anomalies_prog.get(a['programme'], 0) + 1
            anomalies_dir[a['direction']] = anomalies_dir.get(a['direction'], 0) + 1
    programmes = []
    for prog, g in df.groupby('programme', sort=True):
        cr = credits_cle.get(_cle(prog)) or par_ligne_credit.get(prog) or None
        x = _agreger(g, cr)
        x.update(code=prog, arrieres=float(g['_arriere'].sum()), anomalies=anomalies_prog.get(prog, 0))
        programmes.append(x)
    directions = []
    if 'direction' in colonnes:
        for d, g in df[df['direction'] != ''].groupby('direction', sort=True):
            x = _agreger(g)
            x.update(code=d, arrieres=float(g['_arriere'].sum()), anomalies=anomalies_dir.get(d, 0))
            directions.append(x)
    total_credits = sum(p['credits'] or 0 for p in programmes) or None
    total = _agreger(df, total_credits)
    total.update(arrieres=float(df['_arriere'].sum()), anomalies=sum(r['nb'] for r in resultats.values()),
                 programmes=len(programmes))
    mois = []
    if df['date_paiement'].notna().any():
        s = df[df['date_paiement'].notna()].groupby(df['date_paiement'].dt.to_period('M'))['montant_paye'].sum()
        mois = [{'mois': str(k), 'paye': float(v)} for k, v in s.items()]
    return {'total': total, 'programmes': programmes, 'directions': directions, 'mois': mois}


def valeurs_indicateurs(x):
    """Valeurs des indicateurs types (budget_donnees.INDICATEURS) pour une ligne de synthèse."""
    return {'taux_execution': x.get('taux_execution'), 'taux_engagement': x.get('taux_engagement'),
            'delai_paiement': x.get('delai_paiement'), 'arrieres': x.get('arrieres'), 'anomalies': x.get('anomalies')}


# ====================================================================== fichier d'exemple
def fichier_modele():
    """Classeur Excel modèle : les colonnes attendues (obligatoires en gras) et deux lignes d'exemple."""
    import io
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = 'Exécution budgétaire'
    ws.append([c[1] for c in champs()])
    for cell, c in zip(ws[1], champs()):
        cell.font = Font(bold=c[2], color='FFFFFF')
        cell.fill = PatternFill('solid', fgColor='1A3C6B' if c[2] else '64748B')
    exemples = {
        'programme': ['P01', 'P01'], 'engagement': ['ENG-2026-0001', 'ENG-2026-0002'], 'date_engagement': ['15/01/2026', '03/02/2026'],
        'montant_engage': [4500000, 12000000], 'beneficiaire': ['FOURNISSEUR A', 'ENTREPRISE B'], 'ligne': ['6052', '2313'],
        'credit': [50000000, 80000000], 'objet': ['Fournitures de bureau', 'Réhabilitation de bureaux'], 'direction': ['DR Bouaké', 'DR Korhogo'],
        'visa_cf': ['16/01/2026', '05/02/2026'], 'service_fait': ['30/01/2026', '28/03/2026'], 'facture': ['F-118', 'F-2026-07'],
        'date_liquidation': ['02/02/2026', '02/04/2026'], 'montant_liquide': [4500000, 12000000], 'mandat': ['M-0001', 'M-0002'],
        'date_mandat': ['05/02/2026', '06/04/2026'], 'montant_mandate': [4500000, 12000000], 'date_paiement': ['20/02/2026', ''],
        'montant_paye': [4500000, ''], 'rib': ['CI000 01001 000000000001 12', 'CI000 01001 000000000002 34'],
    }
    for i in range(2):
        ws.append([exemples.get(c[0], ['', ''])[i] for c in champs()])
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = max(14, min(34, len(str(col[0].value)) + 4))
    aide = wb.create_sheet('Mode d’emploi')
    aide.append(['Colonne', 'Obligatoire', 'Remarque'])
    for c in champs():
        aide.append([c[1], 'oui' if c[2] else 'non', 'Autres noms reconnus : ' + ', '.join(c[4][:4])])
    out = io.BytesIO()
    wb.save(out)
    return out.getvalue()
