"""Les 200 articles SEO (egalyx/articles_seo) : qualité des données, pages générées à jour, publication progressive."""
import collections
import os
import re
import sys
from datetime import date

import pytest
from flask import Flask
from jinja2 import Environment, FileSystemLoader

from egalyx import articles_seo as seo
from egalyx import blog

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    import flask_login  # noqa: F401
except ImportError:          # banc de test sans Flask-Login : le module factice suffit (en dernier recours)
    sys.path.append(os.path.join(RACINE, 'tests', 'stubs'))
DOSSIER_BLOG = os.path.join(RACINE, 'templates', 'blog')
MARQUE = 'Page générée par egalyx/articles_seo'


@pytest.fixture(scope='module')
def articles():
    return seo.articles()


def test_deux_cents_articles_uniques(articles):
    assert len(articles) == 200
    slugs = [a['slug'] for a in articles]
    assert len(set(slugs)) == 200
    for champ in ('titre', 'h1', 'description'):
        doublons = [k for k, v in collections.Counter(a[champ] for a in articles).items() if v > 1]
        assert not doublons, (champ, doublons)


def test_pas_de_collision_avec_les_pages_existantes(articles):
    from egalyx.seo_pages import PAGES
    for a in articles:
        assert a['slug'] not in PAGES
        chemin = os.path.join(DOSSIER_BLOG, a['slug'] + '.html')
        # un article écrit à la main ne doit jamais être écrasé par le générateur
        assert MARQUE in open(chemin, encoding='utf-8').read(), a['slug']


def test_regles_seo(articles):
    for a in articles:
        assert re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', a['slug']) and len(a['slug']) <= 70, a['slug']
        assert len(a['titre']) <= 65, a['slug']
        assert 110 <= len(a['description']) <= 160, a['slug']
        assert a['h1'] and a['chapo'] and a['mots'], a['slug']
        assert a['categorie'] in blog.CAT, a['slug']
        assert a['cible'] in seo.CIBLES, a['slug']
        assert len(a['faq']) >= 2, a['slug']
        assert a['modules'] and all(m in seo.MODULES for m in a['modules']), a['slug']
        assert len(seo.texte_brut(a).split()) >= 280, a['slug']
        assert '## ' in a['corps'], a['slug']          # au moins un intertitre (sommaire)


def test_maillage_interne_valide(articles):
    connus = seo._titres_connus(RACINE)
    for a in articles:
        assert a['liens'], a['slug']
        for lien in a['liens']:
            assert lien != a['slug'] and lien in connus, (a['slug'], lien)


def test_pages_generees_a_jour(articles):
    """Le texte d'un lot modifié sans relancer le générateur est détecté."""
    connus = seo._titres_connus(RACINE)
    for a in articles:
        attendu = seo.rendre(a, connus)
        assert open(os.path.join(DOSSIER_BLOG, a['slug'] + '.html'), encoding='utf-8').read() == attendu, (
            a['slug'] + ' : relancer « python -m egalyx.articles_seo »')


def test_templates_compilent(articles):
    env = Environment(loader=FileSystemLoader(os.path.join(RACINE, 'templates')), extensions=['jinja2.ext.do'])
    for a in articles:
        env.get_template(f"blog/{a['slug']}.html")
        src = open(os.path.join(DOSSIER_BLOG, a['slug'] + '.html'), encoding='utf-8').read()
        assert '"@type": "FAQPage"' in src or '"@type":"FAQPage"' in src, a['slug']
        assert '/home#contact' in src, a['slug']


def test_calendrier_de_publication(articles):
    dates = [a['date'] for a in articles]
    assert dates == sorted(dates)
    assert dates.count(seo.DEBUT.isoformat()) == seo.PREMIERE_VAGUE
    assert len(set(dates[seo.PREMIERE_VAGUE:])) == len(articles) - seo.PREMIERE_VAGUE   # puis un par jour


class _Jour(date):
    valeur = date(2026, 12, 6)

    @classmethod
    def today(cls):
        return cls.valeur


@pytest.fixture()
def app_blog(monkeypatch):
    monkeypatch.setattr(blog, 'date', _Jour)
    app = Flask(__name__, root_path=RACINE, template_folder=os.path.join(RACINE, 'templates'))
    app.config['TESTING'] = True
    for regle, ep in (('/blog/', 'blog_index'), ('/blog/categorie/<categorie>', 'blog_categorie'),
                      ('/blog/<slug>', 'blog_article')):
        app.add_url_rule(regle, ep, lambda **k: '')
    app.add_url_rule('/sitemap.xml', 'sitemap', lambda: '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"></urlset>')
    blog.enregistrer(app)
    return app


def test_articles_futurs_invisibles(app_blog, articles):
    _Jour.valeur = date(2026, 12, 6)                    # veille de la première vague
    publies = {a['slug'] for a in blog.catalogue(app_blog)}
    assert not publies & {a['slug'] for a in articles}
    assert len(blog.programmes(app_blog)) >= 200
    client = app_blog.test_client()
    assert client.get('/blog/' + articles[0]['slug']).status_code == 404
    assert articles[0]['slug'] not in client.get('/sitemap.xml').get_data(as_text=True)


def test_publication_progressive(app_blog, articles):
    _Jour.valeur = date(2026, 12, 7)                    # première vague
    publies = {a['slug'] for a in blog.catalogue(app_blog)}
    assert {a['slug'] for a in articles[:seo.PREMIERE_VAGUE]} <= publies
    assert articles[seo.PREMIERE_VAGUE]['slug'] not in publies
    plan = app_blog.test_client().get('/sitemap.xml').get_data(as_text=True)
    assert articles[0]['slug'] in plan and articles[seo.PREMIERE_VAGUE]['slug'] not in plan
    _Jour.valeur = date(2027, 12, 31)                   # tout est publié
    assert {a['slug'] for a in articles} <= {a['slug'] for a in blog.catalogue(app_blog)}


def test_lecture_par_le_blog(app_blog, articles):
    _Jour.valeur = date(2027, 12, 31)
    lus = {a['slug']: a for a in blog.catalogue(app_blog)}
    for a in articles:
        lu = lus[a['slug']]
        assert lu['description'] == a['description'], a['slug']   # jamais tronquée
        assert lu['categorie'] == a['categorie'] and lu['date'] == a['date'], a['slug']
        assert lu['h1'] == a['h1'], a['slug']
