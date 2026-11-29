"""Lance toute la recette et affiche un résumé.

    python recette/tout_lancer.py

Utilise une base SQLite de test (recette/recette.db), jamais votre vraie base, et aucune clé du fichier .env
n'est nécessaire. Code de sortie 0 si tout est bon, 1 sinon."""
import os, subprocess, sys, json
ICI = os.path.dirname(os.path.abspath(__file__))
ETAPES = [
    ('Circuit campagne ↔ contrôle interne N2 (22 vérifications)', 'circuit_campagne.py', []),
    ('Tableau de bord : modules du client et permissions', 'tableau_de_bord.py', []),
    ('Tableau de bord stratégique : signaux de vigilance', 'strategique.py', []),
    ('Recommandations, KRI, audit (53 vérifications)', 'ameliorations.py', []),
    ('Plans d\'action et recommandations : modules et permissions', 'coherence_modules.py', []),
    ('Processus et logigrammes', 'logigramme.py', []),
    ('Logigrammes : versions, validation, couloirs, vérification', 'logigramme_gouvernance.py', []),
    ('Masquage partout + permissions cohérentes avec les modules', 'masquage_permissions.py', []),
    ('Cartographie : évaluation en 3 phases par campagne', 'cartographie_campagne.py', []),
    ('Modules désactivés puis réactivés : menus et droits', 'modules_reactives.py', []),
    ('PCA : droits, validation, exercices, activations, documents', 'pca.py', []),
    ('Qualité : droits, validation, non-conformités, revues', 'qualite.py', []),
    ('Super admin : supprimer / réinitialiser / exporter un client', 'gestion_clients.py', []),
    ('Recommandations : suppression de l\'historique', 'historique_recommandations.py', []),
    ('Connexion en anglais avec double authentification', 'connexion_langue.py', []),
    ('Incidents et signalements : droits, délais, conversion, lien public', 'incidents_signalements.py', []),
    ('Dispositifs et plans d\'action des risques ; exports et e-mails des incidents', 'maitrise_plans.py', []),
    ('Démarrage en une semaine : bibliothèque, import Excel, jalons', 'demarrage_import.py', []),
    ('Identité de l\'organisation : nom affiché et logo', 'identite.py', []),
    ('Photo de profil et double authentification de l\'organisation', 'profil_2fa.py', []),
    ('Contrôle interne N2 relié à la cartographie, méthode de test, ménage', 'c2n_cartographie.py', []),
    ('Contrôle interne N2 : réglages, échantillon, plans d\'action réunis', 'c2n_v2.py', []),
    ('Mes notifications, application installable, À traiter, clients', 'notifications_mobile.py', []),
    ('KRI : modules du client contre formule ; scripts des pages intacts', 'kri_formule.py', []),
    ('Sécurité des décisions par rôle', 'securite.py', []),
    ('Pages sans identifiant, 6 rôles', 'balayage.py', ['superadmin', 'admin_a', 'gestionnaire', 'validateur', 'operateur', 'lecteur']),
    ('Pages de détail + étanchéité entre organisations', 'balayage_detail.py', []),
    ('Colonnes fantômes', 'colonnes_fantomes.py', []),
    ('IA honnête et écrans corrigés', 'ia_honnete.py', []),
    ('Fiche cartographie rapide, matrices, clôture des campagnes', 'carto_rapide.py', []),
    ('Notifications sur les appareils (push, pastille)', 'notifications_push.py', []),
    ('Centre d’aide : guide illustré pas à pas', 'guide_illustre.py', []),
    ('Structure de l’organisation, collaborateurs, organigramme', 'structure_orga.py', []),
    ('Structure : « Ajouter » pays, pôle, direction, service sans responsable (à pourvoir)', 'structure_ajouter.py', []),
    ('Sécurité : routes de réparation introuvables', 'routes_reparation.py', []),
    ('Espace opérateur : droits et périmètre sur chaque page', 'operateurs.py', []),
    ('Fenêtres Directions / Pôles, compteur des feuilles de travail', 'correctifs_ui.py', []),
    ('Base de données : migrations (référence, base ancienne, PostgreSQL)', 'migrations_base.py', []),
    ('Feuille de style commune : chargement, variables orphelines, mode sombre', 'feuille_commune.py', []),
    ('Plans d\'action : audit, risque et indépendant chacun dans son module', 'plans_nature.py', []),
    ('Plans d\'action : progression qui tient, plan terminé, recommandation et constatation', 'plans_suivi.py', []),
    ('Heure et devise par organisation ; lettre de mission (en-têtes, PDF, envoi)', 'localisation_lettres.py', []),
    ('Listes découpées en pages', 'pagination.py', []),
    ('Statuts : une seule écriture par objet', 'statuts.py', []),
    ('Centre d\'aide et assistant complets', 'aide_complete.py', []),
    ('Interface actuelle ou harmonisée', 'interface_harmonisee.py', []),
    ('Rapports aux couleurs de chaque organisation', 'rapports_presentation.py', []),
    ('Fichiers déposés conservés sur le disque persistant', 'stockage_persistant.py', []),
    ('Audit : dossier figé après le rapport définitif, réouverture motivée', 'dossier_fige.py', []),
    ('Audit : questionnaire de satisfaction des audités', 'satisfaction_audit.py', []),
    ('Audit : univers d\'audit, qualité de la fonction (IIA 2024), charte', 'fonction_audit.py', []),
    ('Audit : rapports Word aux couleurs et au contenu de l\'organisation', 'rapport_word.py', []),
    ('Rapport d\'audit : cartouche qualité en haut de chaque page (PDF, Word)', 'cartouche_qualite.py', []),
    ('Cartographie des processus : activation par le super admin, carte, droits, cloisonnement', 'carto_processus.py', []),
    ('IA : passerelle (fournisseur, masquage), constats depuis les notes, premier jet du rapport', 'ia_audit.py', []),
    ('Assistant : questions sur les données (couverture, recommandations, indicateurs), avec ou sans IA', 'assistant_donnees.py', []),
    ('Analyse de données : import, 21 tests achats / fournisseurs / paiements, constats, sécurité', 'analyse_donnees.py', []),
    ('Analyse de données, lot 2 : grand livre (SYSCOHADA, FEC), ventes, encaissements, date de clôture', 'analyse_donnees_lot2.py', []),
    ('Analyse de données, lot 3 : connecteurs, audit continu (N2, KRI, notifications)', 'analyse_donnees_lot3.py', []),
    ('Analyse de données, lot 4 : paie, habilitations, crédit, LCB-FT, statistique', 'analyse_donnees_lot4.py', []),
    ('Profil réglementaire par organisation (Côte d’Ivoire / UEMOA, France / UE)', 'profil_reglementaire.py', []),
    ('Formation à la conformité (e-learning) : activation, droits, modules, quiz, campagnes', 'formation_conformite.py', []),
    ('Formation à la conformité, lot 2 : bibliothèque, parcours, attestations, relances, KRI', 'formation_conformite_lot2.py', []),
    ('Formations par secteur d’activité : parcours métier, choix du secteur, classement', 'formation_secteurs.py', []),
    ('Erreurs des journaux du 29/11 : vue transversale des processus, escalades en attente', 'correctifs_journaux_1129.py', []),
    ('Corbeille : suppressions restaurables, fichiers, réglages du super admin, réinitialisation restaurable', 'corbeille.py', []),
    ('PDF sans WeasyPrint et pages réparées', 'pdf_secours.py', []),
    ('Boutons : plus aucune adresse inexistante', 'boutons_morts.py', []),
    ('Compatibilité avec la version de Python de Render', 'compat_python.py', []),
]
BRUIT = ('🟢', '🔐', '📋', '✅', '⚠', '❌', '   ', '🔧', '🔒')
ok_global = True
for titre, script, args in ETAPES:
    print(f'\n=== {titre}', flush=True)
    p = subprocess.run([sys.executable, os.path.join(ICI, script)] + args, capture_output=True, text=True)
    lignes = [l for l in p.stdout.splitlines() if l.strip() and not l.lstrip().startswith(BRUIT)]
    print('\n'.join(lignes[-18:]))
    if p.returncode != 0:
        ok_global = False
        print(p.stderr[-1500:])


def charge(n):
    try:
        return json.load(open(os.path.join(ICI, n), encoding='utf-8'))
    except Exception:
        return None


sec = charge('securite.json') or []
trous = [(l['action'], r) for l in sec for r, v in l.items() if isinstance(v, dict) and v['fait'] and not v['attendu']]
erreurs = []
for n in ('balayage.json', 'balayage_detail.json'):
    for ep, v in (charge(n) or {}).items():
        for r, x in v.items():
            if r != 'rule' and x[0] >= 500 and x[1] and 'weasyprint' not in x[1]:
                erreurs.append((v['rule'], x[1][:120]))
                break
fuites = [v['rule'] for v in (charge('balayage_detail.json') or {}).values() if v.get('admin_b', [0, '', ''])[2]]
print('\n=== Résumé')
print(f'Actions faites par un rôle qui ne devrait pas : {len(trous)}', trous[:10])
print(f'Pages en erreur (cause identifiée) : {len(erreurs)}')
for e in erreurs:
    print('   ', e[0], '→', e[1])
print(f'Fuites entre organisations : {len(fuites)}', fuites)
sys.exit(0 if ok_global and not fuites else 1)
