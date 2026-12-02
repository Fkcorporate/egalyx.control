"""
egalyx/organigramme_gouvernance.py — niveau de gouvernance entre le nom de l'entreprise et les directions.

Dans l'organigramme, entre l'entreprise (logo + nom) et la grille des directions, on peut afficher :
  - 1 à 3 niveaux de gouvernance empilés : Conseil d'administration, Direction générale, Comité de direction…
    (intitulé, titre du responsable, nom du responsable, style plein ou contour) ;
  - des fonctions rattachées de part et d'autre d'un de ces niveaux (en général la Direction générale) :
    Audit interne, Contrôle de gestion, Conformité, Secrétariat général… (4 au plus de chaque côté) ;
  - les Pôles / Filiales en vraie rangée : les directions sont regroupées sous leur pôle au lieu d'afficher
    le pôle en simple étiquette sur chaque direction.

Rendu identique à l'écran (et donc dans l'export PNG / l'impression) et dans l'export PDF.
Paramétrage : Organigramme > Personnaliser > « Niveau de gouvernance » (désactivé par défaut).
Stockage : ClientConfiguration.preferences['organigramme_gouvernance'] (base de données, sans migration).
"""
import logging
import re

from flask import g, has_request_context

journal = logging.getLogger('egalyx.organigramme_gouvernance')

CLE = 'organigramme_gouvernance'
MAX_NIVEAUX = 3
MAX_RATTACHEES = 4
STYLES = ('plein', 'contour')
LONGUEURS = {'intitule': 80, 'fonction': 80, 'responsable': 80}
EXEMPLES_NIVEAUX = [
    {'intitule': "Conseil d'administration", 'fonction': 'Président(e) du conseil', 'style': 'contour'},
    {'intitule': 'Direction générale', 'fonction': 'Directeur(trice) général(e)', 'style': 'plein'},
    {'intitule': 'Comité de direction', 'fonction': '', 'style': 'contour'},
]
EXEMPLES_RATTACHEES = ['Audit interne', 'Contrôle de gestion', 'Conformité', 'Secrétariat général',
                       'Gestion des risques', 'Communication', 'Juridique', 'Qualité']
DEFAUT = {'actif': False, 'niveaux': [], 'gauche': [], 'droite': [], 'rattache_a': -1, 'poles_en_rangee': False}


def _m():
    import models
    return models


def _txt(v, cle):
    v = re.sub(r'\s+', ' ', str(v or '')).strip()
    return v[:LONGUEURS[cle]]


def normaliser(brut):
    brut = brut if isinstance(brut, dict) else {}
    r = dict(DEFAUT)
    r['actif'] = bool(brut.get('actif'))
    niveaux = []
    for n in (brut.get('niveaux') or [])[:MAX_NIVEAUX]:
        if not isinstance(n, dict):
            continue
        it = _txt(n.get('intitule'), 'intitule')
        if not it:
            continue
        niveaux.append({'intitule': it, 'fonction': _txt(n.get('fonction'), 'fonction'),
                        'responsable': _txt(n.get('responsable'), 'responsable'),
                        'style': n.get('style') if n.get('style') in STYLES else 'plein'})
    r['niveaux'] = niveaux
    for cote in ('gauche', 'droite'):
        lst = []
        for f in (brut.get(cote) or [])[:MAX_RATTACHEES]:
            if isinstance(f, dict) and _txt(f.get('intitule'), 'intitule'):
                lst.append({'intitule': _txt(f.get('intitule'), 'intitule'), 'responsable': _txt(f.get('responsable'), 'responsable')})
        r[cote] = lst
    try:
        idx = int(brut.get('rattache_a', -1))
    except (TypeError, ValueError):
        idx = -1
    # -1 = dernier niveau ; un indice hors limites retombe sur le dernier niveau
    r['rattache_a'] = idx if 0 <= idx < len(niveaux) else (len(niveaux) - 1 if niveaux else -1)
    r['poles_en_rangee'] = bool(brut.get('poles_en_rangee'))
    return r


def lire(cid=None):
    if cid is None:
        try:
            from egalyx.commun import client_id_courant
            cid = client_id_courant()
        except Exception:  # noqa: BLE001
            cid = None
    if not cid:
        return normaliser({})
    cache = g.setdefault('_eg_orga_gouv', {}) if has_request_context() else {}
    if cid in cache:
        return cache[cid]
    brut = {}
    try:
        conf = _m().ClientConfiguration.query.filter_by(client_id=cid).first()
        brut = ((conf.preferences or {}).get(CLE) if conf else None) or {}
    except Exception as e:  # noqa: BLE001
        journal.info('Réglage gouvernance illisible pour %s : %s', cid, e)
    r = normaliser(brut)
    cache[cid] = r
    return r


def visible(r):
    """Le bloc s'affiche s'il est activé et contient au moins un niveau ou une fonction rattachée."""
    return bool(r.get('actif')) and bool(r.get('niveaux') or r.get('gauche') or r.get('droite'))


def depuis_formulaire(form):
    """Champs : gouv_actif, gouv_poles, gouv_rattache_a, niveau_{intitule,fonction,responsable,style}_1..3,
    {gauche,droite}_{intitule,responsable}_1..4."""
    brut = {
        'actif': form.get('gouv_actif') == '1',
        'poles_en_rangee': form.get('gouv_poles') == '1',
        'rattache_a': form.get('gouv_rattache_a', -1),
        'niveaux': [{'intitule': form.get(f'niveau_intitule_{i}', ''), 'fonction': form.get(f'niveau_fonction_{i}', ''),
                     'responsable': form.get(f'niveau_responsable_{i}', ''), 'style': form.get(f'niveau_style_{i}', 'plein')}
                    for i in range(1, MAX_NIVEAUX + 1)],
    }
    # l'indice de rattachement désigne une ligne du formulaire : on le recale sur les niveaux réellement remplis
    try:
        ligne = int(brut['rattache_a'])
    except (TypeError, ValueError):
        ligne = -1
    remplis = [i for i, n in enumerate(brut['niveaux']) if (n['intitule'] or '').strip()]
    brut['rattache_a'] = remplis.index(ligne) if ligne in remplis else -1
    for cote in ('gauche', 'droite'):
        brut[cote] = [{'intitule': form.get(f'{cote}_intitule_{i}', ''), 'responsable': form.get(f'{cote}_responsable_{i}', '')}
                      for i in range(1, MAX_RATTACHEES + 1)]
    return normaliser(brut)


def enregistrer_reglage(cid, form):
    m = _m()
    r = depuis_formulaire(form)
    conf = m.ClientConfiguration.query.filter_by(client_id=cid).first()
    if conf is None:
        conf = m.ClientConfiguration(client_id=cid, couleurs={}, preferences={})
        m.db.session.add(conf)
    prefs = dict(conf.preferences or {})
    prefs[CLE] = r
    conf.preferences = prefs          # nouvel objet : la colonne JSON est bien enregistrée
    if has_request_context():
        g.pop('_eg_orga_gouv', None)
    return r


def groupes_poles(directions, r=None):
    """Directions regroupées sous leur pôle : [(pole ou None, [directions]), …].
    Liste vide si l'option est coupée ou si aucune direction n'a de pôle (affichage habituel)."""
    r = r if r is not None else lire()
    if not (r.get('actif') and r.get('poles_en_rangee')):
        return []
    directions = list(directions or [])
    if not any(getattr(d, 'pole', None) for d in directions):
        return []
    ordre, groupes = [], {}
    for d in directions:
        p = getattr(d, 'pole', None)
        if p is not None and getattr(p, 'is_archived', False):
            p = None
        cle = getattr(p, 'id', None) if p is not None else None
        if cle not in groupes:
            groupes[cle] = (p, [])
            ordre.append(cle)
        groupes[cle][1].append(d)
    avec = sorted((k for k in ordre if k is not None), key=lambda k: (getattr(groupes[k][0], 'nom', '') or '').lower())
    res = [groupes[k] for k in avec]
    if None in groupes:                 # directions sans pôle : rattachées directement, en dernier
        res.append(groupes[None])
    return res


def noms_utilisateurs(cid=None):
    """Noms proposés dans les champs « responsable » (saisie libre possible)."""
    try:
        from egalyx.commun import client_id_courant
        cid = cid or client_id_courant()
        if not cid:
            return []
        q = _m().User.query.filter_by(client_id=cid)
        if hasattr(_m().User, 'is_active'):
            q = q.filter_by(is_active=True)
        noms = set()
        for u in q.limit(500).all():
            nom = (getattr(u, 'nom_complet', None) or '').strip() if not callable(getattr(u, 'nom_complet', None)) else ''
            noms.add(nom or u.username)
        return sorted(n for n in noms if n)
    except Exception:  # noqa: BLE001
        return []


def enregistrer(app):
    app.jinja_env.globals['orga_gouvernance'] = lire
    app.jinja_env.globals['orga_gouvernance_visible'] = visible
    app.jinja_env.globals['orga_groupes_poles'] = groupes_poles
    app.jinja_env.globals['orga_noms_utilisateurs'] = noms_utilisateurs
    app.jinja_env.globals['orga_gouv_max'] = {'niveaux': MAX_NIVEAUX, 'rattachees': MAX_RATTACHEES}
    app.jinja_env.globals['orga_gouv_exemples'] = {'niveaux': EXEMPLES_NIVEAUX, 'rattachees': EXEMPLES_RATTACHEES}
