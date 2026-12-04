"""
egalyx/budget_donnees.py — contenu du module « Contrôle budgétaire » (finances publiques) :
  - JEU : colonnes attendues dans l'export de l'exécution budgétaire (une ligne par engagement), avec leurs synonymes ;
  - RISQUES : risques types de la chaîne de la dépense et des recettes, avec leurs contrôles types ;
  - INDICATEURS : indicateurs types créés par programme et alimentés à chaque import.

Ce contenu n'est visible que des organisations pour lesquelles le super admin a activé le module.
Les seuils par défaut sont des points de départ : chaque organisation les règle selon ses textes (code des marchés publics,
règlement de la comptabilité publique, délais de paiement).
"""

# (code, libellé, obligatoire, type, synonymes d'en-tête) — mêmes types que analyse_moteur (id, texte, date, montant, rib)
JEU = {
    'libelle': 'Exécution budgétaire', 'icone': 'fa-landmark', 'ref': 'engagement', 'tiers': 'beneficiaire', 'date': 'date_engagement',
    'montant': 'montant_engage',
    'aide': 'Export du système d’exécution budgétaire : une ligne par engagement, avec ses étapes (liquidation, mandat, paiement).',
    'champs': [
        ('programme', 'Programme', True, 'id', ['programme', 'code programme', 'prog', 'programme budgetaire', 'action', 'mission programme']),
        ('engagement', 'N° d’engagement', True, 'id', ['numero engagement', 'n engagement', 'engagement', 'num engagement', 'ref engagement',
                                                         'bon engagement', 'n be', 'numero be', 'reference engagement']),
        ('date_engagement', 'Date d’engagement', True, 'date', ['date engagement', 'date de l engagement', 'date be', 'engage le']),
        ('montant_engage', 'Montant engagé', True, 'montant', ['montant engage', 'engagement montant', 'montant de l engagement', 'montant be',
                                                               'engage', 'montant']),
        ('beneficiaire', 'Bénéficiaire', True, 'id', ['beneficiaire', 'fournisseur', 'creancier', 'tiers', 'titulaire', 'nom beneficiaire',
                                                      'code beneficiaire', 'prestataire']),
        ('ligne', 'Ligne / imputation budgétaire', False, 'id', ['ligne budgetaire', 'imputation', 'ligne', 'nature', 'compte budgetaire',
                                                                 'article', 'paragraphe', 'code nature']),
        ('credit', 'Crédit disponible de la ligne', False, 'montant', ['credit disponible', 'dotation', 'credits ouverts', 'credit ouvert',
                                                                     'disponible', 'budget', 'credit', 'dotation ligne', 'cp ouverts']),
        ('objet', 'Objet de la dépense', False, 'texte', ['objet', 'libelle', 'designation', 'objet de la depense', 'description']),
        ('direction', 'Direction / région', False, 'texte', ['direction', 'region', 'direction regionale', 'service', 'structure',
                                                            'ordonnateur', 'centre de responsabilite', 'entite']),
        ('visa_cf', 'Date du visa du contrôle financier', False, 'date', ['visa cf', 'date visa', 'visa controle financier', 'date visa cf',
                                                                         'vise le', 'visa']),
        ('service_fait', 'Date du service fait', False, 'date', ['service fait', 'date service fait', 'date reception', 'date pv reception',
                                                                 'attestation service fait', 'date livraison']),
        ('facture', 'N° de facture', False, 'id', ['numero facture', 'n facture', 'facture', 'reference facture', 'decompte']),
        ('date_liquidation', 'Date de liquidation', False, 'date', ['date liquidation', 'liquide le', 'date de liquidation']),
        ('montant_liquide', 'Montant liquidé', False, 'montant', ['montant liquide', 'liquidation', 'liquide', 'montant de la liquidation']),
        ('mandat', 'N° de mandat', False, 'id', ['numero mandat', 'n mandat', 'mandat', 'ordre de paiement', 'n op', 'numero op']),
        ('date_mandat', 'Date de mandatement', False, 'date', ['date mandat', 'date mandatement', 'date ordonnancement', 'mandate le',
                                                              'date op']),
        ('montant_mandate', 'Montant mandaté', False, 'montant', ['montant mandate', 'mandate', 'montant ordonnance', 'montant op']),
        ('date_paiement', 'Date de paiement', False, 'date', ['date paiement', 'paye le', 'date reglement', 'date de paiement', 'date virement']),
        ('montant_paye', 'Montant payé', False, 'montant', ['montant paye', 'paye', 'montant regle', 'reglement', 'paiement']),
        ('rib', 'RIB / compte du bénéficiaire', False, 'rib', ['rib', 'iban', 'compte bancaire', 'compte beneficiaire', 'numero de compte',
                                                             'compte']),
    ],
}

P, D, C, G = 'Préventif', 'Détectif', 'Correctif', 'Dirigeant'
M, A, X = 'Manuel', 'Automatique', 'Mixte'

# (code, catégorie, intitulé, cause, conséquences, impact 1-5, probabilité 1-5, [contrôles (nom, type, nature, fréquence)], tests liés)
RISQUES = [
    ('BUD-01', 'Financier', 'Engagement de dépenses sans crédit disponible',
     'Absence de blocage automatique ; engagements hors système ; prévisions de crédits non actualisées.',
     'Dépassement des autorisations budgétaires, arriérés, responsabilité de l’ordonnateur.', 4, 3,
     [('Contrôle de disponibilité des crédits bloquant dans le système d’exécution', P, A, 'Permanent'),
      ('Rapprochement mensuel engagements / crédits ouverts par programme', D, M, 'Mensuel')], ['BUD_DEPASSEMENT']),
    ('BUD-02', 'Conformité', 'Engagement avant le visa du contrôle financier (régularisation)',
     'Urgence invoquée, commande passée avant la procédure, contrôle financier contourné.',
     'Dépenses irrégulières, contentieux avec les fournisseurs, observations de la juridiction des comptes.', 4, 3,
     [('Visa du contrôle financier préalable à tout bon de commande', P, M, 'Permanent'),
      ('Revue trimestrielle des engagements de régularisation', D, M, 'Trimestriel')], ['BUD_VISA_TARDIF']),
    ('BUD-03', 'Fraude', 'Liquidation ou paiement sans service fait',
     'Attestation de service fait signée sans constat, réception fictive ou partielle.',
     'Paiement de prestations non réalisées, détournement de deniers publics.', 5, 3,
     [('Procès-verbal de réception signé par une commission avant liquidation', P, M, 'Permanent'),
      ('Contrôle sur place d’un échantillon de livraisons et de travaux', D, M, 'Trimestriel')], ['BUD_AVANT_SERVICE_FAIT']),
    ('BUD-04', 'Conformité', 'Paiement avant l’engagement ou hors chaîne de la dépense',
     'Saisie a posteriori de l’engagement, procédures d’urgence non encadrées.',
     'Dépenses irrégulières, perte de traçabilité, responsabilité du comptable.', 4, 2,
     [('Blocage du paiement sans engagement et liquidation préalables', P, A, 'Permanent')], ['BUD_PAIEMENT_AVANT_ENGAGEMENT']),
    ('BUD-05', 'Financier', 'Double paiement d’une même dépense',
     'Même facture mandatée deux fois, ressaisie après un rejet, absence de contrôle d’unicité.',
     'Perte financière directe, recouvrement difficile.', 4, 3,
     [('Contrôle d’unicité bénéficiaire / facture / montant avant mandatement', P, A, 'Permanent'),
      ('Analyse mensuelle des doublons sur l’export d’exécution', D, X, 'Mensuel')], ['BUD_DOUBLE_PAIEMENT']),
    ('BUD-06', 'Conformité', 'Fractionnement de la commande publique',
     'Découpage d’un besoin pour rester sous le seuil de mise en concurrence.',
     'Violation du code des marchés publics, surcoût, favoritisme.', 4, 3,
     [('Programmation annuelle des achats par nature', P, M, 'Annuel'),
      ('Revue des engagements cumulés par bénéficiaire et par nature', D, X, 'Trimestriel')], ['BUD_FRACTIONNEMENT']),
    ('BUD-07', 'Fraude', 'Paiement sur un compte bancaire frauduleux',
     'Modification des coordonnées bancaires sur simple demande, usurpation d’identité du fournisseur.',
     'Détournement des fonds, double paiement au vrai fournisseur.', 5, 2,
     [('Vérification de tout changement de RIB auprès du fournisseur par un canal connu', P, M, 'Permanent'),
      ('Revue des bénéficiaires payés sur plusieurs comptes', D, X, 'Mensuel')], ['BUD_RIB_MULTIPLES']),
    ('BUD-08', 'Financier', 'Arriérés et retards de paiement',
     'Tensions de trésorerie, circuit de la dépense trop long, dossiers incomplets.',
     'Intérêts moratoires, perte de confiance des fournisseurs, surcoûts des marchés.', 4, 4,
     [('Suivi hebdomadaire des dépenses liquidées non payées', D, M, 'Hebdomadaire'),
      ('Plan d’apurement des arriérés validé par la direction', C, M, 'Trimestriel')], ['BUD_ARRIERES', 'BUD_DELAI_PAIEMENT']),
    ('BUD-09', 'Financier', 'Paiement supérieur au montant engagé ou liquidé',
     'Erreur de saisie, avenant non engagé, révision de prix non justifiée.',
     'Perte financière, dépassement de crédit.', 3, 2,
     [('Contrôle bloquant : mandat ≤ liquidation ≤ engagement', P, A, 'Permanent')], ['BUD_PAYE_SUP_ENGAGE']),
    ('BUD-10', 'Opérationnel', 'Engagements précipités en fin d’exercice',
     'Volonté de consommer les crédits avant la clôture, sous-exécution en cours d’année.',
     'Dépenses peu utiles, contrôles allégés, reports de charges.', 3, 4,
     [('Calendrier d’exécution et date limite d’engagement fixés par circulaire', P, M, 'Annuel'),
      ('Revue des engagements des 15 derniers jours de l’exercice', D, M, 'Annuel')], ['BUD_FIN_EXERCICE']),
    ('BUD-11', 'Opérationnel', 'Sous-exécution des crédits des programmes',
     'Retards de passation des marchés, capacités de gestion insuffisantes, déblocages tardifs.',
     'Objectifs de performance non atteints, crédits annulés, projets retardés.', 3, 3,
     [('Revue trimestrielle de l’exécution par programme avec les responsables de programme', D, M, 'Trimestriel')], []),
    ('BUD-12', 'Conformité', 'Opérations de régie non justifiées dans les délais',
     'Absence de contrôle des régisseurs, pièces non transmises, plafonds dépassés.',
     'Manquants de caisse, dépenses irrégulières, responsabilité du régisseur.', 3, 3,
     [('Contrôle inopiné des régies avec procès-verbal', D, M, 'Trimestriel'),
      ('Suivi des délais de justification des avances', D, M, 'Mensuel')], []),
    ('BUD-13', 'Fraude', 'Opérations de paiement en dehors des jours ouvrés',
     'Accès au système hors des heures de service, validation sans contrôle hiérarchique.',
     'Paiements frauduleux non détectés.', 3, 2,
     [('Restriction des droits de validation aux jours et heures de service', P, A, 'Permanent'),
      ('Revue mensuelle des paiements effectués le week-end ou un jour férié', D, X, 'Mensuel')], ['BUD_WEEKEND']),
]

# Indicateurs types créés par programme : (code, libellé, unité, alerte, critique, cible, sens)
# sens : 'superieur' = alerte quand la valeur dépasse le seuil ; 'inferieur' = alerte quand elle passe en dessous.
INDICATEURS = [
    ('taux_execution', 'Taux d’exécution (paiements / crédits)', '%', 60, 40, 90, 'inferieur'),
    ('taux_engagement', 'Taux d’engagement (engagements / crédits)', '%', 100, 110, 95, 'superieur'),
    ('delai_paiement', 'Délai moyen de paiement après liquidation', 'jours', 60, 90, 30, 'superieur'),
    ('arrieres', 'Arriérés (liquidé non payé depuis plus de 90 jours)', 'FCFA', 1, 50_000_000, 0, 'superieur'),
    ('anomalies', 'Anomalies détectées sur l’exécution', 'nombre', 1, 10, 0, 'superieur'),
]
