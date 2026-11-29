#!/usr/bin/env python3
"""
Installe la section « Guides » (SEO) dans le projet Egalyx, sans toucher au reste.

    python3 installer_guides.py /chemin/vers/le/projet            installer
    python3 installer_guides.py /chemin/vers/le/projet --retirer  retirer (marche arrière)

- Copie egalyx/guides.py, egalyx/guides_contenu/, templates/guides/, recette/guides.py (anciennes versions gardées
  dans <projet>/sauvegarde_guides_<date>/ si elles existent).
- Ajoute UNE ligne d'enregistrement dans egalyx/__init__.py, juste après celle du blog (si elle n'y est pas déjà).
- Vérifie que tout se compile.
"""
import os
import py_compile
import shutil
import sys
from datetime import datetime

ICI = os.path.dirname(os.path.abspath(__file__))
FICHIERS = sorted(os.path.relpath(os.path.join(r, f), ICI).replace(os.sep, '/')
                  for r, _d, fs in os.walk(ICI) for f in fs
                  if f not in ('installer_guides.py', 'A_LIRE_GUIDES_SEO.txt') and not f.endswith('.pyc') and '__pycache__' not in r)
LIGNE = ("    from egalyx import guides\n"
         "    guides.enregistrer(app)                 # guides publics (/guides/), sitemap-guides.xml, robots.txt, IndexNow\n")
REPERE = 'blog.enregistrer(app)'


def projet_valide(p):
    return os.path.isfile(os.path.join(p, 'app.py')) and os.path.isfile(os.path.join(p, 'egalyx', '__init__.py'))


def installer(projet):
    sauvegarde = os.path.join(projet, 'sauvegarde_guides_' + datetime.now().strftime('%Y%m%d_%H%M%S'))
    for rel in FICHIERS:
        src, dst = os.path.join(ICI, rel), os.path.join(projet, rel)
        if os.path.exists(dst):
            os.makedirs(os.path.dirname(os.path.join(sauvegarde, rel)), exist_ok=True)
            shutil.copy2(dst, os.path.join(sauvegarde, rel))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
    init = os.path.join(projet, 'egalyx', '__init__.py')
    texte = open(init, encoding='utf-8').read()
    if 'guides.enregistrer(app)' in texte:
        print('egalyx/__init__.py : enregistrement déjà présent.')
    else:
        lignes = texte.splitlines(keepends=True)
        pos = next((i for i, l in enumerate(lignes) if REPERE in l), None)
        if pos is None:
            print("ATTENTION : ligne du blog introuvable dans egalyx/__init__.py. Ajoutez à la main, dans la fonction qui "
                  "enregistre les modules :\n" + LIGNE)
            return False
        os.makedirs(sauvegarde, exist_ok=True)
        shutil.copy2(init, os.path.join(sauvegarde, '__init__.py'))
        lignes.insert(pos + 1, LIGNE)
        open(init, 'w', encoding='utf-8').write(''.join(lignes))
        print('egalyx/__init__.py : enregistrement des guides ajouté après celui du blog.')
    for rel in [f for f in FICHIERS if f.endswith('.py')] + ['egalyx/__init__.py']:
        py_compile.compile(os.path.join(projet, rel), doraise=True)
    for racine, dossiers, _f in os.walk(os.path.join(projet, 'egalyx')):
        if os.path.basename(racine) == '__pycache__':
            shutil.rmtree(racine, ignore_errors=True)
    print(f'Installation terminée : {len(FICHIERS)} fichiers. Redémarrez complètement le serveur.')
    return True


def retirer(projet):
    init = os.path.join(projet, 'egalyx', '__init__.py')
    texte = open(init, encoding='utf-8').read()
    if LIGNE in texte:
        open(init, 'w', encoding='utf-8').write(texte.replace(LIGNE, '', 1))
        print('egalyx/__init__.py : enregistrement des guides retiré.')
    for rel in FICHIERS:
        p = os.path.join(projet, rel)
        if os.path.exists(p):
            os.remove(p)
    for d in ('egalyx/guides_contenu', 'templates/guides'):
        shutil.rmtree(os.path.join(projet, d), ignore_errors=True)
    print('Guides retirés. Pensez à « git add -A » puis commit, et redémarrez le serveur.')


if __name__ == '__main__':
    if len(sys.argv) < 2 or not projet_valide(os.path.abspath(sys.argv[1])):
        print(__doc__)
        sys.exit(1)
    p = os.path.abspath(sys.argv[1])
    retirer(p) if '--retirer' in sys.argv else sys.exit(0 if installer(p) else 1)
