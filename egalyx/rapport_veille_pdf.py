"""
egalyx/rapport_veille_pdf.py — rapport PDF de la veille réglementaire (bouton « Rapport PDF » de la page Rapport).

Le PDF est fait avec reportlab (déjà installé, sans bibliothèque système), pour être téléchargeable sur tous les
serveurs, Render compris. Il reprend les chiffres de la page Rapport et les détaille :
  1. synthèse (textes suivis, actions de conformité, taux de réalisation) ;
  2. répartition des textes par impact et par type ;
  3. actions de conformité à traiter (les retards d'abord) ;
  4. textes suivis, avec l'avancement de leurs actions.
Les couleurs, le nom de l'organisation et le pied de page suivent les réglages « Rapports » du client
(egalyx.identite.presentation_rapport). Ni la page de garde ni les pages n'ont de logo au milieu.
"""
from datetime import date, datetime
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

STATUTS_TEXTE = {'en_vigueur': 'En vigueur', 'projet': 'Projet', 'abroge': 'Abrogé'}
IMPACTS = {'eleve': 'Élevé', 'moyen': 'Moyen', 'faible': 'Faible'}
STATUTS_ACTION = {'a_faire': 'À faire', 'en_cours': 'En cours', 'termine': 'Terminée'}
TYPES = {'loi': 'Loi', 'decret': 'Décret', 'arrete': 'Arrêté', 'ordonnance': 'Ordonnance', 'circulaire': 'Circulaire',
         'directive': 'Directive', 'reglement': 'Règlement', 'norme': 'Norme', 'instruction': 'Instruction',
         'decision': 'Décision', 'code': 'Code', 'autre': 'Autre'}
ORDRE_IMPACT = {'eleve': 0, 'moyen': 1, 'faible': 2}

ENCRE = colors.HexColor('#14202E')
GRIS = colors.HexColor('#5B6B7F')
TRAIT = colors.HexColor('#D9E0E8')
FOND = colors.HexColor('#F4F7FA')
ROUGE = colors.HexColor('#B42318')
ORANGE = colors.HexColor('#B54708')
VERT = colors.HexColor('#067647')


def _t(v):
    return escape(str(v)) if v not in (None, '') else '—'


def _date(d):
    return d.strftime('%d/%m/%Y') if d else '—'


def _libelle(code, table):
    if not code:
        return '—'
    return table.get(code) or str(code).replace('_', ' ').capitalize()


def _nom(u):
    if not u:
        return '—'
    nom = ' '.join(x for x in (getattr(u, 'prenom', None), getattr(u, 'nom', None)) if x)
    return nom or getattr(u, 'username', None) or '—'


def _retard(a):
    try:
        return bool(a.est_en_retard)
    except Exception:  # noqa: BLE001
        return bool(a.date_echeance and a.statut != 'termine' and a.date_echeance < date.today())


def _styles(principale):
    base = dict(fontName='Helvetica', fontSize=9, leading=12, textColor=ENCRE, alignment=TA_LEFT)
    return {
        'corps': ParagraphStyle('corps', **base),
        'petit': ParagraphStyle('petit', **dict(base, fontSize=8, leading=10)),
        'gris': ParagraphStyle('gris', **dict(base, textColor=GRIS)),
        'th': ParagraphStyle('th', **dict(base, fontName='Helvetica-Bold', fontSize=8, leading=10, textColor=colors.white)),
        'h1': ParagraphStyle('h1', **dict(base, fontName='Helvetica-Bold', fontSize=14, leading=18, spaceBefore=6,
                                          spaceAfter=8, textColor=principale)),
        'h2': ParagraphStyle('h2', **dict(base, fontName='Helvetica-Bold', fontSize=10.5, leading=14, spaceBefore=8,
                                          spaceAfter=4)),
        'titre': ParagraphStyle('titre', **dict(base, fontName='Helvetica-Bold', fontSize=26, leading=32)),
        'sous': ParagraphStyle('sous', **dict(base, fontSize=12, leading=16, textColor=GRIS)),
        'kpi': ParagraphStyle('kpi', **dict(base, fontName='Helvetica-Bold', fontSize=18, leading=22, textColor=principale)),
    }


def _tableau(entetes, lignes, largeurs, st, principale, vide='Aucun élément.'):
    if not lignes:
        return Paragraph(vide, st['gris'])
    data = [[Paragraph(h, st['th']) for h in entetes]]
    for l in lignes:
        data.append([c if not isinstance(c, str) else Paragraph(c, st['petit']) for c in l])
    t = Table(data, colWidths=largeurs, repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), principale),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, FOND]),
        ('LINEBELOW', (0, 0), (-1, -1), 0.4, TRAIT),
        ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5), ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    return t


def construire(veilles, actions, rp=None, auteur=None):
    """Rend le PDF (bytes). veilles : textes accessibles (actifs, non archivés) ; actions : leurs actions non archivées."""
    rp = rp or {}
    couleur = (rp.get('couleur_client') or '#0B5FD3') if isinstance(rp, dict) else '#0B5FD3'
    principale = colors.HexColor(couleur)
    st = _styles(principale)
    organisation = (rp.get('nom') if isinstance(rp, dict) else '') or ''
    pied = (rp.get('pied') if isinstance(rp, dict) else '') or ''
    mention = (rp.get('mention') if isinstance(rp, dict) else '') or ''
    maintenant = datetime.now()

    veilles = list(veilles)
    actions = list(actions)
    terminees = [a for a in actions if a.statut == 'termine']
    ouvertes = [a for a in actions if a.statut != 'termine']
    retard = [a for a in ouvertes if _retard(a)]
    taux = round(100 * len(terminees) / len(actions)) if actions else None

    buf = BytesIO()

    def _pages(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(TRAIT)
        canvas.line(18 * mm, 14 * mm, A4[0] - 18 * mm, 14 * mm)
        canvas.setFont('Helvetica', 7.5)
        canvas.setFillColor(GRIS)
        gauche = 'Rapport de veille réglementaire' + (f' · {organisation}' if organisation else '')
        canvas.drawString(18 * mm, 9.5 * mm, gauche[:110])
        canvas.drawRightString(A4[0] - 18 * mm, 9.5 * mm, f'Page {doc.page}')
        if pied:
            canvas.drawCentredString(A4[0] / 2, 5.5 * mm, pied[:140])
        canvas.restoreState()

    def _garde(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(principale)
        canvas.rect(0, A4[1] - 9 * mm, A4[0], 9 * mm, stroke=0, fill=1)
        canvas.restoreState()
        _pages(canvas, doc)

    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm,
                            bottomMargin=20 * mm, title='Rapport de veille réglementaire',
                            author=organisation or 'Egalyx Control')
    larg = A4[0] - 36 * mm
    h = []

    # ------------------------------------------------------------ page de garde (sans logo au milieu)
    h += [Spacer(1, 55 * mm), Paragraph('Rapport de veille réglementaire', st['titre']), Spacer(1, 4 * mm)]
    if organisation:
        h.append(Paragraph(escape(organisation), st['sous']))
    h += [Paragraph(f'Situation au {maintenant.strftime("%d/%m/%Y")}', st['sous']), Spacer(1, 14 * mm)]
    garde = [['Textes suivis', str(len(veilles))], ['Actions de conformité', str(len(actions))],
             ['Actions en retard', str(len(retard))],
             ['Taux de réalisation', f'{taux} %' if taux is not None else '—']]
    tg = Table(garde, colWidths=[70 * mm, 40 * mm], hAlign='LEFT')
    tg.setStyle(TableStyle([('FONT', (0, 0), (-1, -1), 'Helvetica', 10), ('FONT', (1, 0), (1, -1), 'Helvetica-Bold', 10),
                            ('TEXTCOLOR', (0, 0), (-1, -1), ENCRE), ('LINEBELOW', (0, 0), (-1, -1), 0.4, TRAIT),
                            ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    h.append(tg)
    h.append(Spacer(1, 30 * mm))
    infos = f'Généré le {maintenant.strftime("%d/%m/%Y à %H:%M")}'
    if auteur:
        infos += f' par {escape(_nom(auteur))}'
    h.append(Paragraph(infos, st['gris']))
    if mention:
        h.append(Paragraph(escape(mention), st['gris']))
    h.append(PageBreak())

    # ------------------------------------------------------------ 1. synthèse
    h.append(Paragraph('1. Synthèse', st['h1']))
    par_statut = {k: len([v for v in veilles if v.statut == k]) for k in STATUTS_TEXTE}
    cases = [(len(veilles), 'textes suivis'), (par_statut['en_vigueur'], 'en vigueur'),
             (par_statut['projet'], 'en projet'), (par_statut['abroge'], 'abrogés')]
    cases2 = [(len(actions), 'actions de conformité'), (len([a for a in actions if a.statut == 'a_faire']), 'à faire'),
              (len([a for a in actions if a.statut == 'en_cours']), 'en cours'), (len(retard), 'en retard')]
    for ligne in (cases, cases2):
        t = Table([[Paragraph(str(n), st['kpi']) for n, _ in ligne], [Paragraph(l, st['gris']) for _, l in ligne]],
                  colWidths=[larg / 4] * 4)
        t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), FOND), ('LINEAFTER', (0, 0), (-2, -1), 3, colors.white),
                               ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                               ('LEFTPADDING', (0, 0), (-1, -1), 8)]))
        h += [t, Spacer(1, 3 * mm)]
    if actions:
        phrase = (f'{len(terminees)} action(s) sur {len(actions)} sont terminées, soit un taux de réalisation de '
                  f'<b>{taux} %</b>.')
        if retard:
            phrase += f' <font color="#B42318"><b>{len(retard)} action(s) ont dépassé leur échéance.</b></font>'
        else:
            phrase += ' Aucune action n’a dépassé son échéance.'
    else:
        phrase = 'Aucune action de conformité n’est encore définie pour les textes suivis.'
    h.append(Paragraph(phrase, st['corps']))
    sans_action = [v for v in veilles if v.statut == 'en_vigueur' and not any(a.veille_id == v.id for a in actions)]
    if sans_action:
        h.append(Spacer(1, 2 * mm))
        h.append(Paragraph(f'{len(sans_action)} texte(s) en vigueur n’ont aucune action de conformité : à vérifier.',
                           st['corps']))

    # ------------------------------------------------------------ 2. répartition
    h.append(Paragraph('2. Répartition des textes', st['h1']))
    impacts, types = {}, {}
    for v in veilles:
        impacts[v.impact_estime or ''] = impacts.get(v.impact_estime or '', 0) + 1
        types[v.type_reglementation or ''] = types.get(v.type_reglementation or '', 0) + 1
    li = [[_libelle(k, IMPACTS) if k else 'Non estimé', str(n)] for k, n in
          sorted(impacts.items(), key=lambda x: ORDRE_IMPACT.get(x[0], 9))]
    lt = [[_libelle(k, TYPES) if k else 'Non précisé', str(n)] for k, n in sorted(types.items(), key=lambda x: -x[1])]
    gauche = _tableau(['Impact estimé', 'Textes'], li, [45 * mm, 25 * mm], st, principale)
    droite = _tableau(['Type de texte', 'Textes'], lt, [55 * mm, 25 * mm], st, principale)
    cote = Table([[gauche, droite]], colWidths=[larg * .45, larg * .55])
    cote.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    h.append(cote)

    # ------------------------------------------------------------ 3. actions à traiter
    h.append(Paragraph('3. Actions de conformité à traiter', st['h1']))
    ouvertes.sort(key=lambda a: (not _retard(a), a.date_echeance or date.max))
    lignes = []
    for a in ouvertes:
        ech = _date(a.date_echeance)
        if _retard(a):
            try:
                j = a.jours_retard
            except Exception:  # noqa: BLE001
                j = None
            ech = f'<font color="#B42318"><b>{ech}</b><br/>en retard{f" de {j} j" if j else ""}</font>'
        texte = a.veille
        lignes.append([_t(texte.titre if texte else ''), _t(a.description), _t(_nom(a.responsable)), ech,
                       _libelle(a.statut, STATUTS_ACTION)])
    h.append(_tableau(['Texte', 'Action', 'Responsable', 'Échéance', 'Statut'], lignes,
                      [42 * mm, 58 * mm, 30 * mm, 24 * mm, larg - 154 * mm], st, principale,
                      vide='Aucune action ouverte : toutes les actions de conformité sont terminées.'))

    # ------------------------------------------------------------ 4. textes suivis
    h.append(Paragraph('4. Textes suivis', st['h1']))
    tri = sorted(veilles, key=lambda v: (ORDRE_IMPACT.get(v.impact_estime, 9), v.titre or ''))
    lignes = []
    for v in tri:
        acts = [a for a in actions if a.veille_id == v.id]
        fini = len([a for a in acts if a.statut == 'termine'])
        avance = f'{fini}/{len(acts)}' if acts else 'aucune'
        if any(_retard(a) for a in acts):
            avance += '<br/><font color="#B42318">retard</font>'
        titre = f'<b>{_t(v.titre)}</b>' + (f'<br/><font color="#5B6B7F">{_t(v.reference)}</font>' if v.reference else '')
        lignes.append([titre, _t(v.organisme_emetteur), _date(v.date_application),
                       _libelle(v.statut, STATUTS_TEXTE), _libelle(v.impact_estime, IMPACTS), avance])
    h.append(_tableau(['Texte', 'Émetteur', 'Application', 'Statut', 'Impact', 'Actions'], lignes,
                      [62 * mm, 33 * mm, 22 * mm, 20 * mm, 16 * mm, larg - 153 * mm], st, principale,
                      vide='Aucun texte suivi.'))

    doc.build(h, onFirstPage=_garde, onLaterPages=_pages)
    return buf.getvalue()
