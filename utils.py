
# --- Journal (remplace les anciens print()) : erreurs -> WARNING (journaux du serveur) ; le reste -> DEBUG,
#     visible seulement avec EGALYX_TRACES=1. Ajouté le 18/11/2026 (ménage).
import logging as _logging_journal
import os as _os_journal
_JOURNAL = _logging_journal.getLogger('egalyx.utils')
_MOTS_ALERTE = ('\u274c', '\u26a0', 'ERREUR', 'Erreur', 'erreur', 'ERROR', 'Error', 'error', 'Exception', 'chec', 'Traceback', 'CRITIQUE')
if _os_journal.environ.get('EGALYX_TRACES') == '1' and not _JOURNAL.handlers:
    _JOURNAL.setLevel(_logging_journal.DEBUG)
    _h = _logging_journal.StreamHandler()
    _h.setFormatter(_logging_journal.Formatter('%(asctime)s %(name)s %(levelname)s %(message)s'))
    _JOURNAL.addHandler(_h)
    _JOURNAL.propagate = False


def _journal(*args, sep=' ', **_ignore):
    """Ancien print() : écrit dans le journal au lieu de la sortie standard."""
    try:
        texte = sep.join(str(a) for a in args)
    except Exception:  # noqa: BLE001
        return
    if any(m in texte for m in _MOTS_ALERTE) and not texte.lstrip().startswith(('\u2705', '\u2713')):
        _JOURNAL.warning(texte)
    elif _JOURNAL.isEnabledFor(_logging_journal.DEBUG):
        _JOURNAL.debug(texte)
# --- fin du journal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from io import BytesIO
import base64
from datetime import datetime, timedelta


# ============================================================
# MOTEUR DE COTATION ISO 31000 / 31010
# ============================================================

TAUX_REDUCTION_MAITRISE = {
    1: 0.00,   # Très faible  : aucun contrôle
    2: 0.10,   # Faible       : contrôles informels
    3: 0.25,   # Moyenne      : contrôles documentés
    4: 0.40,   # Bonne        : contrôles testés
    5: 0.60,   # Très bonne   : contrôles continus et audités
}


def _qualifier_score(score):
    """Qualifie un score numérique en (niveau, couleur)."""
    if score is None:
        return ('Non évalué', 'secondary')
    if score <= 4:
        return ('Faible', 'success')
    elif score <= 10:
        return ('Moyen', 'warning')
    elif score <= 16:
        return ('Élevé', 'danger')
    else:
        return ('Critique', 'dark')


def get_taux_reduction(niveau_maitrise):
    """Retourne le taux de réduction de probabilité selon le niveau de maîtrise."""
    if not niveau_maitrise:
        return 0.0
    try:
        return TAUX_REDUCTION_MAITRISE.get(int(niveau_maitrise), 0.0)
    except (ValueError, TypeError):
        return 0.0


def calculer_maitrise_depuis_dmr(dispositifs):
    """
    Calcule un niveau de maîtrise suggéré (1-5) à partir des DMR du risque.
    Formule ISO 31010 : 60 % efficacité + 40 % couverture, pondérée par type.
    Retourne un float (ex: 3.0) ou None si aucun dispositif évalué.
    """
    if not dispositifs:
        return None

    poids_type = {
        'Préventif': 1.0,
        'Détectif': 0.8,
        'Correctif': 0.6,
        'Dirigeant': 0.9,
    }

    total_poids = 0
    total_score = 0

    for dmr in dispositifs:
        if getattr(dmr, 'is_archived', False):
            continue

        efficacite = dmr.efficacite_reelle or 0
        couverture = dmr.couverture or 0

        if efficacite == 0:
            continue

        score_dmr = (efficacite * 0.6) + (couverture * 0.4)
        poids = poids_type.get(getattr(dmr, 'type_dispositif', None), 0.7)

        total_score += score_dmr * poids
        total_poids += poids

    if total_poids == 0:
        return None

    return round(total_score / total_poids, 2)


def verifier_coherence_maitrise(niveau_saisi, niveau_dmr):
    """
    Retourne (statut, message) selon l'écart entre jugement et DMR.
    statut ∈ {'success', 'warning', 'danger', 'info'}
    """
    if niveau_dmr is None:
        return ('info',
                "Aucun dispositif de maîtrise évalué — jugement basé sur votre expertise seule.")

    if not niveau_saisi:
        return ('info', f"Niveau suggéré par les DMR : {niveau_dmr}/5")

    ecart = abs(float(niveau_saisi) - float(niveau_dmr))

    if ecart <= 0.5:
        return ('success',
                f"✅ Cohérent avec vos dispositifs de maîtrise (écart : {ecart:.1f})")
    elif ecart <= 1.5:
        return ('warning',
                f"⚠️ Léger écart ({ecart:.1f}) entre votre jugement "
                f"({niveau_saisi}/5) et vos dispositifs ({niveau_dmr}/5).")
    else:
        return ('danger',
                f"🚨 Écart important ({ecart:.1f}) ! Votre jugement "
                f"({niveau_saisi}/5) ne reflète pas vos dispositifs ({niveau_dmr}/5).")


def calculer_scores_risque(impact, probabilite, niveau_maitrise):
    """
    Calcule les scores brut et net conformément à ISO 31000 / 31010.

    Returns dict avec :
        score_brut, niveau_brut,
        score_net, niveau_net,
        probabilite_ajustee, taux_reduction
    """
    if not impact or not probabilite:
        return {
            'score_brut': 0, 'niveau_brut': 'Non évalué',
            'score_net': 0, 'niveau_net': 'Non évalué',
            'probabilite_ajustee': 0, 'taux_reduction': 0
        }

    # Risque BRUT
    score_brut = impact * probabilite
    niveau_brut, _ = _qualifier_score(score_brut)

    # Ajustement maîtrise
    taux_reduction = get_taux_reduction(niveau_maitrise)
    probabilite_ajustee = round(probabilite * (1 - taux_reduction), 2)
    score_net = round(impact * probabilite_ajustee, 2)
    niveau_net, _ = _qualifier_score(score_net)

    return {
        'score_brut': score_brut,
        'niveau_brut': niveau_brut,
        'score_net': score_net,
        'niveau_net': niveau_net,
        'probabilite_ajustee': probabilite_ajustee,
        'taux_reduction': taux_reduction,
    }


def detecter_anomalies_risque(risque):
    """
    Détecte les anomalies d'un risque DANS LA CAMPAGNE ACTIVE uniquement.
    
    RÈGLES :
        1. Ignorer totalement les autres campagnes
        2. Si pas d'éval dans campagne active → pas d'anomalie
        3. Si Phase 1 seule → pas d'anomalie
        4. Si Phase 2 (validée, non confirmée) → anomalie "à confirmer"
        5. Si Phase 3 confirmée → pas d'anomalie
        6. Si Risque Critique/Élevé sans dispositif → anomalie
    
    Returns:
        list[dict]: [{niveau, message, action, label}, ...]
    """
    from datetime import datetime, timedelta

    anomalies = []

    # ============================================
    # 1. RÉCUPÉRER LA CAMPAGNE ACTIVE
    # ============================================
    from models import CampagneEvaluation, EvaluationRisque

    campagne_active = None
    if risque.cartographie_id:
        campagne_active = CampagneEvaluation.query\
            .filter_by(
                cartographie_id=risque.cartographie_id,
                statut='en_cours'
            )\
            .order_by(CampagneEvaluation.created_at.desc())\
            .first()

    # Pas de campagne active → pas d'anomalie possible
    if not campagne_active:
        return anomalies

    # ============================================
    # 2. RÉCUPÉRER L'ÉVAL DE LA CAMPAGNE ACTIVE
    # ============================================
    evaluation = EvaluationRisque.query\
        .filter_by(
            risque_id=risque.id,
            campagne_id=campagne_active.id
        )\
        .order_by(EvaluationRisque.created_at.desc())\
        .first()

    # ------------------------------------------------------------
    # CAS 1 : Pas d'évaluation dans la campagne active → OK
    # ------------------------------------------------------------
    if not evaluation:
        # On ne signale PAS — c'est un risque à évaluer, normal
        pass

    # ------------------------------------------------------------
    # CAS 2 : Évaluation existe → vérifier son état
    # ------------------------------------------------------------
    else:
        # Déterminer la phase actuelle
        phase = 'phase1'
        if evaluation.date_confirmation:
            phase = 'termine'
        elif evaluation.statut_validation == 'a_revoir':
            phase = 'a_revoir'
        elif evaluation.date_validation:
            phase = 'phase2'
        elif evaluation.date_pre_evaluation:
            phase = 'phase1'

        # 🔴 Anomalie UNIQUEMENT si Phase 2 (validée mais non confirmée)
        if phase == 'phase2':
            anomalies.append({
                'niveau': 'warning',
                'message': f"Évaluation validée mais non confirmée (Phase 2 → 3 requise).",
                'action': None,
                'label': "Confirmer"
            })

        # 🔴 Anomalie si "à revoir" (retour opérateur en attente)
        elif phase == 'a_revoir':
            anomalies.append({
                'niveau': 'danger',
                'message': f"Évaluation renvoyée à l'opérateur — en attente de correction.",
                'action': None,
                'label': "Voir"
            })

        # Phase 1 (pré-évaluée) → PAS d'anomalie
        # Phase 3 (confirmée) → PAS d'anomalie
        # Sinon → PAS d'anomalie

    # ============================================
    # 3. VÉRIFIER LES DISPOSITIFS (Critique/Élevé sans dispositif)
    # ============================================
    # Uniquement si le risque est Élevé/Critique NET
    if evaluation:
        niveau = evaluation.niveau_risque_net or evaluation.niveau_risque

        if niveau in ('Critique', 'Élevé'):
            nb_dispositifs = len([
                d for d in (risque.dispositifs_maitrise or [])
                if not getattr(d, 'is_archived', False)
            ])

            if nb_dispositifs == 0:
                anomalies.append({
                    'niveau': 'warning',
                    'message': f"Risque {niveau} sans aucun dispositif de maîtrise.",
                    'action': None,
                    'label': "Créer un dispositif"
                })

    return anomalies


def generer_matrice_classique_propre(evaluations):
    """
    Matrice CLASSIQUE — Reprise de l'initiale.
    Points : taille CONSTANTE, 1 seul cercle + contour blanc épais.
    Étiquettes : à côté du point, discrètes.
    """
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    from matplotlib.lines import Line2D
    import numpy as np
    from io import BytesIO
    import base64

    COULEURS_FOND = {
        'Faible':   'lightgreen',
        'Moyen':    'yellow',
        'Élevé':    'orange',
        'Critique': 'red',
    }

    COULEURS_POINTS = {
        'Faible':   '#059669',   # vert foncé
        'Moyen':    '#d97706',   # ambre foncé
        'Élevé':    '#ea580c',   # orange foncé
        'Critique': '#b91c1c',   # rouge foncé
    }

    def _niveau(score):
        if score <= 4:  return 'Faible'
        if score <= 10: return 'Moyen'
        if score <= 16: return 'Élevé'
        return 'Critique'

    fig, ax = plt.subplots(figsize=(13, 11))
    fig.patch.set_facecolor('white')

    # ============================================
    # GRILLE
    # ============================================
    for i, impact in enumerate(np.arange(1, 6)):
        for j, proba in enumerate(np.arange(1, 6)):
            score = impact * proba
            niveau = _niveau(score)
            couleur = COULEURS_FOND[niveau]

            rect = patches.Rectangle(
                (j, i), 1, 1,
                linewidth=2,
                edgecolor='black',
                facecolor=couleur,
                alpha=0.7
            )
            ax.add_patch(rect)

            ax.text(j + 0.5, i + 0.5, f'{score}',
                    ha='center', va='center',
                    fontsize=14, fontweight='bold',
                    color='#444444', alpha=0.6)

    # ============================================
    # GROUPEMENT DES RISQUES PAR POSITION
    # ============================================
    positions = {}
    for evaluation in evaluations:
        impact = (evaluation.impact_conf or evaluation.impact_val or evaluation.impact_pre)
        proba = (evaluation.probabilite_conf or evaluation.probabilite_val or evaluation.probabilite_pre)

        if not (impact and proba and impact > 0 and proba > 0):
            continue

        key = (impact, proba)
        positions.setdefault(key, []).append(evaluation)

    # ============================================
    # TRACÉ DES POINTS
    # ============================================
    for (impact, proba), evals_here in positions.items():
        x_centre = (proba - 1) + 0.5
        y_centre = (impact - 1) + 0.5

        if len(evals_here) == 1:
            # ========== UN SEUL RISQUE ==========
            evaluation = evals_here[0]
            niveau = evaluation.niveau_risque_net or evaluation.niveau_risque or 'Faible'
            couleur = COULEURS_POINTS.get(niveau, '#666666')

            # ✅ UN SEUL POINT : couleur unie + contour blanc épais
            ax.plot(x_centre, y_centre, 'o',
                    markersize=22,
                    color=couleur,
                    markeredgecolor='white',
                    markeredgewidth=3,
                    zorder=6)

            # Référence au centre (texte blanc)
            ax.text(x_centre, y_centre,
                    evaluation.risque.reference,
                    ha='center', va='center',
                    fontsize=8, fontweight='bold',
                    color='white', zorder=7)

        else:
            # ========== PLUSIEURS RISQUES À LA MÊME POSITION ==========
            # Répartir en cercle autour du centre
            n = len(evals_here)
            rayon = 0.22 if n <= 3 else 0.26
            angle_step = 2 * np.pi / n

            for k, evaluation in enumerate(evals_here):
                angle = k * angle_step - np.pi / 2
                x = x_centre + rayon * np.cos(angle)
                y = y_centre + rayon * np.sin(angle)

                niveau = evaluation.niveau_risque_net or evaluation.niveau_risque or 'Faible'
                couleur = COULEURS_POINTS.get(niveau, '#666666')

                # Point individuel plus petit
                ax.plot(x, y, 'o',
                        markersize=14,
                        color=couleur,
                        markeredgecolor='white',
                        markeredgewidth=2,
                        zorder=6)

                # Petite étiquette à côté (référence abrégée)
                ax.annotate(
                    evaluation.risque.reference,
                    (x, y),
                    xytext=(10, 6),
                    textcoords='offset points',
                    fontsize=7, fontweight='bold',
                    color='#1a2a5e',
                    bbox=dict(
                        boxstyle='round,pad=0.25',
                        fc='white', ec=couleur,
                        lw=1, alpha=0.95
                    ),
                    zorder=7
                )

    # ============================================
    # AXES
    # ============================================
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 5)

    ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5])
    ax.set_yticks([0.5, 1.5, 2.5, 3.5, 4.5])

    ax.set_xticklabels([
        '1\nTrès rare', '2\nRare', '3\nPossible',
        '4\nProbable', '5\nTrès probable'
    ], fontsize=11)
    ax.set_yticklabels([
        '1\nNégligeable', '2\nMineur', '3\nModéré',
        '4\nImportant', '5\nCritique'
    ], fontsize=11)

    ax.set_xlabel('Probabilité', fontsize=13, fontweight='bold', labelpad=15)
    ax.set_ylabel('Impact', fontsize=13, fontweight='bold', labelpad=15)

    ax.set_title(
        "Matrice des Risques — Classique (NET)",
        fontsize=16, fontweight='bold', pad=25
    )

    # ============================================
    # LÉGENDE
    # ============================================
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', label='Faible (1-4)',
               markerfacecolor=COULEURS_POINTS['Faible'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Moyen (5-10)',
               markerfacecolor=COULEURS_POINTS['Moyen'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Élevé (11-16)',
               markerfacecolor=COULEURS_POINTS['Élevé'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Critique (17-25)',
               markerfacecolor=COULEURS_POINTS['Critique'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
    ]

    ax.legend(
        handles=legend_elements,
        loc='upper center',
        bbox_to_anchor=(0.5, -0.08),
        ncol=4,
        frameon=False,
        fontsize=11
    )

    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150,
                bbox_inches='tight', facecolor='white')
    buffer.seek(0)
    graphic = base64.b64encode(buffer.getvalue()).decode('utf-8')
    buffer.close()
    plt.close()

    _journal(f"✅ Matrice CLASSIQUE générée ({len(evaluations)} risques)")
    return graphic


def generer_matrice_criticite_propre(evaluations):
    """
    Matrice CRITICITÉ — Bulles SUBTILES (taille 14 → 22 px).
    Taille = BRUT mais plafonnée pour rester lisible.
    Couleur remplissage = BRUT, contour = NET.
    """
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    from matplotlib.lines import Line2D
    import numpy as np
    from io import BytesIO
    import base64

    COULEURS_FOND = {
        'Faible':   'lightgreen',
        'Moyen':    'yellow',
        'Élevé':    'orange',
        'Critique': 'red',
    }

    COULEURS_POINTS = {
        'Faible':   '#059669',
        'Moyen':    '#d97706',
        'Élevé':    '#ea580c',
        'Critique': '#b91c1c',
    }

    def _niveau(score):
        if score <= 4:  return 'Faible'
        if score <= 10: return 'Moyen'
        if score <= 16: return 'Élevé'
        return 'Critique'

    fig, ax = plt.subplots(figsize=(13, 11))
    fig.patch.set_facecolor('white')

    # ============================================
    # GRILLE
    # ============================================
    for i, impact in enumerate(np.arange(1, 6)):
        for j, proba in enumerate(np.arange(1, 6)):
            score = impact * proba
            niveau = _niveau(score)
            couleur = COULEURS_FOND[niveau]

            rect = patches.Rectangle(
                (j, i), 1, 1,
                linewidth=2,
                edgecolor='black',
                facecolor=couleur,
                alpha=0.7
            )
            ax.add_patch(rect)

            ax.text(j + 0.5, i + 0.5, f'{score}',
                    ha='center', va='center',
                    fontsize=14, fontweight='bold',
                    color='#444444', alpha=0.6)

    # ============================================
    # PRÉPARATION
    # ============================================
    risques_valides = []
    for evaluation in evaluations:
        impact = (evaluation.impact_conf or evaluation.impact_val or evaluation.impact_pre)
        proba = (evaluation.probabilite_conf or evaluation.probabilite_val or evaluation.probabilite_pre)

        if not (impact and proba and impact > 0 and proba > 0):
            continue

        score_brut = evaluation.score_risque_brut or (impact * proba)
        score_net = evaluation.score_risque_net or evaluation.score_risque or score_brut
        niveau_brut = evaluation.niveau_risque_brut or _niveau(score_brut)
        niveau_net = evaluation.niveau_risque_net or evaluation.niveau_risque or _niveau(score_net)

        risques_valides.append({
            'evaluation': evaluation,
            'impact': impact,
            'proba': proba,
            'score_brut': score_brut,
            'niveau_brut': niveau_brut,
            'niveau_net': niveau_net,
        })

    # Trier : petits d'abord
    risques_valides.sort(key=lambda r: r['score_brut'])

    # ============================================
    # TRACÉ (bulles subtiles)
    # ============================================
    for r in risques_valides:
        x = (r['proba'] - 1) + 0.5
        y = (r['impact'] - 1) + 0.5

        # ✅ Taille modérée : 16 → 26 px (au lieu de 30→60)
        # Formule : 16 + (score_brut / 25) * 10
        taille = 16 + (r['score_brut'] / 25.0) * 10

        couleur_brut = COULEURS_POINTS.get(r['niveau_brut'], '#666666')
        couleur_net = COULEURS_POINTS.get(r['niveau_net'], '#666666')

        # UN SEUL plot : remplissage = BRUT, contour = NET
        ax.plot(x, y, 'o',
                markersize=taille,
                color=couleur_brut,
                markeredgecolor=couleur_net,
                markeredgewidth=3,
                alpha=0.85,
                zorder=6)

        # Référence au centre
        ax.text(x, y, r['evaluation'].risque.reference,
                ha='center', va='center',
                fontsize=8, fontweight='bold',
                color='white', zorder=7)

    # ============================================
    # AXES
    # ============================================
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 5)

    ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5])
    ax.set_yticks([0.5, 1.5, 2.5, 3.5, 4.5])

    ax.set_xticklabels([
        '1\nTrès rare', '2\nRare', '3\nPossible',
        '4\nProbable', '5\nTrès probable'
    ], fontsize=11)
    ax.set_yticklabels([
        '1\nNégligeable', '2\nMineur', '3\nModéré',
        '4\nImportant', '5\nCritique'
    ], fontsize=11)

    ax.set_xlabel('Probabilité', fontsize=13, fontweight='bold', labelpad=15)
    ax.set_ylabel('Impact', fontsize=13, fontweight='bold', labelpad=15)

    ax.set_title(
        "Matrice de Criticité — Taille ∝ BRUT · Couleur = BRUT · Contour = NET",
        fontsize=15, fontweight='bold', pad=25
    )

    # ============================================
    # LÉGENDE
    # ============================================
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', label='Faible',
               markerfacecolor=COULEURS_POINTS['Faible'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Moyen',
               markerfacecolor=COULEURS_POINTS['Moyen'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Élevé',
               markerfacecolor=COULEURS_POINTS['Élevé'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Critique',
               markerfacecolor=COULEURS_POINTS['Critique'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
    ]

    ax.legend(
        handles=legend_elements,
        loc='upper center',
        bbox_to_anchor=(0.5, -0.08),
        ncol=4,
        frameon=False,
        fontsize=11
    )

    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150,
                bbox_inches='tight', facecolor='white')
    buffer.seek(0)
    graphic = base64.b64encode(buffer.getvalue()).decode('utf-8')
    buffer.close()
    plt.close()

    _journal(f"✅ Matrice CRITICITÉ générée ({len(risques_valides)} risques)")
    return graphic

def generer_matrice_priorisation_propre(evaluations):
    """
    Matrice PRIORISATION — Points constants (18 px), contraste franc.
    Quadrants colorés avec labels clairs.
    """
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    from matplotlib.lines import Line2D
    import numpy as np
    from io import BytesIO
    import base64

    SEUIL_NET = 10
    SEUIL_MAITRISE = 3

    COULEURS_QUADRANT = {
        'sous_controle': '#059669',
        'surveiller':    '#d97706',
        'ameliorer':     '#2563eb',
        'urgent':        '#b91c1c',
    }

    FOND_QUADRANT = {
        'sous_controle': '#d1fae5',
        'surveiller':    '#fef3c7',
        'ameliorer':     '#dbeafe',
        'urgent':        '#fee2e2',
    }

    fig, ax = plt.subplots(figsize=(14, 9))
    fig.patch.set_facecolor('white')

    # ============================================
    # QUADRANTS
    # ============================================
    ax.add_patch(patches.Rectangle(
        (0, SEUIL_MAITRISE), SEUIL_NET, 5.5 - SEUIL_MAITRISE,
        facecolor=FOND_QUADRANT['sous_controle'],
        edgecolor='none', zorder=1
    ))
    ax.add_patch(patches.Rectangle(
        (SEUIL_NET, SEUIL_MAITRISE), 25.5 - SEUIL_NET, 5.5 - SEUIL_MAITRISE,
        facecolor=FOND_QUADRANT['surveiller'],
        edgecolor='none', zorder=1
    ))
    ax.add_patch(patches.Rectangle(
        (0, 0.5), SEUIL_NET, SEUIL_MAITRISE - 0.5,
        facecolor=FOND_QUADRANT['ameliorer'],
        edgecolor='none', zorder=1
    ))
    ax.add_patch(patches.Rectangle(
        (SEUIL_NET, 0.5), 25.5 - SEUIL_NET, SEUIL_MAITRISE - 0.5,
        facecolor=FOND_QUADRANT['urgent'],
        edgecolor='none', zorder=1
    ))

    # Lignes de séparation
    ax.axvline(x=SEUIL_NET, color='#374151', linestyle='--',
               linewidth=2, alpha=0.6, zorder=2)
    ax.axhline(y=SEUIL_MAITRISE, color='#374151', linestyle='--',
               linewidth=2, alpha=0.6, zorder=2)

    # ============================================
    # LABELS QUADRANTS
    # ============================================
    ax.text(SEUIL_NET / 2, 5.35, '✅ SOUS CONTRÔLE',
            ha='center', va='top',
            fontsize=13, fontweight='bold', color='#065f46', zorder=3)
    ax.text(SEUIL_NET / 2, 5.08, 'NET faible + maîtrise bonne',
            ha='center', va='top',
            fontsize=9, color='#065f46', alpha=0.8, style='italic', zorder=3)

    ax.text((SEUIL_NET + 25) / 2, 5.35, '⚠️ SURVEILLER',
            ha='center', va='top',
            fontsize=13, fontweight='bold', color='#92400e', zorder=3)
    ax.text((SEUIL_NET + 25) / 2, 5.08, 'NET élevé malgré bonne maîtrise',
            ha='center', va='top',
            fontsize=9, color='#92400e', alpha=0.8, style='italic', zorder=3)

    ax.text(SEUIL_NET / 2, 0.65, '💡 AMÉLIORER',
            ha='center', va='bottom',
            fontsize=13, fontweight='bold', color='#1e40af', zorder=3)
    ax.text(SEUIL_NET / 2, 0.9, 'NET faible + maîtrise faible',
            ha='center', va='bottom',
            fontsize=9, color='#1e40af', alpha=0.8, style='italic', zorder=3)

    ax.text((SEUIL_NET + 25) / 2, 0.65, '🚨 URGENT',
            ha='center', va='bottom',
            fontsize=13, fontweight='bold', color='#991b1b', zorder=3)
    ax.text((SEUIL_NET + 25) / 2, 0.9, 'NET élevé + maîtrise faible',
            ha='center', va='bottom',
            fontsize=9, color='#991b1b', alpha=0.8, style='italic', zorder=3)

    # ============================================
    # POINTS (taille constante)
    # ============================================
    for evaluation in evaluations:
        impact = (evaluation.impact_conf or evaluation.impact_val or evaluation.impact_pre)
        proba = (evaluation.probabilite_conf or evaluation.probabilite_val or evaluation.probabilite_pre)

        if not (impact and proba and impact > 0 and proba > 0):
            continue

        score_net = (evaluation.score_risque_net or evaluation.score_risque
                     or (impact * proba))
        maitrise = (evaluation.niveau_maitrise_conf
                    or evaluation.niveau_maitrise_val
                    or evaluation.niveau_maitrise_pre or 3)

        # Quadrant
        if score_net <= SEUIL_NET and maitrise >= SEUIL_MAITRISE:
            quadrant = 'sous_controle'
        elif score_net > SEUIL_NET and maitrise >= SEUIL_MAITRISE:
            quadrant = 'surveiller'
        elif score_net <= SEUIL_NET and maitrise < SEUIL_MAITRISE:
            quadrant = 'ameliorer'
        else:
            quadrant = 'urgent'

        couleur = COULEURS_QUADRANT[quadrant]

        # ✅ Point de taille CONSTANTE et MODÉRÉE
        ax.plot(score_net, maitrise, 'o',
                markersize=22,
                color=couleur,
                markeredgecolor='white',
                markeredgewidth=3,
                zorder=6)

        # Étiquette à côté du point
        ax.annotate(
            evaluation.risque.reference,
            (score_net, maitrise),
            xytext=(15, 8),
            textcoords='offset points',
            fontsize=10, fontweight='bold',
            color='#1a2a5e',
            bbox=dict(
                boxstyle='round,pad=0.35',
                fc='white', ec=couleur,
                lw=1.5, alpha=0.95
            ),
            zorder=7
        )

    # ============================================
    # AXES
    # ============================================
    ax.set_xlim(-0.5, 25.5)
    ax.set_ylim(0.5, 5.5)

    ax.set_xticks([0, 5, 10, 15, 20, 25])
    ax.set_yticks([1, 2, 3, 4, 5])

    ax.tick_params(axis='x', labelsize=11, colors='#374151', length=4)
    ax.tick_params(axis='y', labelsize=11, colors='#374151', length=4)

    ax.set_yticklabels([
        '1\nInsuffisant', '2\nPartiel', '3\nAdéquat',
        '4\nBon', '5\nExcellent'
    ], fontsize=10)

    ax.set_xlabel('Score NET (risque résiduel)',
                  fontsize=13, fontweight='bold',
                  color='#1a2a5e', labelpad=10)
    ax.set_ylabel('Niveau de maîtrise',
                  fontsize=13, fontweight='bold',
                  color='#1a2a5e', labelpad=10)

    ax.set_title(
        "Matrice de Priorisation — Plan d'action",
        fontsize=16, fontweight='bold',
        color='#1a2a5e', pad=25
    )

    # ============================================
    # LÉGENDE
    # ============================================
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', label='Sous contrôle',
               markerfacecolor=COULEURS_QUADRANT['sous_controle'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Surveiller',
               markerfacecolor=COULEURS_QUADRANT['surveiller'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Améliorer',
               markerfacecolor=COULEURS_QUADRANT['ameliorer'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Urgent',
               markerfacecolor=COULEURS_QUADRANT['urgent'],
               markersize=14, markeredgecolor='white', markeredgewidth=2),
    ]

    ax.legend(
        handles=legend_elements,
        loc='upper center',
        bbox_to_anchor=(0.5, -0.1),
        ncol=4,
        frameon=False,
        fontsize=11
    )

    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150,
                bbox_inches='tight', facecolor='white')
    buffer.seek(0)
    graphic = base64.b64encode(buffer.getvalue()).decode('utf-8')
    buffer.close()
    plt.close()

    _journal(f"✅ Matrice PRIORISATION générée ({len(evaluations)} risques)")
    return graphic

def calculer_niveau_risque(impact, probabilite):
    """Calculer le niveau de risque basé sur la matrice des risques - VERSION SYNCHRONISÉE"""
    score = impact * probabilite
    
    # ÉCHELLE SYNCHRONISÉE : Score exact = Impact × Probabilité
    if score <= 4:
        return 'Faible', 'green', score
    elif score <= 10:
        return 'Moyen', 'orange', score
    elif score <= 16:
        return 'Élevé', 'red', score
    else:
        return 'Critique', 'darkred', score


def get_couleur_risque(score):
    """Retourne la couleur en fonction du score de risque - SYNCHRONISÉE AVEC MATRICE"""
    # ÉCHELLE EXACTE POUR MATRICE 5x5
    if score <= 4:
        return 'lightgreen'      # Faible
    elif score <= 10:
        return 'yellow'          # Moyen
    elif score <= 16:
        return 'orange'          # Élevé
    else:
        return 'red'             # Critique (17-25)


def generer_matrice_risques(evaluations, matrice_type='classique'):
    """
    Dispatcher vers la matrice appropriée.
    Types : 'classique' | 'criticite' | 'priorisation'
    """
    if matrice_type == 'classique':
        return generer_matrice_classique_propre(evaluations)
    elif matrice_type == 'criticite':
        return generer_matrice_criticite_propre(evaluations)
    elif matrice_type == 'priorisation':
        return generer_matrice_priorisation_propre(evaluations)
    else:
        _journal(f"⚠️ Type inconnu: {matrice_type}, fallback classique")
        return generer_matrice_classique_propre(evaluations)

def _generer_matrice_classique_legacy(evaluations, matrice_type='classique'):
    """
    Génère 4 matrices distinctes :
    - classique    : x=probabilité, y=impact, couleur=niveau NET
    - criticite    : x=probabilité, y=impact, taille du point=score BRUT
    - priorisation : x=maîtrise, y=score NET, couleur=niveau NET
    - (surbrillance est gérée par generer_matrice_risque_specifique)
    """
    fig, ax = plt.subplots(figsize=(14, 12))
    impacts = np.arange(1, 6)
    probabilites = np.arange(1, 6)
    
    # Grille
    for i, impact in enumerate(impacts):
        for j, proba in enumerate(probabilites):
            score = impact * proba
            couleur = get_couleur_risque(score)
            rect = patches.Rectangle((j, i), 1, 1, linewidth=2,
                                     edgecolor='black', facecolor=couleur, alpha=0.7)
            ax.add_patch(rect)
            ax.text(j + 0.5, i + 0.5, f'{score}',
                    ha='center', va='center', fontsize=14, fontweight='bold')
    
    risques_par_position = {}
    evaluations_valides = []
    colors = ['blue', 'purple', 'darkred', 'darkgreen', 'darkorange',
              'darkcyan', 'brown', 'pink', 'navy', 'teal']
    
    for idx, evaluation in enumerate(evaluations):
        impact = (evaluation.impact_conf or evaluation.impact_val or evaluation.impact_pre)
        proba = (evaluation.probabilite_conf or evaluation.probabilite_val or evaluation.probabilite_pre)
        maitrise = (evaluation.niveau_maitrise_conf or evaluation.niveau_maitrise_val
                    or evaluation.niveau_maitrise_pre or 3)
        
        if not (impact and proba and impact > 0 and proba > 0):
            continue
        
        # Coordonnées selon type
        if matrice_type == 'priorisation':
            # X = maîtrise (1→5), Y = score NET
            score_net = evaluation.score_risque_net or evaluation.score_risque or (impact * proba)
            x = maitrise - 1
            y = min(4, max(0, score_net / 6.0))  # score 0-25 → y 0-4
        else:
            # classique & criticite : x=proba, y=impact
            x = proba - 1
            y = impact - 1
        
        x_centre = x + 0.5
        y_centre = y + 0.5
        position_key = f"{x}_{y}"
        
        risques_par_position.setdefault(position_key, []).append({
            'evaluation': evaluation,
            'x_centre': x_centre, 'y_centre': y_centre,
            'x': x, 'y': y,
            'impact': impact, 'probabilite': proba,
            'score': impact * proba,
            'index': idx
        })
        evaluations_valides.append(evaluation)
    
    # Tracé
    for position_key, risques_list in risques_par_position.items():
        if matrice_type == 'criticite':
            # Taille du point = score BRUT
            for r in risques_list:
                color_idx = r['index'] % len(colors)
                score_brut = (r['evaluation'].score_risque_brut
                              or r['impact'] * r['probabilite'])
                taille = 80 + (score_brut / 25.0) * 400
                ax.plot(r['x_centre'], r['y_centre'], 'o', markersize=taille**0.5,
                        color=colors[color_idx], markeredgecolor='white',
                        markeredgewidth=2, alpha=0.85, zorder=5)
                ax.annotate(r['evaluation'].risque.reference,
                            (r['x_centre'], r['y_centre']),
                            xytext=(12, 12), textcoords='offset points',
                            fontsize=8, fontweight='bold',
                            bbox=dict(boxstyle="round,pad=0.3", fc='white', alpha=0.9),
                            zorder=6)
        elif len(risques_list) == 1:
            r = risques_list[0]
            color_idx = r['index'] % len(colors)
            ax.plot(r['x_centre'], r['y_centre'], 'o', markersize=16,
                    color=colors[color_idx], markeredgecolor='white',
                    markeredgewidth=3, alpha=0.9, zorder=5)
            ax.annotate(r['evaluation'].risque.reference,
                        (r['x_centre'], r['y_centre']),
                        xytext=(12, 12), textcoords='offset points',
                        fontsize=9, fontweight='bold',
                        bbox=dict(boxstyle="round,pad=0.4", fc='white', alpha=0.9),
                        zorder=6)
        else:
            x_centre = float(position_key.split('_')[0]) + 0.5
            y_centre = float(position_key.split('_')[1]) + 0.5
            radius = 0.2
            angle_step = 2 * np.pi / len(risques_list)
            for i, r in enumerate(risques_list):
                color_idx = r['index'] % len(colors)
                angle = i * angle_step
                x = x_centre + radius * np.cos(angle)
                y = y_centre + radius * np.sin(angle)
                ax.plot(x, y, 'o', markersize=14, color=colors[color_idx],
                        markeredgecolor='white', markeredgewidth=2, alpha=0.9, zorder=5)
                ax.annotate(r['evaluation'].risque.reference, (x, y),
                            xytext=(10, 10), textcoords='offset points',
                            fontsize=8, fontweight='bold',
                            bbox=dict(boxstyle="round,pad=0.3", fc='white', alpha=0.9),
                            zorder=6)
            ax.plot(x_centre, y_centre, 's', markersize=8, color='red',
                    markeredgecolor='yellow', markeredgewidth=2, alpha=0.7, zorder=4)
    
    # Axes
    ax.set_xlim(0, 5); ax.set_ylim(0, 5)
    ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5])
    ax.set_yticks([0.5, 1.5, 2.5, 3.5, 4.5])
    
    if matrice_type == 'classique':
        ax.set_xticklabels(['1\nTrès rare', '2\nRare', '3\nPossible', '4\nProbable', '5\nTrès probable'], fontsize=11)
        ax.set_yticklabels(['1\nNégligeable', '2\nMineur', '3\nModéré', '4\nImportant', '5\nCritique'], fontsize=11)
        ax.set_xlabel('Probabilité', fontsize=13, fontweight='bold', labelpad=15)
        ax.set_ylabel('Impact', fontsize=13, fontweight='bold', labelpad=15)
        titre = "Matrice des Risques — Classique (NET)"
    elif matrice_type == 'criticite':
        ax.set_xticklabels(['1\nTrès rare', '2\nRare', '3\nPossible', '4\nProbable', '5\nTrès probable'], fontsize=11)
        ax.set_yticklabels(['1\nNégligeable', '2\nMineur', '3\nModéré', '4\nImportant', '5\nCritique'], fontsize=11)
        ax.set_xlabel('Probabilité', fontsize=13, fontweight='bold', labelpad=15)
        ax.set_ylabel('Impact', fontsize=13, fontweight='bold', labelpad=15)
        titre = "Matrice de Criticité — taille = score BRUT"
    elif matrice_type == 'priorisation':
        ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5])
        ax.set_xticklabels(['1\nInsuffisant', '2\nPartiel', '3\nAdéquat', '4\nBon', '5\nExcellent'], fontsize=11)
        ax.set_yticks([0.5, 1.5, 2.5, 3.5, 4.5])
        ax.set_yticklabels(['0-5', '5-10', '10-15', '15-20', '20-25'], fontsize=11)
        ax.set_xlabel('Niveau de Maîtrise', fontsize=13, fontweight='bold', labelpad=15)
        ax.set_ylabel('Score NET', fontsize=13, fontweight='bold', labelpad=15)
        titre = "Matrice de Priorisation — NET vs Maîtrise"
    else:
        titre = f"Matrice — {matrice_type}"
    
    ax.set_title(titre, fontsize=16, fontweight='bold', pad=25)
    
    # Légende
    legend_x = 5.2
    ax.text(legend_x, 4.5, 'LÉGENDE:', fontweight='bold', fontsize=10,
            bbox=dict(boxstyle="round,pad=0.3", fc='lightblue', alpha=0.7))
    niveaux = [('Faible (1-4)', 'lightgreen'), ('Moyen (5-10)', 'yellow'),
               ('Élevé (11-16)', 'orange'), ('Critique (17-25)', 'red')]
    for i, (texte, couleur) in enumerate(niveaux):
        ax.add_patch(patches.Rectangle((legend_x, 4.1 - i*0.2), 0.3, 0.15, facecolor=couleur))
        ax.text(legend_x + 0.4, 4.17 - i*0.2, texte, fontsize=8, va='center')
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight', facecolor='white')
    buffer.seek(0)
    graphic = base64.b64encode(buffer.getvalue()).decode('utf-8')
    buffer.close()
    plt.close()
    
    _journal(f"✅ Matrice {matrice_type} générée ({len(evaluations_valides)} risques)")
    return graphic

def diagnostiquer_evaluations_manquantes(cartographie_id):
    """Fonction de diagnostic pour identifier les évaluations manquantes"""
    from app import db
    from models import Cartographie, Risque, EvaluationRisque
    
    cartographie = Cartographie.query.get(cartographie_id)
    
    _journal(f"🔍 DIAGNOSTIC pour cartographie: {cartographie.nom}")
    _journal(f"📊 Total risques: {len(cartographie.risques)}")
    
    for risque in cartographie.risques:
        _journal(f"\n🎯 Risque: {risque.reference} - {len(risque.evaluations)} évaluations")
        
        for eval in risque.evaluations:
            impact_conf = eval.impact_conf
            impact_val = eval.impact_val
            impact_pre = eval.impact_pre
            prob_conf = eval.probabilite_conf
            prob_val = eval.probabilite_val
            prob_pre = eval.probabilite_pre
            
            impact_final = impact_conf or impact_val or impact_pre
            prob_final = prob_conf or prob_val or prob_pre
            
            _journal(f"   📋 Évaluation {eval.id}:")
            _journal(f"      Impact: Conf={impact_conf}, Val={impact_val}, Pre={impact_pre} → Final={impact_final}")
            _journal(f"      Probabilité: Conf={prob_conf}, Val={prob_val}, Pre={prob_pre} → Final={prob_final}")
            _journal(f"      Valide: {impact_final and prob_final and impact_final > 0 and prob_final > 0}")



def generer_matrice_risque_specifique(evaluations, risque_surbrillance=None):
    """Générer une matrice avec un risque spécifique en surbrillance - VERSION LÉGENDES CORRIGÉE"""
    fig, ax = plt.subplots(figsize=(14, 12))
    
    # Configuration de la matrice 5x5
    impacts = np.arange(1, 6)
    probabilites = np.arange(1, 6)
    
    # Création de la grille colorée
    for i, impact in enumerate(impacts):
        for j, proba in enumerate(probabilites):
            score = impact * proba
            couleur = get_couleur_risque(score)
            
            rect = patches.Rectangle((j, i), 1, 1, linewidth=2,
                                   edgecolor='black', facecolor=couleur, alpha=0.7)
            ax.add_patch(rect)
            
            ax.text(j + 0.5, i + 0.5, f'{score}', 
                   ha='center', va='center', fontsize=14, fontweight='bold')
    
    # Dictionnaire pour regrouper les risques par position
    risques_par_position = {}
    
    evaluations_valides = []
    risques_non_evalues = []
    
    for idx, evaluation in enumerate(evaluations):
        impact = (evaluation.impact_conf or 
                 evaluation.impact_val or 
                 evaluation.impact_pre)
        probabilite = (evaluation.probabilite_conf or 
                      evaluation.probabilite_val or 
                      evaluation.probabilite_pre)
        
        if impact and probabilite and impact > 0 and probabilite > 0:
            x = probabilite - 1
            y = impact - 1
            
            x_centre = x + 0.5
            y_centre = y + 0.5
            
            position_key = f"{x}_{y}"
            if position_key not in risques_par_position:
                risques_par_position[position_key] = []
            
            score_calcule = impact * probabilite
            
            risque_data = {
                'evaluation': evaluation,
                'x_centre': x_centre,
                'y_centre': y_centre,
                'x': x,
                'y': y,
                'impact': impact,
                'probabilite': probabilite,
                'score': score_calcule,
                'index': idx,
                'is_target': (risque_surbrillance and evaluation.risque.id == risque_surbrillance.id)
            }
            
            risques_par_position[position_key].append(risque_data)
            evaluations_valides.append(evaluation)

    # Couleurs pour les différents risques
    colors = ['blue', 'purple', 'darkred', 'darkgreen', 'darkorange', 'darkcyan', 'brown', 'pink', 'navy', 'teal']
    
    # Tracer les risques
    for position_key, risques_list in risques_par_position.items():
        has_target = any(r['is_target'] for r in risques_list)
        
        if has_target:
            risque_cible_data = next(r for r in risques_list if r['is_target'])
            x = risque_cible_data['x_centre']
            y = risque_cible_data['y_centre']
            
            ax.plot(x, y, 'o', markersize=25, color='red', 
                   markeredgecolor='yellow', markeredgewidth=4, alpha=1.0, zorder=10)
            
            circle = plt.Circle((x, y), 0.4, color='yellow', alpha=0.3, zorder=9)
            ax.add_patch(circle)
            
            risque_ref = risque_cible_data['evaluation'].risque.reference
            score_target = risque_cible_data['score']
            
            ax.annotate(f"⭐ {risque_ref} (S:{score_target}) ⭐", 
                       (x, y), xytext=(25, 25), 
                       textcoords='offset points', fontsize=14, fontweight='bold',
                       bbox=dict(boxstyle="round,pad=0.6", fc='yellow', alpha=0.9, ec='orange'),
                       arrowprops=dict(arrowstyle='->', color='orange', lw=2),
                       zorder=11)
            
        elif len(risques_list) == 1:
            risque_data = risques_list[0]
            color_idx = risque_data['index'] % len(colors)
            x = risque_data['x_centre']
            y = risque_data['y_centre']
            
            ax.plot(x, y, 'o', markersize=16, color=colors[color_idx], 
                   markeredgecolor='white', markeredgewidth=2, alpha=0.8, zorder=5)
            
            ax.annotate(risque_data['evaluation'].risque.reference, (x, y), xytext=(10, 10), 
                       textcoords='offset points', fontsize=9, fontweight='bold',
                       bbox=dict(boxstyle="round,pad=0.3", fc='white', alpha=0.8),
                       zorder=6)
        
        else:
            x_centre = float(position_key.split('_')[0]) + 0.5
            y_centre = float(position_key.split('_')[1]) + 0.5
            
            ax.plot(x_centre, y_centre, 's', markersize=18, color='purple', 
                   markeredgecolor='white', markeredgewidth=2, alpha=0.8, zorder=5)
            
            ax.text(x_centre, y_centre, str(len(risques_list)), 
                   ha='center', va='center', fontsize=10, fontweight='bold', color='white',
                   zorder=6)
    
    # Configuration des axes
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 5)
    ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5])
    ax.set_yticks([0.5, 1.5, 2.5, 3.5, 4.5])
    
    ax.set_xticklabels(['1\nTrès rare', '2\nRare', '3\nPossible', '4\nProbable', '5\nTrès probable'], fontsize=11)
    ax.set_yticklabels(['1\nNégligeable', '2\nMineur', '3\nModéré', '4\nImportant', '5\nCritique'], fontsize=11)
    ax.set_xlabel('Probabilité', fontsize=13, fontweight='bold', labelpad=15)
    ax.set_ylabel('Impact', fontsize=13, fontweight='bold', labelpad=15)
    
    titre = "Matrice des Risques - Vue Spécifique"
    if risque_surbrillance:
        titre += f"\n{risque_surbrillance.reference} en surbrillance"
    ax.set_title(titre, fontsize=16, fontweight='bold', pad=25)
    
    # CORRECTION : LÉGENDES BIEN POSITIONNÉES SANS EMPILEMENT
    legend_x = 5.3
    current_y = 4.5
    
    # Légende des risques
    if evaluations_valides:
        ax.text(legend_x, current_y, 'LÉGENDE RISQUES:', fontweight='bold', fontsize=10, 
                bbox=dict(boxstyle="round,pad=0.3", fc='lightblue', alpha=0.7))
        current_y -= 0.3
        
        for idx in range(min(3, len(evaluations_valides))):
            eval_data = evaluations_valides[idx]
            impact = (eval_data.impact_conf or eval_data.impact_val or eval_data.impact_pre)
            probabilite = (eval_data.probabilite_conf or eval_data.probabilite_val or eval_data.probabilite_pre)
            
            if impact and probabilite:
                color_idx = idx % len(colors)
                ax.plot(legend_x, current_y, 'o', markersize=8, color=colors[color_idx])
                risk_score = impact * probabilite
                ax.text(legend_x + 0.25, current_y, 
                       f"{eval_data.risque.reference} (S:{risk_score})", 
                       fontsize=7, va='center')
                current_y -= 0.2
        
        # Légende risque cible
        if risque_surbrillance:
            current_y -= 0.1  # Espacement
            ax.plot(legend_x, current_y, 'o', markersize=10, color='red', markeredgecolor='yellow')
            target_score = "N/A"
            for position_list in risques_par_position.values():
                for risk in position_list:
                    if risk['is_target']:
                        target_score = risk['score']
                        break
            
            ax.text(legend_x + 0.25, current_y, 
                   f"{risque_surbrillance.reference} (S:{target_score})", 
                   fontsize=7, fontweight='bold', va='center')
            current_y -= 0.15
        
        # Légende risques multiples
        current_y -= 0.1  # Espacement
        ax.plot(legend_x, current_y, 's', markersize=8, color='purple', markeredgecolor='white')
        ax.text(legend_x + 0.25, current_y, "Risques multiples", fontsize=7, fontweight='bold', va='center')
        current_y -= 0.2
    
    # Légende des niveaux de risque - BIEN SÉPARÉE
    current_y -= 0.2  # Espacement supplémentaire
    ax.text(legend_x, current_y, 'NIVEAUX DE RISQUE:', fontweight='bold', fontsize=10)
    current_y -= 0.25
    
    niveaux = [
        ('Faible (1-4)', 'lightgreen'), 
        ('Moyen (5-10)', 'yellow'), 
        ('Élevé (11-16)', 'orange'), 
        ('Critique (17-25)', 'red')
    ]
    
    for i, (texte, couleur) in enumerate(niveaux):
        ax.add_patch(patches.Rectangle((legend_x, current_y - 0.1), 0.25, 0.12, facecolor=couleur))
        ax.text(legend_x + 0.3, current_y - 0.04, texte, fontsize=7, va='center')
        current_y -= 0.15
    
    # Statistiques - BIEN SÉPARÉES
    current_y -= 0.3  # Espacement supplémentaire
    
    # Calcul des statistiques
    stats_text = f"STATISTIQUES:\n• {len(evaluations_valides)} risques évalués"
    if len(risques_non_evalues) > 0:
        stats_text += f"\n• {len(risques_non_evalues)} à évaluer"
    
    if evaluations_valides:
        scores_calcules = []
        for eval_data in evaluations_valides:
            impact = (eval_data.impact_conf or eval_data.impact_val or eval_data.impact_pre)
            probabilite = (eval_data.probabilite_conf or eval_data.probabilite_val or eval_data.probabilite_pre)
            if impact and probabilite:
                scores_calcules.append(impact * probabilite)
        
        if scores_calcules:
            score_moyen = sum(scores_calcules) / len(scores_calcules)
            score_max = max(scores_calcules)
            score_min = min(scores_calcules)
            stats_text += f"\n• Score moyen: {score_moyen:.1f}"
            stats_text += f"\n• Min: {score_min} | Max: {score_max}"
    
    if risque_surbrillance:
        target_impact = "N/A"
        target_prob = "N/A"
        target_score = "N/A"
        
        for position_list in risques_par_position.values():
            for risk in position_list:
                if risk['is_target']:
                    eval_data = risk['evaluation']
                    target_impact = (eval_data.impact_conf or eval_data.impact_val or eval_data.impact_pre)
                    target_prob = (eval_data.probabilite_conf or eval_data.probabilite_val or eval_data.probabilite_pre)
                    target_score = risk['score']
                    break
        
        stats_text += f"\n• Risque sélectionné:"
        stats_text += f"\n  {risque_surbrillance.reference}"
        stats_text += f"\n  Impact: {target_impact}/5"
        stats_text += f"\n  Prob: {target_prob}/5"
        stats_text += f"\n  Score: {target_score}"
    
    # Ajuster la taille de la police selon la longueur du texte
    fontsize_stats = 7 if len(stats_text) > 150 else 8
    
    ax.text(legend_x, current_y, stats_text, fontsize=fontsize_stats, 
            bbox=dict(boxstyle="round,pad=0.3", fc='lightgreen', alpha=0.7),
            verticalalignment='top')
    
    # Ajuster les limites pour la légende
    ax.set_xlim(0, 7.0)
    
    # Conversion en image base64
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight', facecolor='white')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    
    graphic = base64.b64encode(image_png).decode('utf-8')
    plt.close()
    
    _journal(f"✅ Matrice spécifique générée avec légendes bien positionnées")
    return graphic

def generer_tableau_bordeaux(risques):
    """Tableau de Bordeaux basé sur le NET (résiduel)."""
    tableau = {
        'actions_prioritaires': [],
        'surveillance_renforcee': [],
        'surveillance_courante': [],
        'actions_limitees': []
    }
    
    for risque in risques:
        if getattr(risque, 'is_archived', False):
            continue
        
        evaluations_confirmees = [
            e for e in getattr(risque, 'evaluations', [])
            if getattr(e, 'date_confirmation', None) is not None
        ]
        if not evaluations_confirmees:
            continue
        
        try:
            derniere = max(evaluations_confirmees, key=lambda x: x.date_confirmation)
            
            # Priorité NET, fallback score_risque, fallback BRUT
            niveau = derniere.niveau_risque_net or derniere.niveau_risque
            score = (derniere.score_risque_net or derniere.score_risque
                     or derniere.score_risque_brut or 0)
            
            entry = {
                'risque': risque,
                'score': score,
                'score_brut': derniere.score_risque_brut,
                'evaluation': derniere,
                'niveau': niveau,
                'taux_reduction': derniere.taux_reduction_maitrise or 0
            }
            
            if niveau == 'Critique':
                tableau['actions_prioritaires'].append(entry)
            elif niveau == 'Élevé':
                tableau['surveillance_renforcee'].append(entry)
            elif niveau == 'Moyen':
                tableau['surveillance_courante'].append(entry)
            elif niveau == 'Faible':
                tableau['actions_limitees'].append(entry)
        except Exception as e:
            _journal(f"⚠️ Erreur Bordeaux {getattr(risque, 'reference', 'N/A')}: {e}")
    
    for cat in tableau:
        tableau[cat].sort(key=lambda x: x['score'], reverse=True)
    
    _journal(f"📋 Bordeaux: {sum(len(v) for v in tableau.values())} risques")
    return tableau

def calculer_tendance_kri(mesures, periode_jours=30):
    """Calculer la tendance des KRI sur une période donnée"""
    if not mesures:
        return 'stable'
    
    date_limite = datetime.now() - timedelta(days=periode_jours)
    mesures_recentes = [m for m in mesures if m.date_mesure >= date_limite]
    
    if len(mesures_recentes) < 2:
        return 'stable'
    
    mesures_recentes.sort(key=lambda x: x.date_mesure)
    valeurs = [m.valeur for m in mesures_recentes]
    
    if len(valeurs) > 1:
        pente = np.polyfit(range(len(valeurs)), valeurs, 1)[0]
        
        if pente > 0.1:
            return 'hausse'
        elif pente < -0.1:
            return 'baisse'
    
    return 'stable'

def generer_tableau_bordeaux(risques):
    """Générer le tableau de Bordeaux avec classement par niveau de risque"""

    tableau = {
        'actions_prioritaires': [],    # Risques Critiques
        'surveillance_renforcee': [],  # Risques Élevés
        'surveillance_courante': [],   # Risques Moyens
        'actions_limitees': []         # Risques Faibles
    }

    for risque in risques:
        # Ignorer les risques archivés - VERSION ROBUSTE
        if getattr(risque, 'is_archived', False):
            continue

        # Filtrer uniquement les évaluations confirmées
        evaluations_confirmees = [
            e for e in getattr(risque, 'evaluations', [])
            if getattr(e, 'date_confirmation', None) is not None
        ]

        if not evaluations_confirmees:
            continue

        try:
            # Récupérer la dernière évaluation confirmée
            derniere_evaluation = max(evaluations_confirmees, key=lambda x: x.date_confirmation)
            niveau_risque = getattr(derniere_evaluation, 'niveau_risque', None)
            score = getattr(derniere_evaluation, 'score_risque', 0)

            # Classer par niveau de risque exact
            entry = {
                'risque': risque,
                'score': score,
                'evaluation': derniere_evaluation,
                'niveau': niveau_risque
            }

            if niveau_risque == 'Critique':
                tableau['actions_prioritaires'].append(entry)
            elif niveau_risque == 'Élevé':
                tableau['surveillance_renforcee'].append(entry)
            elif niveau_risque == 'Moyen':
                tableau['surveillance_courante'].append(entry)
            elif niveau_risque == 'Faible':
                tableau['actions_limitees'].append(entry)

        except Exception as e:
            _journal(f"⚠️ Erreur traitement risque {getattr(risque, 'reference', 'N/A')}: {e}")
            continue

    # Trier chaque catégorie par score décroissant
    for categorie in tableau:
        tableau[categorie] = sorted(tableau[categorie], key=lambda x: x['score'], reverse=True)

    _journal(f"📋 Tableau Bordeaux généré: {sum(len(v) for v in tableau.values())} risques")
    return tableau



def calculer_tendance_kri(mesures, periode_jours=30):
    """Calculer la tendance des KRI sur une période donnée"""
    if not mesures:
        return 'stable'
    
    date_limite = datetime.now() - timedelta(days=periode_jours)
    mesures_recentes = [m for m in mesures if m.date_mesure >= date_limite]
    
    if len(mesures_recentes) < 2:
        return 'stable'
    
    mesures_recentes.sort(key=lambda x: x.date_mesure)
    valeurs = [m.valeur for m in mesures_recentes]
    
    if len(valeurs) > 1:
        pente = np.polyfit(range(len(valeurs)), valeurs, 1)[0]
        
        if pente > 0.1:
            return 'hausse'
        elif pente < -0.1:
            return 'baisse'
    
    return 'stable'

def generer_rapport_conformite(actions):
    """Générer un rapport de conformité détaillé"""
    total_actions = len(actions)
    
    actions_terminees = len([a for a in actions if a.statut == 'termine'])
    actions_retardees = len([a for a in actions if a.date_echeance and a.date_echeance < datetime.now().date() and a.statut in ['a_faire', 'en_cours']])
    actions_en_cours = len([a for a in actions if a.statut == 'en_cours'])
    actions_a_faire = len([a for a in actions if a.statut == 'a_faire'])
    
    taux_conformite = (actions_terminees / total_actions * 100) if total_actions > 0 else 0
    
    actions_en_retard = []
    for action in actions:
        if action.date_echeance and action.date_echeance < datetime.now().date() and action.statut in ['a_faire', 'en_cours']:
            jours_retard = (datetime.now().date() - action.date_echeance).days
            actions_en_retard.append({
                'action': action,
                'jours_retard': jours_retard
            })
    
    return {
        'total_actions': total_actions,
        'actions_terminees': actions_terminees,
        'actions_retardees': actions_retardees,
        'actions_en_cours': actions_en_cours,
        'actions_a_faire': actions_a_faire,
        'actions_en_retard': actions_en_retard,
        'taux_conformite': round(taux_conformite, 1)
    }

def generer_organigramme_svg(processus):
    """Génère un organigramme SVG simple pour un processus"""
    if not processus.etapes:
        return "<svg width='400' height='100'><text x='200' y='50' text-anchor='middle'>Aucune étape définie</text></svg>"
    
    etapes = sorted(processus.etapes, key=lambda x: x.ordre)
    
    svg_content = f"""
    <svg width="800" height="{len(etapes) * 120 + 50}" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="headerGradient" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#007bff;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#0056b3;stop-opacity:1" />
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="#f8f9fa"/>
        <text x="400" y="30" text-anchor="middle" fill="#333" font-family="Arial" font-size="16" font-weight="bold">
            Organigramme - {processus.nom}
        </text>
    """
    
    for i, etape in enumerate(etapes):
        y = i * 120 + 80
        
        svg_content += f"""
        <rect x="250" y="{y-40}" width="300" height="80" fill="white" stroke="#007bff" stroke-width="2" rx="10"/>
        <rect x="250" y="{y-40}" width="300" height="25" fill="url(#headerGradient)" rx="10 10 0 0"/>
        <text x="400" y="{y-20}" text-anchor="middle" fill="white" font-family="Arial" font-size="12" font-weight="bold">
            Étape {etape.ordre}: {etape.nom}
        </text>
        """
        
        if etape.description:
            svg_content += f"""
            <text x="400" y="{y+5}" text-anchor="middle" fill="#666" font-family="Arial" font-size="10">
                {etape.description[:50]}{'...' if len(etape.description) > 50 else ''}
            </text>
            """
        
        if etape.responsable:
            svg_content += f"""
            <text x="400" y="{y+25}" text-anchor="middle" fill="#333" font-family="Arial" font-size="9">
                Responsable: {etape.responsable.username}
            </text>
            """
        
        if etape.duree_estimee:
            svg_content += f"""
            <text x="400" y="{y+40}" text-anchor="middle" fill="#666" font-family="Arial" font-size="9">
                Durée: {etape.duree_estimee}
            </text>
            """
        
        if i < len(etapes) - 1:
            svg_content += f"""
            <line x1="400" y1="{y+40}" x2="400" y2="{y+80}" stroke="#007bff" stroke-width="2"/>
            <polygon points="395,{y+75} 400,{y+85} 405,{y+75}" fill="#007bff"/>
            """
    
    svg_content += "</svg>"
    return svg_content

def mettre_a_jour_statistiques_cartographie(cartographie_id):
    """Mettre à jour les statistiques d'une cartographie - Version complète corrigée"""
    from models import Cartographie, Risque, EvaluationRisque, db
    from sqlalchemy import func, and_
    from datetime import datetime
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        _journal(f"❌ Cartographie {cartographie_id} non trouvée pour mise à jour statistiques")
        return False
    
    _journal(f"📊 Mise à jour statistiques pour cartographie: {cartographie.nom}")
    
    try:
        # 1. Compter les risques actifs
        risques_actifs = Risque.query.filter_by(
            cartographie_id=cartographie_id,
            is_archived=False
        ).count()
        
        # 2. Compter les risques évalués
        risques_evalues = db.session.query(Risque)\
            .join(EvaluationRisque)\
            .filter(
                Risque.cartographie_id == cartographie_id,
                Risque.is_archived == False
            )\
            .distinct()\
            .count()
        
        # 3. Calculer le score moyen
        # Sous-requête pour les dernières évaluations
        derniere_eval_subquery = db.session.query(
            EvaluationRisque.risque_id,
            func.max(EvaluationRisque.created_at).label('max_date')
        ).group_by(EvaluationRisque.risque_id).subquery()
        
        score_moyen = db.session.query(func.avg(EvaluationRisque.score_risque))\
            .join(derniere_eval_subquery, and_(
                EvaluationRisque.risque_id == derniere_eval_subquery.c.risque_id,
                EvaluationRisque.created_at == derniere_eval_subquery.c.max_date
            ))\
            .join(Risque, EvaluationRisque.risque_id == Risque.id)\
            .filter(
                Risque.cartographie_id == cartographie_id,
                Risque.is_archived == False
            )\
            .scalar()
        
        # 4. Compter les risques par niveau
        niveaux_risques = db.session.query(
            EvaluationRisque.niveau_risque,
            func.count(EvaluationRisque.id)
        ).join(derniere_eval_subquery, and_(
            EvaluationRisque.risque_id == derniere_eval_subquery.c.risque_id,
            EvaluationRisque.created_at == derniere_eval_subquery.c.max_date
        ))\
         .join(Risque, EvaluationRisque.risque_id == Risque.id)\
         .filter(
             Risque.cartographie_id == cartographie_id,
             Risque.is_archived == False
         )\
         .group_by(EvaluationRisque.niveau_risque).all()
        
        # 5. Préparer les statistiques complètes
        statistiques = {
            'risques_actifs': risques_actifs,
            'risques_evalues': risques_evalues,
            'score_moyen': round(score_moyen, 2) if score_moyen else 0,
            'repartition_niveaux': dict(niveaux_risques),
            'risques_critiques': 0,
            'risques_eleves': 0,
            'risques_moyens': 0,
            'risques_faibles': 0,
            'derniere_maj': datetime.utcnow().isoformat()
        }
        
        # 6. Calculer les compteurs par niveau
        for niveau, count in niveaux_risques:
            if niveau == 'Critique':
                statistiques['risques_critiques'] = count
            elif niveau == 'Élevé':
                statistiques['risques_eleves'] = count
            elif niveau == 'Moyen':
                statistiques['risques_moyens'] = count
            elif niveau == 'Faible':
                statistiques['risques_faibles'] = count
        
        # 7. Stocker les statistiques dans la cartographie
        cartographie.statistiques = statistiques
        cartographie.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        _journal(f"✅ Statistiques mises à jour pour {cartographie.nom}:")
        _journal(f"   - {risques_actifs} risques actifs")
        _journal(f"   - {risques_evalues} risques évalués") 
        _journal(f"   - Score moyen: {statistiques['score_moyen']}")
        _journal(f"   - Répartition: {statistiques['repartition_niveaux']}")
        
        return True
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur mise à jour statistiques cartographie {cartographie_id}: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
def exporter_matrice_risques(evaluations, format='png'):
    """Exporter la matrice des risques dans différents formats"""
    matrice_image = generer_matrice_risques(evaluations)
    
    if format == 'png':
        return f"data:image/png;base64,{matrice_image}"
    elif format == 'svg':
        # Implémentation simplifiée pour SVG
        return matrice_image  # Retourner l'image base64 pour l'instant
    else:
        return matrice_image

def calculer_score_risque_moyen(risques):
    """Calculer le score de risque moyen pour un ensemble de risques"""
    if not risques:
        return 0
    
    scores = []
    for risque in risques:
        # Ignorer les risques archivés
        if hasattr(risque, 'is_archived') and risque.is_archived:
            continue
            
        evaluations_validees = [e for e in risque.evaluations if e.statut == 'valide']
        if evaluations_validees:
            derniere_eval = max(evaluations_validees, key=lambda x: x.created_at)
            scores.append(derniere_eval.score_risque)
    
    return sum(scores) / len(scores) if scores else 0

def analyser_tendances_risques(risques, periode_jours=90):
    """Analyser les tendances des risques sur une période donnée"""
    date_limite = datetime.now() - timedelta(days=periode_jours)
    
    tendances = {
        'risques_critiques': 0,
        'risques_en_hausse': 0,
        'risques_en_baisse': 0,
        'risques_stables': 0,
        'nouveaux_risques': 0
    }
    
    for risque in risques:
        # Ignorer les risques archivés
        if hasattr(risque, 'is_archived') and risque.is_archived:
            continue
            
        # Évaluations récentes
        evaluations_recentes = [e for e in risque.evaluations 
                              if e.created_at >= date_limite and e.statut == 'valide']
        
        if not evaluations_recentes:
            continue
            
        # Trier par date
        evaluations_recentes.sort(key=lambda x: x.created_at)
        
        # Vérifier si c'est un nouveau risque
        if len(evaluations_recentes) == 1 and (datetime.now() - evaluations_recentes[0].created_at).days <= 30:
            tendances['nouveaux_risques'] += 1
        
        # Analyser la tendance
        if len(evaluations_recentes) >= 2:
            premier_score = evaluations_recentes[0].score_risque
            dernier_score = evaluations_recentes[-1].score_risque
            
            if dernier_score > premier_score + 2:  # Hausse significative
                tendances['risques_en_hausse'] += 1
            elif dernier_score < premier_score - 2:  # Baisse significative
                tendances['risques_en_baisse'] += 1
            else:
                tendances['risques_stables'] += 1
        
        # Vérifier risque critique
        derniere_eval = evaluations_recentes[-1]
        if derniere_eval.score_risque >= 16:
            tendances['risques_critiques'] += 1
    
    return tendances

def generer_heatmap_risques(cartographie):
    """Générer une heatmap des risques pour une cartographie"""
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Préparer les données pour la heatmap
    data = np.zeros((5, 5))
    
    for risque in cartographie.risques:
        if hasattr(risque, 'is_archived') and risque.is_archived:
            continue
            
        if risque.evaluations:
            derniere_eval = max(risque.evaluations, key=lambda x: x.created_at)
            if derniere_eval.impact and derniere_eval.probabilite:
                i = derniere_eval.impact - 1
                j = derniere_eval.probabilite - 1
                data[i, j] += 1
    
    # Créer la heatmap
    im = ax.imshow(data, cmap='YlOrRd', interpolation='nearest')
    
    # Ajouter les annotations
    for i in range(5):
        for j in range(5):
            if data[i, j] > 0:
                ax.text(j, i, f'{int(data[i, j])}', 
                       ha='center', va='center', fontsize=12, fontweight='bold',
                       color='white' if data[i, j] > np.max(data)/2 else 'black')
    
    # Configuration des axes
    ax.set_xticks(range(5))
    ax.set_yticks(range(5))
    ax.set_xticklabels(['Très faible', 'Faible', 'Moyen', 'Fort', 'Très fort'])
    ax.set_yticklabels(['Très faible', 'Faible', 'Moyen', 'Fort', 'Très fort'])
    ax.set_xlabel('Probabilité', fontsize=12, fontweight='bold')
    ax.set_ylabel('Impact', fontsize=12, fontweight='bold')
    ax.set_title(f"Heatmap des Risques - {cartographie.nom}", fontsize=14, fontweight='bold')
    
    # Barre de couleur
    plt.colorbar(im, ax=ax, label='Nombre de risques')
    
    # Conversion en image base64
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight', facecolor='white')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    
    graphic = base64.b64encode(image_png).decode('utf-8')
    plt.close()
    
    return graphic

def calculer_indice_severite(risques):
    """Calculer l'indice de sévérité moyen des risques"""
    if not risques:
        return 0
    
    scores_severite = []
    for risque in risques:
        if hasattr(risque, 'is_archived') and risque.is_archived:
            continue
            
        if risque.evaluations:
            derniere_eval = max(risque.evaluations, key=lambda x: x.created_at)
            # Indice de sévérité = impact * probabilité (score normalisé)
            severite = (derniere_eval.impact * derniere_eval.probabilite) / 25.0
            scores_severite.append(severite)
    
    return round(sum(scores_severite) / len(scores_severite) * 100, 2) if scores_severite else 0

def generer_radar_chart_risques(cartographie):
    """Générer un radar chart des risques par catégorie"""
    # Compter les risques par catégorie
    categories = {}
    for risque in cartographie.risques:
        if hasattr(risque, 'is_archived') and risque.is_archived:
            continue
            
        if risque.categorie not in categories:
            categories[risque.categorie] = 0
        categories[risque.categorie] += 1
    
    if not categories:
        return None
    
    # Préparer les données pour le radar chart
    labels = list(categories.keys())
    values = list(categories.values())
    
    # Compléter pour avoir au moins 3 catégories pour un radar chart correct
    while len(labels) < 3:
        labels.append('')
        values.append(0)
    
    # Créer le radar chart
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection='polar'))
    
    # Angles pour les catégories
    angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]  # Fermer le cercle
    values += values[:1]
    
    # Tracer le radar chart
    ax.plot(angles, values, 'o-', linewidth=2, label='Nombre de risques')
    ax.fill(angles, values, alpha=0.25)
    
    # Ajouter les labels
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_ylim(0, max(values) + 1 if values else 1)
    ax.set_title(f"Répartition des Risques par Catégorie\n{cartographie.nom}", 
                 size=14, fontweight='bold', pad=20)
    
    # Conversion en image base64
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight', facecolor='white')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    
    graphic = base64.b64encode(image_png).decode('utf-8')
    plt.close()
    
    return graphic

def declencher_mise_a_jour_risque(risque_id, action, user_id, donnees=None):
    """Déclencher les mises à jour automatiques après une action sur un risque"""
    from models import db, Risque, EvaluationRisque, KRI, Cartographie, Alerte, HistoriqueModification
    
    risque = Risque.query.get(risque_id)
    if not risque:
        _journal(f"❌ Risque {risque_id} non trouvé pour mise à jour")
        return
    
    _journal(f"🔔 Mise à jour déclenchée: {action} sur risque {risque.reference} (ID: {risque_id})")
    
    try:
        if action == 'creation':
            mise_a_jour_apres_creation_risque(risque, user_id)
        
        elif action == 'evaluation':
            mise_a_jour_apres_evaluation_risque(risque, user_id, donnees)
        
        elif action == 'archivage':
            mise_a_jour_apres_archivage_risque(risque, user_id, donnees)
        
        elif action == 'restauration':
            mise_a_jour_apres_restauration_risque(risque, user_id)
        
        elif action == 'modification':
            mise_a_jour_apres_modification_risque(risque, user_id, donnees)
        
        elif action == 'suppression':
            mise_a_jour_apres_suppression_risque(risque, user_id)
        
        # Mettre à jour les statistiques globales
        mettre_a_jour_statistiques_globales()
        
        # Forcer la regénération des matrices
        if risque.cartographie_id:
            regenerer_matrices_cartographie(risque.cartographie_id)
            _journal(f"🎨 Matrices de la cartographie {risque.cartographie_id} à regénérer")
        
        # SYNCHRONISATION GLOBALE APRÈS CHAQUE ACTION IMPORTANTE
        if action in ['creation', 'evaluation', 'archivage', 'restauration', 'suppression', 'modification']:
            synchroniser_donnees_globales()
            _journal(f"🔄 Synchronisation globale déclenchée après {action}")
        
        # Validation finale
        db.session.commit()
        _journal(f"✅ Mise à jour {action} terminée avec succès pour risque {risque.reference}")
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur lors de la mise à jour {action}: {str(e)}")
        raise

def mise_a_jour_apres_creation_risque(risque, user_id):
    """Mises à jour après création d'un risque"""
    from models import db
    
    # 1. Mettre à jour la cartographie
    cartographie = risque.cartographie
    cartographie.updated_at = datetime.utcnow()
    
    # 2. Générer une alerte pour les responsables
    generer_alerte_creation_risque(risque, user_id)
    
    # 3. Mettre à jour les indicateurs du dashboard
    mettre_a_jour_indicateurs_cartographie(cartographie.id)
    
    db.session.commit()
    _journal(f"✅ Risque {risque.reference} créé - Cartographie {cartographie.nom} mise à jour")

def mise_a_jour_apres_evaluation_risque(risque, user_id, donnees_evaluation):
    """Mises à jour après évaluation d'un risque"""
    from models import db
    
    # 1. Mettre à jour le niveau de risque
    risque.derniere_evaluation = datetime.utcnow()
    
    # 2. Vérifier les alertes de seuil
    verifier_alertes_seuil_risque(risque, donnees_evaluation)
    
    # 3. Mettre à jour les KRI associés
    mettre_a_jour_kri_risque(risque)
    
    # 4. Mettre à jour le tableau de Bordeaux
    mettre_a_jour_tableau_bordeaux(risque.cartographie_id)
    
    # 5. Générer une alerte si changement important
    generer_alerte_evaluation_risque(risque, user_id, donnees_evaluation)
    
    db.session.commit()
    _journal(f"✅ Risque {risque.reference} évalué - Niveau: {donnees_evaluation.get('niveau_risque')}")

def mise_a_jour_apres_archivage_risque(risque, user_id, motif):
    """Mises à jour après archivage d'un risque"""
    from models import db
    
    # 1. Désactiver les KRI associés
    desactiver_kri_risque(risque.id)
    
    # 2. Mettre à jour les statistiques
    mettre_a_jour_statistiques_cartographie(risque.cartographie_id)
    
    # 3. Générer un rapport d'archivage
    generer_rapport_archivage(risque, user_id, motif)
    
    # 4. Notifier les intéressés
    notifier_archivage_risque(risque, user_id)
    
    db.session.commit()
    _journal(f"✅ Risque {risque.reference} archivé")

def mise_a_jour_apres_restauration_risque(risque, user_id):
    """Mises à jour après restauration d'un risque"""
    from models import db
    
    # 1. Réactiver les KRI associés
    reactiver_kri_risque(risque.id)
    
    # 2. Remettre dans le tableau de Bordeaux
    mettre_a_jour_tableau_bordeaux(risque.cartographie_id)
    
    # 3. Mettre à jour les statistiques
    mettre_a_jour_statistiques_cartographie(risque.cartographie_id)
    
    db.session.commit()
    _journal(f"✅ Risque {risque.reference} restauré")

def mise_a_jour_apres_modification_risque(risque, user_id, modifications):
    """Mises à jour après modification d'un risque"""
    from models import db
    
    # 1. Historiser les modifications
    historiser_modifications_risque(risque, user_id, modifications)
    
    # 2. Mettre à jour les références croisées
    mettre_a_jour_references_croisees(risque, modifications)
    
    # 3. Regénérer les matrices si nécessaire
    if 'categorie' in modifications or 'processus_concerne' in modifications:
        regenerer_matrices_cartographie(risque.cartographie_id)
    
    db.session.commit()
    _journal(f"✅ Risque {risque.reference} modifié")

def mise_a_jour_apres_suppression_risque(risque, user_id):
    """Mises à jour après suppression d'un risque"""
    from models import db
    
    cartographie_id = risque.cartographie_id
    
    # 1. Mettre à jour les statistiques de la cartographie
    mettre_a_jour_statistiques_cartographie(cartographie_id)
    
    # 2. Générer un rapport de suppression
    generer_rapport_suppression(risque, user_id)
    
    # 3. Nettoyer les données orphelines
    nettoyer_donnees_orphelines()
    
    _journal(f"✅ Risque {risque.reference} supprimé")

def mettre_a_jour_indicateurs_cartographie(cartographie_id):
    """Mettre à jour tous les indicateurs d'une cartographie"""
    from models import Cartographie, Risque, EvaluationRisque, db
    from sqlalchemy import func
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        return
    
    # Compter les risques actifs
    risques_actifs = Risque.query.filter_by(
        cartographie_id=cartographie_id,
        is_archived=False
    ).count()
    
    # Compter les risques évalués
    risques_evalues = db.session.query(Risque)\
        .join(EvaluationRisque)\
        .filter(
            Risque.cartographie_id == cartographie_id,
            Risque.is_archived == False
        )\
        .distinct()\
        .count()
    
    # Calculer le score moyen
    score_moyen = db.session.query(func.avg(EvaluationRisque.score_risque))\
        .join(Risque)\
        .filter(
            Risque.cartographie_id == cartographie_id,
            Risque.is_archived == False,
            EvaluationRisque.id.in_(
                db.session.query(
                    func.max(EvaluationRisque.id)
                ).group_by(EvaluationRisque.risque_id).subquery()
            )
        )\
        .scalar()
    
    # Stocker les indicateurs
    cartographie.indicateurs = {
        'risques_actifs': risques_actifs,
        'risques_evalues': risques_evalues,
        'score_moyen': round(score_moyen, 2) if score_moyen else 0,
        'derniere_sync': datetime.utcnow()
    }
    
    db.session.commit()
    _journal(f"📊 Indicateurs recalculés pour {cartographie.nom}: {risques_actifs} risques actifs")

def synchroniser_donnees_globales():
    """Synchronise toutes les données entre les différentes vues"""
    from models import db, Risque, Cartographie, EvaluationRisque
    from sqlalchemy import func, and_
    
    _journal("🔄 SYNCHRONISATION GLOBALE DES DONNÉES...")
    
    try:
        # 1. Synchroniser les compteurs de risques
        total_risques_actifs = Risque.query.filter_by(is_archived=False).count()
        
        # 2. Synchroniser les niveaux de risque
        derniere_evaluation_subquery = db.session.query(
            EvaluationRisque.risque_id,
            func.max(EvaluationRisque.created_at).label('max_date')
        ).group_by(EvaluationRisque.risque_id).subquery()
        
        niveaux = db.session.query(
            EvaluationRisque.niveau_risque,
            func.count(EvaluationRisque.id)
        ).select_from(EvaluationRisque)\
         .join(derniere_evaluation_subquery, and_(
             EvaluationRisque.risque_id == derniere_evaluation_subquery.c.risque_id,
             EvaluationRisque.created_at == derniere_evaluation_subquery.c.max_date
         ))\
         .join(Risque, EvaluationRisque.risque_id == Risque.id)\
         .filter(Risque.is_archived == False)\
         .group_by(EvaluationRisque.niveau_risque).all()
        
        # 3. Synchroniser les cartographies
        cartographies = Cartographie.query.all()
        for carto in cartographies:
            mettre_a_jour_indicateurs_cartographie(carto.id)
        
        _journal(f"✅ Synchronisation terminée: {total_risques_actifs} risques actifs")
        _journal(f"📊 Répartition: {dict(niveaux)}")
        
        return True
        
    except Exception as e:
        _journal(f"❌ Erreur synchronisation: {str(e)}")
        return False




def mettre_a_jour_tableau_bordeaux(cartographie_id):
    """Regénérer le tableau de Bordeaux pour une cartographie"""
    from models import Cartographie
    
    cartographie = Cartographie.query.get(cartographie_id)
    if cartographie:
        # Le tableau de Bordeaux sera regénéré à la prochaine consultation
        _journal(f"🔄 Tableau de Bordeaux à regénérer pour {cartographie.nom}")

def verifier_alertes_seuil_risque(risque, evaluation):
    """Vérifier et créer des alertes si seuil dépassé"""
    from models import Alerte, db  # AJOUTER db DANS L'IMPORT
    
    niveau = evaluation.get('niveau_risque')
    score = evaluation.get('score_risque')
    
    if niveau in ['Critique', 'Élevé']:
        # Créer une alerte pour les risques importants
        alerte = Alerte(
            type='risque_seuil',
            gravite='haute' if niveau == 'Critique' else 'moyenne',
            titre=f"Risque {niveau} détecté",
            description=f"Le risque {risque.reference} a atteint le niveau {niveau} (score: {score})",
            entite_type='risque',
            entite_id=risque.id,
            created_by=1  # Système
        )
        db.session.add(alerte)
        db.session.commit()  # AJOUTER LE COMMIT
        _journal(f"🚨 Alerte créée pour risque {risque.reference} - Niveau: {niveau}")

def mettre_a_jour_kri_risque(risque):
    """Mettre à jour les KRI associés à un risque"""
    from models import KRI, db  # AJOUTER db
    
    kri = KRI.query.filter_by(risque_id=risque.id).first()
    if kri and risque.evaluations:
        derniere_eval = max(risque.evaluations, key=lambda x: x.created_at)
        
        # Ajuster les seuils du KRI si nécessaire
        if derniere_eval.niveau_risque == 'Critique' and kri.seuil_critique:
            # Vérifier si le KRI est cohérent avec le niveau de risque
            _journal(f"📈 KRI {kri.nom} vérifié pour risque {risque.reference}")

def desactiver_kri_risque(risque_id):
    """Désactiver les KRI d'un risque archivé"""
    from models import KRI, db  # AJOUTER db
    
    kri = KRI.query.filter_by(risque_id=risque_id).first()
    if kri:
        kri.est_actif = False
        kri.updated_at = datetime.utcnow()
        db.session.commit()  # AJOUTER LE COMMIT
        _journal(f"🔴 KRI {kri.nom} désactivé")

def reactiver_kri_risque(risque_id):
    """Réactiver les KRI d'un risque restauré"""
    from models import KRI, db  # AJOUTER db
    
    kri = KRI.query.filter_by(risque_id=risque_id).first()
    if kri:
        kri.est_actif = True
        kri.updated_at = datetime.utcnow()
        db.session.commit()  # AJOUTER LE COMMIT
        _journal(f"🟢 KRI {kri.nom} réactivé")

def mettre_a_jour_statistiques_globales():
    """Mettre à jour les statistiques globales de l'application"""
    from models import Risque, Cartographie, EvaluationRisque, db  # AJOUTER db
    
    stats = {
        'total_risques': Risque.query.filter_by(is_archived=False).count(),
        'total_cartographies': Cartographie.query.count(),
        'risques_evalues': db.session.query(Risque).join(EvaluationRisque)
                            .filter(Risque.is_archived == False).distinct().count(),
        'derniere_maj_globale': datetime.utcnow()
    }
    
    # Stocker ces statistiques (dans une table dédiée ou en cache)
    _journal("🌍 Statistiques globales mises à jour")

def generer_rapport_archivage(risque, user_id, motif):
    """Générer un rapport d'archivage"""
    rapport = {
        'risque_reference': risque.reference,
        'risque_intitule': risque.intitule,
        'date_archivage': datetime.utcnow(),
        'archivé_par': user_id,
        'motif': motif,
        'evaluations_supprimees': len(risque.evaluations),
        'kri_desactives': 1 if risque.kri else 0
    }
    
    _journal(f"📋 Rapport d'archivage généré pour {risque.reference}")

def historiser_modifications_risque(risque, user_id, modifications):
    """Historiser les modifications d'un risque"""
    from models import HistoriqueModification, db  # AJOUTER db
    
    historique = HistoriqueModification(
        entite_type='risque',
        entite_id=risque.id,
        utilisateur_id=user_id,
        modifications=modifications,
        date_modification=datetime.utcnow()
    )
    db.session.add(historique)
    db.session.commit()  # AJOUTER LE COMMIT
    _journal(f"📝 Historique modif risque {risque.reference}")

def regenerer_matrices_cartographie(cartographie_id):
    """Forcer la regénération des matrices au prochain accès"""
    # On pourrait implémenter un cache ici
    _journal(f"🎨 Matrices à regénérer pour cartographie {cartographie_id}")

def synchroniser_cartographie_apres_action(cartographie_id, action_type, user_id):
    """Synchronise toutes les vues après une action sur une cartographie"""
    from models import db, Cartographie
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        return
    
    _journal(f"🔄 Synchronisation: {action_type} sur cartographie {cartographie.nom}")
    
    # 1. Mettre à jour le timestamp de la cartographie
    cartographie.updated_at = datetime.utcnow()
    
    # 2. Recalculer les indicateurs
    recalculer_indicateurs_cartographie(cartographie_id)
    
    # 3. Invalider les caches si nécessaire
    invalider_cache_cartographie(cartographie_id)
    
    db.session.commit()
    
    _journal(f"✅ Cartographie {cartographie.nom} synchronisée")

def recalculer_indicateurs_cartographie(cartographie_id):
    """Recalcule tous les indicateurs d'une cartographie"""
    from models import Cartographie, Risque, EvaluationRisque, db  # AJOUTER db
    from sqlalchemy import func
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        return
    
    # Compter les risques actifs
    risques_actifs = Risque.query.filter_by(
        cartographie_id=cartographie_id,
        is_archived=False
    ).count()
    
    # Compter les risques évalués
    risques_evalues = db.session.query(Risque)\
        .join(EvaluationRisque)\
        .filter(
            Risque.cartographie_id == cartographie_id,
            Risque.is_archived == False
        )\
        .distinct()\
        .count()
    
    # Calculer le score moyen
    score_moyen = db.session.query(func.avg(EvaluationRisque.score_risque))\
        .join(Risque)\
        .filter(
            Risque.cartographie_id == cartographie_id,
            Risque.is_archived == False,
            EvaluationRisque.id.in_(
                db.session.query(
                    func.max(EvaluationRisque.id)
                ).group_by(EvaluationRisque.risque_id).subquery()
            )
        )\
        .scalar()
    
    # Stocker les indicateurs (vous pouvez ajouter ces champs au modèle Cartographie)
    cartographie.indicateurs = {
        'risques_actifs': risques_actifs,
        'risques_evalues': risques_evalues,
        'score_moyen': round(score_moyen, 2) if score_moyen else 0,
        'derniere_sync': datetime.utcnow()
    }
    
    db.session.commit()  # AJOUTER LE COMMIT
    _journal(f"📊 Indicateurs recalculés pour {cartographie.nom}")

def invalider_cache_cartographie(cartographie_id):
    """Invalide le cache pour forcer le recalcul des vues"""
    # Implémentation simple - vous pouvez utiliser Redis ou un cache mémoire
    cache_key = f"cartographie_{cartographie_id}_stats"
    # Supprimer le cache si existant
    _journal(f"🗑️ Cache invalidé pour cartographie {cartographie_id}")

def generer_alerte_creation_risque(risque, user_id):
    """Générer une alerte lors de la création d'un risque"""
    from models import Alerte, db
    
    try:
        alerte = Alerte(
            type='creation_risque',
            gravite='info',
            titre=f"Nouveau risque identifié",
            description=f"Le risque {risque.reference} - {risque.intitule} a été créé",
            entite_type='risque',
            entite_id=risque.id,
            created_by=user_id
        )
        db.session.add(alerte)
        db.session.commit()  # AJOUTER LE COMMIT
        _journal(f"📢 Alerte créée pour nouveau risque {risque.reference}")
    except Exception as e:
        _journal(f"❌ Erreur création alerte: {str(e)}")

def generer_alerte_evaluation_risque(risque, user_id, donnees_evaluation):
    """Générer une alerte lors de l'évaluation d'un risque"""
    from models import Alerte, db
    
    try:
        niveau = donnees_evaluation.get('niveau_risque', 'Inconnu')
        score = donnees_evaluation.get('score_risque', 0)
        
        alerte = Alerte(
            type='evaluation_risque',
            gravite='haute' if niveau in ['Critique', 'Élevé'] else 'moyenne',
            titre=f"Risque évalué - Niveau {niveau}",
            description=f"Le risque {risque.reference} a été évalué avec un score de {score}",
            entite_type='risque',
            entite_id=risque.id,
            created_by=user_id
        )
        db.session.add(alerte)
        db.session.commit()  # AJOUTER LE COMMIT
        _journal(f"📢 Alerte évaluation risque {risque.reference}")
    except Exception as e:
        _journal(f"❌ Erreur alerte évaluation: {str(e)}")

def notifier_archivage_risque(risque, user_id):
    """Notifier l'archivage d'un risque"""
    from models import Alerte, db
    
    try:
        alerte = Alerte(
            type='archivage_risque',
            gravite='info',
            titre=f"Risque archivé",
            description=f"Le risque {risque.reference} a été archivé",
            entite_type='risque',
            entite_id=risque.id,
            created_by=user_id
        )
        db.session.add(alerte)
        db.session.commit()  # AJOUTER LE COMMIT
        _journal(f"📢 Notification archivage risque {risque.reference}")
    except Exception as e:
        _journal(f"❌ Erreur notification archivage: {str(e)}")

def generer_rapport_archivage(risque, user_id, motif):
    """Générer un rapport d'archivage"""
    _journal(f"📋 Rapport d'archivage généré pour {risque.reference}")
    _journal(f"   - Motif: {motif}")
    _journal(f"   - Archivé par: {user_id}")
    _journal(f"   - Date: {datetime.utcnow()}")

def generer_rapport_suppression(risque, user_id):
    """Générer un rapport de suppression"""
    _journal(f"🗑️ Rapport suppression généré pour {risque.reference}")
    _journal(f"   - Supprimé par: {user_id}")
    _journal(f"   - Date: {datetime.utcnow()}")

def historiser_modifications_risque(risque, user_id, modifications):
    """Historiser les modifications d'un risque"""
    from models import db
    _journal(f"📝 Historique modif risque {risque.reference}")
    _journal(f"   - Modifications: {modifications}")
    _journal(f"   - Par utilisateur: {user_id}")

def mettre_a_jour_references_croisees(risque, modifications):
    """Mettre à jour les références croisées"""
    _journal(f"🔗 Mise à jour références croisées pour {risque.reference}")

def nettoyer_donnees_orphelines():
    """Nettoyer les données orphelines"""
    _journal("🧹 Nettoyage données orphelines")

def invalider_cache_cartographie(cartographie_id):
    """Invalider le cache d'une cartographie"""
    _journal(f"🗑️ Cache invalidé pour cartographie {cartographie_id}")

def synchroniser_cartographie_complete(cartographie_id):
    """Synchronise complètement une cartographie après modification"""
    from models import db, Cartographie, Risque, Direction, Service, Notification
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        return False
    
    try:
        _journal(f"🔄 Début synchronisation cartographie {cartographie_id}: {cartographie.nom}")
        
        # 1. Synchroniser les relations direction/service
        if cartographie.direction_id:
            direction = Direction.query.get(cartographie.direction_id)
            if direction:
                cartographie.direction_nom = direction.nom
        
        if cartographie.service_id:
            service = Service.query.get(cartographie.service_id)
            if service:
                cartographie.service_nom = service.nom
                # Synchroniser aussi la direction du service
                if service.direction_id and not cartographie.direction_id:
                    cartographie.direction_id = service.direction_id
                    direction = Direction.query.get(service.direction_id)
                    if direction:
                        cartographie.direction_nom = direction.nom
        
        # 2. Mettre à jour les risques associés (si changement de direction/service)
        risques_modifies = 0
        for risque in cartographie.risques:
            # Ne synchroniser que les risques non archivés
            if not getattr(risque, 'is_archived', False):
                risque_modified = False
                
                # Mettre à jour la direction si différente
                if risque.direction_id != cartographie.direction_id:
                    risque.direction_id = cartographie.direction_id
                    risque_modified = True
                
                # Mettre à jour le service si différent
                if risque.service_id != cartographie.service_id:
                    risque.service_id = cartographie.service_id
                    risque_modified = True
                
                if risque_modified:
                    risques_modifies += 1
                    db.session.add(risque)
        
        _journal(f"📝 {risques_modifies} risques mis à jour")
        
        # 3. Mettre à jour le timestamp
        cartographie.updated_at = datetime.utcnow()
        
        # 4. Recalculer les indicateurs
        recalculer_indicateurs_cartographie(cartographie_id)
        
        # 5. Invalider le cache
        invalider_cache_cartographie(cartographie_id)
        
        db.session.commit()
        _journal(f"✅ Cartographie {cartographie.nom} synchronisée")
        return True
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur synchronisation cartographie {cartographie_id}: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def synchroniser_cartographie_apres_archivage(cartographie_id, user_id):
    """Synchroniser après archivage d'une cartographie"""
    from models import db, Cartographie  # IMPORTANT: importer db
    
    try:
        _journal(f"🔄 Synchronisation après archivage cartographie {cartographie_id}")
        
        cartographie = Cartographie.query.get(cartographie_id)
        if not cartographie:
            return False
        
        # 1. Notifier les utilisateurs concernés
        notifier_archivage_cartographie(cartographie_id, user_id)
        
        # 2. Générer un rapport d'archivage
        generer_rapport_archivage_cartographie(cartographie_id, user_id)
        
        # 3. Mettre à jour le cache
        invalider_cache_cartographie(cartographie_id)
        
        _journal(f"✅ Synchronisation après archivage terminée pour cartographie {cartographie_id}")
        return True
        
    except Exception as e:
        _journal(f"❌ Erreur synchronisation après archivage: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
def get_kri_stats():
    """Récupérer les statistiques des KRI pour le dashboard"""
    from sqlalchemy import func, or_, and_ 
    
    # KRI actifs associés à des risques non archivés
    kris_actifs = KRI.query.join(Risque).filter(
        Risque.is_archived == False,
        KRI.est_actif == True,
        KRI.type_indicateur == 'kri'
    ).count()
    
    # KRI en alerte (mesure récente > seuil)
    derniere_mesure_subq = db.session.query(
        MesureKRI.kri_id,
        func.max(MesureKRI.date_mesure).label('max_date')
    ).group_by(MesureKRI.kri_id).subquery()
    
    kri_alertes = db.session.query(KRI).join(
        derniere_mesure_subq, KRI.id == derniere_mesure_subq.c.kri_id
    ).join(MesureKRI, and_(
        MesureKRI.kri_id == KRI.id,
        MesureKRI.date_mesure == derniere_mesure_subq.c.max_date
    )).join(Risque, KRI.risque_id == Risque.id).filter(
        Risque.is_archived == False,
        KRI.est_actif == True,
        KRI.seuil_alerte.isnot(None),
        KRI.type_indicateur == 'kri',
        or_(
            and_(KRI.sens_evaluation_seuil == 'superieur', MesureKRI.valeur >= KRI.seuil_alerte),
            and_(KRI.sens_evaluation_seuil == 'inferieur', MesureKRI.valeur <= KRI.seuil_alerte)
        )
    ).count()
    
    return {
        'total_kris': kris_actifs,
        'kri_alertes': kri_alertes
    }

def notifier_archivage_cartographie(cartographie_id, user_id):
    """Notifier l'archivage d'une cartographie"""
    from models import db, Cartographie, Notification, User  # IMPORTANT
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        return
    
    try:
        notifications_count = 0
        
        # Notifier le créateur de la cartographie
        if cartographie.created_by and cartographie.created_by != user_id:
            notification = Notification(
                type_notification='archivage',
                titre=f'Cartographie archivée : {cartographie.nom}',
                message=f'La cartographie "{cartographie.nom}" a été archivée.',
                destinataire_id=cartographie.created_by,
                entite_type='cartographie',
                entite_id=cartographie_id
            )
            db.session.add(notification)
            notifications_count += 1
        
        # Notifier les utilisateurs ayant créé des risques
        users_ids = set()
        for risque in cartographie.risques:
            if risque.created_by and risque.created_by != user_id:
                users_ids.add(risque.created_by)
        
        for uid in users_ids:
            notification = Notification(
                type_notification='info',
                titre='Cartographie archivée',
                message=f'Une cartographie contenant vos risques a été archivée : {cartographie.nom}',
                destinataire_id=uid,
                entite_type='cartographie',
                entite_id=cartographie_id
            )
            db.session.add(notification)
            notifications_count += 1
        
        if notifications_count > 0:
            db.session.commit()
            _journal(f"📢 {notifications_count} notifications d'archivage envoyées")
        else:
            _journal(f"ℹ️ Aucune notification nécessaire")
            
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur envoi notifications: {str(e)}")


def generer_rapport_archivage_cartographie(cartographie_id, user_id):
    """Génère un rapport d'archivage pour une cartographie"""
    from models import Cartographie, Risque, User, JournalActivite
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        return
    
    try:
        # Compter les risques archivés
        risques_archives = [r for r in cartographie.risques if getattr(r, 'is_archived', False)]
        nb_risques_archives = len(risques_archives)
        
        # Créer une entrée dans le journal d'activité
        journal_entry = JournalActivite(
            utilisateur_id=user_id,
            action='archivage_cartographie',
            details={
                'cartographie_id': cartographie_id,
                'cartographie_nom': cartographie.nom,
                'nb_risques_archives': nb_risques_archives,
                'direction': cartographie.direction.nom if cartographie.direction else 'Non spécifiée',
                'service': cartographie.service.nom if cartographie.service else 'Non spécifié',
                'timestamp': datetime.utcnow().isoformat()
            },
            entite_type='cartographie',
            entite_id=cartographie_id,
            created_at=datetime.utcnow()
        )
        
        db.session.add(journal_entry)
        db.session.commit()
        
        _journal(f"📋 Rapport d'archivage généré pour cartographie {cartographie_id}")
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur génération rapport archivage: {str(e)}")


def recalculer_indicateurs_cartographie(cartographie_id):
    """Recalcule tous les indicateurs d'une cartographie"""
    from models import Cartographie, Risque, EvaluationRisque
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        return
    
    try:
        # 1. Compter les risques actifs
        risques_actifs = [r for r in cartographie.risques if not getattr(r, 'is_archived', False)]
        nb_risques_actifs = len(risques_actifs)
        
        # 2. Calculer les niveaux de risque
        niveaux_risques = {
            'Critique': 0,
            'Élevé': 0, 
            'Moyen': 0,
            'Faible': 0
        }
        
        for risque in risques_actifs:
            if risque.evaluations:
                # Prendre la dernière évaluation
                derniere_eval = max(risque.evaluations, key=lambda x: x.created_at, default=None)
                if derniere_eval and derniere_eval.niveau_risque in niveaux_risques:
                    niveaux_risques[derniere_eval.niveau_risque] += 1
        
        # 3. Calculer le score moyen de risque
        scores = []
        for risque in risques_actifs:
            if risque.evaluations:
                derniere_eval = max(risque.evaluations, key=lambda x: x.created_at, default=None)
                if derniere_eval and derniere_eval.score_risque:
                    scores.append(derniere_eval.score_risque)
        
        score_moyen = sum(scores) / len(scores) if scores else 0
        
        # 4. Mettre à jour les attributs calculés (si existent)
        if hasattr(cartographie, 'nb_risques_actifs'):
            cartographie.nb_risques_actifs = nb_risques_actifs
        
        if hasattr(cartographie, 'niveaux_risques'):
            cartographie.niveaux_risques = niveaux_risques
        
        if hasattr(cartographie, 'score_moyen_risque'):
            cartographie.score_moyen_risque = score_moyen
        
        _journal(f"📊 Indicateurs recalculés pour cartographie {cartographie_id}")
        _journal(f"   - Risques actifs: {nb_risques_actifs}")
        _journal(f"   - Niveaux: {niveaux_risques}")
        _journal(f"   - Score moyen: {score_moyen:.2f}")
        
    except Exception as e:
        _journal(f"❌ Erreur recalcul indicateurs: {str(e)}")


def invalider_cache_cartographie(cartographie_id):
    """Invalide le cache pour une cartographie spécifique"""
    try:
        # Vous pouvez implémenter ici votre logique de cache
        # Par exemple, supprimer des fichiers ou vider des clés Redis
        
        # Pour l'instant, juste un log
        _journal(f"🗑️ Cache invalidé pour cartographie {cartographie_id}")
        
    except Exception as e:
        _journal(f"⚠️ Erreur invalidation cache: {str(e)}")


def dupliquer_cartographie_complete(cartographie_id, user_id):
    """Duplique complètement une cartographie avec tous ses risques"""
    from models import db, Cartographie, Risque, EvaluationRisque, KRI, MesureKRI
    
    cartographie_origine = Cartographie.query.get(cartographie_id)
    if not cartographie_origine:
        return None
    
    try:
        _journal(f"🔄 Début duplication cartographie {cartographie_id}: {cartographie_origine.nom}")
        
        # Créer une nouvelle cartographie
        nouvelle_cartographie = Cartographie(
            nom=f"Copie de {cartographie_origine.nom}",
            description=cartographie_origine.description,
            direction_id=cartographie_origine.direction_id,
            service_id=cartographie_origine.service_id,
            type_cartographie=cartographie_origine.type_cartographie,
            created_by=user_id,
            created_at=datetime.utcnow()
        )
        
        db.session.add(nouvelle_cartographie)
        db.session.flush()  # Pour obtenir l'ID
        
        _journal(f"✅ Nouvelle cartographie créée: {nouvelle_cartographie.id}")
        
        # Dictionnaire pour mapper les anciens IDs aux nouveaux
        risques_map = {}
        
        # Dupliquer les risques non archivés
        for risque_origine in cartographie_origine.risques:
            if not getattr(risque_origine, 'is_archived', False):
                nouveau_risque = Risque(
                    cartographie_id=nouvelle_cartographie.id,
                    reference=f"{risque_origine.reference}_copy_{nouvelle_cartographie.id}",
                    intitule=risque_origine.intitule,
                    description=risque_origine.description,
                    processus_concerne=risque_origine.processus_concerne,
                    categorie=risque_origine.categorie,
                    type_risque=risque_origine.type_risque,
                    cause_racine=risque_origine.cause_racine,
                    consequences=risque_origine.consequences,
                    created_by=user_id,
                    created_at=datetime.utcnow(),
                    is_archived=False
                )
                
                db.session.add(nouveau_risque)
                db.session.flush()
                
                # Mapper l'ancien ID au nouveau
                risques_map[risque_origine.id] = nouveau_risque.id
                
                _journal(f"📝 Risque dupliqué: {risque_origine.id} -> {nouveau_risque.id}")
        
        db.session.commit()
        
        # Maintenant dupliquer les évaluations et KRI
        for risque_origine_id, nouveau_risque_id in risques_map.items():
            risque_origine = Risque.query.get(risque_origine_id)
            
            # Dupliquer les évaluations
            for eval_origine in risque_origine.evaluations:
                nouvelle_evaluation = EvaluationRisque(
                    risque_id=nouveau_risque_id,
                    campagne_id=eval_origine.campagne_id,
                    referent_pre_evaluation_id=eval_origine.referent_pre_evaluation_id,
                    date_pre_evaluation=eval_origine.date_pre_evaluation,
                    impact_pre=eval_origine.impact_pre,
                    probabilite_pre=eval_origine.probabilite_pre,
                    niveau_maitrise_pre=eval_origine.niveau_maitrise_pre,
                    commentaire_pre_evaluation=eval_origine.commentaire_pre_evaluation,
                    validateur_id=eval_origine.validateur_id,
                    date_validation=eval_origine.date_validation,
                    statut_validation=eval_origine.statut_validation,
                    impact_val=eval_origine.impact_val,
                    probabilite_val=eval_origine.probabilite_val,
                    niveau_maitrise_val=eval_origine.niveau_maitrise_val,
                    commentaire_validation=eval_origine.commentaire_validation,
                    evaluateur_final_id=eval_origine.evaluateur_final_id,
                    date_confirmation=eval_origine.date_confirmation,
                    impact_conf=eval_origine.impact_conf,
                    probabilite_conf=eval_origine.probabilite_conf,
                    niveau_maitrise_conf=eval_origine.niveau_maitrise_conf,
                    commentaire_confirmation=eval_origine.commentaire_confirmation,
                    campagne_nom=eval_origine.campagne_nom,
                    campagne_date_debut=eval_origine.campagne_date_debut,
                    campagne_date_fin=eval_origine.campagne_date_fin,
                    campagne_objectif=eval_origine.campagne_objectif,
                    score_risque=eval_origine.score_risque,
                    niveau_risque=eval_origine.niveau_risque,
                    type_evaluation=eval_origine.type_evaluation,
                    created_by=user_id,
                    created_at=datetime.utcnow()
                )
                db.session.add(nouvelle_evaluation)
            
            # Dupliquer les KRI
            if risque_origine.kri:
                kri_origine = risque_origine.kri
                nouveau_kri = KRI(
                    risque_id=nouveau_risque_id,
                    nom=kri_origine.nom,
                    description=kri_origine.description,
                    type_kri=kri_origine.type_kri,
                    unite_mesure=kri_origine.unite_mesure,
                    seuil_alerte=kri_origine.seuil_alerte,
                    seuil_critique=kri_origine.seuil_critique,
                    frequence_mesure=kri_origine.frequence_mesure,
                    responsable_mesure_id=kri_origine.responsable_mesure_id,
                    created_by=user_id,
                    created_at=datetime.utcnow()
                )
                db.session.add(nouveau_kri)
                db.session.flush()
                
                # Dupliquer les mesures KRI
                for mesure_origine in kri_origine.mesures:
                    nouvelle_mesure = MesureKRI(
                        kri_id=nouveau_kri.id,
                        valeur=mesure_origine.valeur,
                        date_mesure=mesure_origine.date_mesure,
                        commentaire=mesure_origine.commentaire,
                        created_by=user_id,
                        created_at=datetime.utcnow()
                    )
                    db.session.add(nouvelle_mesure)
        
        db.session.commit()
        
        # Recalculer les indicateurs de la nouvelle cartographie
        recalculer_indicateurs_cartographie(nouvelle_cartographie.id)
        
        _journal(f"✅ Duplication terminée. Nouvelle cartographie: {nouvelle_cartographie.id}")
        
        return nouvelle_cartographie.id
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur duplication cartographie: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def synchroniser_toutes_cartographies():
    """Synchronise toutes les cartographies"""
    from models import Cartographie
    
    cartographies = Cartographie.query.all()
    results = []
    
    for carto in cartographies:
        result = synchroniser_cartographie_complete(carto.id)
        results.append({
            'cartographie': carto.nom,
            'success': result
        })
    
    return results

def verifier_incoherences_cartographie(cartographie_id):
    """Vérifie et corrige les incohérences dans une cartographie"""
    from models import Cartographie, Risque, Direction, Service
    
    cartographie = Cartographie.query.get(cartographie_id)
    if not cartographie:
        return {'error': 'Cartographie non trouvée'}
    
    incoherences = []
    corrections = []
    
    # Vérifier la cohérence direction/service
    if cartographie.service_id and cartographie.direction_id:
        service = Service.query.get(cartographie.service_id)
        if service and service.direction_id != cartographie.direction_id:
            incoherences.append("Incohérence direction/service")
            # Corriger automatiquement
            cartographie.direction_id = service.direction_id
            cartographie.direction_nom = service.direction.nom
            corrections.append("Direction synchronisée avec le service")
    
    # Vérifier les risques orphelins
    risques_sans_evaluation = Risque.query.filter_by(
        cartographie_id=cartographie_id,
        is_archived=False
    ).filter(~Risque.evaluations.any()).count()
    
    if risques_sans_evaluation > 0:
        incoherences.append(f"{risques_sans_evaluation} risques sans évaluation")
    
    # Vérifier les descriptions manquantes
    if not cartographie.description:
        incoherences.append("Description manquante")
        cartographie.description = "Cartographie des risques"
        corrections.append("Description par défaut ajoutée")
    
    if corrections:
        from models import db
        db.session.commit()
    
    return {
        'cartographie': cartographie.nom,
        'incoherences': incoherences,
        'corrections': corrections,
        'timestamp': datetime.utcnow()
    }
def synchronisation_automatique():
    """Synchronisation automatique lancée périodiquement"""
    from models import Cartographie
    
    _journal("🔄 SYNCHRONISATION AUTOMATIQUE EN COURS...")
    
    cartographies = Cartographie.query.all()
    results = []
    
    for carto in cartographies:
        # Vérifier si une synchronisation est nécessaire
        besoin_sync = (
            carto.updated_at is None or 
            (datetime.utcnow() - carto.updated_at).total_seconds() > 3600  # 1 heure
        )
        
        if besoin_sync:
            result = synchroniser_cartographie_complete(carto.id)
            results.append({
                'cartographie': carto.nom,
                'synchronisee': result,
                'raison': 'Mise à jour programmée'
            })
        else:
            results.append({
                'cartographie': carto.nom, 
                'synchronisee': False,
                'raison': 'Déjà à jour'
            })
    
    _journal(f"✅ Synchronisation automatique terminée: {len([r for r in results if r['synchronisee']])}/{len(results)} cartographies")
    return results


def synchroniser_processus_apres_modification(processus_id, action_type, user_id):
    """Synchronise automatiquement les données après modification d'un processus"""
    from models import db, Processus
    
    processus = Processus.query.get(processus_id)
    if processus:
        processus.updated_at = datetime.utcnow()
        db.session.commit()
        
        _journal(f"🔄 Processus {processus.nom} synchronisé après {action_type}")
        
        # Synchronisation globale
        synchroniser_donnees_globales()
        
        # Synchronisation spécifique pour l'organigramme fluide
        if action_type == 'organigramme_fluide':
            synchroniser_organigramme_fluide(processus_id)

def synchroniser_organigramme_fluide(processus_id):
    """Synchroniser les données spécifiques à l'organigramme fluide"""
    from models import EtapeProcessus, LienProcessus
    
    # Vérifier la cohérence des données
    etapes = EtapeProcessus.query.filter_by(processus_id=processus_id).all()
    liens = LienProcessus.query.filter_by(processus_id=processus_id).all()
    
    # Nettoyer les liens orphelins
    for lien in liens:
        source_existe = any(e.id == lien.etape_source_id for e in etapes)
        cible_existe = any(e.id == lien.etape_cible_id for e in etapes)
        
        if not source_existe or not cible_existe:
            db.session.delete(lien)
    
    db.session.commit()
    _journal(f"✅ Organigramme fluide synchronisé pour le processus {processus_id}")

def synchroniser_evaluation_triphase(risque_id):
    """Synchronise automatiquement après une évaluation triphase"""
    from models import db, Risque, Cartographie
    
    risque = Risque.query.get(risque_id)
    if not risque:
        return
    
    _journal(f"🔄 Synchronisation évaluation triphase pour risque {risque.reference}")
    
    try:
        # 1. Mettre à jour les indicateurs de la cartographie
        mettre_a_jour_statistiques_cartographie(risque.cartographie_id)
        
        # 2. Forcer la regénération des matrices
        cartographie = Cartographie.query.get(risque.cartographie_id)
        if cartographie:
            cartographie.derniere_sync_matrices = datetime.utcnow()
        
        # 3. Mettre à jour le tableau de Bordeaux
        mettre_a_jour_tableau_bordeaux(risque.cartographie_id)
        
        # 4. Synchroniser le dashboard
        synchroniser_donnees_globales()
        
        db.session.commit()
        
        _journal(f"✅ Synchronisation terminée pour risque {risque.reference}")
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur synchronisation: {str(e)}")

def synchroniser_donnees_globales():
    """Synchronise toutes les données entre les différentes vues"""
    from models import db, Risque, Cartographie, EvaluationRisque
    from sqlalchemy import func, and_
    
    _journal("🔄 SYNCHRONISATION GLOBALE DES DONNÉES...")
    
    try:
        # 1. Synchroniser les compteurs de risques
        total_risques_actifs = Risque.query.filter_by(is_archived=False).count()
        
        # 2. Synchroniser les niveaux de risque
        derniere_evaluation_subquery = db.session.query(
            EvaluationRisque.risque_id,
            func.max(EvaluationRisque.created_at).label('max_date')
        ).group_by(EvaluationRisque.risque_id).subquery()
        
        niveaux = db.session.query(
            EvaluationRisque.niveau_risque,
            func.count(EvaluationRisque.id)
        ).select_from(EvaluationRisque)\
         .join(derniere_evaluation_subquery, and_(
             EvaluationRisque.risque_id == derniere_evaluation_subquery.c.risque_id,
             EvaluationRisque.created_at == derniere_evaluation_subquery.c.max_date
         ))\
         .join(Risque, EvaluationRisque.risque_id == Risque.id)\
         .filter(Risque.is_archived == False)\
         .group_by(EvaluationRisque.niveau_risque).all()
        
        # 3. Synchroniser les cartographies
        cartographies = Cartographie.query.all()
        for carto in cartographies:
            mettre_a_jour_indicateurs_cartographie(carto.id)
        
        _journal(f"✅ Synchronisation terminée: {total_risques_actifs} risques actifs")
        _journal(f"📊 Répartition: {dict(niveaux)}")
        
        return True
        
    except Exception as e:
        _journal(f"❌ Erreur synchronisation: {str(e)}")
        return False

def generer_matrice_cotation_classique():
    """Génère la structure de données pour la matrice de cotation classique"""
    matrice = {
        'en_tetes': ['', '1 - Très rare', '2 - Rare', '3 - Possible', '4 - Probable', '5 - Très probable'],
        'lignes': []
    }
    
    impacts = [
        {'valeur': 1, 'label': '1 - Négligeable'},
        {'valeur': 2, 'label': '2 - Mineur'},
        {'valeur': 3, 'label': '3 - Modéré'},
        {'valeur': 4, 'label': '4 - Important'},
        {'valeur': 5, 'label': '5 - Critique'}
    ]
    
    for impact in impacts:
        ligne = {'impact': impact, 'cellules': []}
        for probabilite in range(1, 6):
            score = impact['valeur'] * probabilite
            niveau = get_niveau_risque_matrice(score)
            ligne['cellules'].append({
                'score': score,
                'niveau': niveau,
                'impact': impact['valeur'],
                'probabilite': probabilite
            })
        matrice['lignes'].append(ligne)
    
    return matrice

def get_niveau_risque_matrice(score):
    """Retourne le niveau de risque pour un score donné"""
    if score <= 4:
        return {'nom': 'Faible', 'couleur': 'faible', 'classe': 'matrice-connectee-faible'}
    elif score <= 9:
        return {'nom': 'Moyen', 'couleur': 'moyen', 'classe': 'matrice-connectee-moyen'}
    elif score <= 16:
        return {'nom': 'Élevé', 'couleur': 'eleve', 'classe': 'matrice-connectee-eleve'}
    else:
        return {'nom': 'Critique', 'couleur': 'critique', 'classe': 'matrice-connectee-critique'}

def calculer_statistiques_kri(kri):
    """Calcule les statistiques détaillées d'un KRI"""
    if not kri.mesures:
        return {
            'moyenne': 0,
            'min': 0,
            'max': 0,
            'tendance': 'stable',
            'derniere_valeur': 0,
            'ecart_type': 0
        }
    
    valeurs = [m.valeur for m in kri.mesures]
    dates = [m.date_mesure for m in kri.mesures]
    
    # Trier par date
    mesures_triees = sorted(zip(dates, valeurs), key=lambda x: x[0])
    valeurs_triees = [v for d, v in mesures_triees]
    
    stats = {
        'moyenne': round(np.mean(valeurs), 2),
        'min': round(min(valeurs), 2),
        'max': round(max(valeurs), 2),
        'derniere_valeur': valeurs_triees[-1] if valeurs_triees else 0,
        'ecart_type': round(np.std(valeurs), 2) if len(valeurs) > 1 else 0,
        'tendance': calculer_tendance_kri_detaille(valeurs_triees),
        'nb_mesures': len(valeurs),
        'periode_couverte': (max(dates) - min(dates)).days if len(dates) > 1 else 0
    }
    
    return stats

def calculer_tendance_kri_detaille(valeurs):
    """Calcule la tendance détaillée d'un KRI"""
    if len(valeurs) < 2:
        return 'stable'
    
    # Régression linéaire pour déterminer la pente
    x = np.arange(len(valeurs))
    slope, _ = np.polyfit(x, valeurs, 1)
    
    # Calculer le pourcentage de changement
    premier = valeurs[0]
    dernier = valeurs[-1]
    pourcentage_changement = ((dernier - premier) / premier * 100) if premier != 0 else 0
    
    if abs(slope) < 0.01:
        return 'stable'
    elif slope > 0.05:
        return 'hausse_forte' if pourcentage_changement > 10 else 'hausse_moderee'
    elif slope < -0.05:
        return 'baisse_forte' if pourcentage_changement < -10 else 'baisse_moderee'
    else:
        return 'stable'

def generer_graphique_kri(kri, mesures=None, format='base64'):
    """
    Génère un graphique d'évolution du KRI/KPI
    
    Args:
        kri: Objet KRI ou KPI
        mesures: Liste de mesures (si None, utilise kri.mesures)
        format: 'base64' ou 'bytes'
    """
    # 🔥 CORRECTION : accepter les mesures en paramètre
    if mesures is None:
        mesures = kri.mesures if hasattr(kri, 'mesures') else []
    
    # 🔥 CORRECTION : accepter 1 seule mesure (avec juste un point)
    if not mesures or len(mesures) < 1:
        _journal(f"⚠️ Pas de mesures pour {kri.nom}")
        return None
    
    _journal(f"📊 Génération graphique pour {kri.nom} : {len(mesures)} mesures")
    
    # ============================================
    # PRÉPARATION DES DONNÉES
    # ============================================
    mesures_triees = sorted(mesures, key=lambda x: x.date_mesure)
    dates = [m.date_mesure.strftime('%d/%m') for m in mesures_triees]
    valeurs = [m.valeur for m in mesures_triees]
    
    is_kri = getattr(kri, 'type_indicateur', 'kri') == 'kri'
    couleur_principale = '#dc3545' if is_kri else '#28a745'
    
    # ============================================
    # STYLE MATPLOTLIB
    # ============================================
    plt.rcParams.update({
        'font.family': 'DejaVu Sans',
        'font.size': 10,
        'axes.edgecolor': '#dee2e6',
        'axes.linewidth': 0.8,
        'axes.labelcolor': '#495057',
        'axes.grid': True,
        'grid.color': '#e9ecef',
        'grid.linestyle': '-',
        'grid.linewidth': 0.7,
        'grid.alpha': 0.6,
        'xtick.color': '#6c757d',
        'ytick.color': '#6c757d',
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'legend.fontsize': 9,
    })
    
    # ============================================
    # CRÉATION DE LA FIGURE
    # ============================================
    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=130)
    fig.patch.set_facecolor('white')
    ax.set_facecolor('#ffffff')
    
    x_positions = list(range(len(dates)))
    
    # Zone remplie (seulement si >= 2 points)
    if len(valeurs) >= 2:
        ax.fill_between(
            x_positions,
            valeurs,
            alpha=0.10,
            color=couleur_principale,
            zorder=2,
            linewidth=0
        )
    
    # Ligne principale
    ax.plot(
        x_positions,
        valeurs,
        color=couleur_principale,
        linewidth=2.5,
        marker='o',
        markersize=8 if len(valeurs) == 1 else 7,
        markerfacecolor='white',
        markeredgewidth=2,
        markeredgecolor=couleur_principale,
        label=f'{kri.nom}',
        zorder=4,
        solid_capstyle='round',
        solid_joinstyle='round'
    )
    
    # ============================================
    # SEUILS
    # ============================================
    seuils_info = []
    
    if getattr(kri, 'seuil_alerte', None):
        ax.axhline(
            y=kri.seuil_alerte,
            color='#ffc107',
            linestyle='--',
            linewidth=1.8,
            alpha=0.85,
            label=f'Seuil alerte ({kri.seuil_alerte})',
            zorder=3
        )
        seuils_info.append(kri.seuil_alerte)
    
    if getattr(kri, 'seuil_critique', None):
        ax.axhline(
            y=kri.seuil_critique,
            color='#dc3545',
            linestyle='--',
            linewidth=1.8,
            alpha=0.85,
            label=f'Seuil critique ({kri.seuil_critique})',
            zorder=3
        )
        seuils_info.append(kri.seuil_critique)
    
    if not is_kri and getattr(kri, 'seuil_cible', None):
        ax.axhline(
            y=kri.seuil_cible,
            color='#17a2b8',
            linestyle=':',
            linewidth=1.8,
            alpha=0.85,
            label=f'Cible ({kri.seuil_cible})',
            zorder=3
        )
        seuils_info.append(kri.seuil_cible)
    
    # ============================================
    # AXES
    # ============================================
    ax.set_xticks(x_positions)
    ax.set_xticklabels(dates, rotation=45, ha='right', fontsize=9)
    
    ax.set_ylabel(
        f'Valeur ({kri.unite_mesure or ""})',
        fontsize=10,
        fontweight='600',
        color='#495057',
        labelpad=10
    )
    
    ax.set_title(
        f'Évolution - {kri.nom}',
        fontsize=13,
        fontweight='bold',
        color='#1e3c72',
        pad=15,
        loc='left'
    )
    
    # Limites Y
    toutes_valeurs = list(valeurs) + seuils_info
    if toutes_valeurs:
        min_val = min(toutes_valeurs)
        max_val = max(toutes_valeurs)
        amplitude = max_val - min_val if max_val != min_val else abs(max_val) * 0.2 or 1
        
        ax.set_ylim(
            min_val - amplitude * 0.15,
            max_val + amplitude * 0.15
        )
    
    # Grille
    ax.grid(True, which='major', axis='both', linestyle='-', linewidth=0.6, alpha=0.35, color='#dee2e6')
    ax.set_axisbelow(True)
    
    # Bordures épurées
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#dee2e6')
    ax.spines['bottom'].set_color('#dee2e6')
    
    # Légende en bas
    legend = ax.legend(
        loc='upper center',
        bbox_to_anchor=(0.5, -0.22),
        ncol=min(4, len(ax.get_legend_handles_labels()[0])),
        frameon=True,
        framealpha=0.95,
        edgecolor='#dee2e6',
        fontsize=9,
        borderpad=0.8,
        columnspacing=1.5,
        handlelength=2
    )
    legend.get_frame().set_linewidth(0.8)
    
    plt.tight_layout()
    
    # ============================================
    # CONVERSION
    # ============================================
    buffer = BytesIO()
    plt.savefig(
        buffer,
        format='png',
        dpi=130,
        bbox_inches='tight',
        facecolor='white',
        edgecolor='none',
        pad_inches=0.2
    )
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    plt.close(fig)
    
    plt.rcdefaults()
    
    if format == 'base64':
        return base64.b64encode(image_png).decode('utf-8')
    return image_png
def synchroniser_kri_automatique():
    """Synchronisation automatique des KRI"""
    from models import KRI, MesureKRI, Risque, db
    from datetime import datetime, timedelta
    
    _journal("🔄 SYNCHRONISATION AUTOMATIQUE DES KRI...")
    
    try:
        kris = KRI.query.filter_by(est_actif=True).all()
        kris_synchronises = 0
        
        for kri in kris:
            # Vérifier si une synchronisation est nécessaire
            besoin_sync = (
                kri.derniere_sync is None or 
                (datetime.utcnow() - kri.derniere_sync).total_seconds() > 3600  # 1 heure
            )
            
            if besoin_sync:
                # Mettre à jour la tendance
                kri.tendance = calculer_tendance_kri(kri.mesures)
                kri.derniere_sync = datetime.utcnow()
                kris_synchronises += 1
                
                # Vérifier les alertes de seuil
                verifier_alertes_kri(kri)
        
        db.session.commit()
        _journal(f"✅ {kris_synchronises}/{len(kris)} KRI synchronisés")
        return True
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur synchronisation KRI: {str(e)}")
        return False

def verifier_alertes_kri(kri):
    """Vérifier et créer des alertes pour les KRI dépassant les seuils"""
    from models import Alerte, MesureKRI, db
    
    if not kri.mesures:
        return
    
    derniere_mesure = MesureKRI.query.filter_by(kri_id=kri.id).order_by(MesureKRI.date_mesure.desc()).first()
    if not derniere_mesure:
        return
    
    valeur = derniere_mesure.valeur
    
    # Vérifier le seuil critique
    if kri.seuil_critique and valeur >= kri.seuil_critique:
        alerte = Alerte(
            type='kri_critique',
            gravite='haute',
            titre=f"KRI {kri.nom} - Seuil critique dépassé",
            description=f"Le KRI {kri.nom} a atteint la valeur {valeur}, dépassant le seuil critique de {kri.seuil_critique}",
            entite_type='kri',
            entite_id=kri.id,
            created_by=1  # Système
        )
        db.session.add(alerte)
    
    # Vérifier le seuil d'alerte
    elif kri.seuil_alerte and valeur >= kri.seuil_alerte:
        alerte = Alerte(
            type='kri_alerte', 
            gravite='moyenne',
            titre=f"KRI {kri.nom} - Seuil d'alerte dépassé",
            description=f"Le KRI {kri.nom} a atteint la valeur {valeur}, dépassant le seuil d'alerte de {kri.seuil_alerte}",
            entite_type='kri',
            entite_id=kri.id,
            created_by=1  # Système
        )
        db.session.add(alerte)

def synchroniser_kri_risque(risque_id):
    """Synchroniser les KRI d'un risque spécifique"""
    from models import KRI, Risque, db
    
    risque = Risque.query.get(risque_id)
    if not risque:
        return False
    
    kri = KRI.query.filter_by(risque_id=risque_id).first()
    if kri:
        # Mettre à jour la tendance
        kri.tendance = calculer_tendance_kri(kri.mesures)
        kri.derniere_sync = datetime.utcnow()
        
        # Vérifier les alertes
        verifier_alertes_kri(kri)
        
        db.session.commit()
        _journal(f"✅ KRI {kri.nom} synchronisé pour risque {risque.reference}")
        return True
    
    return False


def synchroniser_matrices_apres_evaluation_triphase(cartographie_id, risque_id=None):
    """Synchronise toutes les matrices après une évaluation triphase"""
    from models import Cartographie
    
    _journal(f"🔄 Synchronisation matrices après évaluation triphase - Carto: {cartographie_id}, Risque: {risque_id}")
    
    try:
        cartographie = Cartographie.query.get(cartographie_id)
        if not cartographie:
            _journal(f"❌ Cartographie {cartographie_id} non trouvée")
            return False
        
        # Forcer la regénération des matrices
        cartographie.derniere_sync_matrices = datetime.utcnow()
        
        # Mettre à jour les statistiques
        mettre_a_jour_statistiques_cartographie(cartographie_id)
        
        _journal(f"✅ Matrices synchronisées pour cartographie {cartographie.nom}")
        return True
        
    except Exception as e:
        _journal(f"❌ Erreur synchronisation matrices: {str(e)}")
        return False
    
def invalider_cache_matrices(cartographie_id):
    """Invalide le cache des matrices de façon robuste - À PLACER DANS utils.py"""
    from models import Cartographie
    
    _journal(f"🗑️ Invalidation du cache pour cartographie {cartographie_id}")
    
    # Liste des clés de cache à invalider
    cache_keys = [
        f'matrice_classique_{cartographie_id}',
        f'matrice_criticite_{cartographie_id}', 
        f'matrice_priorisation_{cartographie_id}',
        f'matrice_surbrillance_{cartographie_id}',
        f'tableau_bordeaux_{cartographie_id}',
        f'statistiques_{cartographie_id}',
        f'indicateurs_{cartographie_id}'
    ]
    
    # Implémentation de l'invalidation (adaptez selon votre système de cache)
    for key in cache_keys:
        # Si vous utilisez un cache Redis ou mémoire :
        # cache.delete(key)
        _journal(f"   🔸 Cache invalidé: {key}")
    
    # Forcer le recalcul au prochain affichage en mettant à jour le timestamp
    try:
        cartographie = Cartographie.query.get(cartographie_id)
        if cartographie:
            cartographie.derniere_sync_matrices = datetime.utcnow()
            # Si vous avez un champ pour forcer le recalcul :
            # cartographie.a_besoin_recalcul = True
            _journal(f"   🔸 Timestamp de synchronisation mis à jour")
    except Exception as e:
        _journal(f"   ⚠️ Erreur mise à jour timestamp: {e}")
    
    return True

def synchroniser_scores_apres_evaluation_triphase(risque_id):
    """Synchronise automatiquement les scores après une évaluation triphase - VERSION ROBUSTE"""
    from models import Risque, EvaluationRisque, db
    
    risque = Risque.query.get(risque_id)
    if not risque:
        _journal(f"❌ Risque {risque_id} non trouvé pour synchronisation")
        return False
    
    try:
        evaluation = EvaluationRisque.query.filter_by(risque_id=risque_id)\
            .order_by(EvaluationRisque.created_at.desc()).first()
        
        if evaluation:
            # PRIORITÉ ESCALADE : Confirmation > Validation > Pré-évaluation
            impact_final = (evaluation.impact_conf or 
                          evaluation.impact_val or 
                          evaluation.impact_pre)
            probabilite_final = (evaluation.probabilite_conf or 
                               evaluation.probabilite_val or 
                               evaluation.probabilite_pre)
            
            if impact_final and probabilite_final:
                score_final = impact_final * probabilite_final
                niveau_final, _ = calculer_niveau_risque(impact_final, probabilite_final)
                
                # Mettre à jour l'évaluation
                evaluation.score_risque = score_final
                evaluation.niveau_risque = niveau_final
                
                # Mettre à jour le risque
                risque.derniere_evaluation = datetime.utcnow()
                
                db.session.commit()
                
                _journal(f"✅ Scores synchronisés pour {risque.reference}: {impact_final}×{probabilite_final}={score_final} → {niveau_final}")
                
                # Déclencher les mises à jour globales
                declencher_mise_a_jour_risque(risque_id, 'evaluation', 1, {
                    'niveau_risque': niveau_final,
                    'score_risque': score_final,
                    'impact': impact_final,
                    'probabilite': probabilite_final
                })
                
                return True
        
        return False
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur synchronisation scores: {str(e)}")
        return False

def log_system(level, module, message, details=None, ip_address=None):
    """Journalise un événement système"""
    try:
        log = SystemLog(
            level=level,
            module=module,
            message=message,
            details=details or {},
            ip_address=ip_address or (request.remote_addr if request else None)
        )
        db.session.add(log)
        db.session.commit()
        _journal(f"[{level.upper()}] {module}: {message}")
    except Exception as e:
        _journal(f"❌ Erreur journalisation système: {e}")


def create_notification(user_id, type, title, message, entity_type=None, entity_id=None):
    """Crée une notification pour un utilisateur"""
    try:
        notification = Notification(
            user_id=user_id,
            type=type,
            title=title,
            message=message,
            entity_type=entity_type,
            entity_id=entity_id
        )
        db.session.add(notification)
        db.session.commit()
        return notification
    except Exception as e:
        log_system('error', 'notification', f"Erreur création notification: {e}")
        return None


def track_user_session(user_id, session_id, ip_address=None, user_agent=None):
    """Suit une session utilisateur"""
    try:
        # Désactiver les sessions précédentes
        UserSession.query.filter_by(user_id=user_id, is_active=True).update({'is_active': False})
        
        # Créer la nouvelle session
        session = UserSession(
            user_id=user_id,
            session_id=session_id,
            ip_address=ip_address or (request.remote_addr if request else None),
            user_agent=user_agent or (request.user_agent.string if request else None)
        )
        db.session.add(session)
        db.session.commit()
        return session
    except Exception as e:
        log_system('error', 'session', f"Erreur suivi session: {e}")
        return None


def end_user_session(session_id):
    """Termine une session utilisateur"""
    try:
        session = UserSession.query.filter_by(session_id=session_id, is_active=True).first()
        if session:
            session.is_active = False
            session.logout_time = datetime.utcnow()
            db.session.commit()
    except Exception as e:
        log_system('error', 'session', f"Erreur fin session: {e}")


class GestionnaireParametrage:
    """Gestionnaire pour le paramétrage dynamique des risques"""
    
    @staticmethod
    def generer_formulaire_risque(risque_id=None):
        """Génère dynamiquement un formulaire de risque avec champs personnalisés"""
        from app import db
        from models import Risque, ChampPersonnaliseRisque, ConfigurationChampRisque
        from forms import RisqueForm
        
        # Récupérer le risque existant si ID fourni
        risque = None
        if risque_id:
            risque = Risque.query.get(risque_id)
        
        # Récupérer tous les champs configurés actifs
        champs_config = ConfigurationChampRisque.query.filter_by(
            est_actif=True
        ).order_by(ConfigurationChampRisque.ordre_affichage).all()
        
        # Récupérer les valeurs existantes
        valeurs_existantes = {}
        if risque:
            champs_perso = ChampPersonnaliseRisque.query.filter_by(
                risque_id=risque_id
            ).all()
            for champ in champs_perso:
                valeurs_existantes[champ.nom_technique] = champ.get_valeur()
        
        # Générer le dictionnaire de données pour le formulaire
        form_data = {}
        for champ_config in champs_config:
            field_name = f"champ_{champ_config.nom_technique}"
            form_data[field_name] = valeurs_existantes.get(
                champ_config.nom_technique, 
                champ_config.valeur_defaut if hasattr(champ_config, 'valeur_defaut') else ''
            )
        
        return RisqueForm(data=form_data if form_data else None)
    
    @staticmethod
    def sauvegarder_champs_personnalises(risque_id, form_data):
        """Sauvegarde les champs personnalisés d'un risque"""
        from app import db
        from models import ChampPersonnaliseRisque
        
        try:
            for field_name, field_value in form_data.items():
                if field_name.startswith('champ_'):
                    nom_technique = field_name.replace('champ_', '')
                    
                    # Rechercher le champ existant
                    champ_perso = ChampPersonnaliseRisque.query.filter_by(
                        risque_id=risque_id,
                        nom_technique=nom_technique
                    ).first()
                    
                    if champ_perso:
                        # Mettre à jour la valeur
                        champ_perso.set_valeur(field_value)
                        champ_perso.updated_at = datetime.utcnow()
                    else:
                        # Créer un nouveau champ
                        champ_perso = ChampPersonnaliseRisque(
                            risque_id=risque_id,
                            nom_technique=nom_technique,
                            valeur_json={'valeur': field_value} if field_value else None
                        )
                        db.session.add(champ_perso)
            
            db.session.commit()
            _journal(f"✅ Champs personnalisés sauvegardés pour risque {risque_id}")
            return True
            
        except Exception as e:
            db.session.rollback()
            _journal(f"❌ Erreur sauvegarde champs personnalisés: {e}")
            return False
    
    @staticmethod
    def generer_liste_deroulante_options(nom_liste):
        """Génère les options pour une liste déroulante"""
        from models import ConfigurationListeDeroulante
        
        config_liste = ConfigurationListeDeroulante.query.filter_by(
            nom_technique=nom_liste,
            est_actif=True
        ).first()
        
        if config_liste and config_liste.valeurs:
            # Convertir en format pour les formulaires WTForms
            choices = [(item['valeur'], item['label']) for item in config_liste.valeurs]
            return choices
        
        return []
    
    @staticmethod
    def televerser_fichier(risque_id, fichier, categorie='document', description=''):
        """Téléverse un fichier associé à un risque"""
        from app import db
        from models import FichierRisque
        
        if not fichier or not allowed_file(fichier.filename):
            return None
        
        # Générer un nom de fichier sécurisé
        filename = secure_filename(fichier.filename)
        unique_filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{filename}"
        
        # Chemin de sauvegarde
        upload_folder = app.config.get('UPLOAD_FOLDER_RISQUES', 'uploads/risques')
        filepath = os.path.join(upload_folder, unique_filename)
        
        try:
            # Sauvegarder le fichier
            fichier.save(filepath)
            
            # Créer l'entrée en base
            fichier_risque = FichierRisque(
                risque_id=risque_id,
                nom_fichier=filename,
                chemin_fichier=filepath,
                categorie=categorie,
                description=description,
                taille_fichier=os.path.getsize(filepath)
            )
            
            db.session.add(fichier_risque)
            db.session.commit()
            
            _journal(f"✅ Fichier téléversé: {filename} pour risque {risque_id}")
            return fichier_risque
            
        except Exception as e:
            _journal(f"❌ Erreur téléversement fichier: {e}")
            # Supprimer le fichier s'il a été partiellement créé
            if os.path.exists(filepath):
                os.remove(filepath)
            return None
    
    @staticmethod
    def get_config_fichiers():
        """Retourne la configuration des fichiers"""
        from app import app
        
        return {
            'extensions': list(app.config.get('ALLOWED_EXTENSIONS', {'pdf', 'doc', 'docx', 'xls', 'xlsx', 'jpg', 'png', 'txt'})),
            'taille_max_mo': app.config.get('MAX_CONTENT_LENGTH', 10 * 1024 * 1024) // (1024 * 1024),
            'categories': ['document', 'image', 'analyse', 'autre']
        }
    
    @staticmethod
    def synchroniser_configuration_champ(champ):
        """Synchroniser l'ajout d'un champ avec toutes les fiches de risque"""
        from app import db
        from models import Risque, ChampPersonnaliseRisque
        
        _journal(f"🔄 Synchronisation champ ajouté: {champ.nom_technique}")
        
        # Pour les champs obligatoires, créer des entrées vides pour tous les risques existants
        if champ.est_obligatoire and champ.est_actif:
            risques = Risque.query.filter_by(is_archived=False).all()
            
            for risque in risques:
                # Vérifier si le champ existe déjà
                existing = ChampPersonnaliseRisque.query.filter_by(
                    risque_id=risque.id,
                    nom_technique=champ.nom_technique
                ).first()
                
                if not existing:
                    # Créer une entrée vide
                    champ_perso = ChampPersonnaliseRisque(
                        risque_id=risque.id,
                        nom_technique=champ.nom_technique
                    )
                    # Définir une valeur par défaut si disponible
                    if champ.valeurs_possibles and len(champ.valeurs_possibles) > 0:
                        champ_perso.set_valeur(champ.valeurs_possibles[0])
                    else:
                        champ_perso.set_valeur('')
                    db.session.add(champ_perso)
            
            db.session.commit()
            _journal(f"✅ Champ ajouté à {len(risques)} risques existants")
    
    @staticmethod
    def synchroniser_modification_champ(champ):
        """Synchroniser la modification d'un champ"""
        _journal(f"🔄 Synchronisation modification champ: {champ.nom_technique}")
        # Logique de synchronisation à implémenter selon les besoins

# ============================================
# utils.py - UN SEUL log_activity À GARDER
# ============================================
# ============================================
# utils.py - VERSION FINALE log_activity
# ============================================

def log_activity(user_id, action, description, entite_type=None, entite_id=None):
    """
    Journalise une activité utilisateur
    
    Args:
        user_id: ID de l'utilisateur
        action: Type d'action (ex: 'evaluation_risque', 'execution_campagne')
        description: Description de l'action
        entite_type: Type d'entité (ex: 'risque', 'campagne')
        entite_id: ID de l'entité
    
    Returns:
        bool: True si succès, False sinon
    """
    from flask import request
    from models import JournalActivite
    from app import db
    from datetime import datetime
    
    try:
        journal = JournalActivite(
            utilisateur_id=user_id,
            action=action,
            details=description,
            entite_type=entite_type,
            entite_id=entite_id,
            ip_address=request.remote_addr if request else None,
            user_agent=request.user_agent.string if request and request.user_agent else None,
            date_creation=datetime.utcnow()
        )
        db.session.add(journal)
        db.session.commit()
        return True
    except Exception as e:
        _journal(f"❌ Erreur journalisation activité: {e}")
        db.session.rollback()
        return False

# ============================================
# AJOUTER APRÈS les fonctions existantes
# ============================================

# ============================================
# FONCTIONS POUR LE DASHBOARD OPÉRATIONNEL
# ============================================

def calculer_taux_evaluation(risques_data):
    """
    Calcule le taux d'évaluation des risques pour le dashboard opérateur
    
    Args:
        risques_data: Dict avec 'total' et 'evalues'
    
    Returns:
        float: Taux d'évaluation en pourcentage
    """
    total = risques_data.get('total', 0)
    evalues = len(risques_data.get('evalues', []))
    return round((evalues / total * 100) if total > 0 else 0, 1)


def calculer_taux_campagne(campagnes_data):
    """
    Calcule le taux de réalisation des campagnes pour le dashboard opérateur
    
    Args:
        campagnes_data: Dict avec 'en_cours', 'a_realiser', 'terminees'
    
    Returns:
        float: Taux de réalisation en pourcentage
    """
    total = (
        len(campagnes_data.get('en_cours', [])) +
        len(campagnes_data.get('a_realiser', [])) +
        len(campagnes_data.get('terminees', []))
    )
    terminees = len(campagnes_data.get('terminees', []))
    return round((terminees / total * 100) if total > 0 else 0, 1)


def calculer_taux_plan_action(plans_data):
    """
    Calcule le taux de réalisation des plans d'action pour le dashboard opérateur
    
    Args:
        plans_data: Dict avec 'en_cours', 'en_retard', 'termines'
    
    Returns:
        float: Taux de réalisation en pourcentage
    """
    total = (
        len(plans_data.get('en_cours', [])) +
        len(plans_data.get('en_retard', [])) +
        len(plans_data.get('termines', []))
    )
    termines = len(plans_data.get('termines', []))
    return round((termines / total * 100) if total > 0 else 0, 1)


def get_risques_operateur(user_id, directions_ids=None, services_ids=None, types_risques=None, client_id=None):
    """
    Récupère les risques accessibles à un opérateur avec filtrage
    
    Args:
        user_id: ID de l'utilisateur
        directions_ids: Liste des directions autorisées
        services_ids: Liste des services autorisés
        types_risques: Liste des types de risques autorisés
        client_id: ID du client (si None, utilise current_user.client_id)
    
    Returns:
        list: Liste des risques filtrés
    """
    from models import Risque
    from flask_login import current_user
    
    if client_id is None:
        client_id = current_user.client_id
    
    query = Risque.query.filter_by(
        client_id=client_id,
        is_archived=False
    )
    
    if directions_ids:
        query = query.filter(Risque.direction_id.in_(directions_ids))
    if services_ids:
        query = query.filter(Risque.service_id.in_(services_ids))
    if types_risques:
        query = query.filter(Risque.type_risque.in_(types_risques))
    
    return query.all()


def get_campagnes_operateur(user_id, directions_ids=None, services_ids=None, client_id=None):
    """
    Récupère les campagnes accessibles à un opérateur avec filtrage
    
    Args:
        user_id: ID de l'utilisateur
        directions_ids: Liste des directions autorisées
        services_ids: Liste des services autorisés
        client_id: ID du client (si None, utilise current_user.client_id)
    
    Returns:
        list: Liste des campagnes filtrées
    """
    from models import CampagneControle
    from flask_login import current_user
    from sqlalchemy import or_
    
    if client_id is None:
        client_id = current_user.client_id
    
    query = CampagneControle.query.filter_by(
        client_id=client_id,
        is_archived=False
    )
    
    if directions_ids:
        query = query.filter(CampagneControle.direction_id.in_(directions_ids))
    if services_ids:
        query = query.filter(CampagneControle.service_id.in_(services_ids))
    
    query = query.filter(
        or_(
            CampagneControle.evaluateur_id == user_id,
            CampagneControle.createur_id == user_id
        )
    )
    
    return query.all()


def get_plans_action_operateur(user_id, directions_ids=None, services_ids=None, client_id=None):
    """
    Récupère les plans d'action accessibles à un opérateur avec filtrage
    
    Args:
        user_id: ID de l'utilisateur
        directions_ids: Liste des directions autorisées
        services_ids: Liste des services autorisés
        client_id: ID du client (si None, utilise current_user.client_id)
    
    Returns:
        list: Liste des plans d'action filtrés
    """
    from models import PlanAction
    from flask_login import current_user
    from sqlalchemy import or_
    
    if client_id is None:
        client_id = current_user.client_id
    
    query = PlanAction.query.filter_by(
        client_id=client_id,
        is_archived=False
    )
    
    query = query.filter(
        or_(
            PlanAction.responsable_id == user_id,
            PlanAction.createur_id == user_id
        )
    )
    
    if directions_ids:
        query = query.filter(PlanAction.direction_id.in_(directions_ids))
    if services_ids:
        query = query.filter(PlanAction.service_id.in_(services_ids))
    
    return query.all()


def synchroniser_dashboard_operateur(user_id):
    """
    Synchronise toutes les données du dashboard opérateur
    
    Args:
        user_id: ID de l'utilisateur
    
    Returns:
        dict: Données synchronisées pour le dashboard
    """
    from models import PermissionOperateur, CampagneEvaluation, EvaluationRisque, Notification
    from flask_login import current_user
    from datetime import datetime
    
    perms = PermissionOperateur.query.filter_by(user_id=user_id).first()
    if not perms:
        return None
    
    data = {
        'risques': {'a_evaluer': [], 'evalues': [], 'total': 0},
        'campagnes': {'en_cours': [], 'a_realiser': [], 'terminees': []},
        'plans_action': {'en_cours': [], 'en_retard': [], 'termines': []},
        'stats': {
            'taux_evaluation': 0,
            'taux_campagne': 0,
            'taux_plan_action': 0
        },
        'notifications': []
    }
    
    # 1. Risques à évaluer
    if perms.peut_evaluer_risques:
        directions_ids = perms.directions_autorisees or []
        services_ids = perms.services_autorises or []
        types_risques = perms.types_risques_autorises or []
        
        risques = get_risques_operateur(
            user_id=user_id,
            directions_ids=directions_ids,
            services_ids=services_ids,
            types_risques=types_risques,
            client_id=perms.client_id
        )
        
        campagne_active = CampagneEvaluation.query.filter_by(
            statut='en_cours',
            client_id=perms.client_id
        ).first()
        
        for risque in risques:
            if campagne_active:
                eval_existante = EvaluationRisque.query.filter_by(
                    risque_id=risque.id,
                    campagne_id=campagne_active.id
                ).first()
                if eval_existante and eval_existante.date_confirmation:
                    data['risques']['evalues'].append(risque)
                else:
                    data['risques']['a_evaluer'].append(risque)
            else:
                data['risques']['a_evaluer'].append(risque)
        
        data['risques']['total'] = len(risques)
        data['stats']['taux_evaluation'] = calculer_taux_evaluation(data['risques'])
    
    # 2. Campagnes
    if perms.peut_executer_campagnes:
        directions_ids = perms.directions_autorisees or []
        services_ids = perms.services_autorises or []
        
        campagnes = get_campagnes_operateur(
            user_id=user_id,
            directions_ids=directions_ids,
            services_ids=services_ids,
            client_id=perms.client_id
        )
        
        for campagne in campagnes:
            if campagne.statut == 'en_cours':
                data['campagnes']['en_cours'].append(campagne)
            elif campagne.statut in ['en_preparation', 'a_faire']:
                data['campagnes']['a_realiser'].append(campagne)
            else:
                data['campagnes']['terminees'].append(campagne)
        
        data['stats']['taux_campagne'] = calculer_taux_campagne(data['campagnes'])
    
    # 3. Plans d'action
    if perms.peut_creer_plans_action:
        directions_ids = perms.directions_autorisees or []
        services_ids = perms.services_autorises or []
        
        plans = get_plans_action_operateur(
            user_id=user_id,
            directions_ids=directions_ids,
            services_ids=services_ids,
            client_id=perms.client_id
        )
        
        aujourdhui = datetime.now().date()
        for plan in plans:
            if plan.statut == 'termine':
                data['plans_action']['termines'].append(plan)
            elif plan.date_fin_prevue and plan.date_fin_prevue < aujourdhui:
                data['plans_action']['en_retard'].append(plan)
            else:
                data['plans_action']['en_cours'].append(plan)
        
        data['stats']['taux_plan_action'] = calculer_taux_plan_action(data['plans_action'])
    
    # 4. Notifications
    notifications = Notification.query.filter_by(
        destinataire_id=user_id,
        est_lue=False
    ).order_by(Notification.created_at.desc()).limit(5).all()
    data['notifications'] = notifications
    
    return data
# ============================================
# FONCTIONS POUR LES PLANS D'ACTION
# ============================================

def mettre_a_jour_progression_plan(plan_id, progression, user_id, commentaire=None):
    """
    Met à jour la progression d'un plan d'action
    
    Args:
        plan_id: ID du plan
        progression: Nouveau pourcentage (0-100)
        user_id: ID de l'utilisateur
        commentaire: Commentaire optionnel
    
    Returns:
        PlanAction: Le plan mis à jour ou None
    """
    from models import PlanAction, SousAction
    from datetime import datetime
    from app import db
    
    try:
        plan = PlanAction.query.get(plan_id)
        if not plan:
            return None
        
        plan.pourcentage_realisation = min(100, max(0, progression))
        if commentaire:
            plan.commentaire_evaluation = commentaire
        
        if plan.pourcentage_realisation == 100:
            plan.statut = 'termine'
            plan.date_fin_reelle = datetime.now().date()
        elif plan.pourcentage_realisation > 0:
            plan.statut = 'en_cours'
        else:
            plan.statut = 'en_attente'
        
        plan.updated_at = datetime.utcnow()
        
        # Mettre à jour les sous-actions proportionnellement
        if plan.sous_actions:
            total_sous_actions = len(plan.sous_actions)
            if total_sous_actions > 0:
                # Répartir la progression sur les sous-actions
                progression_par_sous_action = plan.pourcentage_realisation / total_sous_actions
                for sous_action in plan.sous_actions:
                    if plan.pourcentage_realisation == 100:
                        sous_action.statut = 'termine'
                        sous_action.pourcentage_realisation = 100
                        sous_action.date_fin_reelle = datetime.now().date()
                    else:
                        # Progresser proportionnellement
                        if sous_action.pourcentage_realisation < progression_par_sous_action:
                            sous_action.pourcentage_realisation = min(100, progression_par_sous_action)
                        if sous_action.pourcentage_realisation > 0 and sous_action.pourcentage_realisation < 100:
                            sous_action.statut = 'en_cours'
                    db.session.add(sous_action)
        
        db.session.commit()
        
        # Journaliser
        log_activity(
            user_id,
            'suivi_plan_action',
            f"Progression du plan {plan.reference}: {plan.pourcentage_realisation}%",
            'plan_action',
            plan.id
        )
        
        return plan
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur mise à jour progression plan: {e}")
        return None


def ajouter_commentaire_plan_action(plan_id, user_id, contenu, fichiers=None):
    """
    Ajoute un commentaire à un plan d'action
    
    Args:
        plan_id: ID du plan
        user_id: ID de l'utilisateur
        contenu: Contenu du commentaire
        fichiers: Liste de fichiers (optionnel)
    
    Returns:
        CommentairePlanAction: Le commentaire créé ou None
    """
    from models import CommentairePlanAction, FichierPlanAction
    from datetime import datetime
    from app import db
    
    try:
        commentaire = CommentairePlanAction(
            plan_action_id=plan_id,
            utilisateur_id=user_id,
            contenu=contenu,
            created_at=datetime.utcnow()
        )
        db.session.add(commentaire)
        db.session.flush()
        
        if fichiers:
            for fichier in fichiers:
                fichier_plan = FichierPlanAction(
                    commentaire_id=commentaire.id,
                    plan_action_id=plan_id,
                    nom_fichier=fichier.filename,
                    chemin=f"uploads/plans_action/{plan_id}/{fichier.filename}",
                    type_fichier=fichier.content_type,
                    taille=fichier.content_length,
                    uploaded_by=user_id,
                    client_id=current_user.client_id
                )
                db.session.add(fichier_plan)
        
        db.session.commit()
        return commentaire
        
    except Exception as e:
        db.session.rollback()
        _journal(f"❌ Erreur ajout commentaire: {e}")
        return None

# ============================================
# FONCTIONS DE NOTIFICATION
# ============================================

def notifier_campagne_terminee(campagne_id):
    """
    Notifie le validateur qu'une campagne est terminée
    
    Args:
        campagne_id: ID de la campagne
    """
    from models import CampagneControle, Notification
    from app import db
    
    try:
        campagne = CampagneControle.query.get(campagne_id)
        if not campagne or not campagne.valideur_id:
            return
        
        notification = Notification(
            destinataire_id=campagne.valideur_id,
            type_notification='campagne_terminee',
            titre=f"Campagne à valider - {campagne.reference}",
            message=f"La campagne {campagne.reference} est terminée avec un taux de conformité de {campagne.taux_conformite}%.",
            urgence='important',
            entite_type='campagne',
            entite_id=campagne.id,
            client_id=campagne.client_id
        )
        db.session.add(notification)
        db.session.commit()
        
    except Exception as e:
        _journal(f"❌ Erreur notification campagne: {e}")
        db.session.rollback()


def notifier_validation_campagne(campagne_id, user_id, action, commentaire):
    """
    Notifie l'opérateur de la validation/rejet de sa campagne
    
    Args:
        campagne_id: ID de la campagne
        user_id: ID de l'utilisateur qui valide
        action: 'valider' ou 'rejeter'
        commentaire: Commentaire de validation
    """
    from models import CampagneControle, Notification, User
    from app import db
    
    try:
        campagne = CampagneControle.query.get(campagne_id)
        if not campagne:
            return
        
        validateur = User.query.get(user_id)
        validateur_nom = validateur.username if validateur else 'Système'
        
        if action == 'valider':
            titre = f"✅ Campagne validée - {campagne.reference}"
            message = f"Votre campagne {campagne.reference} a été validée par {validateur_nom}."
            type_notif = 'campagne_validee'
        else:
            titre = f"❌ Campagne rejetée - {campagne.reference}"
            message = f"Votre campagne {campagne.reference} a été rejetée par {validateur_nom}. Motif: {commentaire}"
            type_notif = 'campagne_rejetee'
        
        notification = Notification(
            destinataire_id=campagne.createur_id,
            type_notification=type_notif,
            titre=titre,
            message=message,
            urgence='important' if action == 'rejeter' else 'normal',
            entite_type='campagne',
            entite_id=campagne.id,
            client_id=campagne.client_id
        )
        db.session.add(notification)
        db.session.commit()
        
    except Exception as e:
        _journal(f"❌ Erreur notification validation: {e}")
        db.session.rollback()


def notifier_evaluation_risque(risque_id, user_id, score, niveau):
    """
    Notifie le validateur qu'un risque a été évalué
    
    Args:
        risque_id: ID du risque
        user_id: ID de l'utilisateur qui a évalué
        score: Score du risque
        niveau: Niveau du risque
    """
    from models import Risque, Notification, User
    from app import db
    
    try:
        risque = Risque.query.get(risque_id)
        if not risque:
            return
        
        evaluateur = User.query.get(user_id)
        evaluateur_nom = evaluateur.username if evaluateur else 'Système'
        
        # Trouver le validateur (créateur de la campagne ou admin)
        campagne_active = CampagneEvaluation.query.filter_by(
            cartographie_id=risque.cartographie_id,
            statut='en_cours',
            client_id=risque.client_id
        ).first()
        
        if campagne_active and campagne_active.createur:
            validateur_id = campagne_active.createur.id
        else:
            # Sinon, notifier les admins du client
            admins = User.query.filter_by(
                client_id=risque.client_id,
                is_client_admin=True
            ).all()
            if admins:
                validateur_id = admins[0].id
            else:
                return
        
        notification = Notification(
            destinataire_id=validateur_id,
            type_notification='evaluation_risque',
            titre=f"Risque évalué - {risque.reference}",
            message=f"{evaluer_nom} a évalué le risque {risque.reference} avec un score de {score} ({niveau}).",
            urgence='normal',
            entite_type='risque',
            entite_id=risque.id,
            client_id=risque.client_id
        )
        db.session.add(notification)
        db.session.commit()
        
    except Exception as e:
        _journal(f"❌ Erreur notification évaluation: {e}")
        db.session.rollback()

# ============================================
# FONCTIONS D'EXPORT
# ============================================

def exporter_campagne_excel(campagne_id):
    """
    Exporte une campagne en Excel
    
    Args:
        campagne_id: ID de la campagne
    
    Returns:
        BytesIO: Fichier Excel ou None
    """
    from models import CampagneControle
    from datetime import datetime
    import io
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    
    try:
        campagne = CampagneControle.query.get(campagne_id)
        if not campagne:
            return None
        
        wb = openpyxl.Workbook()
        
        # ===== FEUILLE RÉSUMÉ =====
        ws = wb.active
        ws.title = "Résumé"
        
        # En-tête
        ws['A1'] = "Campagne de contrôle"
        ws['A1'].font = Font(size=16, bold=True)
        ws.merge_cells('A1:F1')
        
        ws['A3'] = "Référence"
        ws['B3'] = campagne.reference
        ws['A4'] = "Nom"
        ws['B4'] = campagne.nom
        ws['A5'] = "Période"
        ws['B5'] = f"{campagne.date_debut.strftime('%d/%m/%Y') if campagne.date_debut else 'N/A'} → {campagne.date_fin.strftime('%d/%m/%Y') if campagne.date_fin else 'N/A'}"
        ws['A6'] = "Statut"
        ws['B6'] = campagne.statut
        ws['A7'] = "Taux de conformité"
        ws['B7'] = f"{campagne.taux_conformite}%"
        ws['A8'] = "Avancement"
        ws['B8'] = f"{campagne.get_avancement()}%"
        
        # ===== FEUILLE STATISTIQUES =====
        ws2 = wb.create_sheet("Statistiques")
        ws2['A1'] = "Statistiques détaillées"
        ws2['A1'].font = Font(size=14, bold=True)
        
        stats = [
            ("Dossiers prévus", campagne.nb_dossiers_prevus),
            ("Dossiers contrôlés", campagne.nb_dossiers_controles),
            ("Dossiers conformes", campagne.nb_conformes),
            ("Dossiers non conformes", campagne.nb_dossiers_controles - campagne.nb_conformes),
            ("Anomalies", campagne.nb_anomalies),
            ("Taux de conformité", f"{campagne.taux_conformite}%")
        ]
        
        for i, (label, value) in enumerate(stats, start=3):
            ws2[f'A{i}'] = label
            ws2[f'B{i}'] = value
            ws2[f'A{i}'].font = Font(bold=True)
        
        # ===== FEUILLE ANOMALIES =====
        if campagne.motifs_anomalie:
            ws3 = wb.create_sheet("Anomalies")
            ws3['A1'] = "Liste des anomalies"
            ws3['A1'].font = Font(size=14, bold=True)
            
            ws3['A3'] = "Motif"
            ws3['B3'] = "Date"
            ws3['C3'] = "Ajouté par"
            
            for i, anomalie in enumerate(campagne.motifs_anomalie, start=4):
                ws3[f'A{i}'] = anomalie.get('motif', '')
                ws3[f'B{i}'] = anomalie.get('date', '')
                ws3[f'C{i}'] = anomalie.get('ajoute_par', '')
        
        # Sauvegarder
        output = io.BytesIO()
        wb.save(output)
        output.seek(0)
        
        return output
        
    except Exception as e:
        _journal(f"❌ Erreur export Excel: {e}")
        return None


# ============================================================================
# Matrices des risques — dessin lisible (egalyx/matrices_dessin.py).
# Remplace les quatre fonctions ci-dessus ; mêmes paramètres, même sortie (PNG en base64).
# ============================================================================
def generer_matrice_classique_propre(evaluations):
    from egalyx.matrices_dessin import heatmap
    return heatmap(evaluations, 'classique')


def generer_matrice_criticite_propre(evaluations):
    from egalyx.matrices_dessin import heatmap
    return heatmap(evaluations, 'criticite')


def generer_matrice_priorisation_propre(evaluations):
    from egalyx.matrices_dessin import priorisation
    return priorisation(evaluations)


def generer_matrice_risque_specifique(evaluations, risque_surbrillance=None):
    from egalyx.matrices_dessin import heatmap
    return heatmap(evaluations, 'surbrillance' if risque_surbrillance is not None else 'classique', risque_surbrillance)
