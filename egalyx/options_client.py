"""
egalyx/options_client.py — options réservées au super admin, organisation par organisation.

Une option n'est jamais activée par défaut et seul le super admin la coche (page « Options Egalyx » du client, liée depuis
la page « Modules »). Une option qui dépend d'un module n'a d'effet que si ce module est aussi attribué au client.
Stockage : ClientConfiguration.preferences['options_egalyx'] = {code: True/False}.

  - budget_pont_audit      : sur les résultats du contrôle budgétaire, « Créer des constats » dans une mission et
                             « Préparer une mission d'inspection » pour une direction (egalyx/budget_audit.py) ;
  - budget_tests_missions  : les 12 contrôles budgétaires dans l'analyse de données des missions d'audit
                             (jeu « Exécution budgétaire ») ;
  - vocabulaire_inspection : « audit » devient « inspection », « auditeur » devient « inspecteur »… dans les écrans
                             de l'organisation (les documents déjà produits ne changent pas).
"""
import re

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from egalyx.commun import est_super_admin, journaliser

bp = Blueprint('options_client', __name__, url_prefix='/super-admin/client')

# (code, libellé, description, modules requis) — l'option n'a d'effet que si TOUS les modules requis sont attribués
OPTIONS = [
    ('budget_pont_audit', 'Contrôle budgétaire → audit',
     'Sur les résultats du contrôle budgétaire : créer des constats dans une mission à partir des anomalies, et préparer une mission '
     'd’inspection pour une direction (avec ses anomalies à vérifier).', ('controle_budgetaire', 'audit')),
    ('budget_tests_missions', 'Contrôles budgétaires dans les missions',
     'Les 12 contrôles budgétaires deviennent disponibles dans l’analyse de données des missions d’audit (import « Exécution '
     'budgétaire »).', ('controle_budgetaire', 'analyse_donnees')),
    ('budget_pilotage', 'Exécution budgétaire dans le pilotage',
     'Une section « Exécution budgétaire » dans le rapport au comité (chiffres, programmes, anomalies, décisions attendues) et une '
     'carte dans le tableau de bord stratégique.', ('controle_budgetaire',)),
    ('budget_incidents', 'Anomalies budgétaires → incidents',
     'Sur les résultats du contrôle budgétaire : « Déclarer en incident » les anomalies cochées (fraude, double paiement…), '
     'qui suivent ensuite le circuit des incidents (escalade, résolution, plan d’action).', ('controle_budgetaire', 'incidents')),
    ('budget_formation', 'Anomalies budgétaires → formation',
     'Bouton « Former » sur une direction du contrôle budgétaire : campagne d’e-learning préremplie (direction, formation sur la '
     'chaîne de la dépense), reliée au contrôle.', ('controle_budgetaire', 'formation_conformite')),
    ('budget_notifications', 'Notifications du contrôle budgétaire',
     'Après chaque contrôle : notification aux gestionnaires du budget (nombre d’anomalies, dont élevées) et à chaque responsable '
     'de programme pour son programme.', ('controle_budgetaire',)),
    ('budget_assistant', 'Contrôle budgétaire dans l’assistant',
     'L’assistant répond aux questions sur l’exécution budgétaire (taux d’exécution, arriérés, anomalies par programme ou région), '
     'dans la limite de ce que la personne peut voir.', ('controle_budgetaire',)),
    ('budget_performance', 'Performance des programmes',
     'Objectifs et indicateurs de performance de chaque programme (référence, cible, réalisé), lecture croisée « exécution '
     'financière × performance × anomalies », projet de rapport annuel de performance en Word et export Excel.', ('controle_budgetaire',)),
    ('budget_maitrise_proposee', 'Proposition de note de maîtrise',
     'Pour les risques budgétaires : l’outil propose une note de maîtrise à partir des anomalies du dernier contrôle, des tests de '
     'contrôle et des incidents, avec son explication. La personne qui évalue décide ; une note différente doit être justifiée, et '
     'la note proposée, la note retenue et la justification sont tracées.', ('controle_budgetaire',)),
    ('budget_import_connecteur', 'Import de l’exécution depuis une source',
     'Lire l’export d’exécution budgétaire directement dans une source de l’analyse de données (serveur SFTP, lien https, '
     'SharePoint / OneDrive, Google Drive, base de données en lecture seule), en un clic ou chaque nuit (commande '
     '« flask budget-importer-sources »).', ('controle_budgetaire', 'analyse_donnees')),
    ('vocabulaire_inspection', 'Vocabulaire « Inspection »',
     'Dans les écrans de l’organisation, « audit interne » devient « inspection », « mission d’audit » « mission d’inspection », '
     '« auditeur » « inspecteur »… Les rapports PDF, exports et e-mails déjà produits ne changent pas.', ()),
]
PAR_CODE = {o[0]: o for o in OPTIONS}


def _m():
    import models
    return models


def options(cid):
    """{code: True/False} tel que choisi par le super admin (sans tenir compte des modules)."""
    if not cid:
        return {o[0]: False for o in OPTIONS}
    m = _m()
    conf = m.ClientConfiguration.query.filter_by(client_id=cid).first()
    choix = ((conf.preferences or {}) if conf else {}).get('options_egalyx') or {}
    return {o[0]: bool(choix.get(o[0])) for o in OPTIONS}


def _module_ok(cid, module):
    if not module:
        return True
    from egalyx.modules_client import module_ouvert
    return module_ouvert(cid, module)


def modules_manquants(cid, code):
    return [mod for mod in PAR_CODE[code][3] if not _module_ok(cid, mod)]


def active(cid, code):
    """L'option est-elle en vigueur pour cette organisation (cochée par le super admin et modules requis attribués) ?"""
    try:
        if not cid or code not in PAR_CODE or not options(cid).get(code):
            return False
        return not modules_manquants(cid, code)
    except Exception:  # noqa: BLE001
        return False


def definir(cid, choix):
    m = _m()
    conf = m.ClientConfiguration.query.filter_by(client_id=cid).first()
    if conf is None:
        conf = m.ClientConfiguration(client_id=cid, couleurs={}, preferences={})
        m.db.session.add(conf)
    prefs = dict(conf.preferences or {})
    prefs['options_egalyx'] = {o[0]: bool(choix.get(o[0])) for o in OPTIONS}
    conf.preferences = prefs
    try:
        m.marquer_json_modifie(conf, 'preferences')
    except Exception:  # noqa: BLE001
        pass


@bp.route('/<int:client_id>/options', methods=['GET', 'POST'])
@login_required
def page(client_id):
    if not est_super_admin(current_user):
        abort(403)
    m = _m()
    client = m.db.session.get(m.Client, client_id)
    if client is None:
        abort(404)
    if request.method == 'POST':
        choix = {o[0]: request.form.get(o[0]) == '1' for o in OPTIONS}
        definir(client_id, choix)
        journaliser('options_egalyx', choix, client_id=client_id)
        m.db.session.commit()
        flash(f'Options de {client.nom} enregistrées.', 'success')
        return redirect(url_for('options_client.page', client_id=client_id))
    from egalyx.modules_client import MODULES
    choix = options(client_id)
    lignes = [{'code': c, 'libelle': lib, 'description': d, 'modules': [MODULES[x][1] for x in mods if x in MODULES],
               'manquants': [MODULES[x][1] for x in modules_manquants(client_id, c) if x in MODULES], 'coche': choix[c]}
              for c, lib, d, mods in OPTIONS]
    return render_template('egalyx/options_client.html', client=client, lignes=lignes)


@bp.route('/options', methods=['GET'])
@login_required
def vue_generale():
    """Super admin : les options de toutes les organisations sur une page."""
    if not est_super_admin(current_user):
        abort(403)
    m = _m()
    clients = m.Client.query.order_by(m.Client.nom).all()
    lignes = []
    for cl in clients:
        choix = options(cl.id)
        etats = {}
        for c, *_r in OPTIONS:
            if not choix[c]:
                etats[c] = 'non'
            else:
                etats[c] = 'oui' if not modules_manquants(cl.id, c) else 'sans_effet'
        lignes.append({'client': cl, 'etats': etats, 'nb': sum(1 for v in etats.values() if v == 'oui')})
    return render_template('egalyx/options_vue_generale.html', lignes=lignes, OPTIONS=OPTIONS)


# ====================================================================== vocabulaire « Inspection »
_APOS = "[’']"
REMPLACEMENTS = [
    # expressions d'abord (les plus longues)
    (rf'\bAudits internes\b', 'Inspections'), (rf'\baudits internes\b', 'inspections'),
    (rf'\bAudit interne\b', 'Inspection'), (rf'\baudit interne\b', 'inspection'),
    (rf'\bMissions d({_APOS})audit\b', r'Missions d\1inspection'), (rf'\bmissions d({_APOS})audit\b', r'missions d\1inspection'),
    (rf'\bMission d({_APOS})audit\b', r'Mission d\1inspection'), (rf'\bmission d({_APOS})audit\b', r'mission d\1inspection'),
    (rf'\bRapports d({_APOS})audit\b', r'Rapports d\1inspection'), (rf'\brapports d({_APOS})audit\b', r'rapports d\1inspection'),
    (rf'\bRapport d({_APOS})audit\b', r'Rapport d\1inspection'), (rf'\brapport d({_APOS})audit\b', r'rapport d\1inspection'),
    (rf'\bProgramme d({_APOS})audit\b', r'Programme d\1inspection'), (rf'\bprogramme d({_APOS})audit\b', r'programme d\1inspection'),
    (rf'\bPlan d({_APOS})audit\b', r'Plan d\1inspection'), (rf'\bplan d({_APOS})audit\b', r'plan d\1inspection'),
    (rf'\bUnivers d({_APOS})audit\b', r'Univers d\1inspection'), (rf'\bunivers d({_APOS})audit\b', r'univers d\1inspection'),
    (rf'\bÉquipe d({_APOS})audit\b', r'Équipe d\1inspection'), (rf'\béquipe d({_APOS})audit\b', r'équipe d\1inspection'),
    (r'\bAudit continu\b', 'Inspection continue'), (r'\baudit continu\b', 'inspection continue'),
    (rf'\bNouvel audit\b', 'Nouvelle inspection'), (rf'\bnouvel audit\b', 'nouvelle inspection'),
    (r'\bUn audit\b', 'Une inspection'), (r'\bun audit\b', 'une inspection'), (r'\bCet audit\b', 'Cette inspection'),
    (r'\bcet audit\b', 'cette inspection'), (r'\bAucun audit\b', 'Aucune inspection'), (r'\baucun audit\b', 'aucune inspection'),
    (r'\bdu audit\b', 'de l’inspection'),
    # mots seuls (« comité d'audit » et « audité(s) » sont conservés)
    (r'\bAuditrices\b', 'Inspectrices'), (r'\bauditrices\b', 'inspectrices'), (r'\bAuditrice\b', 'Inspectrice'), (r'\bauditrice\b', 'inspectrice'),
    (r'\bAuditeurs\b', 'Inspecteurs'), (r'\bauditeurs\b', 'inspecteurs'), (r'\bAuditeur\b', 'Inspecteur'), (r'\bauditeur\b', 'inspecteur'),
    (r'\bAudits\b', 'Inspections'), (r"(?<!omité d[’'])\baudits\b", 'inspections'),
    (r'\bAUDIT\b', 'INSPECTION'), (r'\bAudit\b(?![ée])', 'Inspection'),
    (r"(?<!omité d[’'])\baudit\b(?![ée])", 'inspection'),
]
_REGLES = [(re.compile(a), b) for a, b in REMPLACEMENTS]
_DECOUPE = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<textarea\b.*?</textarea>|<pre\b.*?</pre>|<!--.*?-->|<[^>]+>)',
                      re.IGNORECASE | re.DOTALL)


def remplacer_texte(texte):
    for rx, rep in _REGLES:
        texte = rx.sub(rep, texte)
    return texte


def vocabulaire_html(html):
    """Remplace le vocabulaire dans le TEXTE affiché seulement : jamais dans les balises, attributs, scripts, styles,
    zones de saisie (le texte saisi par l'utilisateur ne doit pas être modifié à l'enregistrement) ni commentaires."""
    morceaux = _DECOUPE.split(html)
    return ''.join(x if (i % 2 == 1) else remplacer_texte(x) for i, x in enumerate(morceaux))


def _apres_requete(reponse):
    try:
        if (reponse.status_code != 200 or reponse.direct_passthrough or not reponse.mimetype == 'text/html'
                or not getattr(current_user, 'is_authenticated', False)):
            return reponse
        from egalyx.commun import client_id_courant
        cid = client_id_courant()
        if not cid or not active(cid, 'vocabulaire_inspection'):
            return reponse
        html = reponse.get_data(as_text=True)
        reponse.set_data(vocabulaire_html(html))
    except Exception:  # noqa: BLE001  — jamais bloquant
        pass
    return reponse


def enregistrer(app):
    app.register_blueprint(bp)
    app.after_request(_apres_requete)
    app.jinja_env.globals['option_egalyx'] = lambda code: active(_cid_courant(), code)


def _cid_courant():
    try:
        from egalyx.commun import client_id_courant
        return client_id_courant()
    except Exception:  # noqa: BLE001
        return None
