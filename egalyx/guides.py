"""
egalyx/guides.py — section publique « Guides » : 50 articles pratiques (contrôle interne, audit, risques, conformité),
indépendants du blog, pensés pour Google Search Console et Bing.

Adresses (toutes en 200, AUCUNE redirection — leçon de novembre : pas de redirection d'hôte ni de protocole ici) :
  /guides/                 sommaire des guides, par thème        (/guides sert la même page, sans redirection)
  /guides/theme/<code>     guides d'un thème
  /guides/<slug>           un guide
  /sitemap-guides.xml      sitemap dédié, à déclarer dans Google Search Console et Bing Webmaster Tools
  /robots.txt              seulement si l'application n'en sert pas déjà un (déclare les deux sitemaps)
  /indexnow.txt            clé IndexNow (Bing, Yandex…) si EGALYX_INDEXNOW_CLE est défini
  flask guides-indexnow    envoie toutes les adresses des guides à IndexNow

Réglages facultatifs (variables d'environnement) :
  EGALYX_SITE                    adresse canonique du site (défaut https://www.egalyx.com, sans / final)
  EGALYX_INDEXNOW_CLE            clé IndexNow (8 à 128 caractères a-z, A-Z, 0-9, -)
  EGALYX_GOOGLE_VERIFICATION     contenu de la balise google-site-verification (si vous validez par balise)
  EGALYX_BING_VERIFICATION       contenu de la balise msvalidate.01

HTML : une page autonome légère (pas de JavaScript, CSS en ligne, polices système), balises title / description /
canonical / Open Graph / hreflang, données structurées Article, BreadcrumbList, FAQPage, CollectionPage, ItemList.
"""
import json
import os
import re
from datetime import date
from html import escape

from flask import Blueprint, Response, abort, current_app, render_template, request
from markupsafe import Markup

from egalyx.guides_contenu import ARTICLES, THEMES

bp = Blueprint('guides', __name__)

PUBLIE = '2026-11-30'
PAR_SLUG = {a['slug']: a for a in ARTICLES}
_SLUG_OK = re.compile(r'[a-z0-9\-]{3,90}')
_CLE_INDEXNOW = re.compile(r'[A-Za-z0-9\-]{8,128}')
_NUM = re.compile(r'^\d+\.\s')


def site():
    return (os.environ.get('EGALYX_SITE') or 'https://www.egalyx.com').strip().rstrip('/')


def accueil_site():
    """Page d'accueil réelle : /home si elle existe (la racine « / » y redirige), pour éviter un lien qui redirige."""
    try:
        current_app.url_map.bind('localhost').match('/home', method='GET')
        return '/home'
    except Exception:  # noqa: BLE001
        return '/'


# ====================================================================== mise en forme du texte
def _ancre(t):
    import unicodedata
    s = unicodedata.normalize('NFKD', t.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:60]


def _en_ligne(t):
    t = escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)

    def lien(m):
        texte, cible = m.group(1), m.group(2)
        if not cible.startswith('/'):
            return texte
        return f'<a href="{escape(cible)}">{texte}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lien, t)


def rendre(texte):
    """Texte des guides -> HTML sûr (paragraphes, listes, encadrés, tableaux, gras, liens internes)."""
    html = []
    for bloc in re.split(r'\n\s*\n', (texte or '').strip()):
        lignes = [l.rstrip() for l in bloc.strip().split('\n') if l.strip()]
        if not lignes:
            continue
        if all(l.lstrip().startswith('|') for l in lignes):
            rangs = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lignes]
            tete = ''.join(f'<th scope="col">{_en_ligne(c)}</th>' for c in rangs[0])
            corps = ''.join('<tr>' + ''.join(f'<td>{_en_ligne(c)}</td>' for c in r) + '</tr>' for r in rangs[1:])
            html.append(f'<div class="g-tableau"><table><thead><tr>{tete}</tr></thead><tbody>{corps}</tbody></table></div>')
        elif all(l.startswith('- ') for l in lignes):
            html.append('<ul>' + ''.join(f'<li>{_en_ligne(l[2:])}</li>' for l in lignes) + '</ul>')
        elif all(re.match(r'\d+\.\s', l) for l in lignes):
            html.append('<ol>' + ''.join('<li>' + _en_ligne(_NUM.sub('', l)) + '</li>' for l in lignes) + '</ol>')
        elif lignes[0].startswith('> '):
            contenu = ' '.join(l[2:] if l.startswith('> ') else l for l in lignes)
            m = re.match(r'([^:]{2,30}) : (.+)', contenu)
            titre, corps = (m.group(1), m.group(2)) if m else ('À noter', contenu)
            classe = 'attention' if titre.lower().startswith('attention') else 'info'
            html.append(f'<aside class="g-encadre {classe}"><strong>{escape(titre)}</strong><p>{_en_ligne(corps)}</p></aside>')
        else:
            # paragraphe éventuellement suivi d'une liste dans le même bloc
            texte_p, liste, numerotee = [], [], False
            for l in lignes:
                if l.startswith('- ') or re.match(r'\d+\.\s', l):
                    numerotee = numerotee or bool(re.match(r'\d+\.\s', l))
                    liste.append(re.sub(r'^(- |\d+\.\s)', '', l))
                elif liste:
                    liste[-1] += ' ' + l
                else:
                    texte_p.append(l)
            if texte_p:
                html.append(f'<p>{_en_ligne(" ".join(texte_p))}</p>')
            if liste:
                b = 'ol' if numerotee else 'ul'
                html.append(f'<{b}>' + ''.join(f'<li>{_en_ligne(x)}</li>' for x in liste) + f'</{b}>')
    return Markup('\n'.join(html))


def _mots(a):
    brut = ' '.join([a['intro'], a['retenir']] + [t for _h, t in a['sections']] + [q + ' ' + r for q, r in a['faq']])
    return len(re.sub(r'[|*#>\[\]()]', ' ', brut).split())


def lecture(a):
    return max(3, round(_mots(a) / 200))


def page_produit(a):
    """Lien vers une page Egalyx : seulement si l'adresse existe dans l'application, sinon /fonctionnalites."""
    libelle, adresse = a.get('page_produit') or ('Découvrir Egalyx', '/fonctionnalites')
    try:
        adapter = current_app.url_map.bind('localhost')
        adapter.match(adresse.split('#')[0], method='GET')
        return libelle, adresse
    except Exception:  # noqa: BLE001
        return libelle, '/fonctionnalites'


# ====================================================================== données structurées
def _org():
    return {'@type': 'Organization', 'name': 'Egalyx', 'url': site() + accueil_site(),
            'logo': {'@type': 'ImageObject', 'url': site() + '/static/logo.png'}}


def _fil(elements):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': nom, 'item': site() + adr} for i, (nom, adr) in enumerate(elements)]}


def jsonld_article(a):
    url = f'{site()}/guides/{a["slug"]}'
    graphe = [
        {'@type': 'Article', '@id': url + '#article', 'headline': a['h1'][:110], 'name': a['titre'], 'description': a['description'],
         'inLanguage': 'fr-FR', 'datePublished': a.get('publie', PUBLIE), 'dateModified': a.get('maj', a.get('publie', PUBLIE)),
         'author': _org(), 'publisher': _org(), 'mainEntityOfPage': url, 'url': url,
         'image': site() + '/static/images/og-image-1200x630.jpg', 'articleSection': THEMES[a['theme']][0],
         'wordCount': _mots(a), 'isAccessibleForFree': True},
        _fil([('Accueil', accueil_site()), ('Guides', '/guides/'), (THEMES[a['theme']][0], f'/guides/theme/{a["theme"]}'), (a['titre'], f'/guides/{a["slug"]}')]),
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}} for q, r in a['faq']]},
    ]
    return _json({'@context': 'https://schema.org', '@graph': graphe})


def jsonld_liste(nom, description, adresse, articles, fil):
    return _json({'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': nom, 'description': description, 'url': site() + adresse, 'inLanguage': 'fr-FR',
         'publisher': _org()},
        {'@type': 'ItemList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'url': f'{site()}/guides/{a["slug"]}', 'name': a['titre']} for i, a in enumerate(articles)]},
        _fil(fil)]})


def _json(obj):
    # « </ » neutralisé : le JSON reste valide et ne peut pas fermer la balise script
    return Markup(json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))


# ====================================================================== pages
def _reponse(html, statut=200):
    r = Response(html, status=statut, mimetype='text/html')
    r.headers['Cache-Control'] = 'public, max-age=3600'
    r.headers['X-Robots-Tag'] = 'noindex' if statut != 200 else 'index, follow'
    return r


def _contexte():
    return dict(SITE=site(), THEMES=THEMES, ACCUEIL=accueil_site(), google_verif=os.environ.get('EGALYX_GOOGLE_VERIFICATION', ''),
                bing_verif=os.environ.get('EGALYX_BING_VERIFICATION', ''), annee=date.today().year, ARTICLES_TOTAL=len(ARTICLES),
                par_theme={c: [a for a in ARTICLES if a['theme'] == c] for c in THEMES}, lecture=lecture)


@bp.route('/guides/', strict_slashes=False)
def accueil():
    nom = 'Guides pratiques : contrôle interne, audit, risques, conformité'
    desc = (f'{len(ARTICLES)} guides pratiques et gratuits : contrôle interne, audit interne, gestion des risques, conformité, '
            'modèles, checklists et choix des logiciels.')
    return _reponse(render_template('guides/accueil.html', titre_page=nom, description=desc, canonique='/guides/',
                                    jsonld=jsonld_liste(nom, desc, '/guides/', ARTICLES, [('Accueil', accueil_site()), ('Guides', '/guides/')]),
                                    **_contexte()))


@bp.route('/guides/theme/<code>')
def theme(code):
    if code not in THEMES:
        return _introuvable()
    nom, desc = THEMES[code]
    arts = [a for a in ARTICLES if a['theme'] == code]
    titre = f'{nom} : guides pratiques et méthodes'
    return _reponse(render_template('guides/theme.html', titre_page=titre, description=f'{desc} {len(arts)} guides avec exemples et FAQ.',
                                    canonique=f'/guides/theme/{code}', code=code, nom=nom, intro=desc, articles=arts,
                                    jsonld=jsonld_liste(titre, desc, f'/guides/theme/{code}', arts,
                                                        [('Accueil', accueil_site()), ('Guides', '/guides/'), (nom, f'/guides/theme/{code}')]),
                                    **_contexte()))


@bp.route('/guides/<slug>')
def article(slug):
    if not _SLUG_OK.fullmatch(slug or '') or slug not in PAR_SLUG:
        return _introuvable()
    a = PAR_SLUG[slug]
    lies = [PAR_SLUG[s] for s in a['liens'] if s in PAR_SLUG]
    meme_theme = [x for x in ARTICLES if x['theme'] == a['theme'] and x['slug'] != slug and x not in lies][:5]
    sections = [(h, _ancre(h), rendre(t)) for h, t in a['sections']]
    return _reponse(render_template('guides/article.html', a=a, titre_page=a['titre'], description=a['description'],
                                    canonique=f'/guides/{slug}', sections=sections, intro=rendre(a['intro']), lies=lies,
                                    meme_theme=meme_theme, produit=page_produit(a), jsonld=jsonld_article(a),
                                    faq=[(q, rendre(r)) for q, r in a['faq']], **_contexte()))


def _introuvable():
    return _reponse(render_template('guides/introuvable.html', titre_page='Guide introuvable', description='', canonique='/guides/',
                                    jsonld=None, **_contexte()), 404)


@bp.route('/sitemap-guides.xml')
def sitemap():
    s = site()
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']

    def url(adresse, maj, priorite):
        lignes.append(f'  <url><loc>{escape(s + adresse)}</loc><lastmod>{maj}</lastmod><changefreq>monthly</changefreq>'
                      f'<priority>{priorite}</priority></url>')
    dernier = max(a.get('maj', a.get('publie', PUBLIE)) for a in ARTICLES)
    url('/guides/', dernier, '0.8')
    for code in THEMES:
        url(f'/guides/theme/{code}', dernier, '0.6')
    for a in ARTICLES:
        url(f'/guides/{a["slug"]}', a.get('maj', a.get('publie', PUBLIE)), '0.7')
    lignes.append('</urlset>')
    r = Response('\n'.join(lignes) + '\n', mimetype='application/xml')
    r.headers['Cache-Control'] = 'public, max-age=3600'
    return r


def _robots():
    s = site()
    texte = ('User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /super-admin/\n\n'
             f'Sitemap: {s}/sitemap.xml\nSitemap: {s}/sitemap-guides.xml\n')
    return Response(texte, mimetype='text/plain')


def _indexnow_cle():
    cle = (os.environ.get('EGALYX_INDEXNOW_CLE') or '').strip()
    return cle if _CLE_INDEXNOW.fullmatch(cle) else None


def _indexnow_fichier():
    cle = _indexnow_cle()
    if not cle:
        abort(404)
    return Response(cle, mimetype='text/plain')


def adresses():
    return [f'{site()}/guides/'] + [f'{site()}/guides/theme/{c}' for c in THEMES] + [f'{site()}/guides/{a["slug"]}' for a in ARTICLES]


def envoyer_indexnow():
    """Envoie toutes les adresses des guides à IndexNow (Bing et les moteurs partenaires). Renvoie le code HTTP."""
    import urllib.request
    cle = _indexnow_cle()
    if not cle:
        raise RuntimeError('Définissez EGALYX_INDEXNOW_CLE (8 à 128 caractères : lettres, chiffres, tirets).')
    hote = site().split('://', 1)[-1]
    corps = json.dumps({'host': hote, 'key': cle, 'keyLocation': f'{site()}/indexnow.txt', 'urlList': adresses()}).encode()
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=corps, method='POST',
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    with urllib.request.urlopen(req, timeout=20) as rep:     # noqa: S310 — adresse fixe
        return rep.status


# ====================================================================== branchement
def enregistrer(app):
    if 'guides' in app.blueprints:
        return
    app.register_blueprint(bp)
    regles = {r.rule for r in app.url_map.iter_rules()}
    publics = {'guides.accueil', 'guides.theme', 'guides.article', 'guides.sitemap'}
    if '/robots.txt' not in regles:
        app.add_url_rule('/robots.txt', 'guides_robots', _robots)
        publics.add('guides_robots')
    if '/indexnow.txt' not in regles:
        app.add_url_rule('/indexnow.txt', 'guides_indexnow', _indexnow_fichier)
        publics.add('guides_indexnow')
    try:
        from egalyx.commun import exempter_controle_ancien
        exempter_controle_ancien(app, publics)
    except Exception:  # noqa: BLE001
        pass

    @app.cli.command('guides-indexnow')
    def _cli_indexnow():
        """Envoie les adresses des guides à IndexNow (Bing)."""
        print(f'IndexNow : {len(adresses())} adresses envoyées, réponse HTTP {envoyer_indexnow()}')
