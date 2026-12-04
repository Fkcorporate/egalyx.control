"""Recette du 04/12/2026 : contrôles statiques qui empêchent le retour des anomalies corrigées.

- aucun nom indéfini dans egalyx/, sections/ et dans les routes atteignables d'app.py (hors code mort connu) ;
- les liens d'action vers des adresses POST passent par data-post (envoi en POST avec le jeton) ;
- les notifications mènent à des adresses qui existent.
"""
import builtins
import os
import re
import symtable

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = set(dir(builtins)) | {'__file__', '__name__', '__doc__', '__builtins__', '__spec__', '__path__', '__package__', '__loader__'}

# fonctions d'app.py jamais appelées ou neutralisées (routes de réparation en 404, context processors remplacés)
CODE_MORT = {'t', 'translate', 'test_multi_tenant', 'fix_all_formules_modules_mapping', 'ajouter_commentaire',
             'admin_organigramme_exporter', 'utility_processor', 'importer_risques_corrige', 'mettre_a_jour_evaluation_risque',
             'api_envoyer_lettre_mission'}  # remplacée par egalyx/lettre_mission.py


def _lire(p):
    return open(os.path.join(RACINE, p), encoding='utf-8').read()


def _haut(src, nom):
    t = symtable.symtable(src, nom, 'exec')
    return t, {s.get_name() for s in t.get_symbols() if s.is_assigned() or s.is_imported() or s.is_namespace()}


def _indefinis(src, nom, connus):
    t, _ = _haut(src, nom)
    pile, out = [t], set()
    while pile:
        x = pile.pop()
        for s in x.get_symbols():
            n = s.get_name()
            if s.is_referenced() and n not in connus and \
                    ((x is t and not (s.is_assigned() or s.is_imported())) or (x is not t and s.is_global())):
                out.add((x.get_name(), n))
        pile.extend(x.get_children())
    return out


def test_aucun_nom_indefini():
    app_src = _lire('app.py')
    sections = {p: _lire(p) for p in ('sections/audit.py', 'sections/risques.py')}
    connus = set(B)
    for nom, src in [('app.py', app_src)] + list(sections.items()):
        connus |= _haut(src, nom)[1]
    restes = {x for x in _indefinis(app_src, 'app.py', connus) if x[0] not in CODE_MORT}
    for nom, src in sections.items():
        restes |= {x for x in _indefinis(src, nom, connus) if x[0] not in CODE_MORT}
    import glob
    for p in glob.glob(os.path.join(RACINE, 'egalyx', '*.py')) + [os.path.join(RACINE, 'forms.py'), os.path.join(RACINE, 'routes', 'notifications.py')]:
        src = open(p, encoding='utf-8').read()
        restes |= {(os.path.basename(p), n) for _f, n in _indefinis(src, p, _haut(src, p)[1] | B)}
    assert not restes, sorted(restes)


def test_liens_action_en_post():
    for gabarit, endpoint in [('_risk_actions.html', 'archiver_risque'), ('veille/archives.html', 'supprimer_veille'),
                              ('veille/archives.html', 'restaurer_veille'), ('admin/editer_utilisateur.html', 'admin_supprimer_utilisateur'),
                              ('plans_action/espace_travail_independant.html', 'supprimer_fichier_plan_action')]:
        h = _lire(os.path.join('templates', gabarit))
        assert re.search(r'<a\b[^>]*data-post href="\{\{ url_for\(\'%s\'' % endpoint, h), (gabarit, endpoint)
    assert "a[data-post]" in _lire('templates/_partials/securite_client.html')


def test_corrections_ciblees():
    app_src = _lire('app.py')
    assert 'def send_user_creation_email(' in app_src
    assert "from forms_admin import ClientUpgradeForm" in app_src
    assert "veille = get_client_filter(VeilleReglementaire).filter_by(id=id).first_or_404()" in app_src
    assert '# ... (le reste du code' not in app_src
    assert "url_for('detail_ticket'" not in _lire('templates/incidents/detail.html')
    assert "supprimer_definitivement_incident" not in _lire('templates/incidents/archives.html')
    assert 'class ConfigurationFichier(' in _lire('models.py') and 'class PhotoProfil(' in _lire('models.py')
    assert "notification.get_url()" in _lire('routes/notifications.py')
    assert '        from email_service import email_service' not in app_src
    assert 'from flask_mail import' not in _lire('services/veille_notification_service.py')
    from egalyx.cloisonnement_carte import CARTE
    assert CARTE['api_reorder_categories'] == {'id': 'Questionnaire'} and CARTE['synchroniser_cartographie'] == {'id': 'Cartographie'}


def test_migrations_enchainees():
    import glob
    revs = {}
    for p in glob.glob(os.path.join(RACINE, 'migrations', 'versions', '2026120*_00*.py')):
        s = open(p, encoding='utf-8').read()
        revs[re.search(r"^revision = '([^']+)'", s, re.M).group(1)] = re.search(r"^down_revision = '([^']+)'", s, re.M).group(1)
    assert revs['egalyx_0022_configurations_fichier'] == 'egalyx_0021_photos_profil'
    assert revs['egalyx_0021_photos_profil'] == 'egalyx_0020_controle_budgetaire'
    enfants = list(revs.values())
    assert len(enfants) == len(set(enfants)), 'deux migrations ont le même parent'
