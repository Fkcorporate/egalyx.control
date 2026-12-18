"""Les 30 pages « logiciel » (egalyx/seo_logiciel) : règles SEO, contenu réel, liens valides, rendu et redirections."""
import collections
import json
import os
import re
import sys

import pytest
from flask import Flask
from jinja2 import ChainableUndefined

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
try:
    import flask_login  # noqa: F401
except ImportError:
    sys.path.append(os.path.join(RACINE, 'tests', 'stubs'))

from egalyx import seo_pages  # noqa: E402
from egalyx.seo_logiciel import ANCIENNES_ADRESSES, PAGES_LOGICIEL  # noqa: E402

CHEMINS_SITE = {'/', '/contact', '/tarifs', '/securite', '/fonctionnalites', '/a-propos', '/blog/'}


def _texte(p):
    html = ' '.join(s['html'] for s in p['sections'])
    brut = re.sub(r'<[^>]+>', ' ', html)
    return ' '.join([p['chapo'], brut] + [a + ' ' + b for a, b in p['points']] + [q + ' ' + r for q, r in p['faq']])


def test_trente_pages_distinctes():
    assert len(PAGES_LOGICIEL) == 30
    tout = seo_pages.PAGES
    assert len(tout) == 41 and set(seo_pages.ORDRE) == set(tout)
    for champ in ('titre', 'description', 'h1', 'court'):
        doublons = [k for k, v in collections.Counter(p[champ] for p in tout.values()).items() if v > 1]
        assert not doublons, (champ, doublons)


def test_regles_seo():
    for slug, p in PAGES_LOGICIEL.items():
        assert re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug) and slug.startswith('logiciel-'), slug
        assert len(p['titre']) <= 60 and p['titre'].endswith('| Egalyx'), slug
        assert 110 <= len(p['description']) <= 158, (slug, len(p['description']))
        assert len(p['points']) == 3 and len(p['sections']) >= 2 and len(p['faq']) >= 3, slug
        assert len(_texte(p).split()) >= 400, (slug, len(_texte(p).split()))
        assert len(p['liens']) >= 3 and len(p['blog']) >= 3, slug


def test_aucune_promesse_non_prouvee():
    interdits = re.compile(r'certifi[ée] (ISO|SOC)|SOC 2|\bHDS\b|n°\s*1\b|leader|clients satisfaits|\d+\s*% de (temps|gain)', re.I)
    for slug, p in seo_pages.PAGES.items():
        assert not interdits.search(_texte(p)), slug
    for q, r in seo_pages.FAQ_ACCUEIL:
        assert not interdits.search(r), q


def test_liens_internes_valides():
    from egalyx import articles_seo
    blog = {a['slug'] for a in articles_seo.articles()} | {f[:-5] for f in os.listdir(os.path.join(RACINE, 'templates', 'blog'))
                                                           if f.endswith('.html')}
    for slug, p in PAGES_LOGICIEL.items():
        for l in p['liens']:
            assert l in seo_pages.PAGES and l != slug, (slug, l)
        for b in p['blog']:
            assert b in blog, (slug, b)
        for href in re.findall(r'href="([^"#]+)"', ' '.join(s['html'] for s in p['sections'])):
            assert (href.strip('/') in seo_pages.PAGES or href in CHEMINS_SITE
                    or href.startswith('/blog/') and href[6:] in blog), (slug, href)
            assert href.strip('/') not in ANCIENNES_ADRESSES, (slug, href)


def test_plus_aucun_lien_vers_les_anciennes_adresses():
    motif = re.compile('|'.join(ANCIENNES_ADRESSES))
    for dossier in ('templates', 'egalyx'):
        for base, _d, fichiers in os.walk(os.path.join(RACINE, dossier)):
            for f in fichiers:
                if f.endswith(('.html', '.py')) and 'copie' not in f and not base.endswith('seo_logiciel'):
                    assert not motif.search(open(os.path.join(base, f), encoding='utf-8').read()), os.path.join(base, f)


@pytest.fixture(scope='module')
def client():
    from egalyx import blog, seo
    app = Flask(__name__, root_path=RACINE, template_folder=os.path.join(RACINE, 'templates'))
    app.config['TESTING'] = True
    app.secret_key = 'x'
    app.jinja_env.undefined = ChainableUndefined
    app.jinja_env.add_extension('jinja2.ext.do')
    app.jinja_env.add_extension('jinja2.ext.loopcontrols')
    try:
        from flask_login import LoginManager
        LoginManager(app).user_loader(lambda uid: None)
    except (ImportError, AttributeError):       # module factice du banc de test
        pass
    app.jinja_env.globals.update(csrf_token=lambda: 'jeton', t=lambda s, *a, **k: s, url_exists=lambda e: False,
                                 diagnostic_gratuit_actif=lambda: False)
    for nom in ('index', 'home', 'login', 'dashboard', 'contact'):
        app.add_url_rule('/' + ('' if nom == 'index' else nom), nom, lambda: 'page')
    for regle, ep in (('/blog/', 'blog_index'), ('/blog/categorie/<categorie>', 'blog_categorie'),
                      ('/blog/<slug>', 'blog_article')):
        app.add_url_rule(regle, ep, lambda **k: '')
    app.add_url_rule('/sitemap.xml', 'sitemap', lambda: '<urlset></urlset>')
    blog.enregistrer(app)
    app.url_build_error_handlers.append(lambda err, ep, vals: '/#' + ep)
    seo.enregistrer(app)
    return app.test_client()


@pytest.mark.parametrize('slug', sorted(PAGES_LOGICIEL))
def test_rendu(client, slug):
    r = client.get('/' + slug)
    assert r.status_code == 200, slug
    h = r.get_data(as_text=True)
    p = PAGES_LOGICIEL[slug]
    assert f'<title>{p["titre"]}' in h.replace('&#39;', "'").replace('&amp;', '&') or p['titre'].replace("'", '&#39;') in h
    assert h.count('<h1') == 1 and 'Toutes les solutions Egalyx' in h
    bloc = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1)
    types = {n['@type'] for n in json.loads(bloc)['@graph']}
    assert {'WebPage', 'SoftwareApplication', 'BreadcrumbList', 'FAQPage'} <= types


def test_anciennes_adresses_redirigees(client):
    for ancien, nouveau in ANCIENNES_ADRESSES.items():
        r = client.get('/' + ancien)
        assert r.status_code == 301 and r.headers['Location'].endswith('/' + nouveau)
        assert client.get('/' + nouveau).status_code == 200


def test_sitemap_contient_toutes_les_pages():
    """Le /sitemap.xml de app.py doit servir sitemap_base() : les 41 pages clés y figurent (et pas les anciennes adresses)."""
    src = open(os.path.join(RACINE, 'app.py'), encoding='utf-8').read()
    i = src.index("@app.route('/sitemap.xml')")
    assert 'return sitemap_base()' in src[i:i + 800]
    from flask import Flask as F
    from egalyx import seo
    with F(__name__).test_request_context('/sitemap.xml'):
        xml = seo.sitemap_base().get_data(as_text=True)
    for slug in seo_pages.ORDRE:
        assert f'/{slug}</loc>' in xml, slug
    for ancien in ANCIENNES_ADRESSES:
        assert f'/{ancien}</loc>' not in xml
