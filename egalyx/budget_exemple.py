"""
egalyx/budget_exemple.py — export fictif d'exécution budgétaire (démonstrations et tests), avec des anomalies placées
volontairement pour que chaque test du contrôle budgétaire ait quelque chose à montrer. Déterministe (graine fixe).
"""
import csv
import io
import random
from datetime import date, timedelta

PROGRAMMES = [
    ('P01', 'Administration générale et pilotage', 2_100_000_000),
    ('P02', 'Gestion budgétaire et financière', 1_800_000_000),
    ('P03', 'Services aux usagers en région', 1_430_000_000),
]
BENEFICIAIRES = ['SOCOGEB SARL', 'IVOIRE BUREAUTIQUE', 'ENTREPRISE KONAN BTP', 'GROUPE DIGITAL CI', 'TRANSPORT ZANA',
                 'NETTOYAGE PRO', 'ATELIER YAO MEUBLES', 'CI INFORMATIQUE', 'GARAGE DU PLATEAU', 'IMPRIMERIE NOUVELLE']
BENEFICIAIRES += [f'{a} {b}' for a in ('SOCIÉTÉ', 'ÉTS', 'CABINET', 'GROUPE') for b in ('AKWABA', 'LAGUNE', 'SAVANE', 'BANCO', 'COMOÉ', 'BANDAMA', 'YAMOUSSO')]
OBJETS = ['Fournitures de bureau', 'Entretien des véhicules', 'Maintenance informatique', 'Travaux de réhabilitation',
          'Prestations de nettoyage', 'Mobilier de bureau', 'Impression de documents', 'Carburant', 'Location de salle']
ENTETES = ['Programme', 'N° engagement', 'Date engagement', 'Montant engagé', 'Bénéficiaire', 'Imputation', 'Objet', 'Direction',
           'Date visa CF', 'Date service fait', 'N° facture', 'Date liquidation', 'Montant liquidé', 'N° mandat', 'Date mandat',
           'Montant mandaté', 'Date paiement', 'Montant payé', 'RIB']


FERIES = {(1, 1), (1, 5), (7, 8), (15, 8), (1, 11), (15, 11), (25, 12)}


def _non_ouvre(d):
    return d.weekday() >= 5 or (d.day, d.month) in FERIES


def _rib(i):
    return f'CI{(i * 7919) % 100:02d} 01001 {i:012d} {(i * 31) % 97:02d}'


def lignes(annee, directions, graine=7, n=180):
    """Liste de dict (en-têtes ENTETES), dates en jj/mm/aaaa. directions : noms (ex. directions régionales)."""
    h = random.Random(graine)
    rib_de = {b: _rib(i + 1) for i, b in enumerate(BENEFICIAIRES)}
    out = []

    def ligne(k, prog, d_eng, montant, benef, direction, *, visa=1, sf=20, liq=25, man=28, pay=45, paye=True, facture=None, rib=None,
              montant_paye=None, montant_liq=None, ouvre=True):
        d = lambda base, j: (base + timedelta(days=j)).strftime('%d/%m/%Y') if j is not None else ''  # noqa: E731
        if ouvre:                                   # dates de mandat et de paiement sur des jours ouvrés
            while man is not None and _non_ouvre(d_eng + timedelta(days=man)):
                man += 1
            while pay is not None and (_non_ouvre(d_eng + timedelta(days=pay)) or (man is not None and pay < man)):
                pay += 1
        liquide = montant if montant_liq is None else montant_liq
        return {'Programme': prog, 'N° engagement': f'ENG-{annee}-{k:04d}', 'Date engagement': d_eng.strftime('%d/%m/%Y'),
                'Montant engagé': montant, 'Bénéficiaire': benef, 'Imputation': h.choice(['6052', '6132', '6241', '2313', '6411']),
                'Objet': h.choice(OBJETS), 'Direction': direction, 'Date visa CF': d(d_eng, visa), 'Date service fait': d(d_eng, sf),
                'N° facture': facture or f'F-{k:05d}', 'Date liquidation': d(d_eng, liq), 'Montant liquidé': liquide if liq is not None else '',
                'N° mandat': f'M-{k:05d}' if man is not None else '', 'Date mandat': d(d_eng, man),
                'Montant mandaté': liquide if man is not None else '', 'Date paiement': d(d_eng, pay) if paye else '',
                'Montant payé': (montant_paye if montant_paye is not None else liquide) if paye else '', 'RIB': rib or rib_de[benef]}

    debut = date(annee, 1, 10)
    k = 0
    ordinaires = BENEFICIAIRES[10:]                         # les 10 premiers servent aux anomalies placées
    for _ in range(n):
        k += 1
        prog = h.choice(PROGRAMMES)[0]
        d_eng = debut + timedelta(days=h.randint(0, 300))
        while d_eng.weekday() >= 5:
            d_eng += timedelta(days=1)
        pay = h.choice([25, 30, 40, 45, 60])
        while _non_ouvre(d_eng + timedelta(days=pay)) or _non_ouvre(d_eng + timedelta(days=pay - 3)):
            pay += 1
        montant = (h.randint(1_200, 26_000) if h.random() < .45 else h.randint(10_500, 60_000)) * 1_000 + h.randint(0, 9) * 125
        out.append(ligne(k, prog, d_eng, montant, h.choice(ordinaires), h.choice(directions), pay=pay, man=pay - 3))
    # ---- anomalies placées
    dr = directions[min(2, len(directions) - 1)]           # une région « faible » concentre plusieurs anomalies
    k += 1; out.append(ligne(k, 'P03', date(annee, 3, 12), 7_800_000, 'GARAGE DU PLATEAU', dr, visa=-12, sf=-15, liq=-10, man=-8, pay=-5))  # payé avant engagement
    k += 1; out.append(ligne(k, 'P03', date(annee, 4, 2), 11_000_000, 'ENTREPRISE KONAN BTP', dr, visa=30, sf=40, liq=12, man=15, pay=30))   # liquidé avant service fait + visa tardif
    k += 1; out.append(ligne(k, 'P02', date(annee, 5, 6), 3_900_000, 'IMPRIMERIE NOUVELLE', directions[0], visa=None, pay=40))               # sans visa
    for j in range(4):                                                                                                                      # fractionnement
        k += 1; out.append(ligne(k, 'P01', date(annee, 6, 3) + timedelta(days=4 * j), (9_400_000, 9_150_000, 8_870_000, 9_620_000)[j],
                                 'ATELIER YAO MEUBLES', dr, pay=40 + j))
    k += 1; out.append(ligne(k, 'P02', date(annee, 7, 8), 6_250_000, 'CI INFORMATIQUE', directions[0], facture='F-DOUBLE-77', pay=30))      # double paiement
    k += 1; out.append(ligne(k, 'P02', date(annee, 7, 15), 6_250_000, 'CI INFORMATIQUE', directions[0], facture='F-DOUBLE-77', pay=29))
    k += 1; out.append(ligne(k, 'P01', date(annee, 5, 5), 4_350_000, 'TRANSPORT ZANA', dr, pay=30))
    k += 1; out.append(ligne(k, 'P01', date(annee, 8, 4), 5_100_000, 'TRANSPORT ZANA', dr, rib='CI99 02002 000000099999 11', pay=31))     # autre RIB
    for j in range(3):                                                                                                                      # arriérés
        k += 1; out.append(ligne(k, 'P03', date(annee, 2, 2) + timedelta(days=9 * j), (18_000_000, 17_450_000, 18_320_000)[j],
                                 'NETTOYAGE PRO', dr, paye=False))
    k += 1; out.append(ligne(k, 'P03', date(annee, 3, 3), 8_000_000, 'SOCOGEB SARL', dr, pay=170))                                        # payé très tard
    k += 1; out.append(ligne(k, 'P02', date(annee, 9, 9), 4_000_000, 'IVOIRE BUREAUTIQUE', directions[-1], montant_paye=4_600_000, pay=33))  # payé > engagé
    k += 1; out.append(ligne(k, 'P01', date(annee, 12, 22), 23_000_000, 'GROUPE DIGITAL CI', directions[0], paye=False, liq=None, man=None, sf=None))  # fin d'exercice
    k += 1; out.append(ligne(k, 'P01', date(annee, 12, 27), 14_500_000, 'CI INFORMATIQUE', directions[1 % len(directions)], paye=False, liq=None, man=None, sf=None))
    sam = date(annee, 10, 4)
    while sam.weekday() != 5:
        sam += timedelta(days=1)
    k += 1; out.append(ligne(k, 'P02', sam - timedelta(days=40), 2_900_000, 'NETTOYAGE PRO', directions[-1], pay=40, man=37, ouvre=False))  # payé un samedi
    return out


def credits():
    return {code: montant for code, _lib, montant in PROGRAMMES}


def en_csv(lst):
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=ENTETES, delimiter=';')
    w.writeheader()
    for l in lst:
        w.writerow(l)
    return out.getvalue().encode('utf-8')
