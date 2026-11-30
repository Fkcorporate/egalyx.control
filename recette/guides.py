"""Recette : section publique « Guides » (SEO).

Contenu (50 guides, thèmes, longueurs, liens internes), pages publiques sans connexion, codes 200 sans AUCUNE redirection,
balises (title, description, canonical, hreflang, Open Graph), données structurées valides (Article, FAQPage, Breadcrumb,
ItemList), HTML bien formé (un seul h1, ids uniques, pas de lien interne cassé), sitemap XML valide, robots.txt,
IndexNow, page introuvable en 404 noindex, pas de fuite de l'application (aucun menu de l'outil).
"""
import json
import os
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

os.environ['EGALYX_COLLECTE_AUTO'] = '0'
os.environ['EGALYX_INDEXNOW_CLE'] = 'egalyx-recette-0123456789'
import socle
from socle import Muet, appel
with Muet():
    A, ids = socle.preparer()
from egalyx import guides as G
from egalyx.guides_contenu import ARTICLES, THEMES

res = []


def verif(nom, cond, detail=''):
    res.append(bool(cond)); print('OK   ' if cond else 'ÉCHEC', nom, detail)


class Analyse(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1, self.ids, self.liens, self.jsonld, self._json, self.pile, self.erreurs = 0, [], [], [], False, [], []
        self.meta, self.canon, self.titre, self._titre = {}, None, '', False

    VIDES = {'meta', 'link', 'img', 'br', 'hr', 'input', 'source'}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in self.VIDES:
            self.pile.append(tag)
        if tag == 'h1':
            self.h1 += 1
        if a.get('id'):
            self.ids.append(a['id'])
        if tag == 'a' and a.get('href'):
            self.liens.append(a['href'])
        if tag == 'script' and a.get('type') == 'application/ld+json':
            self._json = True
        if tag == 'meta':
            self.meta[a.get('name') or a.get('property')] = a.get('content')
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canon = a.get('href')
        if tag == 'title':
            self._titre = True

    def handle_endtag(self, tag):
        if tag in self.VIDES:
            return
        if not self.pile or self.pile[-1] != tag:
            self.erreurs.append(f'</{tag}> inattendu (ouvert : {self.pile[-3:]})')
            if tag in self.pile:
                while self.pile and self.pile.pop() != tag:
                    pass
            return
        self.pile.pop()
        if tag == 'script':
            self._json = False
        if tag == 'title':
            self._titre = False

    def handle_data(self, d):
        if self._json:
            self.jsonld.append(d)
        if self._titre:
            self.titre += d


anonyme = A.app.test_client()
# l'adresse du site est figée en production (EGALYX_SITE) : ici, celle par défaut
SITE = G.site()

print('--- 1. Contenu')
slugs = [a['slug'] for a in ARTICLES]
verif('100 guides, adresses uniques', len(ARTICLES) == 100 and len(set(slugs)) == 100)
verif('8 thèmes, chaque guide dans un thème', len(THEMES) == 8 and all(a['theme'] in THEMES for a in ARTICLES))
verif('titres de 30 à 65 caractères', all(30 <= len(a['titre']) <= 65 for a in ARTICLES), [a['slug'] for a in ARTICLES if not 30 <= len(a['titre']) <= 65])
verif('descriptions de 110 à 165 caractères', all(110 <= len(a['description']) <= 165 for a in ARTICLES),
      [(a['slug'], len(a['description'])) for a in ARTICLES if not 110 <= len(a['description']) <= 165])
verif('titres et descriptions tous différents', len({a['titre'] for a in ARTICLES}) == 100 and len({a['description'] for a in ARTICLES}) == 100)
verif('au moins 3 sections, 3 questions de FAQ et 3 liens par guide', all(len(a['sections']) >= 3 and len(a['faq']) >= 3 and len(a['liens']) >= 3 for a in ARTICLES))
verif('au moins 300 mots de texte par guide', all(G._mots(a) >= 300 for a in ARTICLES), min(G._mots(a) for a in ARTICLES))
verif('aucun guide n’a la même adresse qu’un article du blog', not (set(slugs) & {f[:-5] for f in os.listdir(os.path.join(A.app.root_path, 'templates', 'blog'))}))

print('--- 2. Pages publiques, sans connexion ni redirection')
pages = ['/guides/', '/guides'] + [f'/guides/theme/{c}' for c in THEMES] + [f'/guides/{s}' for s in slugs]
codes = {p: anonyme.get(p).status_code for p in pages}
verif(f'{len(pages)} pages en 200, sans redirection, sans connexion', all(c == 200 for c in codes.values()), {p: c for p, c in codes.items() if c != 200})
r = anonyme.head('/guides/separation-des-taches-matrice')
verif('HEAD en 200 (robots)', r.status_code == 200)
r = anonyme.get('/guides/n-existe-pas')
verif('guide inconnu : 404 et noindex', r.status_code == 404 and 'noindex' in r.headers.get('X-Robots-Tag', '') and 'noindex' in r.data.decode())
verif('adresse avec / final : 404 propre (pas de redirection)', anonyme.get('/guides/separation-des-taches-matrice/').status_code == 404)
verif('en-tête de cache public', 'public' in anonyme.get('/guides/').headers.get('Cache-Control', ''))
verif('aucune page n’envoie Location (redirection)', not any(anonyme.get(p).headers.get('Location') for p in pages[:10]))

print('--- 3. Balises et HTML')
problemes, internes = [], set()
for p in pages:
    if p == '/guides':
        continue
    t = anonyme.get(p).data.decode()
    an = Analyse(); an.feed(t)
    canon_attendu = SITE + ('/guides/' if p == '/guides/' else p)
    if an.h1 != 1: problemes.append((p, 'h1', an.h1))
    if an.canon != canon_attendu: problemes.append((p, 'canonical', an.canon))
    if not an.meta.get('description') and p != '/guides/n-existe-pas': problemes.append((p, 'description'))
    if not an.titre.endswith('| Egalyx') or len(an.titre) > 80: problemes.append((p, 'title', an.titre))
    if len(an.ids) != len(set(an.ids)): problemes.append((p, 'ids en double'))
    if an.erreurs: problemes.append((p, 'balises', an.erreurs[:2]))
    if 'hreflang="fr"' not in t or 'og:title' not in t: problemes.append((p, 'hreflang/og'))
    for js in an.jsonld:
        try:
            json.loads(js)
        except ValueError as e:
            problemes.append((p, 'json-ld', str(e)))
    if not an.jsonld: problemes.append((p, 'pas de json-ld'))
    internes.update(h.split('#')[0] for h in an.liens if h.startswith('/'))
verif('chaque page : 1 seul h1, title, description, canonical, hreflang, Open Graph, JSON-LD valide, HTML bien imbriqué', not problemes, problemes[:6])
t = anonyme.get('/guides/approche-par-les-risques-lcb-ft').data.decode()
an = Analyse(); an.feed(t)
graphe = json.loads(an.jsonld[0])['@graph']
types = {g['@type'] for g in graphe}
verif('guide : données Article + BreadcrumbList + FAQPage', {'Article', 'BreadcrumbList', 'FAQPage'} <= types, types)
faq = next(g for g in graphe if g['@type'] == 'FAQPage')
verif('FAQPage : questions et réponses identiques à la page', all(q['name'] in t for q in faq['mainEntity']) and len(faq['mainEntity']) >= 3)
art = next(g for g in graphe if g['@type'] == 'Article')
verif('Article : titre, dates, auteur, éditeur, image, langue', all(art.get(k) for k in ('headline', 'datePublished', 'dateModified', 'author', 'publisher', 'image'))
      and art['inLanguage'] == 'fr-FR')
t = anonyme.get('/guides/').data.decode()
an = Analyse(); an.feed(t)
verif('sommaire : CollectionPage + ItemList de 100 guides', '"ItemList"' in t and len(json.loads(an.jsonld[0])['@graph'][1]['itemListElement']) == 100)
casses = {}
for h in sorted(internes):
    if h.startswith('/static/'):
        continue
    c = anonyme.get(h).status_code
    if c not in (200,):
        casses[h] = c
verif('liens internes : aucun lien cassé ni redirigé', not casses, casses)
verif('tableaux, encadrés et sommaire rendus', '<table>' in anonyme.get('/guides/taille-echantillon-test-controle').data.decode()
      and 'g-encadre' in anonyme.get('/guides/separation-des-taches-matrice').data.decode() and 'Sommaire' in t + anonyme.get('/guides/separation-des-taches-matrice').data.decode())
t = anonyme.get('/guides/separation-des-taches-matrice').data.decode()
verif('page légère : aucun script exécutable, aucune feuille de style externe', '<script>' not in t and '<script src' not in t and 'stylesheet' not in t)
verif('aucun élément de l’application (menu interne, compteur de notifications)', 'sidebar' not in t and 'notification' not in t.lower())
verif('poids de page raisonnable (< 60 Ko)', len(t.encode()) < 60_000, len(t.encode()))
verif('texte échappé : pas de HTML injecté depuis le contenu', '<strong>' in t and '&lt;strong' not in t)

print('--- 4. Sitemap, robots, IndexNow')
r = anonyme.get('/sitemap-guides.xml')
racine = ET.fromstring(r.data)
ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
locs = [u.find('s:loc', ns).text for u in racine.findall('s:url', ns)]
verif('sitemap-guides.xml : XML valide, 109 adresses (sommaire, 8 thèmes, 100 guides)', r.status_code == 200 and 'xml' in r.content_type and len(locs) == 109, len(locs))
verif('sitemap : adresses absolues sur le domaine canonique, toutes avec lastmod', all(l.startswith(SITE + '/guides') for l in locs)
      and all(u.find('s:lastmod', ns) is not None for u in racine.findall('s:url', ns)))
verif('sitemap : chaque adresse répond 200 (sans redirection)', all(anonyme.get(l[len(SITE):]).status_code == 200 for l in locs))
r = anonyme.get('/robots.txt')
verif('robots.txt : 200, déclare les deux sitemaps, n’interdit pas /guides', r.status_code == 200 and f'Sitemap: {SITE}/sitemap-guides.xml' in r.data.decode()
      and 'Disallow: /guides' not in r.data.decode() and 'Disallow: /\n' not in r.data.decode())
r = anonyme.get('/indexnow.txt')
verif('IndexNow : fichier de clé servi', r.status_code == 200 and r.data.decode() == 'egalyx-recette-0123456789')
verif('IndexNow : 109 adresses prêtes à envoyer', len(G.adresses()) == 109)
verif('commande « flask guides-indexnow » disponible', 'guides-indexnow' in A.app.cli.commands)

from egalyx.guides_contenu import VERS_SOLUTION
t = anonyme.get('/guides/base-incidents-pertes-operationnelles').data.decode()
verif('maillage : chaque guide pratique renvoie vers sa page logiciel (ancre mot-clé)', len(VERS_SOLUTION) == 50
      and 'href="/guides/logiciel-gestion-des-incidents"' in t and 'Logiciel de gestion des incidents</a>' in t)
t = anonyme.get('/guides/logiciel-gestion-des-incidents').data.decode()
verif('pages logiciels : appel à la démo et lien vers les tarifs', 'href="/contact"' in t and 'href="/tarifs"' in t)

print('--- 5. Aucun effet sur le reste')
verif('blog toujours en 200', anonyme.get('/blog/').status_code == 200)
verif('page d’accueil inchangée (pas de redirection ajoutée)', anonyme.get('/home').status_code == 200)

print(f'\n{sum(res)}/{len(res)} vérifications réussies')
