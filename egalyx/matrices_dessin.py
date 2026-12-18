"""
Dessin des matrices de risques (images PNG en base64) — version lisible.

- Cases aux couleurs douces séparées par un filet blanc, score discret dans le coin.
- Chaque risque est une étiquette (référence) rangée proprement dans sa case : plus aucun chevauchement.
  Au-delà de 8 risques dans une case, les derniers sont regroupés en « +N ».
- Légende avec le nombre de risques par niveau.
Mêmes entrées et mêmes sorties que les anciennes fonctions de utils.py (qui appellent désormais ce module).
"""
import base64
import unicodedata
from io import BytesIO

NIVEAUX = ('Faible', 'Moyen', 'Élevé', 'Critique')
SEUILS = {'Faible': '1–4', 'Moyen': '5–10', 'Élevé': '11–16', 'Critique': '17–25'}
FOND = {'Faible': '#DCF5E7', 'Moyen': '#FDF3C8', 'Élevé': '#FDE0C5', 'Critique': '#FBD0D0'}
FONCE = {'Faible': '#0F8A5F', 'Moyen': '#B7791F', 'Élevé': '#DD6B20', 'Critique': '#C53030'}
TEXTE_CASE = {'Faible': '#3F7F62', 'Moyen': '#8A6A1C', 'Élevé': '#9C4F17', 'Critique': '#9B2C2C'}
ENCRE, GRIS, GRIS_CLAIR = '#1E293B', '#64748B', '#CBD5E1'
PROBA = ('Très rare', 'Rare', 'Possible', 'Probable', 'Très probable')
IMPACT = ('Négligeable', 'Mineur', 'Modéré', 'Important', 'Critique')
POLICE = 'DejaVu Sans'


def niveau_du_score(score):
    s = score or 0
    return 'Faible' if s <= 4 else 'Moyen' if s <= 10 else 'Élevé' if s <= 16 else 'Critique'


def normaliser_niveau(valeur, score=None):
    """« élevé », « Eleve », « Très élevé », « Majeur »… → un des 4 niveaux ; à défaut, d'après le score."""
    v = unicodedata.normalize('NFKD', str(valeur or '')).encode('ascii', 'ignore').decode().lower().strip()
    if v:
        if 'crit' in v or 'majeur' in v or 'tres eleve' in v or 'extreme' in v:
            return 'Critique'
        if 'elev' in v or 'fort' in v or 'import' in v or 'haut' in v:
            return 'Élevé'
        if 'moy' in v or 'mod' in v:
            return 'Moyen'
        if 'faib' in v or 'bas' in v or 'negl' in v:
            return 'Faible'
    return niveau_du_score(score)


def _ip(e):
    impact = e.impact_conf or e.impact_val or e.impact_pre
    proba = e.probabilite_conf or e.probabilite_val or e.probabilite_pre
    try:
        impact, proba = int(impact or 0), int(proba or 0)
    except (TypeError, ValueError):
        return None, None
    if not (1 <= impact <= 5 and 1 <= proba <= 5):
        return None, None
    return impact, proba


def _ref(e):
    r = getattr(e, 'risque', None)
    return str(getattr(r, 'reference', None) or f"#{getattr(e, 'id', '')}")


def _plt():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    return plt


def _png(fig):
    plt = _plt()
    buf = BytesIO()
    fig.savefig(buf, format='png', dpi=150, bbox_inches='tight', facecolor='white', pad_inches=0.25)
    plt.close(fig)
    return base64.b64encode(buf.getvalue()).decode('utf-8')


def _etiquette(ax, x, y, w, h, texte, fond, bord=None, couleur='white', taille=8.6, gras=True, z=6, lw=0):
    from matplotlib.patches import FancyBboxPatch
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0,rounding_size=0.05',
                                facecolor=fond, edgecolor=bord or fond, linewidth=lw, zorder=z))
    t = ax.text(x, y, texte, ha='center', va='center', fontsize=taille, color=couleur,
                fontweight='bold' if gras else 'normal', zorder=z + 1, family=POLICE)
    if len(texte) > 5:                     # réduit la police si la référence est longue (ex. RSK-2026-0012)
        try:
            r = ax.figure.canvas.get_renderer()
            ax.apply_aspect()
            largeur = abs(ax.transData.transform((w, 0))[0] - ax.transData.transform((0, 0))[0])
            while t.get_window_extent(r).width > 0.88 * largeur and t.get_fontsize() > 5.6:
                t.set_fontsize(t.get_fontsize() - 0.4)
        except Exception:  # noqa: BLE001
            pass


def _grille(ax, cible=None):
    from matplotlib.patches import FancyBboxPatch
    g = 0.035
    for i in range(5):
        for j in range(5):
            score = (i + 1) * (j + 1)
            n = niveau_du_score(score)
            attenue = cible is not None
            ax.add_patch(FancyBboxPatch((j + g, i + g), 1 - 2 * g, 1 - 2 * g, boxstyle='round,pad=0,rounding_size=0.06',
                                        facecolor=FOND[n], edgecolor='none', alpha=0.55 if attenue else 1, zorder=1))
            ax.text(j + 0.09, i + 0.91, str(score), ha='left', va='top', fontsize=9.5, color=TEXTE_CASE[n],
                    fontweight='bold', alpha=0.75, zorder=2, family=POLICE)
    ax.set_xlim(-0.02, 5.02)
    ax.set_ylim(-0.02, 5.02)
    ax.set_aspect('equal')
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([k + 0.5 for k in range(5)])
    ax.set_yticks([k + 0.5 for k in range(5)])
    ax.set_xticklabels([f'{p}\n{k + 1}' for k, p in enumerate(PROBA)], fontsize=10, color=GRIS, family=POLICE)
    ax.set_yticklabels([f'{p}  {k + 1}' for k, p in enumerate(IMPACT)], fontsize=10, color=GRIS, family=POLICE)
    ax.tick_params(length=0, pad=8)
    ax.set_xlabel('PROBABILITÉ  →', fontsize=10.5, color=ENCRE, fontweight='bold', labelpad=12, family=POLICE)
    ax.set_ylabel('IMPACT  →', fontsize=10.5, color=ENCRE, fontweight='bold', labelpad=12, family=POLICE)


def _ranger(ax, j, i, elements):
    """Range les étiquettes d'une case en 2 colonnes x 4 lignes (8 au plus, sinon « +N »)."""
    capacite = 8
    if len(elements) > capacite:
        visibles, reste = elements[:capacite - 1], len(elements) - (capacite - 1)
    else:
        visibles, reste = elements, 0
    items = visibles + ([None] if reste else [])
    n = len(items)
    cols = 1 if n <= 3 else 2
    lignes = (n + cols - 1) // cols
    w, h, dx, dy = (0.62, 0.155, 0, 0.19) if cols == 1 else (0.40, 0.15, 0.44, 0.18)
    y0 = i + 0.47 + (lignes - 1) * dy / 2 - 0.02
    for k, it in enumerate(items):
        c, l = k % cols, k // cols
        x = j + 0.5 + (c - (cols - 1) / 2) * dx
        y = y0 - l * dy
        if it is None:
            _etiquette(ax, x, y, w, h, f'+{reste}', 'white', bord=GRIS_CLAIR, couleur=ENCRE, lw=1)
        else:
            it(ax, x, y, w, h)


def _legende(fig, comptes, note):
    from matplotlib.patches import FancyBboxPatch
    x = 0.12
    for n in NIVEAUX:
        fig.patches.append(FancyBboxPatch((x, 0.032), 0.018, 0.022, boxstyle='round,pad=0,rounding_size=0.004',
                                          transform=fig.transFigure, facecolor=FONCE[n], edgecolor='none'))
        fig.text(x + 0.026, 0.043, f'{n} ({SEUILS[n]})', fontsize=10, color=ENCRE, va='center', family=POLICE,
                 fontweight='bold')
        fig.text(x + 0.026, 0.017, f"{comptes.get(n, 0)} risque{'s' if comptes.get(n, 0) > 1 else ''}", fontsize=9,
                 color=GRIS, va='center', family=POLICE)
        x += 0.2
    if note:
        fig.text(0.12, -0.012, note, fontsize=9, color=GRIS, va='center', family=POLICE, style='italic')


def _titre(fig, titre, sous_titre):
    fig.text(0.12, 0.965, titre, fontsize=16, fontweight='bold', color=ENCRE, va='top', family=POLICE)
    fig.text(0.12, 0.925, sous_titre, fontsize=10.5, color=GRIS, va='top', family=POLICE)


def heatmap(evaluations, mode='classique', cible=None):
    """mode : 'classique' (couleur = niveau net), 'criticite' (couleur = brut, bordure = net), 'surbrillance' (cible)."""
    plt = _plt()
    fig = plt.figure(figsize=(11, 10.4))
    ax = fig.add_axes([0.12, 0.155, 0.84, 0.72])
    cases, comptes, total = {}, {}, 0
    cible_id = getattr(cible, 'id', None)
    info_cible = None
    for e in evaluations:
        impact, proba = _ip(e)
        if impact is None:
            continue
        total += 1
        brut = e.score_risque_brut or impact * proba
        net = e.score_risque_net or e.score_risque or brut
        if mode == 'criticite':
            n_coul = normaliser_niveau(e.niveau_risque_brut, brut)
            n_bord = normaliser_niveau(e.niveau_risque_net or e.niveau_risque, net)
            poids = brut
        else:
            n_coul = normaliser_niveau(e.niveau_risque_net or e.niveau_risque, net)
            n_bord, poids = None, net
        comptes[n_coul] = comptes.get(n_coul, 0) + 1
        est_cible = cible_id is not None and getattr(getattr(e, 'risque', None), 'id', None) == cible_id
        if est_cible:
            info_cible = (impact, proba, net, n_coul)
        cases.setdefault((impact, proba), []).append((est_cible, poids, _ref(e), n_coul, n_bord))
    _grille(ax, cible=info_cible if mode == 'surbrillance' else None)
    for (impact, proba), lst in cases.items():
        lst.sort(key=lambda t: (not t[0], -t[1], t[2]))      # la cible d'abord, puis les plus forts

        def fabrique(t):
            est_cible, _p, ref, n_coul, n_bord = t

            def dessiner(ax_, x, y, w, h):
                if mode == 'surbrillance' and not est_cible:
                    _etiquette(ax_, x, y, w, h, ref, '#E2E8F0', couleur='#64748B', gras=False)
                elif mode == 'surbrillance':
                    _etiquette(ax_, x, y, w + 0.04, h + 0.03, ref, FONCE[n_coul], bord=ENCRE, lw=2.2, taille=9.5, z=8)
                elif n_bord and n_bord != n_coul:
                    _etiquette(ax_, x, y, w, h, ref, FONCE[n_coul], bord=FONCE[n_bord], lw=2.6)
                else:
                    _etiquette(ax_, x, y, w, h, ref, FONCE[n_coul])
            return dessiner
        _ranger(ax, proba - 1, impact - 1, [fabrique(t) for t in lst])
    if mode == 'surbrillance' and info_cible:
        from matplotlib.patches import FancyBboxPatch
        imp, pro, net, niv = info_cible
        ax.add_patch(FancyBboxPatch((pro - 1 + 0.02, imp - 1 + 0.02), 0.96, 0.96, boxstyle='round,pad=0,rounding_size=0.06',
                                    facecolor='none', edgecolor=ENCRE, linewidth=2.4, zorder=5))
    # titres
    if mode == 'criticite':
        _titre(fig, 'Matrice de criticité', f'{total} risques évalués · couleur = risque brut · bordure = risque net (si différent)')
        note = 'Position : impact et probabilité évalués. Une bordure d’une autre couleur montre l’effet des contrôles.'
    elif mode == 'surbrillance':
        ref = getattr(cible, 'reference', '') or ''
        intit = (getattr(cible, 'intitule', '') or '')[:70]
        if info_cible:
            imp, pro, net, niv = info_cible
            _titre(fig, f'{ref} — {intit}', f'Impact {imp}/5 · Probabilité {pro}/5 · Score {imp * pro} · Niveau {niv.lower()}'
                   f' · parmi {total} risques')
        else:
            _titre(fig, f'{ref} — {intit}', 'Ce risque n’est pas encore évalué')
        note = 'Les autres risques de la cartographie sont affichés en gris.'
    else:
        _titre(fig, 'Matrice des risques', f'{total} risques évalués · couleur = niveau de risque net (après contrôles)')
        note = 'Position : impact et probabilité évalués. Le chiffre en haut à gauche de chaque case est le score.'
    _legende(fig, comptes, note)
    return _png(fig)


def priorisation(evaluations):
    """Score net (horizontal) x niveau de maîtrise (vertical), 4 zones d'action ; étiquettes sans chevauchement."""
    from matplotlib.patches import FancyBboxPatch
    plt = _plt()
    SEUIL_NET, SEUIL_M = 10, 3
    ZONES = {'sous_controle': ('Sous contrôle', 'Risque net faible, maîtrise suffisante', '#E3F6EC', '#0F8A5F'),
             'surveiller': ('À surveiller', 'Risque net élevé malgré la maîtrise', '#FDF1D6', '#B7791F'),
             'ameliorer': ('À améliorer', 'Risque net faible mais maîtrise insuffisante', '#E3ECFB', '#2B6CB0'),
             'urgent': ('Urgent', 'Risque net élevé et maîtrise insuffisante', '#FCE1E1', '#C53030')}
    fig = plt.figure(figsize=(13, 8.6))
    ax = fig.add_axes([0.1, 0.16, 0.87, 0.7])
    X0, X1, Y0, Y1 = 0, 25.5, 0.45, 5.55
    ax.set_xlim(X0, X1)
    ax.set_ylim(Y0, Y1)
    g = 0.12
    for cle, (x, y, w, h) in {'sous_controle': (X0, SEUIL_M - 0.5, SEUIL_NET + 0.5, Y1 - SEUIL_M + 0.5),
                              'surveiller': (SEUIL_NET + 0.5, SEUIL_M - 0.5, X1 - SEUIL_NET - 0.5, Y1 - SEUIL_M + 0.5),
                              'ameliorer': (X0, Y0, SEUIL_NET + 0.5, SEUIL_M - 0.5 - Y0),
                              'urgent': (SEUIL_NET + 0.5, Y0, X1 - SEUIL_NET - 0.5, SEUIL_M - 0.5 - Y0)}.items():
        ax.add_patch(FancyBboxPatch((x + g, y + g / 6), w - 2 * g, h - g / 3, boxstyle='round,pad=0,rounding_size=0.25',
                                    facecolor=ZONES[cle][2], edgecolor='none', zorder=1, mutation_aspect=0.2))
        haut = cle in ('sous_controle', 'surveiller')
        ty = y + h - 0.13 if haut else y + 0.33
        ax.text(x + 0.45, ty, ZONES[cle][0].upper(), fontsize=11, fontweight='bold', color=ZONES[cle][3], va='top',
                family=POLICE, zorder=2)
        ax.text(x + 0.45, ty - 0.2, ZONES[cle][1], fontsize=8.8, color=ZONES[cle][3], va='top', family=POLICE,
                alpha=0.85, zorder=2)
    pts, comptes = [], {k: 0 for k in ZONES}
    for e in evaluations:
        impact, proba = _ip(e)
        if impact is None:
            continue
        net = e.score_risque_net or e.score_risque or impact * proba
        m = e.niveau_maitrise_conf or e.niveau_maitrise_val or e.niveau_maitrise_pre or 3
        try:
            net, m = float(net), float(m)
        except (TypeError, ValueError):
            continue
        zone = ('sous_controle' if m >= SEUIL_M else 'ameliorer') if net <= SEUIL_NET else ('surveiller' if m >= SEUIL_M else 'urgent')
        comptes[zone] += 1
        pts.append((net, m, _ref(e), zone))
    # placement : étiquette centrée sur le point ; en cas de collision, décalage vertical alterné dans la même zone
    W, H = 1.75, 0.2
    places = []
    for net, m, ref, zone in sorted(pts, key=lambda p: (-p[0], p[1], p[2])):
        gauche, droite = ((X0 + W / 2 + 0.15, SEUIL_NET + 0.5 - W / 2 - 0.2) if net <= SEUIL_NET
                          else (SEUIL_NET + 0.5 + W / 2 + 0.2, X1 - W / 2 - 0.15))
        x = min(max(net, gauche), droite)
        bas, haut = (SEUIL_M - 0.5 + 0.12, Y1 - 0.5) if m >= SEUIL_M else (Y0 + 0.5, SEUIL_M - 0.5 - 0.12)
        choix = None
        candidats = sorted(((c, l) for c in range(-6, 7) for l in range(-6, 7)), key=lambda cl: (abs(cl[0]) * 1.6 + abs(cl[1]), cl))
        for c, l in candidats:
            xx, y = x + c * (W + 0.12), m + l * (H + 0.05)
            if not (bas <= y <= haut and gauche <= xx <= droite):
                continue
            if all(abs(xx - px) >= W + 0.08 or abs(y - py) >= H + 0.04 for px, py in places):
                choix = (xx, y)
                break
        choix = choix or (x, m)
        places.append(choix)
        if abs(choix[1] - m) > 0.02 or abs(choix[0] - net) > 0.3:
            ax.plot([net, choix[0]], [m, choix[1]], color=ZONES[zone][3], lw=0.8, alpha=0.5, zorder=4)
            ax.plot(net, m, 'o', ms=4, color=ZONES[zone][3], zorder=5)
        _etiquette(ax, choix[0], choix[1], W, H, ref, ZONES[zone][3], taille=8.6)
    ax.axvline(SEUIL_NET + 0.5, color='#94A3B8', lw=1, ls=(0, (4, 4)), zorder=0)
    ax.axhline(SEUIL_M - 0.5, color='#94A3B8', lw=1, ls=(0, (4, 4)), zorder=0)
    ax.set_xlim(X0, X1)
    ax.set_ylim(Y0, Y1)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([1, 5, 10, 15, 20, 25])
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(['Insuffisant  1', 'Partiel  2', 'Adéquat  3', 'Bon  4', 'Excellent  5'], fontsize=10, color=GRIS,
                       family=POLICE)
    ax.tick_params(axis='x', labelsize=10, labelcolor=GRIS, length=0, pad=6)
    ax.tick_params(axis='y', length=0, pad=8)
    ax.set_xlabel('SCORE DE RISQUE NET  →', fontsize=10.5, color=ENCRE, fontweight='bold', labelpad=10, family=POLICE)
    ax.set_ylabel('NIVEAU DE MAÎTRISE  →', fontsize=10.5, color=ENCRE, fontweight='bold', labelpad=10, family=POLICE)
    fig.text(0.1, 0.965, 'Matrice de priorisation', fontsize=16, fontweight='bold', color=ENCRE, va='top', family=POLICE)
    fig.text(0.1, 0.925, f'{len(pts)} risques · où agir en premier : la zone « Urgent » d’abord', fontsize=10.5,
             color=GRIS, va='top', family=POLICE)
    x = 0.1
    for cle, (nom, _d, _f, c) in ZONES.items():
        fig.patches.append(FancyBboxPatch((x, 0.035), 0.014, 0.026, boxstyle='round,pad=0,rounding_size=0.004',
                                          transform=fig.transFigure, facecolor=c, edgecolor='none'))
        fig.text(x + 0.021, 0.048, f"{nom} : {comptes[cle]}", fontsize=10, color=ENCRE, va='center', family=POLICE,
                 fontweight='bold')
        x += 0.19
    return _png(fig)
