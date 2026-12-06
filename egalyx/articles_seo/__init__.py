"""
egalyx/articles_seo — 200 articles du blog écrits pour attirer des prospects (Côte d'Ivoire, Afrique francophone,
France) et les amener à demander une démonstration.

Organisation :
  - lot01.py … lot20.py : le texte des articles (une liste ARTICLES de dictionnaires, voir FORMAT ci-dessous) ;
  - ce fichier : le rendu en page HTML du blog (templates/blog/<slug>.html), le calendrier de publication et les
    blocs communs (« ce que fait Egalyx », appel à l'action, FAQ en données structurées).

Régénérer les pages après une modification :   python -m egalyx.articles_seo
(les fichiers templates/blog/<slug>.html sont réécrits ; ne pas les modifier à la main).

Publication progressive : chaque article a une date ; tant qu'elle n'est pas atteinte, l'article n'existe pas pour
le public (ni liste, ni page, ni sitemap — voir egalyx/blog.py). Google voit un blog qui publie régulièrement au lieu
de 200 pages apparues le même jour, et chaque article est indexé à son tour.

Règles d'écriture suivies (et vérifiées par tests/test_articles_seo.py) :
  - une intention de recherche par article, sans doublon avec les articles existants ;
  - titre ≤ 65 caractères, description de 110 à 160 caractères, au moins 650 mots ;
  - textes réglementaires cités avec leur référence exacte, vérifiée à la date de rédaction (décembre 2026) ;
  - aucune promesse invérifiable : ni chiffre de clientèle, ni avis, ni gain chiffré, ni prix inventé ;
  - uniquement des fonctions qui existent dans Egalyx.

FORMAT d'un article :
  dict(slug='…', titre='… (balise title)', description='… (meta description)', h1='…', chapo='…',
       categorie='audit-interne' | 'controle-interne' | 'gestion-des-risques' | 'conformite' | 'kri' |
                 'choisir-un-logiciel' | 'gouvernance-rse' | 'cybersecurite',
       cible='ci' | 'afrique' | 'france' | 'tous', mots='mots-clés séparés par des virgules',
       corps=\"\"\"texte (voir _markdown)\"\"\", faq=[(question, réponse), …], modules=['cartographie', …],
       liens=['slug-d-article-ou-de-page', …])
"""
import html
import importlib
import os
import re
from datetime import date, timedelta

SITE = 'https://www.egalyx.com'
DEMO = '/home#contact'

# ------------------------------------------------------------------ calendrier de publication
DEBUT = date(2026, 12, 7)          # premier jour de publication
PREMIERE_VAGUE = 40                # publiés ensemble le premier jour (les articles « achat », les plus proches d'une demande de démo)
RYTHME_JOURS = 1                   # ensuite : un article tous les N jours


def calendrier(n):
    """Date de publication du n-ième article (0 = premier)."""
    if n < PREMIERE_VAGUE:
        return DEBUT
    return DEBUT + timedelta(days=(n - PREMIERE_VAGUE + 1) * RYTHME_JOURS)


# ------------------------------------------------------------------ fonctions d'Egalyx citées dans les articles
MODULES = {
    'cartographie': ("Cartographie des risques", "identification, cotation brute et nette, matrice de criticité, appétence au risque et plans de traitement", '/cartographie-risques-logiciel'),
    'kri': ("Indicateurs de risque (KRI)", "seuils d'alerte, saisie des mesures, tendances et alertes automatiques", '/indicateurs-risques-kri'),
    'incidents': ("Registre des incidents", "déclaration, qualification, coût, analyse des causes et rattachement au risque et aux dispositifs de maîtrise", '/gestion-risques-entreprise-ia'),
    'plans': ("Plans d'action", "responsables, échéances, avancement, relances et preuves de réalisation", '/plan-action-correctif-logiciel'),
    'audit': ("Audit interne", "univers d'audit, plan fondé sur les risques, lettre de mission, programme de travail, feuilles de travail, rapport", '/logiciel-audit-interne-ia'),
    'recommandations': ("Suivi des recommandations", "chaque constat devient une recommandation suivie jusqu'à sa clôture, avec relances et taux de mise en œuvre", '/plan-action-correctif-logiciel'),
    'controle_interne': ("Contrôle interne", "référentiel de contrôles, campagnes d'autoévaluation, contrôles de 1er et 2e niveau, tests et preuves", '/controle-interne-logiciel-pme'),
    'processus': ("Processus et procédures", "cartographie des processus, logigrammes, procédures et rattachement des risques et contrôles", '/controle-interne-logiciel-pme'),
    'analyse': ("Analyse de données et audit continu", "tests sur fichiers (doublons, fractionnement, jours non ouvrés, écritures sensibles) et analyses programmées", '/audit-interne-automatise'),
    'conformite': ("Conformité", "veille réglementaire, plans de mise en conformité et contrôles associés", '/conformite-ohada-logiciel'),
    'lcbft': ("Tiers et LCB-FT", "connaissance des tiers, criblage des listes de sanctions, niveau de vigilance", '/conformite-ohada-logiciel'),
    'alerte': ("Dispositif d'alerte", "signalements confidentiels, accusé de réception, délais de traitement et confidentialité du lanceur d'alerte", '/conformite-rgpd-logiciel'),
    'rgpd': ("Données personnelles", "risques sur les données dans la cartographie, contrôles des habilitations et des sous-traitants, questionnaires et plans d'action", '/conformite-rgpd-logiciel'),
    'elearning': ("E-learning de conformité", "modules de formation, campagnes par public, quiz, attestations et suivi des taux de réalisation", '/conformite-ohada-logiciel'),
    'budget': ("Contrôle de l'exécution budgétaire", "import de l'export de la chaîne de la dépense, 12 tests (dépassements, doubles paiements, fractionnement, arriérés…) et suivi par programme et par direction", '/conformite-ohada-logiciel'),
    'pca': ("Continuité d'activité", "analyse d'impact, plans de continuité, exercices et suivi des actions", '/gestion-risques-entreprise-ia'),
    'pilotage': ("Pilotage de la direction", "tableau de bord stratégique et rapport au comité d'audit prêt à présenter", '/gouvernance-entreprise-logiciel'),
    'ia': ("Assistant IA", "aide à la rédaction des constats et des rapports, activable organisation par organisation ; l'auditeur garde la main", '/logiciel-audit-interne-ia'),
    'multi': ("Groupes et filiales", "pays, pôles, directions et filiales dans un même espace, avec cloisonnement des accès", '/gouvernance-entreprise-logiciel'),
}

CIBLES = {
    'ci': ("Vous êtes en Côte d'Ivoire ?", "Egalyx est réglé pour votre environnement : franc CFA, SYSCOHADA, références UMOA, ARTCI et CENTIF. "
                                           "Nous vous présentons l'outil sur vos propres cas, avec un accompagnement de notre représentant à Abidjan."),
    'afrique': ("Vous êtes en Afrique francophone ?", "Egalyx fonctionne en ligne, en français, en franc CFA ou dans votre monnaie, avec les références "
                                                      "UMOA, CEMAC, CIMA et OHADA. Une démonstration à distance suffit pour juger sur vos propres cas."),
    'france': ("Vous êtes en France ?", "Egalyx couvre audit interne, contrôle interne, risques et conformité (Sapin II, alerte, RGPD) dans un seul outil "
                                        "en français. Une démonstration de 45 minutes, sur vos propres cas."),
    'tous': ("Passez de la théorie à la pratique", "Egalyx relie risques, contrôles, audits, incidents et plans d'action dans un seul outil en français. "
                                                   "Demandez une démonstration sur vos propres cas."),
}


# ------------------------------------------------------------------ mini-markdown → HTML
def _inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    t = re.sub(r'\[([^\]]+)\]\(((?:/|https://)[^)\s]*)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    return t


def _markdown(texte):
    """## titre (h2, ancré) ; ### sous-titre ; - liste ; 1. liste numérotée ; | tableau | ; > encadré ; paragraphes."""
    blocs, sommaire = [], []
    lignes = texte.strip('\n').split('\n')
    i = 0
    while i < len(lignes):
        l = lignes[i].rstrip()
        if not l.strip():
            i += 1
            continue
        if l.startswith('## '):
            titre = l[3:].strip()
            ancre = re.sub(r'[^a-z0-9]+', '-', _sans_accents(titre.lower())).strip('-')[:60]
            sommaire.append((ancre, titre))
            blocs.append(f'<h2 id="{ancre}">{_inline(titre)}</h2>')
            i += 1
        elif l.startswith('### '):
            blocs.append(f'<h3>{_inline(l[4:].strip())}</h3>')
            i += 1
        elif l.startswith('- '):
            items = []
            while i < len(lignes) and lignes[i].startswith('- '):
                items.append(f'<li>{_inline(lignes[i][2:].strip())}</li>')
                i += 1
            blocs.append('<ul>' + ''.join(items) + '</ul>')
        elif re.match(r'\d+\. ', l):
            items = []
            while i < len(lignes) and re.match(r'\d+\. ', lignes[i]):
                item = re.sub(r'^\d+\. ', '', lignes[i]).strip()
                items.append(f'<li>{_inline(item)}</li>')
                i += 1
            blocs.append('<ol>' + ''.join(items) + '</ol>')
        elif l.startswith('|'):
            rangs = []
            while i < len(lignes) and lignes[i].startswith('|'):
                cellules = [c.strip() for c in lignes[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?', c) for c in cellules):
                    rangs.append(cellules)
                i += 1
            tete = ''.join(f'<th scope="col">{_inline(c)}</th>' for c in rangs[0])
            corps = ''.join('<tr>' + ''.join(f'<td>{_inline(c)}</td>' for c in r) + '</tr>' for r in rangs[1:])
            blocs.append(f'<div class="table-responsive"><table><thead><tr>{tete}</tr></thead><tbody>{corps}</tbody></table></div>')
        elif l.startswith('> '):
            contenu = []
            while i < len(lignes) and lignes[i].startswith('> '):
                contenu.append(lignes[i][2:].strip())
                i += 1
            blocs.append('<blockquote>' + ' '.join(_inline(c) for c in contenu) + '</blockquote>')
        else:
            par = []
            while i < len(lignes) and lignes[i].strip() and not re.match(r'(## |### |- |\d+\. |\||> )', lignes[i]):
                par.append(lignes[i].strip())
                i += 1
            blocs.append(f'<p>{_inline(" ".join(par))}</p>')
    return '\n'.join(blocs), sommaire


def _sans_accents(t):
    import unicodedata
    return unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()


def texte_brut(a):
    """Texte lisible de l'article (pour compter les mots)."""
    h, _ = _markdown(a['corps'])
    txt = re.sub(r'<[^>]+>', ' ', h) + ' ' + a['chapo'] + ' ' + ' '.join(q + ' ' + r for q, r in a.get('faq', []))
    return html.unescape(re.sub(r'\s+', ' ', txt)).strip()


# ------------------------------------------------------------------ lecture des lots
def articles():
    """Tous les articles, dans l'ordre de publication, avec leur date."""
    tous = []
    dossier = os.path.dirname(__file__)
    for nom in sorted(f for f in os.listdir(dossier) if re.fullmatch(r'lot\d\d\.py', f)):
        mod = importlib.import_module(f'egalyx.articles_seo.{nom[:-3]}')
        tous.extend(mod.ARTICLES)
    for n, a in enumerate(tous):
        a.setdefault('date', calendrier(n).isoformat())
    return tous


def _titres_connus(racine):
    """slug → titre des articles et pages existants (pour les liens « à lire aussi »)."""
    connus = {}
    for a in articles():
        connus[a['slug']] = ('/blog/' + a['slug'], a['h1'])
    try:
        from egalyx.seo_pages import PAGES
        for slug, p in PAGES.items():
            connus[slug] = ('/' + slug, p.get('h1') or p.get('court'))
    except Exception:  # noqa: BLE001
        pass
    dossier = os.path.join(racine, 'templates', 'blog')
    for f in os.listdir(dossier):
        slug = f[:-5]
        if f.endswith('.html') and slug not in connus and not slug.startswith('_'):
            src = open(os.path.join(dossier, f), encoding='utf-8', errors='replace').read()
            m = re.search(r'<h1[^>]*>(.*?)</h1>', src, re.S)
            if m:
                connus[slug] = ('/blog/' + slug, re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(1))).strip(' 🤖📊🎯'))
    return connus


# ------------------------------------------------------------------ rendu d'un article
def rendre(a, connus):
    corps_html, sommaire = _markdown(a['corps'])
    j_echap = lambda s: s.replace('</', '<\\/')  # noqa: E731
    import json
    faq = a.get('faq') or []
    jsonld_faq = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in faq]},
        ensure_ascii=False) if faq else ''
    modules = ''.join(
        f'<li><a href="{MODULES[m][2]}"><strong>{MODULES[m][0]}</strong></a> : {html.escape(MODULES[m][1])}.</li>'
        for m in a.get('modules', []) if m in MODULES)
    liens = ''.join(f'<li><a href="{connus[s][0]}">{html.escape(connus[s][1])}</a></li>'
                    for s in a.get('liens', []) if s in connus and s != a['slug'])
    cible_titre, cible_texte = CIBLES[a.get('cible', 'tous')]
    toc = ''.join(f'<li><a href="#{an}">{_inline(t)}</a></li>' for an, t in sommaire)
    faq_html = ''.join(f'<h3>{html.escape(q)}</h3><p>{_inline(r)}</p>' for q, r in faq)
    e = html.escape
    return f"""{{# blog: date={a['date']} categorie={a['categorie']} #}}
{{# Page générée par egalyx/articles_seo ({a['slug']}) : modifier le texte dans le lot, puis « python -m egalyx.articles_seo ». #}}
{{% extends "blog/_layout.html" %}}

{{% block title %}}{e(a['titre'])}{{% endblock %}}

{{% block meta_description %}}{e(a['description'])}{{% endblock %}}

{{% block meta_keywords %}}{e(a.get('mots', ''))}{{% endblock %}}

{{% block content %}}
<article class="container py-5 art-seo">
  <div class="row"><div class="col-lg-9 mx-auto">
    <h1 class="display-5 mb-3">{e(a['h1'])}</h1>
    <p class="lead">{_inline(a['chapo'])}</p>
    <nav class="art-sommaire" aria-label="Sommaire"><p class="art-sommaire-titre">Au sommaire</p><ol>{toc}</ol></nav>
{corps_html}
    <aside class="art-egalyx" aria-label="Ce que fait Egalyx">
      <h2 id="egalyx">Ce qu'Egalyx met à votre disposition</h2>
      <ul>{modules}</ul>
      <p class="art-cta-ligne"><a class="btn btn-primary" href="{DEMO}">Demander une démonstration</a>
         <a class="btn btn-outline-primary" href="/fonctionnalites">Voir toutes les fonctionnalités</a></p>
    </aside>
    {f'<section class="art-faq" aria-labelledby="faq"><h2 id="faq">Questions fréquentes</h2>{faq_html}</section>' if faq else ''}
    <aside class="art-cible">
      <p class="art-cible-titre">{e(cible_titre)}</p>
      <p>{e(cible_texte)}</p>
      <p><a class="btn btn-primary" href="{DEMO}">Planifier une démonstration</a> <a class="btn btn-link" href="/tarifs">Voir les tarifs</a></p>
    </aside>
    {f'<nav class="art-liens" aria-label="À lire aussi"><h2 id="a-lire">À lire aussi</h2><ul>{liens}</ul></nav>' if liens else ''}
  </div></div>
</article>
{('<script type="application/ld+json">' + j_echap(jsonld_faq) + '</script>') if jsonld_faq else ''}
<style>
.art-seo .art-sommaire{{background:var(--paper,#F6F8FB);border:1px solid var(--line,#E3E8EF);border-radius:16px;padding:1rem 1.4rem;margin:1.6rem 0 2rem}}
.art-seo .art-sommaire-titre{{font-weight:650;margin:0 0 .4rem}}
.art-seo .art-sommaire ol{{margin:0;padding-left:1.2rem}}
.art-seo .art-egalyx,.art-seo .art-cible{{border:1px solid var(--line,#E3E8EF);border-radius:20px;padding:1.4rem 1.6rem;margin:2.4rem 0;background:#fff}}
.art-seo .art-egalyx{{border-left:5px solid var(--signal,#0A66E8)}}
.art-seo .art-egalyx h2{{margin-top:0}}
.art-seo .art-cible{{background:var(--signal-soft,#EEF4FF)}}
.art-seo .art-cible-titre{{font-weight:700;font-size:1.15rem;margin-bottom:.3rem}}
.art-seo .art-cta-ligne{{margin:1rem 0 0;display:flex;flex-wrap:wrap;gap:.6rem}}
</style>
{{% endblock %}}
"""


def generer(racine=None):
    """Écrit templates/blog/<slug>.html pour chaque article. Rend le nombre de pages écrites."""
    racine = racine or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    connus = _titres_connus(racine)
    n = 0
    for a in articles():
        chemin = os.path.join(racine, 'templates', 'blog', a['slug'] + '.html')
        contenu = rendre(a, connus)
        if not os.path.exists(chemin) or open(chemin, encoding='utf-8').read() != contenu:
            with open(chemin, 'w', encoding='utf-8') as f:
                f.write(contenu)
        n += 1
    return n

