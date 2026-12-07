# Egalyx — suivi des connexions des clients (super admin)

À installer APRÈS le bloc « Pilotage avancé » (ce bloc contient models.py, base.html et egalyx/__init__.py à jour).

Menu Super admin > « Connexions des clients » (/super-admin/connexions/) ; lien aussi dans la fiche d'un client.

Ce qui est enregistré, pour toutes les voies de connexion (page de connexion, page d'un client, SSO) :
- chaque connexion réussie : date, utilisateur, organisation, IP, appareil (navigateur · système), méthode ;
- chaque connexion refusée : date, IP, motif (mot de passe, compte désactivé, identifiant inconnu) — l'identifiant
  tapé n'est jamais conservé ;
- la dernière activité de chaque utilisateur (toutes les 10 minutes au plus).
Corrige au passage la « dernière connexion » des utilisateurs, qui n'était pas mise à jour par la page de connexion
principale. Les super admins ne sont pas suivis. Conservation 13 mois, purge automatique.

Données : 2 tables nouvelles (migration 0024, créées aussi au démarrage). Aucune table existante modifiée.
Le détail (historique, appareils, IP) commence au déploiement ; avant, seule la dernière connexion connue est affichée.
