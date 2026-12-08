"""
egalyx/excellence — modules « excellence », tous SUR ACTIVATION du super admin (fermés par défaut, client par client) :

  chiffrage_risques        pertes possibles en montant (simulation), appétence en montant, « et si » d'un plan
  objectifs_strategiques   objectifs de la direction reliés aux risques qui les menacent
  diagnostic_express       questionnaire PME → cartographie, contrôles, plan d'action, KRI préparés
  assurance_combinee       qui donne une assurance sur quoi (trous, chevauchements), calculé depuis l'existant
  rapports_reglementaires  rapport annuel UMOA / rapport du conseil CIMA / rapport COBAC pré-remplis, export Word
  releves_terrain          saisie sur téléphone sans réseau (inventaire de caisse, constat, visite), envoi différé
  portail_tiers            lien personnel : le tiers remplit son questionnaire et dépose ses pièces
  messagerie_equipe        notifications existantes recopiées dans Teams / Slack

Règles communes :
  - un module non attribué n'existe pas pour l'organisation : menus absents, pages en 404 ;
  - aucune donnée existante n'est modifiée par ces modules (tables nouvelles, ou lecture seule) ; le diagnostic express
    crée une NOUVELLE cartographie, il n'en modifie jamais une existante ;
  - le super admin peut tout consulter pour l'organisation qu'il regarde ; l'administrateur de l'organisation a tous
    les droits des modules ouverts ; les autres utilisateurs selon leurs permissions.
"""
from functools import wraps

from flask import abort, redirect, request, url_for
from flask_login import current_user

from egalyx.commun import client_id_courant, est_super_admin

CODES = ('chiffrage_risques', 'objectifs_strategiques', 'diagnostic_express', 'assurance_combinee',
         'rapports_reglementaires', 'releves_terrain', 'portail_tiers', 'messagerie_equipe')


def _m():
    import models
    return models


def module_actif(cid, code):
    from egalyx.modules_client import module_sur_activation_actif
    m = _m()
    client = m.db.session.get(m.Client, cid) if cid else None
    return client is not None and module_sur_activation_actif(client, code)


def _admin_org(u):
    return getattr(u, 'role', None) == 'admin' or bool(getattr(u, 'is_client_admin', False))


def peut(code, *perms, u=None, cid=None):
    """Le module est ouvert pour l'organisation ET (super admin, administrateur de l'organisation, ou une des permissions)."""
    u = u or current_user
    if not getattr(u, 'is_authenticated', False):
        return False
    cid = cid or client_id_courant()
    if not cid or not module_actif(cid, code):
        return False
    if est_super_admin(u) or _admin_org(u):
        return True
    return any(u.has_permission(p) for p in perms)


def garde(code, *perms):
    """Organisation courante si l'accès est permis ; 404 si le module n'est pas attribué, 403 sinon."""
    cid = client_id_courant()
    if not cid or not module_actif(cid, code):
        abort(404)
    if not peut(code, *perms, cid=cid):
        abort(403)
    return cid


def requis(code, *perms):
    def deco(f):
        @wraps(f)
        def enveloppe(*a, **k):
            if not getattr(current_user, 'is_authenticated', False):
                if request.path.startswith(('/terrain/api/',)) or request.is_json:
                    abort(401)
                try:
                    return redirect(url_for('login', next=request.full_path))
                except Exception:  # noqa: BLE001
                    abort(401)
            return f(garde(code, *perms), *a, **k)
        return enveloppe
    return deco


def visible(code, *perms):
    try:
        return peut(code, *perms)
    except Exception:  # noqa: BLE001
        return False


def preferences(cid, cle, defaut=None):
    m = _m()
    conf = m.ClientConfiguration.query.filter_by(client_id=cid).first() if cid else None
    r = dict(defaut or {})
    r.update(((conf.preferences or {}) if conf else {}).get(cle) or {})
    return r


def enregistrer_preferences(cid, cle, valeurs):
    """Range des réglages dans ClientConfiguration.preferences[cle] (sans commit)."""
    m = _m()
    conf = m.ClientConfiguration.query.filter_by(client_id=cid).first()
    if conf is None:
        conf = m.ClientConfiguration(client_id=cid, couleurs={}, preferences={})
        m.db.session.add(conf)
    prefs = dict(conf.preferences or {})
    prefs[cle] = valeurs
    conf.preferences = prefs
    try:
        m.marquer_json_modifie(conf, 'preferences')
    except Exception:  # noqa: BLE001
        pass
    return conf


def devise(cid):
    """Symbole de la devise de l'organisation (réglage existant : egalyx/localisation.py)."""
    try:
        from egalyx.localisation import devise as _devise
        return _devise(cid)
    except Exception:  # noqa: BLE001
        return 'FCFA'


def montant(x, dev=''):
    """12 500 000 FCFA (espaces fines) ; — si vide."""
    if x is None:
        return '—'
    try:
        v = float(x)
    except (TypeError, ValueError):
        return str(x)
    if abs(v) >= 1e9:
        s = f'{v / 1e9:,.1f}'.replace(',', ' ').replace('.', ',') + ' Md'
    elif abs(v) >= 1e6:
        s = f'{v / 1e6:,.0f}'.replace(',', ' ') + ' M'
    else:
        s = f'{v:,.0f}'.replace(',', ' ')
    return f'{s} {dev}'.strip()


def risques_actifs(cid):
    m = _m()
    return [r for r in m.Risque.query.filter_by(client_id=cid).all()
            if not getattr(r, 'is_archived', False) and (getattr(r, 'statut', 'actif') or 'actif') not in ('archive', 'inactif')]


def score_risque(r):
    """Criticité courante (net si évalué, sinon cotation de la fiche)."""
    for a in ('dernier_score_risque', 'score_risque'):
        v = getattr(r, a, None)
        if isinstance(v, (int, float)):
            return float(v)
    return None


MENTIONS_DEFAUT = 'Connexion chiffrée • Double authentification • Données cloisonnées par organisation'


def mentions_confiance():
    """Ligne « confiance » du pied de page du site : uniquement des faits vérifiables. Une certification obtenue
    (ISO 27001, SOC 2…) s'ajoute par la variable EGALYX_MENTIONS_CONFIANCE, réglée par le propriétaire du site."""
    import os
    return (os.environ.get('EGALYX_MENTIONS_CONFIANCE') or MENTIONS_DEFAUT).strip()


def enregistrer(app):
    from egalyx.excellence import (assurance, chiffrage, diagnostic, diagnostic_public, messagerie, objectifs, portail_tiers,
                                   rapports, terrain)
    for mod in (chiffrage, objectifs, diagnostic, diagnostic_public, assurance, rapports, terrain, portail_tiers, messagerie):
        mod.enregistrer(app)
    app.jinja_env.globals['excellence_visible'] = visible
    app.jinja_env.globals['mentions_confiance'] = mentions_confiance
    app.jinja_env.globals['excellence_montant'] = montant
    with app.app_context():
        try:
            m = _m()
            for t in (m.QuantificationRisque, m.ObjectifStrategique, m.RapportReglementaire, m.InvitationTiers,
                      m.PieceInvitationTiers, m.ReleveTerrain, m.PhotoReleveTerrain):
                t.__table__.create(m.db.engine, checkfirst=True)
        except Exception:  # noqa: BLE001
            pass
