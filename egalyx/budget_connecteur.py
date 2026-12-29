"""
egalyx/budget_connecteur.py — importer l'export d'exécution budgétaire depuis une source de données (option super admin
« budget_import_connecteur », éteinte par défaut ; il faut aussi le module « Analyse de données », où les sources sont déclarées).

Les sources sont celles de l'analyse de données (serveur SFTP, lien https d'export, SharePoint / OneDrive, Google Drive, base de
données en lecture seule). On indique une fois où se trouve l'export (chemin, adresse, identifiant de fichier ou requête SELECT) :
c'est retenu, et l'import se relance en un clic, ou chaque nuit par la commande « flask budget-importer-sources ».
Le fichier lu suit exactement le même chemin qu'un fichier déposé à la main : empreinte, correspondance des colonnes, 12 contrôles.
"""
import copy
import logging
from datetime import date

import click
from flask import abort, flash, redirect, request, url_for
from flask_login import current_user, login_required

from egalyx import budget
from egalyx.budget import bp
from egalyx.commun import journaliser

journal = logging.getLogger(__name__)
CODE_OPTION = 'budget_import_connecteur'
JEU = 'execution_budgetaire'
# type d'emplacement attendu selon le connecteur : clé dans « extractions » et libellé du champ
EMPLACEMENT = {'requete': ('requete', 'Requête SELECT (lecture seule)'), 'chemin': ('chemin', 'Chemin du fichier sur la source'),
               'url': ('url', 'Adresse https du fichier exporté'), 'fichier': ('fichier', 'Identifiant ou lien du fichier')}


def _m():
    import models
    return models


def option_active(cid):
    try:
        from egalyx import options_client
        return options_client.active(cid, CODE_OPTION)
    except Exception:  # noqa: BLE001
        return False


def sources_compatibles(cid):
    """Sources actives de l'organisation dont le connecteur peut lire un fichier ou une requête (pas les API comptables)."""
    from egalyx import analyse_connecteurs as ac
    m = _m()
    out = []
    for s in m.SourceAnalyse.query.filter_by(client_id=cid, actif=True).order_by(m.SourceAnalyse.nom).all():
        c = ac.PAR_CODE.get(s.connecteur)
        if c and c.get('extraction') in EMPLACEMENT:
            out.append((s, c))
    return out


def contexte(cid=None):
    """Pour la page du contrôle budgétaire : None si l'option est éteinte, sinon les sources et le dernier réglage."""
    try:
        from egalyx.commun import client_id_courant
        cid = cid or client_id_courant()
        if not cid or not option_active(cid):
            return None
        r = budget.reglages_org(cid)
        return {'sources': [(s, c, EMPLACEMENT[c['extraction']][1]) for s, c in sources_compatibles(cid)],
                'source_id': r.get('source_id'), 'emplacement': r.get('source_emplacement') or ''}
    except Exception:  # noqa: BLE001
        return None


def lire_source(source, emplacement):
    """(octets, nom du fichier) lus dans la source. ErreurSource si la lecture échoue (message sans secret)."""
    from egalyx import analyse_connecteurs as ac
    from egalyx import analyse_sources as asrc
    c = ac.PAR_CODE.get(source.connecteur)
    if c is None or c.get('extraction') not in EMPLACEMENT:
        raise ac.ErreurSource('Cette source ne peut pas fournir un fichier d’exécution.')
    cle = EMPLACEMENT[c['extraction']][0]
    p = copy.deepcopy(source.parametres or {})
    p.setdefault('extractions', {})[JEU] = {cle: emplacement}
    ext = c['f'](p, asrc.secrets_de(source), JEU, None, None)
    if ext.secrets_a_jour:
        asrc._maj_secrets(source, ext.secrets_a_jour)
    octets = ext.en_octets()
    if not octets:
        raise ac.ErreurSource('La source n’a renvoyé aucune donnée.')
    if len(octets) > budget.TAILLE_MAX:
        raise ac.ErreurSource('Fichier trop volumineux (25 Mo au maximum).')
    return octets, ext.nom_fichier(source.connecteur, JEU)


def importer_depuis(cid, source, emplacement, exercice=None, date_extraction=None, auteur=None):
    """Crée l'import et lance le contrôle si les colonnes sont reconnues. Renvoie (import, contrôlé ?)."""
    octets, nom = lire_source(source, emplacement)
    imp = budget.creer_import(cid, octets, nom, exercice, date_extraction or date.today(),
                              origine={'source': source.nom, 'connecteur': source.connecteur})
    if budget._bm().manquants(imp.correspondance or {}):
        return imp, False
    budget.analyser(imp, getattr(auteur, 'id', None))
    journaliser('budget_controle', {'import': imp.id, 'lignes': imp.nb_lignes, 'anomalies': imp.nb_anomalies, 'source': source.nom},
                client_id=cid)
    return imp, True


@bp.route('/importer-source', methods=['POST'])
@login_required
def importer_source():
    from egalyx import analyse_connecteurs as ac
    cid = budget._cid(gestion=True)
    if not option_active(cid):
        abort(404)
    m = _m()
    sid = request.form.get('source_id', type=int)
    source = m.db.session.get(m.SourceAnalyse, sid) if sid else None
    if source is None or source.client_id != cid or not source.actif:
        abort(404)
    emplacement = (request.form.get('emplacement') or '').strip()[:4000]
    if not emplacement:
        flash('Indiquez où se trouve l’export dans la source (chemin, adresse ou requête).', 'warning')
        return redirect(url_for('budget.accueil'))
    r = budget.reglages_org(cid)
    r.update(source_id=source.id, source_emplacement=emplacement)
    budget.enregistrer_reglages_org(cid, r)
    try:
        imp, controle = importer_depuis(cid, source, emplacement, request.form.get('exercice', type=int),
                                        request.form.get('date_extraction') or None, current_user)
    except (ac.ErreurSource, ValueError) as e:
        m.db.session.commit()                     # le réglage (source, emplacement) est gardé même si la lecture échoue
        journaliser('budget_import_source_echec', {'source': source.nom, 'message': str(e)[:300]}, client_id=cid, valider=True)
        flash(f'{source.nom} : {e}', 'warning')
        return redirect(url_for('budget.accueil'))
    m.db.session.commit()
    if not controle:
        flash(f'Export lu dans « {source.nom} ». Associez les colonnes avant de lancer le contrôle.', 'info')
        return redirect(url_for('budget.colonnes', imp_id=imp.id))
    try:
        from egalyx import budget_suites
        budget_suites.notifier_controle(imp, current_user.id)
        m.db.session.commit()
    except Exception as e:  # noqa: BLE001
        journal.warning('Contrôle budgétaire : notifications non envoyées (%r)', e)
    flash(f'Export lu dans « {source.nom} » : {imp.nb_lignes} ligne(s) contrôlée(s), {imp.nb_anomalies} anomalie(s).', 'success')
    return redirect(url_for('budget.resultat', imp_id=imp.id))


def importer_toutes(aujourdhui=None):
    """Pour la commande planifiée : chaque organisation qui a l'option et une source retenue. Renvoie [(organisation, message)]."""
    from egalyx import analyse_connecteurs as ac
    m = _m()
    out = []
    for conf in m.ClientConfiguration.query.all():
        cid = conf.client_id
        r = ((conf.preferences or {}).get('controle_budgetaire') or {})
        if not r.get('source_id') or not r.get('source_emplacement') or not option_active(cid):
            continue
        source = m.db.session.get(m.SourceAnalyse, r['source_id'])
        if source is None or source.client_id != cid or not source.actif:
            out.append((cid, 'source introuvable ou désactivée'))
            continue
        try:
            imp, controle = importer_depuis(cid, source, r['source_emplacement'], None, aujourdhui or date.today())
            m.db.session.commit()
            out.append((cid, f'{imp.nb_lignes or 0} ligne(s), {imp.nb_anomalies or 0} anomalie(s)' if controle else 'colonnes à associer'))
        except (ac.ErreurSource, ValueError) as e:
            m.db.session.rollback()
            out.append((cid, f'échec : {e}'))
        except Exception as e:  # noqa: BLE001
            m.db.session.rollback()
            out.append((cid, f'échec : {type(e).__name__}'))
    return out


def enregistrer_cli(app):
    @app.cli.command('budget-importer-sources')
    def _cli():
        """Importe et contrôle l'exécution budgétaire de chaque organisation depuis sa source retenue (à planifier chaque nuit)."""
        for cid, msg in importer_toutes():
            print(f'Organisation {cid} : {msg}')
