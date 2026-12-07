# Egalyx — modules « Pilotage avancé » (8 modules, gérés par le super admin)

Tous les modules sont FERMÉS par défaut, pour tous les clients (même ceux en « suite complète »).
Pour en ouvrir un : Super admin > client > Modules > cocher le module. Les administrateurs du client reçoivent
automatiquement ses droits ; les autres utilisateurs selon leurs permissions (page Permissions).
Un client sans ces modules ne voit aucune différence : ni menu, ni page (404).

| Module | Menu « Pilotage avancé » | Ce qu'il fait |
|---|---|---|
| Diagnostic express (PME) | Diagnostic express | 16 questions → NOUVELLE cartographie, contrôles, 5 actions, 3 à 5 KRI, synthèse dirigeant |
| Chiffrage des risques | Chiffrage des risques | fréquence + coût habituel + coût grave par risque → perte moyenne, 1 an sur 20, 1 an sur 100, appétence en montant, « et si » |
| Objectifs stratégiques | Objectifs stratégiques | objectifs de la direction reliés aux risques qui les menacent |
| Assurance combinée | Assurance combinée | qui contrôle quoi (dispositifs, contrôles N2 et campagnes, évaluations, missions) : trous et chevauchements |
| Rapports réglementaires | Rapports réglementaires | rapport annuel UMOA, rapport du conseil CIMA, rapport COBAC pré-remplis, modifiables, validation, Word et PDF |
| Relevés terrain hors ligne | Relevés terrain | inventaire de caisse / constat sur téléphone sans réseau, photos, signature, envoi au retour du réseau, incident en un clic |
| Portail tiers | Portail tiers | lien personnel : le tiers remplit son questionnaire et dépose ses pièces ; la revue s'enregistre dans sa fiche |
| Notifications Teams / Slack | Teams / Slack | les notifications existantes (KRI, incidents, échéances…) publiées dans un canal ; signalements sans aucun détail |

Données : 7 tables nouvelles (migration 0023, créées aussi au démarrage si besoin). Aucune table existante modifiée.
Les cotations, fiches risques et cartographies existantes ne sont jamais modifiées par ces modules.

Site public : la ligne « ISO 27001 • RGPD • SOC 2 Type II • Certifié HDS » du pied de page et les mentions
« certifié ISO 27001 » sont remplacées par des faits vérifiables. Si une certification est obtenue, la mettre dans la
variable d'environnement Render EGALYX_MENTIONS_CONFIANCE (pied de page).

Relevés terrain : ouvrir une fois /terrain/saisie sur le téléphone avec du réseau (et l'ajouter à l'écran d'accueil) ;
la page fonctionne ensuite sans réseau.

Tests : tests/test_excellence.py (+ tests/simu_excellence.py).
