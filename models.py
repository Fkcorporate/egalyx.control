
# --- Journal (remplace les anciens print()) : erreurs -> WARNING (journaux du serveur) ; le reste -> DEBUG,
#     visible seulement avec EGALYX_TRACES=1. Ajouté le 18/11/2026 (ménage).
from egalyx.localisation import aujourdhui as _aujourdhui  # date du jour dans le fuseau de l'organisation
import logging as _logging_journal
import os as _os_journal
_JOURNAL = _logging_journal.getLogger('egalyx.models')
_MOTS_ALERTE = ('\u274c', '\u26a0', 'ERREUR', 'Erreur', 'erreur', 'ERROR', 'Error', 'error', 'Exception', 'chec', 'Traceback', 'CRITIQUE')
if _os_journal.environ.get('EGALYX_TRACES') == '1' and not _JOURNAL.handlers:
    _JOURNAL.setLevel(_logging_journal.DEBUG)
    _h = _logging_journal.StreamHandler()
    _h.setFormatter(_logging_journal.Formatter('%(asctime)s %(name)s %(levelname)s %(message)s'))
    _JOURNAL.addHandler(_h)
    _JOURNAL.propagate = False


def _journal(*args, sep=' ', **_ignore):
    """Ancien print() : écrit dans le journal au lieu de la sortie standard."""
    try:
        texte = sep.join(str(a) for a in args)
    except Exception:  # noqa: BLE001
        return
    if any(m in texte for m in _MOTS_ALERTE) and not texte.lstrip().startswith(('\u2705', '\u2713')):
        _JOURNAL.warning(texte)
    elif _JOURNAL.isEnabledFor(_logging_journal.DEBUG):
        _JOURNAL.debug(texte)
# --- fin du journal
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime, date, timezone, timedelta
from werkzeug.security import generate_password_hash, check_password_hash
import cotation as _cotation   # règle unique de cotation des risques (cotation.py, à côté de app.py)
import os
from flask_login import current_user
from sqlalchemy.orm.attributes import flag_modified


# ============================================================================
# CHIFFREMENT DES SECRETS (mots de passe de base, clés SSH…)
# ----------------------------------------------------------------------------
# Clé : variable d'environnement EGALYX_CLE_CHIFFREMENT (clé Fernet).
#   Générer une clé :  python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
# Les valeurs chiffrées commencent par « enc1: ». Les anciennes valeurs en clair restent lisibles
# et sont chiffrées à la prochaine écriture (ou en une fois : flask chiffrer-secrets).
# ============================================================================
PREFIXE_SECRET = 'enc1:'


def _fernet():
    cle = os.environ.get('EGALYX_CLE_CHIFFREMENT')
    if not cle:
        return None
    from cryptography.fernet import Fernet
    return Fernet(cle.encode() if isinstance(cle, str) else cle)


def chiffrer_secret(valeur):
    if valeur in (None, '') or str(valeur).startswith(PREFIXE_SECRET):
        return valeur
    f = _fernet()
    if f is None:
        _journal("⚠️ EGALYX_CLE_CHIFFREMENT non définie : secret enregistré EN CLAIR")
        return valeur
    return PREFIXE_SECRET + f.encrypt(str(valeur).encode()).decode()


def dechiffrer_secret(valeur):
    if valeur in (None, '') or not str(valeur).startswith(PREFIXE_SECRET):
        return valeur
    f = _fernet()
    if f is None:
        _journal("⚠️ EGALYX_CLE_CHIFFREMENT non définie : impossible de lire un secret chiffré")
        return None
    return f.decrypt(str(valeur)[len(PREFIXE_SECRET):].encode()).decode()


def marquer_json_modifie(objet, *champs):
    """À appeler après avoir modifié un champ JSON « sur place » (append, clé de dict…) :
    sinon SQLAlchemy ne détecte pas le changement et rien n'est enregistré."""
    for champ in champs:
        try:
            flag_modified(objet, champ)
        except Exception:
            pass

db = SQLAlchemy()


# -------------------- USER --------------------

class _ResultatMotDePasse(tuple):
    """(succès, message) qui vaut aussi True/False dans un « if » : un mauvais mot de passe n'ouvre jamais de session."""
    def __new__(cls, succes, message=''):
        return super().__new__(cls, (bool(succes), message))

    def __bool__(self):
        return self[0]


class User(UserMixin, db.Model):
    __tablename__ = 'user'
    
    # ============================================
    # CHAMPS EXISTANTS (conservés)
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    updated_at = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255))
    role = db.Column(db.String(20), default='utilisateur')
    department = db.Column(db.String(100))
    # Rattachement à la structure (egalyx/structure.py) — entiers simples, sans contrainte de clé étrangère :
    # la table direction pointe déjà vers user (responsable), on évite le cycle de dépendances.
    direction_id = db.Column(db.Integer, nullable=True, index=True)
    service_id = db.Column(db.Integer, nullable=True, index=True)
    perimetre_acces = db.Column(db.String(20), default='organisation')   # organisation | pole | direction | service
    # Identité affichée (organigramme, listes) : à défaut, le nom d'utilisateur mis en forme (« awa.kone » -> « Awa Kone »)
    prenom = db.Column(db.String(80), nullable=True)
    nom = db.Column(db.String(80), nullable=True)
    fonction = db.Column(db.String(120), nullable=True)                  # intitulé de poste : « Directrice financière »

    @property
    def nom_affiche(self):
        """« Prénom Nom », sinon le nom d'utilisateur mis en forme (« awa.kone » -> « Awa Kone »)."""
        complet = ' '.join(x.strip() for x in (self.prenom or '', self.nom or '') if x and x.strip())
        if complet:
            return complet
        brut = (self.username or '').split('@')[0]
        morceaux = [m for m in brut.replace('_', '.').replace('-', '.').split('.') if m]
        return ' '.join(m[:1].upper() + m[1:] for m in morceaux) or (self.username or '')

    @property
    def initiales_affichees(self):
        mots = [m for m in self.nom_affiche.replace('-', ' ').split() if m]
        return (''.join(m[0] for m in mots[:2]) or '?').upper()
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    is_operateur = db.Column(db.Boolean, default=False)
    operateur_permissions_id = db.Column(db.Integer, db.ForeignKey('permissions_operateur.id'), nullable=True)
    is_blocked = db.Column(db.Boolean, default=False)
    blocked_at = db.Column(db.DateTime, nullable=True)
    blocked_by = db.Column(db.Integer, nullable=True)
    blocked_reason = db.Column(db.String(255), nullable=True)
    deleted_at = db.Column(db.DateTime, nullable=True)
    deleted_by = db.Column(db.Integer, nullable=True)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    is_client_admin = db.Column(db.Boolean, default=False)

    @property
    def is_super_admin(self):
        """Raccourci utilisé par plusieurs routes de gestion des clients (absent auparavant : erreur 500)."""
        return self.role == 'super_admin'
    can_manage_users = db.Column(db.Boolean, default=False)
    can_view_users_list = db.Column(db.Boolean, default=False)

    # Double authentification (TOTP) — voir egalyx/double_auth.py
    totp_secret_chiffre = db.Column(db.String(255))          # secret chiffré (enc1:…)
    totp_actif = db.Column(db.Boolean, default=False)
    totp_active_le = db.Column(db.DateTime)
    totp_dernier_pas = db.Column(db.Integer)                 # interdit la réutilisation d'un code
    totp_codes_secours = db.Column(db.JSON)                  # empreintes des codes de secours restants
    
    # Relation client
    client = db.relationship('Client', back_populates='utilisateurs')
    operateur_permissions = db.relationship('PermissionOperateur', 
                                            foreign_keys=[operateur_permissions_id],
                                            uselist=False)
    # ============================================
    # NOUVEAUX CHAMPS POUR LA SÉCURITÉ DES MOTS DE PASSE
    # ============================================
    
    # Historique des mots de passe (pour éviter la réutilisation)
    password_history = db.Column(db.JSON, default=[])
    
    # Date du dernier changement de mot de passe
    password_changed_at = db.Column(db.DateTime, nullable=True)
    
    # Tentatives de connexion échouées
    failed_login_attempts = db.Column(db.Integer, default=0)
    
    # Date du dernier échec de connexion
    last_failed_login = db.Column(db.DateTime, nullable=True)
    
    # Date d'expiration du mot de passe (90 jours par défaut)
    password_expires_at = db.Column(db.DateTime, nullable=True)
    
    # Token de réinitialisation de mot de passe
    reset_password_token = db.Column(db.String(100), nullable=True, unique=True)
    
    # Date d'expiration du token
    reset_password_expires = db.Column(db.DateTime, nullable=True)
    
    # Forcer le changement de mot de passe à la prochaine connexion
    force_password_change = db.Column(db.Boolean, default=False)
    
    # Verrouillage temporaire du compte
    locked_until = db.Column(db.DateTime, nullable=True)
    lock_reason = db.Column(db.String(255), nullable=True)
    
    # Token de session pour invalider toutes les sessions
    session_token = db.Column(db.String(100), nullable=True)
    
    # ============================================
    # PERMISSIONS (JSON)
    # ============================================
    # Dans models.py - Ajoutez ces permissions manquantes dans le champ permissions par défaut

    permissions = db.Column(db.JSON, default={
        # ==================== PERMISSIONS EXISTANTES ====================
        'can_view_dashboard': True,
        'can_manage_risks': False,
        'can_manage_kri': False,
        'can_manage_audit': False,
        'can_manage_regulatory': False,
        'can_manage_logigram': False,
        'can_manage_settings': False,
        'can_export_data': False,
        'can_view_reports': True,
        'can_delete_data': False,
        'can_access_all_departments': False,
        'can_archive_data': False,
        'can_validate_risks': False,
        'can_confirm_evaluations': False,
        'can_view_departments': False,
        'can_manage_departments': False,
        'can_view_users_list': False,
        'can_edit_users': False,
        'can_create_users': False,
        'can_deactivate_users': False,
        'can_delete_users': False,
        'can_block_users': False,
        'can_manage_permissions': False,
        'can_manage_action_plans': False,
        'can_view_action_plans': False,
        'can_view_tableau_bord_strategique': False,
        'can_view_controle_interne_n2': False,
        'can_manage_controle_interne_n2': False,
        'can_view_recommandations': False,
        'can_manage_recommandations': False,
        
        'can_view_reports': True,
        
        # ==================== NOUVELLES PERMISSIONS ====================
        # Qualité
        'can_manage_quality': False,
        'can_manage_quality_plans': False,
        'can_manage_quality_audits': False,
        
        # Campagnes de contrôle
        'can_manage_campaigns': False,
        'can_view_campaigns': False,
        'can_conduct_campaigns': False,
        
        # Plans de continuité (PCA/BCP)
        'can_manage_bcp': False,
        'can_view_bcp': False,
        'can_view_quality': False,
        'can_test_bcp': False,
        
        # Incidents
        'can_manage_incidents': False,
        'can_view_incidents': False,
        'can_escalate_incidents': False,
        'can_resolve_incidents': False,
        
        # Programme d'audit
        'can_manage_audit_program': False,
        'can_view_audit_program': False,
        'can_plan_audits': False,
        
        # Questionnaires
        'can_manage_questionnaires': False,
        'can_create_questionnaires': False,
        'can_view_responses': False,
        'can_export_responses': False,
        
        # Support
        'can_view_tickets': False,
        'can_manage_tickets': False,
        'can_resolve_tickets': False,
        
        # Modules
        'module_cartographie': True,
        'module_kri': True,
        'module_audit': True,
        'module_veille': False,
        'module_processus': False,
        'module_questionnaires': False,
        'module_plans_action': True,
        'module_analyse_ia': False,
        'module_qualite': False,
        'module_campagnes': False,
        'module_pca': False,
        'module_incidents': False,
        'module_programme_audit': False
    })
    
    # ============================================
    # PRÉFÉRENCES NOTIFICATIONS
    # ============================================
    preferences_notifications = db.Column(db.JSON, default={
        'web': {
            'nouvelle_constatation': True,
            'nouvelle_recommandation': True,
            'nouveau_plan': True,
            'echeance_7j': True,
            'echeance_3j': True,
            'echeance_1j': True,
            'retard': True,
            'validation_requise': True,
            'kri_alerte': True,
            'veille_nouvelle': True,
            'audit_demarre': True,
            'audit_termine': True
        },
        'email': {
            'nouvelle_constatation': False,
            'nouvelle_recommandation': False,
            'nouveau_plan': False,
            'echeance_7j': False,
            'echeance_3j': True,
            'echeance_1j': True,
            'retard': True,
            'validation_requise': True,
            'kri_alerte': True,
            'veille_nouvelle': False
        },
        'frequence_email': 'quotidien',
        'pause_until': None
    })
    
    # ============================================
    # RELATIONS
    # ============================================
    
    # Pôles
    poles_geres = db.relationship('Pole', 
                                  back_populates='responsable', 
                                  foreign_keys='Pole.responsable_id',
                                  lazy=True)
    
    # Directions
    directions_managees = db.relationship('Direction', 
                                         back_populates='responsable', 
                                         foreign_keys='Direction.responsable_id',
                                         lazy=True)
    
    directions_archivees = db.relationship('Direction', 
                                         back_populates='archived_by_user', 
                                         foreign_keys='Direction.archived_by',
                                         lazy=True)
    
    # Services
    services_managees = db.relationship('Service', 
                                       back_populates='responsable', 
                                       foreign_keys='Service.responsable_id',
                                       lazy=True)
    
    services_archivees = db.relationship('Service', 
                                       back_populates='archived_by_user', 
                                       foreign_keys='Service.archived_by',
                                       lazy=True)
    
    # Processus
    processus_geres = db.relationship('Processus', 
                                     back_populates='responsable', 
                                     foreign_keys='Processus.responsable_id',
                                     lazy=True)
    
    # Évaluations
    evaluations_faites = db.relationship('EvaluationRisque', 
                                        back_populates='evaluateur_final',
                                        foreign_keys='EvaluationRisque.evaluateur_final_id', 
                                        lazy=True)
    
    validations_faites = db.relationship('EvaluationRisque', 
                                        back_populates='validateur',
                                        foreign_keys='EvaluationRisque.validateur_id', 
                                        lazy=True)
    
    pre_evaluations_faites = db.relationship('EvaluationRisque', 
                                            back_populates='referent_pre_evaluation',
                                            foreign_keys='EvaluationRisque.referent_pre_evaluation_id', 
                                            lazy=True)
    
    # Cartographies
    cartographies_crees = db.relationship('Cartographie', 
                                         back_populates='createur',
                                         foreign_keys='Cartographie.created_by', 
                                         lazy=True)
    
    # Risques
    risques_crees = db.relationship('Risque', 
                                   back_populates='createur',
                                   foreign_keys='Risque.created_by', 
                                   lazy=True)
    
    risques_archives = db.relationship('Risque', 
                                      back_populates='archive_user',
                                      foreign_keys='Risque.archived_by', 
                                      lazy=True)
    
    # KRI
    kris_geres = db.relationship('KRI', 
                                back_populates='responsable_mesure', 
                                foreign_keys='KRI.responsable_mesure_id', 
                                lazy=True)
    
    kris_crees = db.relationship('KRI', 
                                back_populates='createur',
                                foreign_keys='KRI.created_by', 
                                lazy=True)
    
    kris_archives = db.relationship('KRI', 
                                   back_populates='archive_par',
                                   foreign_keys='KRI.archived_by', 
                                   lazy=True)
    
    # Audits
    audits_realises = db.relationship('Audit', 
                                     back_populates='responsable',
                                     foreign_keys='Audit.responsable_id', 
                                     lazy=True)
    
    audits_crees = db.relationship('Audit', 
                                  back_populates='createur',
                                  foreign_keys='Audit.created_by', 
                                  lazy=True)
    
    # Mesures KRI
    mesures_prises = db.relationship('MesureKRI', 
                                    back_populates='createur', 
                                    lazy=True)
    
    # Veille
    # Veille
    veilles_crees = db.relationship('VeilleReglementaire', 
                                   back_populates='createur',
                                   foreign_keys='VeilleReglementaire.created_by',  # ← AJOUT CRUCIAL
                                   lazy=True)
    
    actions_conformite = db.relationship('ActionConformite', 
                                        back_populates='responsable',
                                        foreign_keys='ActionConformite.responsable_id',  # ✅ AJOUT
                                        lazy=True)
    
    documents_veille = db.relationship('VeilleDocument', 
                                      back_populates='uploader', 
                                      foreign_keys='VeilleDocument.uploaded_by', 
                                      lazy=True)
    
    # Logigrammes
    logigrammes_crees = db.relationship('ProcessusActivite', 
                                       back_populates='createur',
                                       foreign_keys='ProcessusActivite.created_by', 
                                       lazy=True)
    
    # Journal d'activité
    activites = db.relationship('JournalActivite', 
                               back_populates='utilisateur',
                               foreign_keys='JournalActivite.utilisateur_id', 
                               lazy=True)
    
    # Plans d'action
    plans_action = db.relationship('PlanAction', 
                                  back_populates='responsable',
                                  foreign_keys='PlanAction.responsable_id', 
                                  lazy=True)
    
    # Notifications
    notifications_recues = db.relationship('Notification', 
                                          back_populates='destinataire',
                                          foreign_keys='Notification.destinataire_id',
                                          lazy=True,
                                          order_by='Notification.created_at.desc()')
    audits_createur = db.relationship(
        'Audit', 
        foreign_keys='Audit.created_by',
        back_populates='createur',
        lazy=True
    )

    audits_responsable = db.relationship(
        'Audit', 
        foreign_keys='Audit.responsable_id',
        back_populates='responsable',
        lazy=True
    )

    audits_archiveur = db.relationship(
        'Audit', 
        foreign_keys='Audit.archived_by',
        back_populates='archiveur',
        lazy=True
    )

    # ============================================
    # MÉTHODES DE GESTION DES MOTS DE PASSE
    # ============================================
    
    def set_password(self, password, check_history=True):
        """
        Définit le mot de passe avec validation de force et historique
        
        Args:
            password: Le nouveau mot de passe
            check_history: Vérifier l'historique (True pour changement)
        
        Raises:
            ValueError: Si le mot de passe ne respecte pas les critères
        """
        import re
        from datetime import datetime, timedelta
        from werkzeug.security import generate_password_hash
        
        # ============================================
        # 1. VALIDATION DE LA FORCE DU MOT DE PASSE
        # ============================================
        
        # Minimum 12 caractères (recommandation ANSSI)
        if len(password) < 12:
            raise ValueError("Le mot de passe doit contenir au moins 12 caractères")
        
        # Au moins une majuscule
        if not re.search(r"[A-Z]", password):
            raise ValueError("Le mot de passe doit contenir au moins une majuscule")
        
        # Au moins une minuscule
        if not re.search(r"[a-z]", password):
            raise ValueError("Le mot de passe doit contenir au moins une minuscule")
        
        # Au moins un chiffre
        if not re.search(r"[0-9]", password):
            raise ValueError("Le mot de passe doit contenir au moins un chiffre")
        
        # Au moins un caractère spécial
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            raise ValueError("Le mot de passe doit contenir au moins un caractère spécial")
        
        # Pas d'espaces
        if " " in password:
            raise ValueError("Le mot de passe ne doit pas contenir d'espaces")
        
        # Pas de séquences évidentes
        common_patterns = [
            r"123456", r"password", r"motdepasse", r"azerty", r"qwerty",
            r"admin", r"root", r"test", r"123456789", r"0123456789"
        ]
        password_lower = password.lower()
        for pattern in common_patterns:
            if pattern in password_lower:
                raise ValueError(f"Le mot de passe contient une séquence trop simple: '{pattern}'")
        
        # Pas de répétitions (aaaa, 1111, etc.)
        if re.search(r"(.)\1{3,}", password):
            raise ValueError("Le mot de passe contient trop de caractères répétés")
        
        # ============================================
        # 2. VÉRIFICATION DE L'HISTORIQUE
        # ============================================
        
        if check_history and self.password_history:
            # Vérifier les 5 derniers mots de passe
            for old_hash in self.password_history[-5:]:
                if check_password_hash(old_hash, password):
                    raise ValueError("Vous ne pouvez pas réutiliser un des 5 derniers mots de passe")
        
        # ============================================
        # 3. SAUVEGARDE DE L'ANCIEN MOT DE PASSE
        # ============================================
        
        if self.password_hash and self.id:  # Si c'est une modification
            if not self.password_history:
                self.password_history = []
            
            # Ajouter l'ancien hash à l'historique
            self.password_history.append(self.password_hash)
            marquer_json_modifie(self, 'password_history')
            
            # Garder seulement les 10 derniers
            if len(self.password_history) > 10:
                self.password_history = self.password_history[-10:]
        
        # ============================================
        # 4. HASHAGE DU NOUVEAU MOT DE PASSE
        # ============================================
        
        self.password_hash = generate_password_hash(password, method='pbkdf2:sha256:600000')   # tient dans la colonne
        self.password_changed_at = datetime.utcnow()
        self.failed_login_attempts = 0  # Réinitialiser les tentatives
        self.force_password_change = False  # Désactiver le flag
        
        # Date d'expiration (90 jours)
        self.password_expires_at = datetime.utcnow() + timedelta(days=90)
        
        # Nouveau token de session (invalide les anciennes sessions)
        import secrets
        self.session_token = secrets.token_urlsafe(32)

    # ============================================
    # 🔥 PERMISSIONS C2N CENTRALISÉES
    # ============================================
    
    def _is_admin_c2n(self):
        """Vérifie si l'utilisateur a les droits admin C2N"""
        return (
            self.role in ['super_admin', 'admin']
            or self.has_permission('can_manage_audit')
        )
    
    def _is_validateur_c2n(self):
        """Vérifie si l'utilisateur est un validateur C2N (par rôle)"""
        return self.role in ['responsable_qualite', 'manager']
    
    # ---------- PLANIFICATION ----------
    
    def peut_voir_planification(self, planification):
        """Vérifie si l'utilisateur peut voir une planification"""
        if self.role == 'super_admin':
            return True
        if self.client_id != planification.client_id:
            return False
        if self._is_admin_c2n() or self._is_validateur_c2n():
            return True
        if planification.controleur_id == self.id:
            return True
        if planification.validateur_requis_id == self.id:
            return True
        return False
    
    def peut_executer_planification(self, planification):
        """Vérifie si l'utilisateur peut exécuter/saisir les résultats"""
        if self.role == 'super_admin':
            return True
        if self.client_id != planification.client_id:
            return False
        if self._is_admin_c2n():
            return True
        return planification.controleur_id == self.id
    
    def peut_soumettre_planification(self, planification):
        """Vérifie si l'utilisateur peut soumettre à validation"""
        if self.role == 'super_admin':
            return True
        if self.client_id != planification.client_id:
            return False
        # Seul le contrôleur assigné peut soumettre
        return planification.controleur_id == self.id
    
    def peut_valider_planification(self, planification):
        """Vérifie si l'utilisateur peut valider une planification"""
        if self.role == 'super_admin':
            return True
        if self.client_id != planification.client_id:
            return False
        # On ne valide jamais sa propre planification
        if planification.controleur_id == self.id:
            return False
        if planification.validateur_requis_id == self.id:
            return True
        if self._is_validateur_c2n():
            return True
        if self._is_admin_c2n():
            return True
        return False
    
    def peut_rejeter_planification(self, planification):
        """Alias : mêmes droits que pour valider"""
        return self.peut_valider_planification(planification)
    
    def peut_rouvrir_planification(self, planification):
        """Vérifie si l'utilisateur peut rouvrir une planification"""
        if self.role == 'super_admin':
            return True
        if self.client_id != planification.client_id:
            return False
        # Seul un admin peut rouvrir
        return self._is_admin_c2n()
    
    def peut_modifier_planification(self, planification):
        """Vérifie si l'utilisateur peut modifier une planification"""
        if self.role == 'super_admin':
            return True
        if self.client_id != planification.client_id:
            return False
        if self._is_admin_c2n():
            return True
        # Le contrôleur peut modifier sa planification si elle n'est pas validée
        if planification.controleur_id == self.id:
            return planification.statut in ['a_faire', 'en_cours', 'rejete']
        return False
    
    # ---------- ANOMALIE ----------
    
    def peut_modifier_anomalie(self, anomalie):
        """Vérifie si l'utilisateur peut modifier une anomalie"""
        if self.role == 'super_admin':
            return True
        if self.client_id != anomalie.client_id:
            return False
        if self._is_admin_c2n():
            return True
        # L'exécuteur de l'exécution liée peut modifier
        if anomalie.execution and anomalie.execution.execute_par_id == self.id:
            return True
        if anomalie.campagne and anomalie.campagne.evaluateur_id == self.id:
            return True
        return False
    
    def peut_ecarter_anomalie(self, anomalie):
        """Vérifie si l'utilisateur peut écarter une anomalie"""
        # Mêmes droits que modifier + vérif du statut
        if anomalie.statut not in ['a_traiter', 'confirmee']:
            return False
        return self.peut_modifier_anomalie(anomalie)
    
    def peut_convertir_anomalie_en_nc(self, anomalie):
        """Vérifie si l'utilisateur peut convertir une anomalie en NC"""
        if anomalie.statut not in ['a_traiter', 'confirmee']:
            return False
        if anomalie.non_conformite_id:
            return False
        return self.peut_modifier_anomalie(anomalie)
    
    # ---------- RECOMMANDATION ----------
    
    def peut_gerer_recommandation(self, recommandation):
        """Vérifie si l'utilisateur peut gérer une recommandation C2N"""
        if self.role == 'super_admin':
            return True
        if self.client_id != recommandation.client_id:
            return False
        if self._is_admin_c2n():
            return True
        # Le contrôleur de la planification liée peut gérer
        if (recommandation.planification 
            and recommandation.planification.controleur_id == self.id):
            return True
        return False
    
    # ---------- NON-CONFORMITÉ ----------
    
    def peut_gerer_non_conformite(self, nc):
        """Vérifie si l'utilisateur peut gérer une NC"""
        if self.role == 'super_admin':
            return True
        if self.client_id != nc.client_id:
            return False
        if self._is_admin_c2n():
            return True
        if nc.created_by == self.id:
            return True
        # Le contrôleur de la planification d'origine
        if nc.execution and nc.execution.planification:
            if nc.execution.planification.controleur_id == self.id:
                return True
        return False
    
    # ---------- PLAN D'ACTION C2N ----------
    
    def peut_gerer_plan_action_c2n(self, plan):
        """Vérifie si l'utilisateur peut gérer un plan d'action C2N"""
        if self.role == 'super_admin':
            return True
        if self.client_id != plan.client_id:
            return False
        if self._is_admin_c2n():
            return True
        if plan.responsable_id == self.id:
            return True
        if plan.createur_id == self.id:
            return True
        return False

    def check_password(self, password):
        """
        Vérifie le mot de passe avec gestion des tentatives échouées
        
        Returns:
            tuple: (success, message) - success est un booléen, message est un string
        """
        from datetime import datetime
        from werkzeug.security import check_password_hash
        
        # 1. VÉRIFIER SI LE COMPTE EST BLOQUÉ
        if self.is_blocked:
            if self.locked_until and self.locked_until > datetime.utcnow():
                return _ResultatMotDePasse(False, f"Compte temporairement bloqué jusqu'au {self.locked_until.strftime('%d/%m/%Y %H:%M')}")
            elif self.locked_until and self.locked_until <= datetime.utcnow():
                # Débloquer automatiquement
                self.is_blocked = False
                self.locked_until = None
                self.failed_login_attempts = 0
                self.lock_reason = None
            else:
                return _ResultatMotDePasse(False, "Ce compte est bloqué. Contactez l'administrateur.")
        
        # 2. VÉRIFIER LE MOT DE PASSE
        is_valid = check_password_hash(self.password_hash, password)
        
        if is_valid:
            self.failed_login_attempts = 0
            self.last_failed_login = None
            return _ResultatMotDePasse(True, "Connexion réussie")
        
        # Échec : incrémenter le compteur
        self.failed_login_attempts += 1
        self.last_failed_login = datetime.utcnow()
        
        # 3. POLITIQUE DE BLOCAGE PROGRESSIVE
        if self.failed_login_attempts >= 10:
            self.is_blocked = True
            self.blocked_at = datetime.utcnow()
            self.blocked_reason = "Trop de tentatives de connexion échouées (10+)"
            return _ResultatMotDePasse(False, "Compte bloqué pour sécurité. Contactez l'administrateur.")
        
        elif self.failed_login_attempts >= 5:
            self.locked_until = datetime.utcnow() + timedelta(minutes=30)
            self.lock_reason = f"Trop de tentatives échouées ({self.failed_login_attempts})"
            return _ResultatMotDePasse(False, f"Trop de tentatives. Compte bloqué 30 minutes.")
        
        elif self.failed_login_attempts >= 3:
            return _ResultatMotDePasse(False, f"Mot de passe incorrect. Tentative {self.failed_login_attempts}/5")
        
        else:
            return _ResultatMotDePasse(False, "Nom d'utilisateur ou mot de passe incorrect")

    @property
    def est_operateur(self):
        return self.is_operateur and self.operateur_permissions is not None
    
    def peut_evaluer_risque(self, risque):
        if not self.est_operateur:
            return False
        perms = self.operateur_permissions
        if not perms.peut_evaluer_risques:
            return False
        if perms.directions_autorisees and risque.direction_id not in perms.directions_autorisees:
            return False
        if perms.services_autorises and risque.service_id not in perms.services_autorises:
            return False
        return True
    
    def peut_executer_campagne(self, campagne):
        if not self.est_operateur:
            return False
        perms = self.operateur_permissions
        if not perms.peut_executer_campagnes:
            return False
        if perms.directions_autorisees and campagne.direction_id not in perms.directions_autorisees:
            return False
        if perms.services_autorises and campagne.service_id not in perms.services_autorises:
            return False
        return True
    
    def peut_suivre_plan_action(self, plan):
        if not self.est_operateur:
            return False
        perms = self.operateur_permissions
        if not perms.peut_creer_plans_action:
            return False
        if plan.responsable_id == self.id or plan.createur_id == self.id:
            return True
        if perms.directions_autorisees and plan.direction_id in perms.directions_autorisees:
            return True
        if perms.services_autorises and plan.service_id in perms.services_autorises:
            return True
        return False
    
    def is_password_expired(self):
        """Vérifie si le mot de passe a expiré"""
        from datetime import datetime
        if not self.password_expires_at:
            return False
        return datetime.utcnow() > self.password_expires_at
    
    def generate_reset_token(self, expires_in=3600):
        """
        Génère un token de réinitialisation de mot de passe
        
        Args:
            expires_in: Durée de validité en secondes (défaut: 1 heure)
        
        Returns:
            str: Le token de réinitialisation
        """
        import secrets
        from datetime import datetime, timedelta
        
        self.reset_password_token = secrets.token_urlsafe(32)
        self.reset_password_expires = datetime.utcnow() + timedelta(seconds=expires_in)
        db.session.commit()
        return self.reset_password_token
    
    def verify_reset_token(self, token):
        """
        Vérifie si un token de réinitialisation est valide
        
        Args:
            token: Le token à vérifier
        
        Returns:
            bool: True si le token est valide
        """
        from datetime import datetime
        
        if not self.reset_password_token or not self.reset_password_expires:
            return False
        
        if self.reset_password_token != token:
            return False
        
        if datetime.utcnow() > self.reset_password_expires:
            return False
        
        return True
    
    def invalidate_sessions(self):
        """Invalide toutes les sessions de l'utilisateur"""
        import secrets
        self.session_token = secrets.token_urlsafe(32)
        db.session.commit()

    # ============================================
    # MÉTHODES DE PERMISSIONS
    # ============================================
    
    def has_permission(self, permission):
        """Vérifie si l'utilisateur a une permission spécifique"""

        
        # ============================================
        # 1. SUPER ADMIN : TOUJOURS AUTORISÉ
        # ============================================
        if self.role == 'super_admin':
            return True
        
        # ============================================
        # 1 bis. MODULES ACTIVÉS POUR SON ORGANISATION (choix du super admin)
        # Un module désactivé l'emporte sur toute permission individuelle.
        # ============================================
        try:
            from egalyx.modules_client import permission_autorisee_par_module
            if not permission_autorisee_par_module(self, permission):
                return False
        except ImportError:
            pass
        
        # ============================================
        # 2. VÉRIFIER D'ABORD LES PERMISSIONS EXPLICITES DANS LA BASE
        # ============================================
        if self.permissions and permission in self.permissions:
            value = bool(self.permissions[permission])
            return value
        
        # ============================================
        # 3. ADMIN CLIENT : Permissions automatiques
        # ============================================
        is_admin_client = (self.role == 'admin') or (getattr(self, 'is_client_admin', False))
        
        if is_admin_client:
            
            # Permissions OBLIGATOIRES pour admin client (NON NÉGOCIABLES)
            permissions_admin_obligatoires = {
                # Tableau de bord et reporting
                'can_view_dashboard': True,
                'can_view_departments': True,
                'can_view_notifications': True,
                'can_export_data': True,
                
                # 🔥 RAPPORTS - PLUS DE FORCAGE ! Utilise la valeur de la DB
                # 'can_view_reports': True,  ← SUPPRIMÉ
                
                # 🔥 TABLEAU DE BORD STRATÉGIQUE - NOUVEAU
                'can_view_tableau_bord_strategique': True,
                
                # 🔥 CONTRÔLE INTERNE N2
                'can_view_controle_interne_n2': True,
                'can_manage_controle_interne_n2': True,
                
                # 🔥 TICKETS SUPPORT
                'can_view_tickets': True,
                'can_manage_tickets': True,
                
                # Gestion des risques
                'can_manage_risks': True,
                'can_validate_risks': True,
                'can_manage_kri': True,
                'can_confirm_evaluations': True,
                
                # Gestion des audits
                'can_manage_audit': True,
                'can_manage_audit_program': True,
                'can_manage_action_plans': True,
                'can_view_action_plans': True,
                
                # Gestion des départements
                'can_manage_departments': True,
                'can_access_all_departments': True,
                
                # Gestion des utilisateurs (CRITIQUE)
                'can_view_users_list': True,
                'can_edit_users': True,
                'can_manage_users': True,
                'can_create_users': True,
                'can_deactivate_users': True,
                'can_delete_users': True,
                'can_block_users': True,
                
                # Administration
                'can_manage_settings': True,
                'can_manage_permissions': True,
                'can_archive_data': True,
                'can_delete_data': True,
                
                # IA
                'can_use_ia_analysis': True,

                # Registre des recommandations
                'can_view_recommandations': True,
                'can_manage_recommandations': True,

                # Conformité et reporting (v4/v5)
                'can_view_tiers': True,
                'can_manage_tiers': True,
                'can_manage_alertes': True,
                'can_view_rapport_comite': True,
                'can_sign_documents': True,
                
                # Qualité
                'can_manage_quality': True,
                'can_manage_quality_plans': True,
                'can_manage_quality_audits': True,
                
                # Campagnes
                'can_manage_campaigns': True,
                'can_view_campaigns': True,
                'can_conduct_campaigns': True,
                
                # PCA / BCP
                'can_manage_bcp': True,
                'can_view_bcp': True,
                'can_test_bcp': True,
                
                # Incidents
                'can_manage_incidents': True,
                'can_view_incidents': True,
                'can_escalate_incidents': True,
                'can_resolve_incidents': True,
                
                # Questionnaires
                'can_manage_questionnaires': True,
                'can_create_questionnaires': True,
                'can_view_responses': True,
                'can_export_responses': True,
                
                # Intégrations
                'can_manage_api': True,
                'can_manage_import_export': True,
                'can_manage_webhooks': True,
                'can_view_api_logs': True,
                
                # Veille et processus (selon formule)
                'can_manage_regulatory': False,   # Par défaut, ajusté selon formule
                'can_manage_logigram': False,     # Par défaut, ajusté selon formule
                
                # Permissions système (TOUJOURS false pour admin client)
                'can_manage_clients': False,      # Jamais pour admin client
                'can_provision_servers': False,   # Jamais pour admin client
            }
            
            if permission in permissions_admin_obligatoires:
                # Vérifier si la permission a été explicitement désactivée dans la DB
                if self.permissions and permission in self.permissions:
                    # Si explicitement désactivée, respecter ce choix
                    if not self.permissions[permission]:
                        return False
                return permissions_admin_obligatoires[permission]
        
        # ============================================
        # 4. GESTIONNAIRE (manager)
        # ============================================
        if self.role == 'manager':
            
            # Vérifier d'abord les permissions explicites
            if self.permissions and permission in self.permissions:
                value = bool(self.permissions[permission])
                return value
            
            # Permissions par défaut pour un manager (UNIQUEMENT si non définies)
            manager_defaults = {
                'can_view_dashboard': True,
                'can_view_departments': True,
                'can_view_notifications': True,
                'can_view_action_plans': True,
                'can_view_tiers': True,
                'can_sign_documents': True,
                'can_export_data': True,
                
                # 🔥 RAPPORTS - Plus de forcage, utilisateur la DB
                # 'can_view_reports': True,  ← SUPPRIMÉ
                
                # 🔥 NOUVEAUX MODULES - Optionnels
                'can_view_tableau_bord_strategique': False,
                'can_view_controle_interne_n2': False,
                'can_manage_controle_interne_n2': False,
                'can_view_tickets': False,
                'can_manage_tickets': False,
                
                # Risques (optionnel selon configuration)
                'can_manage_risks': False,
                'can_validate_risks': False,
                'can_manage_kri': False,
                'can_confirm_evaluations': False,
                
                # Audit
                'can_manage_audit': False,
                'can_manage_audit_program': False,
                'can_manage_action_plans': False,
                
                # Gestion utilisateurs (optionnel)
                'can_view_users_list': False,
                'can_edit_users': False,
                'can_manage_users': False,
                'can_create_users': False,
                'can_deactivate_users': False,
                'can_delete_users': False,
                'can_block_users': False,
                'can_manage_permissions': False,
                
                # Administration
                'can_manage_settings': False,
                'can_archive_data': False,
                'can_delete_data': False,
                
                # Autres modules
                'can_manage_regulatory': False,
                'can_manage_logigram': False,
                'can_manage_quality': False,
                'can_manage_campaigns': False,
                'can_manage_bcp': False,
                'can_manage_incidents': False,
                'can_manage_questionnaires': False,
                'can_create_questionnaires': False,
                'can_view_responses': False,
                'can_export_responses': False,
                'can_use_ia_analysis': False,
                'can_manage_api': False,
                'can_manage_import_export': False,
                'can_manage_webhooks': False,
                'can_view_api_logs': False,
                'can_manage_departments': False,
                'can_access_all_departments': False,
                
                # Système (TOUJOURS false)
                'can_manage_clients': False,
                'can_provision_servers': False,
            }
            
            if permission in manager_defaults:
                return manager_defaults[permission]
            
            return False
        
        # ============================================
        # 5. PERMISSIONS PAR DÉFAUT SELON LE RÔLE
        # ============================================
        role_defaults = {
            'auditeur': {
                'can_view_dashboard': True,
                'can_view_departments': True,
                'can_view_notifications': True,
                'can_manage_audit': True,
                'can_view_action_plans': True,
                'can_view_tiers': True,
                'can_sign_documents': True,
            },
            'utilisateur': {
                'can_view_dashboard': True,
                'can_view_departments': True,
                'can_view_notifications': True,
                'can_view_action_plans': True,
            },
            'compliance': {
                'can_view_dashboard': True,
                'can_view_departments': True,
                'can_view_notifications': True,
                'can_manage_regulatory': True,
                'can_view_tiers': True,
                'can_manage_tiers': True,
                'can_manage_alertes': True,
                'can_sign_documents': True,
            },
            'consultant': {
                'can_view_dashboard': True,
                'can_view_departments': True,
            }
        }
        
        if self.role in role_defaults and permission in role_defaults[self.role]:
            return role_defaults[self.role][permission]
        
        # ============================================
        # 6. ✅ PERMISSIONS MODULE VEILLE RÉGLEMENTAIRE
        # (AVANT le return False final)
        # ============================================
        veille_permissions = {
            # Accès de base
            'can_view_veille': True,
            'can_manage_regulatory': self.role in ['admin', 'manager', 'compliance'] or getattr(self, 'is_client_admin', False),
            
            # Création / Édition
            'can_create_veille': self.role in ['admin', 'manager'] or getattr(self, 'is_client_admin', False),
            'can_edit_veille': self.role in ['admin', 'manager'] or getattr(self, 'is_client_admin', False),
            'can_delete_veille': self.role == 'admin' or getattr(self, 'is_client_admin', False),
            
            # Workflow
            'can_approve_veille': self.role in ['admin', 'manager'] or getattr(self, 'is_client_admin', False),
            
            # Gestion
            'can_manage_actions_veille': self.role in ['admin', 'manager'] or getattr(self, 'is_client_admin', False),
            'can_upload_documents_veille': self.role in ['admin', 'manager', 'auditeur'],
            'can_export_veille': self.role in ['admin', 'manager'] or getattr(self, 'is_client_admin', False),
            'can_view_audit_trail': self.role == 'admin' or getattr(self, 'is_client_admin', False),
        }
        
        if permission in veille_permissions:
            return veille_permissions[permission]
        
        # ============================================
        # 7. ❌ PAR DÉFAUT : REFUS
        # ============================================
        return False
    
    # ============================================
    # MÉTHODES DE GESTION DES UTILISATEURS
    # ============================================
    
    def can_manage_user(self, target_user):
        """Vérifie si l'utilisateur peut gérer un autre utilisateur"""
        
        # On ne peut pas gérer soi-même
        if self.id == target_user.id:
            return False
        
        # Même client
        if self.client_id != target_user.client_id:
            return False
        
        # SUPER ADMIN
        if self.role == 'super_admin':
            return True
        
        # ADMIN CLIENT
        if self.is_client_admin:
            return not target_user.is_client_admin
        
        # GESTIONNAIRE
        if self.can_manage_users:
            return (not target_user.is_client_admin and 
                    not target_user.can_manage_users)
        
        return False
    
    def can_edit_plan(self, plan):
        """Vérifie si l'utilisateur peut modifier un plan d'action"""
        
        # SUPER ADMIN
        if self.role == 'super_admin':
            return True
        
        # Même client
        plan_client_id = getattr(plan, 'client_id', None)
        if plan_client_id and self.client_id != plan_client_id:
            return False
        
        # ADMIN CLIENT
        if self.is_client_admin:
            return True
        
        # Créateur du plan
        if hasattr(plan, 'created_by') and self.id == plan.created_by:
            return True
        
        # Responsable du plan
        if hasattr(plan, 'responsable_id') and self.id == plan.responsable_id:
            return True
        
        # Permission spécifique
        return self.has_permission('can_manage_action_plans')
    
    def can_archive_audit(self, audit):
        """Vérifie si l'utilisateur peut archiver un audit"""
        
        if self.role == 'super_admin':
            return True
        
        audit_client_id = getattr(audit, 'client_id', None)
        
        if audit_client_id is None:
            if hasattr(audit, 'created_by') and self.id == audit.created_by:
                return True
            if hasattr(audit, 'responsable_id') and self.id == audit.responsable_id:
                return True
            return False
        
        if audit_client_id != self.client_id:
            return False
        
        if self.is_client_admin:
            return True
        
        if self.id == getattr(audit, 'created_by', None) or \
           self.id == getattr(audit, 'responsable_id', None):
            return True
        
        return self.has_permission('can_manage_audit')
    
    # ============================================
    # MÉTHODES DE NOTIFICATIONS
    # ============================================
    
    def get_notification_preference(self, channel, event):
        """Obtenir la préférence de notification"""
        if not self.preferences_notifications:
            return True
        if channel not in self.preferences_notifications:
            return True
        return self.preferences_notifications[channel].get(event, True)
    
    def should_receive_notification(self, notification_type, channel='web'):
        """Vérifie si l'utilisateur devrait recevoir une notification"""
        
        # Vérifier pause
        if self.preferences_notifications and self.preferences_notifications.get('pause_until'):
            try:
                from datetime import datetime
                pause_date = self.preferences_notifications['pause_until']
                if isinstance(pause_date, str):
                    pause_date = datetime.strptime(pause_date, '%Y-%m-%d').date()
                elif isinstance(pause_date, datetime):
                    pause_date = pause_date.date()
                
                if pause_date and pause_date >= _aujourdhui():
                    return False
            except Exception:
                pass
        
        return self.get_notification_preference(channel, notification_type)
    
    def get_notifications_non_lues_count(self):
        """Compter les notifications non lues"""
        from models import Notification
        return Notification.query.filter_by(
            destinataire_id=self.id,
            est_lue=False
        ).count()
    
    def get_notifications_recentes(self, limit=10):
        """Obtenir les notifications récentes"""
        from models import Notification
        return Notification.query.filter_by(
            destinataire_id=self.id
        ).order_by(
            Notification.created_at.desc()
        ).limit(limit).all()
    
    # ============================================
    # MÉTHODES UTILITAIRES
    # ============================================
    
    def get_role_display_name(self):
        """Retourne le nom d'affichage du rôle"""
        role_names = {
            'admin': 'Administrateur',
            'manager': 'Manager',
            'auditeur': 'Auditeur',
            'compliance': 'Responsable Conformité',
            'consultant': 'Consultant',
            'utilisateur': 'Utilisateur',
            'super_admin': 'Super Administrateur'
        }
        return role_names.get(self.role, self.role.title())
    
    def update_last_login(self):
        """Met à jour la date de dernière connexion"""
        from datetime import datetime
        self.last_login = datetime.utcnow()
        db.session.commit()
    
    def get_allowed_sections(self):
        """Retourne les sections accessibles"""
        sections = []
        if self.has_permission('can_view_dashboard'):
            sections.append('dashboard')
        if self.has_permission('can_manage_risks'):
            sections.extend(['cartographie', 'risques'])
        if self.has_permission('can_manage_kri'):
            sections.append('kri')
        if self.has_permission('can_manage_audit'):
            sections.extend(['audit', 'plans_action'])
        if self.has_permission('can_manage_regulatory'):
            sections.append('veille')
        if self.has_permission('can_manage_logigram'):
            sections.append('logigrammes')
        if self.has_permission('can_manage_users'):
            sections.append('administration')
        if self.has_permission('can_view_reports'):
            sections.append('rapports')
        return sections
    
    def __repr__(self):
        return f'<User {self.username} ({self.role})>'


# -------------------- DIRECTION --------------------
class Direction(db.Model):
    __tablename__ = 'direction'
    
    id = db.Column(db.Integer, primary_key=True)
    updated_at = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    nom = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    # 🔴 NOUVEAU: Lien vers le pôle/filiale
    pole_id = db.Column(db.Integer, db.ForeignKey('poles.id'), nullable=True)
    
    # Responsable peut être soit un utilisateur (ID) soit un nom saisi manuellement
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    responsable_nom_manuel = db.Column(db.String(200), nullable=True)
    responsable_type = db.Column(db.String(20), default='utilisateur')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    # Relations
    pole = db.relationship('Pole', back_populates='directions')
    
    responsable = db.relationship('User', 
                                 back_populates='directions_managees', 
                                 foreign_keys=[responsable_id])
    
    archived_by_user = db.relationship('User', 
                                      back_populates='directions_archivees', 
                                      foreign_keys=[archived_by])
    
    services = db.relationship('Service', back_populates='direction', lazy=True)
    cartographies = db.relationship('Cartographie', back_populates='direction', lazy=True)
    processus = db.relationship('Processus', back_populates='direction', lazy=True)
    
    @property
    def responsable_nom(self):
        if self.responsable_id and self.responsable:
            return self.responsable.username
        elif self.responsable_nom_manuel:
            return self.responsable_nom_manuel
        else:
            return "Non assigné"
    
    @property
    def a_responsable(self):
        return bool(self.responsable_id or self.responsable_nom_manuel)

# -------------------- SERVICE --------------------
class Service(db.Model):
    __tablename__ = 'service'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'))
    
    # 🔴 NOUVEAU: Responsable peut être soit un utilisateur (ID) soit un nom saisi manuellement
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    responsable_nom_manuel = db.Column(db.String(200), nullable=True)  # Nom saisi manuellement
    responsable_type = db.Column(db.String(20), default='utilisateur')  # 'utilisateur' ou 'manuel'
    
    # 🔴 NOUVEAU: Membres de l'équipe (stockés en JSON)
    equipe_membres = db.Column(db.JSON, default=[])  # Liste des noms des membres
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    # Relations
    direction = db.relationship('Direction', back_populates='services')
    
    responsable = db.relationship('User', 
                                 back_populates='services_managees', 
                                 foreign_keys=[responsable_id])
    
    archived_by_user = db.relationship('User', 
                                      back_populates='services_archivees', 
                                      foreign_keys=[archived_by])
    
    processus = db.relationship('Processus', back_populates='service', lazy=True)
    cartographies = db.relationship('Cartographie', back_populates='service', lazy=True)
    
    # Propriété pour obtenir le nom du responsable (quel que soit le mode)
    @property
    def responsable_nom(self):
        if self.responsable_id and self.responsable:
            return self.responsable.username
        elif self.responsable_nom_manuel:
            return self.responsable_nom_manuel
        else:
            return "Non assigné"
    
    # Propriété pour savoir si le responsable est assigné
    @property
    def a_responsable(self):
        return bool(self.responsable_id or self.responsable_nom_manuel)
    
    # Méthode pour ajouter un membre à l'équipe
    def ajouter_membre_equipe(self, nom_membre):
        if not self.equipe_membres:
            self.equipe_membres = []
        if nom_membre not in self.equipe_membres:
            self.equipe_membres.append(nom_membre)
            marquer_json_modifie(self, 'equipe_membres')
    
    # Méthode pour retirer un membre de l'équipe
    def retirer_membre_equipe(self, nom_membre):
        if self.equipe_membres and nom_membre in self.equipe_membres:
            self.equipe_membres.remove(nom_membre)
            marquer_json_modifie(self, 'equipe_membres')
    
    # Propriété pour obtenir le nombre de membres
    @property
    def nb_membres_equipe(self):
        return len(self.equipe_membres) if self.equipe_membres else 0


class Pole(db.Model):
    """Pôle ou Filiale - niveau hiérarchique au-dessus des directions"""
    __tablename__ = 'poles'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    # Responsable du pôle (optionnel)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    responsable_nom_manuel = db.Column(db.String(200), nullable=True)
    responsable_type = db.Column(db.String(20), default='utilisateur')
    
    # 🔴 NOUVEAU: Rattachement à un pays
    pays_id = db.Column(db.Integer, db.ForeignKey('pays.id'), nullable=True)
    
    # Couleur personnalisée pour ce pôle (optionnel)
    couleur = db.Column(db.String(20), default='#3b82f6')
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Métadonnées
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Archivage
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    ordre = db.Column(db.Integer, default=0)  # Pour ordonner l'affichage
    
    # Relations
    responsable = db.relationship('User', foreign_keys=[responsable_id],
                                  back_populates='poles_geres')
    pays = db.relationship('Pays', back_populates='poles')  # 🔴 NOUVEAU
    directions = db.relationship('Direction', back_populates='pole', lazy=True)
    createur = db.relationship('User', foreign_keys=[created_by])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    
    @property
    def responsable_nom(self):
        if self.responsable_id and self.responsable:
            return self.responsable.username
        elif self.responsable_nom_manuel:
            return self.responsable_nom_manuel
        return "Non assigné"
    
    @property
    def a_responsable(self):
        return bool(self.responsable_id or self.responsable_nom_manuel)
    
    @property
    def nb_directions(self):
        return len([d for d in self.directions if not d.is_archived and d.is_active])
    
    @property
    def nb_services(self):
        total = 0
        for direction in self.directions:
            if not direction.is_archived and direction.is_active:
                total += len([s for s in direction.services 
                             if not s.is_archived and s.is_active])
        return total
    
    @property
    def pays_nom(self):
        """Retourne le nom du pays associé"""
        return self.pays.nom if self.pays else "Non rattaché"
    
    @property
    def pays_drapeau(self):
        """Retourne le drapeau du pays associé"""
        return self.pays.drapeau if self.pays else "🌍"


class Pays(db.Model):
    """Pays pour l'organisation géographique"""
    __tablename__ = 'pays'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'code', name='uq_pays_client_code'),)
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(3), nullable=False)  # Code ISO: FRA, USA, etc.
    code_telephone = db.Column(db.String(5), nullable=True)  # +33, +1, etc.
    drapeau = db.Column(db.String(10), nullable=True)  # Emoji ou code du drapeau
    description = db.Column(db.Text)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Métadonnées
    ordre = db.Column(db.Integer, default=0)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    
    # Relation avec les pôles (un pays peut avoir plusieurs pôles/filiales)
    poles = db.relationship('Pole', back_populates='pays')
    
    @property
    def nb_poles(self):
        return len([p for p in self.poles if not p.is_archived])
    
    @property
    def nb_directions(self):
        total = 0
        for pole in self.poles:
            if not pole.is_archived:
                total += len([d for d in pole.directions if not d.is_archived and d.is_active])
        return total


# -------------------- CONFIGURATION ORGANIGRAMME --------------------
class ConfigurationOrganigramme(db.Model):
    """Configuration de l'organigramme pour chaque client"""
    __tablename__ = 'configuration_organigramme'
    
    id = db.Column(db.Integer, primary_key=True)
    logo_taille = db.Column(db.String(50), nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    logo_type = db.Column(db.String(50), nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), unique=True)
    nom_entreprise = db.Column(db.String(200), default="Nom de l'entreprise")
    logo_entreprise = db.Column(db.String(500), nullable=True)  # Chemin du logo
    logo_nom = db.Column(db.String(255), nullable=True)  # Nom original du fichier
    couleur_primaire = db.Column(db.String(20), default="#2563eb")
    couleur_secondaire = db.Column(db.String(20), default="#10b981")
    pied_de_page = db.Column(db.String(500), default="Document confidentiel")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)
    
    client = db.relationship('Client', backref='config_organigramme')
    


    
# -------------------- RISQUE --------------------
class Cartographie(db.Model):
    __tablename__ = 'cartographie'
    
    id = db.Column(db.Integer, primary_key=True)
    updated_at = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    derniere_sync_matrices = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    valideur_operateurs_id = db.Column(db.Integer, nullable=True)   # valideur des évaluations des opérateurs pour CETTE cartographie (sinon : celui de l'organisation)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # 🔥 AJOUT : Pays (niveau le plus haut de la hiérarchie)
    pays_id = db.Column(db.Integer, db.ForeignKey('pays.id'), nullable=True)
    
    pole_id = db.Column(db.Integer, db.ForeignKey('poles.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=True)
    type_cartographie = db.Column(db.String(50), default='direction')
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'), nullable=True)
    
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.Text)
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    campagne_active_id = db.Column(db.Integer, db.ForeignKey('campagnes_evaluation.id'), nullable=True)
    
    # ============================================
    # RELATIONS
    # ============================================
    # 🔥 AJOUT : Relation vers Pays
    pays = db.relationship('Pays', backref='cartographies')
    
    pole = db.relationship('Pole', backref='cartographies')
    direction = db.relationship('Direction', back_populates='cartographies')
    service = db.relationship('Service', back_populates='cartographies')
    createur = db.relationship('User', foreign_keys=[created_by])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    risques = db.relationship('Risque', back_populates='cartographie')
    processus = db.relationship('Processus', backref='cartographies')
    
    campagne_active = db.relationship(
        'CampagneEvaluation', 
        foreign_keys=[campagne_active_id],
        backref='cartographie_active_ref'
    )
    
    campagnes = db.relationship(
        'CampagneEvaluation', 
        foreign_keys='CampagneEvaluation.cartographie_id',
        back_populates='cartographie',
        cascade='all, delete-orphan'
    )
    
    
    # ============================================
    # MÉTHODES DE GESTION DE LA CAMPAGNE ACTIVE
    # ============================================
    
    def get_campagne_active(self):
        """
        Retourne la campagne active ou None.
        Priorité : 1. campagne_active_id, 2. campagne en cours
        """
        # 1. Vérifier si une campagne active est définie
        if self.campagne_active_id:
            campagne = CampagneEvaluation.query.get(self.campagne_active_id)
            if campagne and campagne.statut != 'archivee':
                return campagne
        
        # 2. Fallback : chercher une campagne en cours
        campagne = CampagneEvaluation.query.filter_by(
            cartographie_id=self.id,
            statut='en_cours'
        ).first()
        
        # 3. Si aucune campagne en cours, chercher une campagne terminée
        if not campagne:
            campagne = CampagneEvaluation.query.filter_by(
                cartographie_id=self.id,
                statut='terminee'
            ).order_by(CampagneEvaluation.created_at.desc()).first()
        
        return campagne
    
    def set_campagne_active(self, campagne_id):
        """
        Définit la campagne active pour cette cartographie.
        Retourne True si réussi, False sinon.
        """
        try:
            campagne = CampagneEvaluation.query.get(campagne_id)
            if not campagne:
                _journal(f"❌ Campagne {campagne_id} introuvable")
                return False
            
            if campagne.cartographie_id != self.id:
                _journal(f"❌ Campagne {campagne_id} n'appartient pas à la cartographie {self.id}")
                return False
            
            # ✅ Définir la campagne active
            self.campagne_active_id = campagne_id
            
            # ✅ S'assurer que la campagne est en cours
            if campagne.statut != 'en_cours':
                campagne.statut = 'en_cours'
            
            db.session.commit()
            _journal(f"✅ Campagne active définie: {campagne.nom} (ID: {campagne_id})")
            return True
            
        except Exception as e:
            db.session.rollback()
            _journal(f"❌ Erreur set_campagne_active: {e}")
            return False
    
    def clear_campagne_active(self):
        """Supprime la référence à la campagne active"""
        self.campagne_active_id = None
        db.session.commit()
        _journal(f"✅ Campagne active supprimée pour cartographie {self.id}")
    
    def get_campagne_active_display(self):
        """
        Retourne un dictionnaire d'informations sur la campagne active
        pour l'affichage dans les templates
        """
        campagne = self.get_campagne_active()
        if not campagne:
            return {
                'id': None,
                'nom': 'Aucune campagne active',
                'statut': 'inactive',
                'date_debut': None,
                'date_fin': None,
                'progression': 0,
                'nb_risques': 0,
                'nb_evalues': 0
            }
        
        # Statistiques de la campagne
        nb_risques = Risque.query.filter_by(
            cartographie_id=self.id,
            is_archived=False
        ).count()
        
        nb_evalues = EvaluationRisque.query\
            .join(Risque)\
            .filter(
                Risque.cartographie_id == self.id,
                Risque.is_archived == False,
                EvaluationRisque.campagne_id == campagne.id,
                EvaluationRisque.date_confirmation.isnot(None)
            ).count()
        
        progression = int((nb_evalues / nb_risques * 100) if nb_risques > 0 else 0)
        
        return {
            'id': campagne.id,
            'nom': campagne.nom,
            'statut': campagne.statut,
            'date_debut': campagne.date_debut,
            'date_fin': campagne.date_fin,
            'progression': progression,
            'nb_risques': nb_risques,
            'nb_evalues': nb_evalues,
            'est_terminee': campagne.statut == 'terminee',
            'est_archivee': campagne.statut == 'archivee'
        }
    
    def get_campagnes_disponibles(self):
        """
        Retourne toutes les campagnes disponibles pour cette cartographie
        avec leur statut et progression
        """
        campagnes = CampagneEvaluation.query.filter_by(
            cartographie_id=self.id
        ).order_by(CampagneEvaluation.created_at.desc()).all()
        
        result = []
        for campagne in campagnes:
            nb_risques = Risque.query.filter_by(
                cartographie_id=self.id,
                is_archived=False
            ).count()
            
            nb_evalues = EvaluationRisque.query\
                .join(Risque)\
                .filter(
                    Risque.cartographie_id == self.id,
                    Risque.is_archived == False,
                    EvaluationRisque.campagne_id == campagne.id,
                    EvaluationRisque.date_confirmation.isnot(None)
                ).count()
            
            progression = int((nb_evalues / nb_risques * 100) if nb_risques > 0 else 0)
            
            result.append({
                'id': campagne.id,
                'nom': campagne.nom,
                'statut': campagne.statut,
                'date_debut': campagne.date_debut,
                'date_fin': campagne.date_fin,
                'progression': progression,
                'nb_risques': nb_risques,
                'nb_evalues': nb_evalues,
                'est_active': self.campagne_active_id == campagne.id,
                'peut_etre_active': campagne.statut == 'en_cours' or campagne.statut == 'terminee'
            })
        
        return result
    
    # ============================================
    # PROPRIÉTÉS EXISTANTES
    # ============================================
    
    @property
    def nom_complet(self):
        if self.pole:
            return f"{self.pole.nom} > {self.nom}"
        return self.nom
    
    @property
    def hierarchie_complete(self):
        parts = []
        if self.pole:
            parts.append(self.pole.nom)
        if self.direction:
            parts.append(self.direction.nom)
        if self.service:
            parts.append(self.service.nom)
        return " > ".join(parts)
    
    @property
    def nb_risques_actifs(self):
        return Risque.query.filter_by(
            cartographie_id=self.id,
            is_archived=False
        ).count()
    
    @property
    def nb_campagnes(self):
        return CampagneEvaluation.query.filter_by(
            cartographie_id=self.id
        ).count()
    
    @property
    def progression_globale(self):
        """Progression globale de toutes les campagnes confondues"""
        nb_risques = self.nb_risques_actifs
        if nb_risques == 0:
            return 0
        
        nb_evalues = EvaluationRisque.query\
            .join(Risque)\
            .filter(
                Risque.cartographie_id == self.id,
                Risque.is_archived == False,
                EvaluationRisque.date_confirmation.isnot(None)
            ).distinct(EvaluationRisque.risque_id).count()
        
        return int((nb_evalues / nb_risques) * 100)
    
    # ============================================
    # MÉTHODES D'ARCHIVAGE
    # ============================================
    
    def archiver(self, user_id, reason=None):
        """Archive la cartographie"""
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.archive_reason = reason
    
    def restaurer(self):
        """Restaure une cartographie archivée"""
        self.is_archived = False
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
    
    # ============================================
    # REPRÉSENTATION
    # ============================================
    
    def __repr__(self):
        return f'<Cartographie {self.id}: {self.nom}>'
    
    def to_dict(self):
        """Convertit en dictionnaire pour l'API"""
        campagne_active = self.get_campagne_active()
        return {
            'id': self.id,
            'nom': self.nom,
            'description': self.description,
            'type': self.type_cartographie,
            'pole_id': self.pole_id,
            'direction_id': self.direction_id,
            'service_id': self.service_id,
            'nb_risques': self.nb_risques_actifs,
            'nb_campagnes': self.nb_campagnes,
            'progression': self.progression_globale,
            'campagne_active': campagne_active.to_dict() if campagne_active and hasattr(campagne_active, 'to_dict') else None,
            'campagne_active_id': self.campagne_active_id,
            'is_archived': self.is_archived,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

# -------------------- EVALUATION RISQUE (CORRIGÉ) --------------------
# models.py - Version complète corrigée

# models.py - Classe EvaluationRisque (COMPLÈTE AVEC CORRECTIONS)
class EvaluationRisque(db.Model):
    __tablename__ = 'evaluations_risque'
    
    id = db.Column(db.Integer, primary_key=True)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=False)
    campagne_id = db.Column(db.Integer, db.ForeignKey('campagnes_evaluation.id'), nullable=True)

    # Phase 1 - Pré-évaluation
    referent_pre_evaluation_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_pre_evaluation = db.Column(db.DateTime)
    impact_pre = db.Column(db.Integer)
    probabilite_pre = db.Column(db.Integer)
    niveau_maitrise_pre = db.Column(db.Integer)
    commentaire_pre_evaluation = db.Column(db.Text)
    
    # Phase 2 - Validation  
    validateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_validation = db.Column(db.DateTime)
    statut_validation = db.Column(db.String(20), default='en_attente')
    impact_val = db.Column(db.Integer)
    probabilite_val = db.Column(db.Integer)
    niveau_maitrise_val = db.Column(db.Integer)
    commentaire_validation = db.Column(db.Text)
    
    # Phase 3 - Confirmation
    evaluateur_final_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_confirmation = db.Column(db.DateTime)
    impact_conf = db.Column(db.Integer)
    probabilite_conf = db.Column(db.Integer)
    niveau_maitrise_conf = db.Column(db.Integer)
    commentaire_confirmation = db.Column(db.Text)
    
    # Informations de campagne
    campagne_nom = db.Column(db.String(200))
    campagne_date_debut = db.Column(db.Date)
    campagne_date_fin = db.Column(db.Date)
    campagne_objectif = db.Column(db.Text)
    
    # ============================================================
    # 🔥 RÉSULTATS FINAUX — VERSION ENRICHIE ISO 31000
    # ============================================================
    
    # Score principal (= score NET après application des contrôles)
    score_risque = db.Column(db.Float)                    # ← passé en Float
    niveau_risque = db.Column(db.String(20))
    
    # Score BRUT (avant contrôles) = impact × probabilité
    score_risque_brut = db.Column(db.Float, default=0)
    niveau_risque_brut = db.Column(db.String(20), nullable=True)
    
    # Score NET (après réduction par la maîtrise)
    score_risque_net = db.Column(db.Float, default=0)
    niveau_risque_net = db.Column(db.String(20), nullable=True)
    
    # ============================================================
    # 🔥 TRAÇABILITÉ DE LA MAÎTRISE (NOUVEAU)
    # ============================================================
    
    # Probabilité ajustée = probabilité × (1 - taux_reduction)
    probabilite_ajustee = db.Column(db.Float, nullable=True)
    
    # Taux de réduction appliqué (0.00 → 0.60)
    taux_reduction_maitrise = db.Column(db.Float, default=0)
    
    # Niveau de maîtrise SUGGÉRÉ par les DMR (calculé automatiquement)
    niveau_maitrise_dmr = db.Column(db.Float, nullable=True)
    
    # Écart entre le niveau saisi et celui suggéré par les DMR
    ecart_maitrise = db.Column(db.Float, nullable=True)
    
    type_evaluation = db.Column(db.String(50), default='pre_evaluation')
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ============================================
    # 🔥 CHAMPS POUR LA TRACABILITÉ COMPLÈTE
    # ============================================
    
    origine = db.Column(db.String(50), default='manuel')
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=True)
    constat_id = db.Column(db.Integer, db.ForeignKey('constatations.id'), nullable=True)
    demande_reevaluation_id = db.Column(db.Integer, db.ForeignKey('demandes_reevaluation.id'), nullable=True)
    cartographie_id = db.Column(db.Integer, db.ForeignKey('cartographie.id'), nullable=True)
    
    metadonnees = db.Column(db.JSON, default={
        'source': None,
        'campagne_origine': None,
        'audit_reference': None,
        'constat_reference': None,
        'justification': None,
        'reevaluation_demande_id': None,
        'historique_modifications': [],
        'versions_anterieures': [],
        'date_creation_originale': None
    })
    
    # Audit
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ============================================
    # RELATIONS — INCHANGÉES
    # ============================================
    
    risque = db.relationship('Risque', back_populates='evaluations')
    campagne = db.relationship('CampagneEvaluation', back_populates='evaluations')
    referent_pre_evaluation = db.relationship('User', foreign_keys=[referent_pre_evaluation_id])
    validateur = db.relationship('User', foreign_keys=[validateur_id])
    evaluateur_final = db.relationship('User', foreign_keys=[evaluateur_final_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    audit_source = db.relationship('Audit', 
                                   foreign_keys=[audit_id], 
                                   backref='evaluations_issues_de_audit')
    constat_source = db.relationship('Constatation', 
                                     foreign_keys=[constat_id], 
                                     backref='evaluations_issues_de_constat')
    demande_reevaluation = db.relationship('DemandeReevaluation', 
                                           foreign_keys=[demande_reevaluation_id], 
                                           backref='evaluation_issue_de_la_demande')
    cartographie = db.relationship('Cartographie', 
                                   foreign_keys=[cartographie_id], 
                                   backref='evaluations_risque_issues')

    # ============================================
    # MÉTHODES EXISTANTES (inchangées)
    # ============================================
    
    def get_valeurs_finales(self):
        """Retourne les valeurs finales selon la hiérarchie triphasée"""
        return {
            'impact': self.impact_conf or self.impact_val or self.impact_pre,
            'probabilite': self.probabilite_conf or self.probabilite_val or self.probabilite_pre,
            'niveau_maitrise': self.niveau_maitrise_conf or self.niveau_maitrise_val or self.niveau_maitrise_pre,
            'score': self.score_risque,
            'niveau_risque': self.niveau_risque,
            'phase': 'confirmee' if self.date_confirmation else 
                    'validee' if self.date_validation else 
                    'pre_evaluation'
        }
    
    def est_complete(self):
        return bool(self.date_confirmation)

    def marquer_origine_audit(self, audit_id, constat_id=None, justification=None):
        self.origine = 'audit'
        self.audit_id = audit_id
        self.constat_id = constat_id
        self.metadonnees['source'] = 'audit'
        marquer_json_modifie(self, 'metadonnees')
        self.metadonnees['audit_reference'] = Audit.query.get(audit_id).reference if audit_id else None
        marquer_json_modifie(self, 'metadonnees')
        self.metadonnees['justification'] = justification
        marquer_json_modifie(self, 'metadonnees')
        self.updated_at = datetime.utcnow()
        
        if constat_id:
            constat = Constatation.query.get(constat_id)
            if constat:
                self.metadonnees['constat_reference'] = constat.reference
                marquer_json_modifie(self, 'metadonnees')
        
        self.ajouter_historique_modification(
            'creation_audit',
            f"Évaluation créée depuis l'audit {self.metadonnees.get('audit_reference', 'N/A')}",
            current_user.id if hasattr(current_user, 'id') else None
        )
    
    def marquer_origine_campagne(self, campagne_id, campagne_nom):
        self.origine = 'campagne'
        self.metadonnees['source'] = 'campagne'
        marquer_json_modifie(self, 'metadonnees')
        self.metadonnees['campagne_origine'] = campagne_nom
        marquer_json_modifie(self, 'metadonnees')
        self.updated_at = datetime.utcnow()
    
    def ajouter_historique_modification(self, action, details, user_id):
        if not self.metadonnees:
            self.metadonnees = {}
        
        if 'historique_modifications' not in self.metadonnees:
            self.metadonnees['historique_modifications'] = []
            marquer_json_modifie(self, 'metadonnees')
        
        user_nom = 'Système'
        if user_id:
            user = User.query.get(user_id)
            if user:
                user_nom = user.username
        
        self.metadonnees['historique_modifications'].append({
            'date': datetime.utcnow().isoformat(),
            'action': action,
            'details': details,
            'utilisateur_id': user_id,
            'utilisateur_nom': user_nom
        })
        marquer_json_modifie(self, 'metadonnees')
        
        self.updated_at = datetime.utcnow()
    
    def get_origine_label(self):
        labels = {
            'manuel': '📝 Manuel',
            'audit': '🔍 Audit',
            'reevaluation': '🔄 Réévaluation',
            'campagne': '📊 Campagne'
        }
        return labels.get(self.origine, self.origine)
    
    def get_origine_css(self):
        css = {
            'manuel': 'secondary',
            'audit': 'info',
            'reevaluation': 'warning',
            'campagne': 'success'
        }
        return css.get(self.origine, 'secondary')
    
    def get_historique_complet(self):
        historique = []
        
        if self.created_at:
            historique.append({
                'date': self.created_at,
                'action': 'creation',
                'details': f"Évaluation créée",
                'type': 'creation'
            })
        
        if self.date_pre_evaluation:
            historique.append({
                'date': self.date_pre_evaluation,
                'action': 'pre_evaluation',
                'details': f"Pré-évaluation réalisée",
                'type': 'phase1'
            })
        
        if self.date_validation:
            historique.append({
                'date': self.date_validation,
                'action': 'validation',
                'details': f"Validation par {self.validateur.username if self.validateur else 'N/A'}",
                'type': 'phase2'
            })
        
        if self.date_confirmation:
            historique.append({
                'date': self.date_confirmation,
                'action': 'confirmation',
                'details': f"Confirmation finale par {self.evaluateur_final.username if self.evaluateur_final else 'N/A'}",
                'type': 'phase3'
            })
        
        for mod in self.metadonnees.get('historique_modifications', []):
            historique.append({
                'date': datetime.fromisoformat(mod['date']) if isinstance(mod['date'], str) else mod['date'],
                'action': mod['action'],
                'details': mod['details'],
                'type': 'modification'
            })
        
        historique.sort(key=lambda x: x['date'])
        return historique

    # ============================================================
    # 🔥 NOUVELLES MÉTHODES — COTATION ISO 31000
    # ============================================================
    
    def get_scores_complets(self):
        """
        Retourne un dictionnaire complet des scores brut/net avec
        toutes les métadonnées de calcul. Utilisable dans les templates.
        """
        impact = self.impact_conf or self.impact_val or self.impact_pre
        proba = self.probabilite_conf or self.probabilite_val or self.probabilite_pre
        maitrise = (self.niveau_maitrise_conf 
                    or self.niveau_maitrise_val 
                    or self.niveau_maitrise_pre)
        
        return {
            # Brut
            'score_brut': self.score_risque_brut or (impact * proba if impact and proba else 0),
            'niveau_brut': self.niveau_risque_brut,
            
            # Net
            'score_net': self.score_risque_net or self.score_risque or 0,
            'niveau_net': self.niveau_risque_net or self.niveau_risque,
            
            # Détail du calcul
            'impact': impact,
            'probabilite': proba,
            'niveau_maitrise': maitrise,
            'probabilite_ajustee': self.probabilite_ajustee,
            'taux_reduction': self.taux_reduction_maitrise or 0,
            
            # Cohérence
            'niveau_maitrise_dmr': self.niveau_maitrise_dmr,
            'ecart_maitrise': self.ecart_maitrise,
            'est_coherent': (
                self.ecart_maitrise is not None and self.ecart_maitrise <= 1.5
            ),
            'coherence_statut': self.get_coherence_statut(),
            'coherence_message': self.get_coherence_message(),
        }
    
    def get_coherence_statut(self):
        """Retourne le statut de cohérence maîtrise saisi vs DMR"""
        if self.niveau_maitrise_dmr is None:
            return 'info'
        if self.ecart_maitrise is None:
            return 'info'
        if self.ecart_maitrise <= 0.5:
            return 'success'
        if self.ecart_maitrise <= 1.5:
            return 'warning'
        return 'danger'
    
    def get_coherence_message(self):
        """Retourne un message explicatif sur la cohérence maîtrise"""
        if self.niveau_maitrise_dmr is None:
            return "Aucun dispositif de maîtrise évalué."
        
        maitrise = (self.niveau_maitrise_conf 
                    or self.niveau_maitrise_val 
                    or self.niveau_maitrise_pre)
        
        if maitrise is None:
            return f"Niveau suggéré par les DMR : {self.niveau_maitrise_dmr}/5"
        
        ecart = abs(maitrise - self.niveau_maitrise_dmr)
        
        if ecart <= 0.5:
            return f"✅ Cohérent (écart : {ecart:.1f})"
        elif ecart <= 1.5:
            return f"⚠️ Léger écart ({ecart:.1f}) — à valider"
        else:
            return f"🚨 Écart important ({ecart:.1f}) — revoir la cotation"
    
    def get_pourcentage_reduction(self):
        """Retourne le pourcentage de réduction sous forme lisible"""
        return round((self.taux_reduction_maitrise or 0) * 100)

    @property
    def score_net_safe(self):
        """Score NET avec fallback legacy si colonne absente."""
        val = getattr(self, 'score_risque_net', None)
        return val if val is not None else (self.score_risque or 0)
    
    @property
    def niveau_net_safe(self):
        """Niveau NET avec fallback legacy."""
        val = getattr(self, 'niveau_risque_net', None)
        return val or self.niveau_risque
    
    @property
    def score_brut_safe(self):
        """Score BRUT avec fallback calculé."""
        val = getattr(self, 'score_risque_brut', None)
        if val:
            return val
        impact = self.impact_conf or self.impact_val or self.impact_pre
        proba = self.probabilite_conf or self.probabilite_val or self.probabilite_pre
        return impact * proba if impact and proba else 0
    
    @property
    def niveau_brut_safe(self):
        """Niveau BRUT avec fallback."""
        return getattr(self, 'niveau_risque_brut', None)
    
    @property
    def taux_reduction_safe(self):
        """Taux de réduction avec fallback."""
        return getattr(self, 'taux_reduction_maitrise', 0) or 0
    
    def get_score_affichage(self):
        """
        Retourne une structure prête pour l'affichage :
        - brut + net
        - flèche de réduction
        - couleurs
        """
        def couleur(niveau):
            return {
                'Faible': 'success',
                'Moyen': 'warning',
                'Élevé': 'danger',
                'Critique': 'dark'
            }.get(niveau, 'secondary')
        
        return {
            'brut': {
                'score': self.score_risque_brut or 0,
                'niveau': self.niveau_risque_brut or 'Non évalué',
                'couleur': couleur(self.niveau_risque_brut),
            },
            'net': {
                'score': self.score_risque_net or self.score_risque or 0,
                'niveau': self.niveau_risque_net or self.niveau_risque or 'Non évalué',
                'couleur': couleur(self.niveau_risque_net or self.niveau_risque),
            },
            'reduction': {
                'pourcentage': self.get_pourcentage_reduction(),
                'taux': self.taux_reduction_maitrise or 0,
            },
            'probabilite_ajustee': self.probabilite_ajustee,
        }
    
    def __repr__(self):
        return f'<EvaluationRisque {self.id} pour risque {self.risque_id}>'


    
class CampagneEvaluation(db.Model):
    __tablename__ = 'campagnes_evaluation'
    
    id = db.Column(db.Integer, primary_key=True)
    cartographie_id = db.Column(db.Integer, db.ForeignKey('cartographie.id'), nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    date_debut = db.Column(db.Date)
    date_fin = db.Column(db.Date)
    statut = db.Column(db.String(20), default='en_cours')
    
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.Text)
    
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ✅ RELATION VERS LA CARTOGRAPHIE
    cartographie = db.relationship(
        'Cartographie', 
        foreign_keys=[cartographie_id],  # ✅ SPÉCIFIER LA CLÉ
        back_populates='campagnes'
    )
    
    # Autres relations
    createur = db.relationship('User', foreign_keys=[created_by])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    evaluations = db.relationship('EvaluationRisque', back_populates='campagne', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<CampagneEvaluation {self.id}: {self.nom}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'nom': self.nom,
            'description': self.description,
            'statut': self.statut,
            'date_debut': self.date_debut.isoformat() if self.date_debut else None,
            'date_fin': self.date_fin.isoformat() if self.date_fin else None,
            'is_archived': self.is_archived,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

# -------------------- KRI (CORRIGÉ) --------------------
class KRI(db.Model):
    __tablename__ = 'kri'
    
    id = db.Column(db.Integer, primary_key=True)
    tendance = db.Column(db.String(20), nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    
    # TYPE D'INDICATEUR : 'kri' ou 'kpi'
    type_indicateur = db.Column(db.String(50), nullable=True)  # Ajoutez cette ligne si manquante
    
    # RISQUE ASSOCIÉ (optionnel, surtout pour les KPI)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=True)
    
    # INFORMATIONS DE BASE
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    formule_calcul = db.Column(db.String(300))
    unite_mesure = db.Column(db.String(50))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # SEUILS D'ALERTE
    seuil_alerte = db.Column(db.Float)
    seuil_critique = db.Column(db.Float)
    seuil_cible = db.Column(db.Float, nullable=True) 
    
    # SENS D'ÉVALUATION DES SEUILS
    sens_evaluation_seuil = db.Column(db.String(20), default='superieur')
    # 'superieur' : Risque si valeur actuelle > seuil (défaut)
    # 'inferieur' : Risque si valeur actuelle < seuil
    
    
    # FRÉQUENCE ET RESPONSABLE
    frequence_mesure = db.Column(db.String(50))
    responsable_mesure_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # MÉTADONNÉES SUPPLÉMENTAIRES
    categorie = db.Column(db.String(50))
    source_donnees = db.Column(db.String(100))
    notes_internes = db.Column(db.Text)
    
    # TIMESTAMPS ET ÉTAT
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    est_actif = db.Column(db.Boolean, default=True)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))

    # RELATIONS
    risque = db.relationship('Risque', back_populates='kri')
    responsable_mesure = db.relationship('User', foreign_keys=[responsable_mesure_id], back_populates='kris_geres')
    createur = db.relationship('User', foreign_keys=[created_by], back_populates='kris_crees')
    archive_par = db.relationship('User', foreign_keys=[archived_by])
    mesures = db.relationship('MesureKRI', back_populates='kri', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<{self.get_type_display()} {self.nom}>'

    def to_dict(self):
        return {
            'id': self.id,
            'type_indicateur': self.type_indicateur,
            'risque_id': self.risque_id,
            'nom': self.nom,
            'description': self.description,
            'formule_calcul': self.formule_calcul,
            'unite_mesure': self.unite_mesure,
            'seuil_alerte': self.seuil_alerte,
            'seuil_critique': self.seuil_critique,
            'sens_evaluation_seuil': self.sens_evaluation_seuil,
            'frequence_mesure': self.frequence_mesure,
            'responsable_mesure_id': self.responsable_mesure_id,
            'categorie': self.categorie,
            'source_donnees': self.source_donnees,
            'notes_internes': self.notes_internes,
            'est_actif': self.est_actif,
            'archived_at': self.archived_at.isoformat() if self.archived_at else None,
            'archived_by': self.archived_by,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'created_by': self.created_by
        }

    def archiver(self, user_id):
        """Archiver l'indicateur"""
        self.est_actif = False
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.updated_at = datetime.utcnow()

    def restaurer(self):
        """Restaurer l'indicateur"""
        self.est_actif = True
        self.archived_at = None
        self.archived_by = None
        self.updated_at = datetime.utcnow()

    def get_derniere_mesure(self):
        """Obtenir la dernière mesure"""
        if self.mesures:
            return max(self.mesures, key=lambda x: x.date_mesure)
        return None

    def get_statistiques(self):
        """Obtenir les statistiques de l'indicateur"""
        if not self.mesures:
            return None
            
        valeurs = [m.valeur for m in self.mesures]
        return {
            'moyenne': sum(valeurs) / len(valeurs) if valeurs else 0,
            'min': min(valeurs) if valeurs else 0,
            'max': max(valeurs) if valeurs else 0,
            'nb_mesures': len(valeurs),
            'derniere_valeur': valeurs[-1] if valeurs else None
        }

    def get_etat_alerte(self, valeur):
        """Retourne l'état d'alerte basé sur le sens d'évaluation"""
        if valeur is None:
            return 'inconnu'
        
        # Pour les KPI, on utilise aussi la logique des seuils mais avec des libellés différents
        if self.sens_evaluation_seuil == 'inferieur':
            # Risque/alerte si valeur < seuil
            if self.seuil_critique is not None and valeur <= self.seuil_critique:
                return 'critique' if self.type_indicateur == 'kri' else 'hors_cible'
            elif self.seuil_alerte is not None and valeur <= self.seuil_alerte:
                return 'alerte' if self.type_indicateur == 'kri' else 'sous_performance'
            else:
                return 'normal' if self.type_indicateur == 'kri' else 'dans_cible'
        else:
            # Risque/alerte si valeur > seuil (par défaut)
            if self.seuil_critique is not None and valeur >= self.seuil_critique:
                return 'critique' if self.type_indicateur == 'kri' else 'hors_cible'
            elif self.seuil_alerte is not None and valeur >= self.seuil_alerte:
                return 'alerte' if self.type_indicateur == 'kri' else 'sous_performance'
            else:
                return 'normal' if self.type_indicateur == 'kri' else 'dans_cible'
    
    def get_couleur_etat(self, valeur):
        """Retourne la couleur Bootstrap correspondant à l'état"""
        etat = self.get_etat_alerte(valeur)
        
        if self.type_indicateur == 'kri':
            couleurs = {
                'critique': 'danger',
                'alerte': 'warning',
                'normal': 'success',
                'inconnu': 'secondary'
            }
        else:  # KPI
            couleurs = {
                'hors_cible': 'danger',
                'sous_performance': 'warning',
                'dans_cible': 'success',
                'inconnu': 'secondary'
            }
        
        return couleurs.get(etat, 'secondary')
    
    def get_libelle_etat(self, valeur):
        """Retourne le libellé de l'état selon le type d'indicateur"""
        etat = self.get_etat_alerte(valeur)
        
        if self.type_indicateur == 'kri':
            libelles = {
                'critique': 'CRITIQUE',
                'alerte': 'ALERTE',
                'normal': 'NORMAL',
                'inconnu': 'N/A'
            }
        else:  # KPI
            libelles = {
                'hors_cible': 'HORS CIBLE',
                'sous_performance': 'SOUS-PERFORMANCE',
                'dans_cible': 'DANS CIBLE',
                'inconnu': 'N/A'
            }
        
        return libelles.get(etat, 'INCONNU')
    
    def get_description_sens_evaluation(self):
        """Retourne une description lisible du sens d'évaluation"""
        if self.type_indicateur == 'kri':
            descriptions = {
                'superieur': 'Risque si valeur > seuil',
                'inferieur': 'Risque si valeur < seuil'
            }
        else:  # KPI
            descriptions = {
                'superieur': 'Sous-performance si valeur > seuil',
                'inferieur': 'Sous-performance si valeur < seuil'
            }
        
        return descriptions.get(self.sens_evaluation_seuil, 'Sens non défini')
    
    def get_type_display(self):
        """Retourne l'affichage du type d'indicateur"""
        types = {
            'kri': 'KRI',
            'kpi': 'KPI'
        }
        return types.get(self.type_indicateur, 'Indicateur')
    
    def get_couleur_type(self):
        """Retourne la couleur Bootstrap selon le type"""
        return 'danger' if self.type_indicateur == 'kri' else 'success'
    
    def get_icon_type(self):
        """Retourne l'icône FontAwesome selon le type"""
        return 'exclamation-triangle' if self.type_indicateur == 'kri' else 'chart-line'
    
    def est_associe_risque(self):
        """Vérifie si l'indicateur est associé à un risque"""
        return self.risque_id is not None
    
    def get_risque_associe_info(self):
        """Retourne les informations du risque associé si disponible"""
        if self.risque:
            return {
                'reference': self.risque.reference,
                'intitule': self.risque.intitule,
                'niveau': self.risque.get_derniere_evaluation_niveau() if self.risque.evaluations else 'N/A'
            }
        return None
    
    def peut_etre_supprime(self):
        """Vérifie si l'indicateur peut être supprimé"""
        # Un indicateur sans mesure peut être supprimé
        return len(self.mesures) == 0
    
    def clone(self, nouveau_nom=None, nouveau_createur_id=None):
        """Clone l'indicateur avec un nouveau nom"""
        clone = KRI(
            type_indicateur=self.type_indicateur,
            risque_id=self.risque_id,
            nom=nouveau_nom or f"{self.nom} (Copie)",
            description=self.description,
            formule_calcul=self.formule_calcul,
            unite_mesure=self.unite_mesure,
            seuil_alerte=self.seuil_alerte,
            seuil_critique=self.seuil_critique,
            sens_evaluation_seuil=self.sens_evaluation_seuil,
            frequence_mesure=self.frequence_mesure,
            responsable_mesure_id=self.responsable_mesure_id,
            categorie=self.categorie,
            source_donnees=self.source_donnees,
            notes_internes=self.notes_internes,
            created_by=nouveau_createur_id or self.created_by
        )
        return clone

    @classmethod
    def get_actifs(cls):
        """Obtenir tous les indicateurs actifs"""
        return cls.query.filter_by(est_actif=True).order_by(cls.type_indicateur, cls.nom).all()
    
    @classmethod
    def get_actifs_par_type(cls, type_indicateur):
        """Obtenir tous les indicateurs actifs d'un type spécifique"""
        return cls.query.filter_by(est_actif=True, type_indicateur=type_indicateur).order_by(cls.nom).all()
    
    @classmethod
    def get_kris_actifs(cls):
        """Obtenir tous les KRI actifs"""
        return cls.get_actifs_par_type('kri')
    
    @classmethod
    def get_kpis_actifs(cls):
        """Obtenir tous les KPI actifs"""
        return cls.get_actifs_par_type('kpi')

    @classmethod
    def get_archives(cls):
        """Obtenir tous les indicateurs archivés"""
        return cls.query.filter_by(est_actif=False).order_by(cls.archived_at.desc()).all()

    @classmethod
    def get_par_risque(cls, risque_id):
        """Obtenir les indicateurs d'un risque spécifique"""
        return cls.query.filter_by(risque_id=risque_id, est_actif=True).all()
    
    @classmethod
    def get_sans_risque(cls):
        """Obtenir les indicateurs non associés à un risque"""
        return cls.query.filter(cls.risque_id.is_(None), cls.est_actif==True).all()

    
    def get_difference_cible(self, valeur):
        """
        Calcule la différence entre une valeur et la cible
        Retourne None si pas de cible définie
        """
        if self.type_indicateur != 'kpi' or self.seuil_cible is None:
            return None
        
        try:
            return valeur - self.seuil_cible
        except (TypeError, ValueError):
            return None
    
    def get_interpretation_difference(self, valeur):
        """
        Interprète l'écart par rapport à la cible
        Retourne un dict avec couleur, message et explication
        """
        diff = self.get_difference_cible(valeur)
        if diff is None:
            return None
        
        # Calcul du pourcentage d'écart
        if self.seuil_cible != 0:
            pourcentage = (diff / self.seuil_cible) * 100
        else:
            pourcentage = float('inf') if diff > 0 else float('-inf')
        
        # Interprétation selon le sens d'évaluation
        if self.sens_evaluation_seuil == 'inferieur':
            # Pour un KPI, on veut généralement une valeur ÉLEVÉE (donc diff positive = bonne)
            if diff >= 0:
                if pourcentage > 10:
                    return {
                        'couleur': 'success',
                        'message': 'Excellent',
                        'explication': f'Dépasse la cible de {pourcentage:.1f}%'
                    }
                else:
                    return {
                        'couleur': 'info',
                        'message': 'Atteint',
                        'explication': f'Dans la cible (écart de {pourcentage:.1f}%)'
                    }
            else:
                if pourcentage < -10:
                    return {
                        'couleur': 'danger',
                        'message': 'Critique',
                        'explication': f'Sous la cible de {abs(pourcentage):.1f}%'
                    }
                else:
                    return {
                        'couleur': 'warning',
                        'message': 'Attention',
                        'explication': f'Légèrement sous la cible ({abs(pourcentage):.1f}%)'
                    }
        else:  # sens_evaluation_seuil == 'superieur'
            # Pour certains KPI, on veut une valeur BASSE (ex: taux de défaut)
            if diff <= 0:
                if pourcentage < -10:
                    return {
                        'couleur': 'success',
                        'message': 'Excellent',
                        'explication': f'En dessous de la cible de {abs(pourcentage):.1f}%'
                    }
                else:
                    return {
                        'couleur': 'info',
                        'message': 'Atteint',
                        'explication': f'Dans la cible (écart de {abs(pourcentage):.1f}%)'
                    }
            else:
                if pourcentage > 10:
                    return {
                        'couleur': 'danger',
                        'message': 'Critique',
                        'explication': f'Au-dessus de la cible de {pourcentage:.1f}%'
                    }
                else:
                    return {
                        'couleur': 'warning',
                        'message': 'Attention',
                        'explication': f'Légèrement au-dessus de la cible ({pourcentage:.1f}%)'
                    }
    
    # Optionnel : Ajouter une méthode pour formater la différence
    def format_difference_cible(self, valeur):
        """Formate la différence par rapport à la cible"""
        diff = self.get_difference_cible(valeur)
        if diff is None:
            return "N/A"
        
        signe = "+" if diff > 0 else ""
        return f"{signe}{diff:.2f} {self.unite_mesure or ''}"
    
    @classmethod
    def get_statistiques_globales(cls):
        """Obtenir les statistiques globales des indicateurs"""
        total = cls.query.filter_by(est_actif=True).count()
        kris = cls.query.filter_by(est_actif=True, type_indicateur='kri').count()
        kpis = cls.query.filter_by(est_actif=True, type_indicateur='kpi').count()
        avec_risque = cls.query.filter(cls.risque_id.isnot(None), cls.est_actif==True).count()
        sans_risque = total - avec_risque
        
        return {
            'total': total,
            'kris': kris,
            'kpis': kpis,
            'avec_risque': avec_risque,
            'sans_risque': sans_risque,
            'pourcentage_kris': (kris / total * 100) if total > 0 else 0,
            'pourcentage_kpis': (kpis / total * 100) if total > 0 else 0
        }

# -------------------- MESURE KRI --------------------
class MesureKRI(db.Model):
    __tablename__ = 'mesure_kri'
    
    id = db.Column(db.Integer, primary_key=True)
    updated_at = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    kri_id = db.Column(db.Integer, db.ForeignKey('kri.id'))
    valeur = db.Column(db.Float, nullable=False)
    date_mesure = db.Column(db.DateTime, nullable=False)
    commentaire = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    kri = db.relationship('KRI', back_populates='mesures')
    createur = db.relationship('User', back_populates='mesures_prises', foreign_keys=[created_by])
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

class SousEtapeProcessus(db.Model):
    __tablename__ = 'sous_etape_processus'
    
    id = db.Column(db.Integer, primary_key=True)
    responsable_id = db.Column(db.Integer, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    duree_estimee = db.Column(db.String(50), nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    inputs = db.Column(db.Text, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    outputs = db.Column(db.Text, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    reference = db.Column(db.String(50), nullable=False)
    ordre = db.Column(db.Integer, default=1)
    
    # 🔥 CLÉ ÉTRANGÈRE VERS ETAPE
    etape_id = db.Column(db.Integer, db.ForeignKey('etape_processus.id'), nullable=False)
    
    # Durée estimée
    duree_estimee_jours = db.Column(db.Integer, default=1)
    
    # Statut
    statut = db.Column(db.String(50), default='actif')
    
    # Traçabilité
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ============================================
    # CONTRAINTE UNIQUE COMPOSITE
    # ============================================
    __table_args__ = (
        db.UniqueConstraint('reference', 'client_id', name='uix_sous_etape_reference_client'),
    )
    
    # ============================================
    # RELATIONS
    # ============================================
    
    # 🔥 RELATION VERS ETAPE PARENTE - AVEC back_populates
    etape_parente = db.relationship(
        'EtapeProcessus',
        back_populates='sous_etapes',  # ← Correspond à la relation dans EtapeProcessus
        foreign_keys=[etape_id]
    )
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    @staticmethod
    def generer_reference(client_id):
        from datetime import datetime
        annee = datetime.now().year
        prefixe = f"SE-{annee}-"
        
        count = SousEtapeProcessus.query.filter(
            SousEtapeProcessus.reference.like(f'{prefixe}%'),
            SousEtapeProcessus.client_id == client_id
        ).count()
        
        return f"{prefixe}{(count + 1):04d}"
    
    def __init__(self, **kwargs):
        if 'reference' not in kwargs and 'client_id' in kwargs and kwargs['client_id']:
            kwargs['reference'] = self.generer_reference(kwargs['client_id'])
        
        super().__init__(**kwargs)
    
    def get_statut_label(self):
        labels = {
            'actif': '✅ Actif',
            'inactif': '⛔ Inactif',
            'en_cours': '🔄 En cours',
            'termine': '✅ Terminé'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        css = {
            'actif': 'success',
            'inactif': 'secondary',
            'en_cours': 'warning',
            'termine': 'info'
        }
        return css.get(self.statut, 'secondary')
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'nom': self.nom,
            'description': self.description,
            'ordre': self.ordre,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'duree_estimee_jours': self.duree_estimee_jours,
            'etape_id': self.etape_id,
            'etape_nom': self.etape_parente.nom if self.etape_parente else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'is_archived': self.is_archived,
            'client_id': self.client_id
        }
    
    def __repr__(self):
        return f'<SousEtapeProcessus {self.reference}: {self.nom}>'

# -------------------- LIEN PROCESSUS --------------------
class LienProcessus(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'))
    etape_source_id = db.Column(db.Integer, db.ForeignKey('etape_processus.id'))
    etape_cible_id = db.Column(db.Integer, db.ForeignKey('etape_processus.id'))
    type_lien = db.Column(db.String(50), default='sequence')
    label = db.Column(db.String(100))
    position_x = db.Column(db.Float)
    position_y = db.Column(db.Float)
    direction = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    processus = db.relationship('Processus', back_populates='liens')
    etape_source = db.relationship('EtapeProcessus', foreign_keys=[etape_source_id], backref='liens_sortants')
    etape_cible = db.relationship('EtapeProcessus', foreign_keys=[etape_cible_id], backref='liens_entrants')

# -------------------- ZONE RISQUE PROCESSUS --------------------
class ZoneRisqueProcessus(db.Model):
    __tablename__ = 'zone_risque_processus'
    
    id = db.Column(db.Integer, primary_key=True)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'))
    etape_source_id = db.Column(db.Integer, db.ForeignKey('etape_processus.id'))
    etape_cible_id = db.Column(db.Integer, db.ForeignKey('etape_processus.id'))
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    type_risque = db.Column(db.String(100))
    niveau_risque = db.Column(db.String(20))
    impact = db.Column(db.Text)
    mesures_controle = db.Column(db.Text)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)  # <-- IMPORTANT
    
    # Relations
    processus = db.relationship('Processus', back_populates='zones_risque')
    etape_source = db.relationship('EtapeProcessus', foreign_keys=[etape_source_id], backref='zones_risque_source')
    etape_cible = db.relationship('EtapeProcessus', foreign_keys=[etape_cible_id], backref='zones_risque_cible')
    responsable = db.relationship('User', backref='zones_risque_geres')



# models.py - Classe ControleProcessus (CORRIGÉE)
class ControleProcessus(db.Model):
    __tablename__ = 'controle_processus'
    
    # ============================================
    # COLONNES
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    reference = db.Column(db.String(50), nullable=False)
    type_controle = db.Column(db.String(100))
    frequence = db.Column(db.String(100))
    statut = db.Column(db.String(50), default='actif')
    efficacite = db.Column(db.Integer, default=3)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=False)
    
    # Dates
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)
    date_derniere_execution = db.Column(db.DateTime)
    date_prochaine_execution = db.Column(db.DateTime)
    
    # Responsables
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    createur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Traçabilité
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    # Rattachement au processus (fiche processus) et à l'étape contrôlée
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'), nullable=True, index=True)
    etape_id = db.Column(db.Integer, db.ForeignKey('etape_processus.id'), nullable=True)
    
    # Métadonnées
    metadonnees = db.Column(db.JSON, default={})
    
    # ============================================
    # CONTRAINTE UNIQUE COMPOSITE
    # ============================================
    __table_args__ = (
        db.UniqueConstraint('reference', 'client_id', name='uix_controle_reference_client'),
    )
    
    # ============================================
    # RELATIONS - COMPLÈTES
    # ============================================
    
    risque = db.relationship('Risque', backref='controles_du_risque', lazy=True)
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    createur = db.relationship('User', foreign_keys=[createur_id])
    archive_par = db.relationship('User', foreign_keys=[archived_by])

    def get_dernier_resultat_cn1(self):
        """Dernier résultat du contrôle de 1er niveau : la dernière campagne de contrôle terminée sur ce contrôle
        (taux de conformité et date), ou None. Utilisé par la fiche d'un audit et la feuille de travail."""
        from types import SimpleNamespace
        try:
            camps = [c for c in (self.campagnes_controle or []) if c.taux_conformite is not None and
                     (c.statut or '') in ('termine', 'terminee', 'cloture', 'cloturee', 'validee', 'valide')]
        except Exception:  # noqa: BLE001
            return None
        if not camps:
            return None
        c = max(camps, key=lambda x: (x.date_fin or x.date_debut or date.min))
        quand = c.date_fin or c.date_debut
        return SimpleNamespace(taux_conformite=float(c.taux_conformite or 0), campagne=c,
                               date_execution=datetime.combine(quand, datetime.min.time()) if quand else None)

    def get_dernier_resultat_cn2(self):
        """Le contrôle de 2e niveau n'est pas rattaché à un contrôle de processus : pas de résultat (affiché « Non exécuté »)."""
        return None
    
    # 🔥 RELATION AVEC CONSTATATIONS - AJOUTÉE
    conteneur_constats_controle = db.relationship(
        'Constatation',
        foreign_keys='Constatation.controle_id',
        back_populates='controle',
        lazy=True
    )
    
    # Campagnes de contrôle
    campagnes_controle = db.relationship(
        'CampagneControle',
        foreign_keys='CampagneControle.controle_id',
        back_populates='controle',
        lazy=True,
        cascade='all, delete-orphan'
    )
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    @staticmethod
    def generer_reference(client_id):
        from datetime import datetime
        annee = datetime.now().year
        prefixe = f"CTRL-{annee}-"
        
        count = ControleProcessus.query.filter(
            ControleProcessus.reference.like(f'{prefixe}%'),
            ControleProcessus.client_id == client_id
        ).count()
        
        return f"{prefixe}{(count + 1):04d}"
    
    def __init__(self, **kwargs):
        if 'reference' not in kwargs and 'client_id' in kwargs and kwargs['client_id']:
            kwargs['reference'] = self.generer_reference(kwargs['client_id'])
        
        super().__init__(**kwargs)
    
    def get_statut_label(self):
        labels = {
            'actif': '✅ Actif',
            'inactif': '⛔ Inactif',
            'en_cours': '🔄 En cours',
            'obsolete': '📦 Obsolète'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        css = {
            'actif': 'success',
            'inactif': 'secondary',
            'en_cours': 'warning',
            'obsolete': 'dark'
        }
        return css.get(self.statut, 'secondary')
    
    def get_nb_constats_ouverts(self):
        """Retourne le nombre de constats ouverts liés à ce contrôle"""
        return len([c for c in self.conteneur_constats_controle if c.statut != 'clos'])
    
    def get_constats_ouverts(self):
        """Retourne la liste des constats ouverts"""
        return [c for c in self.conteneur_constats_controle if c.statut != 'clos']
    
    def get_nb_constats_total(self):
        """Retourne le nombre total de constats"""
        return len(self.conteneur_constats_controle)
    
    def get_efficacite_label(self):
        if not self.efficacite:
            return 'Non évalué'
        if self.efficacite >= 4:
            return 'Élevée'
        elif self.efficacite >= 3:
            return 'Moyenne'
        else:
            return 'Faible'
    
    def get_efficacite_css(self):
        if not self.efficacite:
            return 'secondary'
        if self.efficacite >= 4:
            return 'success'
        elif self.efficacite >= 3:
            return 'warning'
        else:
            return 'danger'
    
    def get_nb_campagnes(self):
        return len(self.campagnes_controle) if self.campagnes_controle else 0
    
    def get_campagnes_actives(self):
        if self.campagnes_controle:
            return [c for c in self.campagnes_controle if c.statut == 'en_cours']
        return []
    
    def archiver(self, user_id=None, reason=None):
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.statut = 'obsolete'
    
    def restaurer(self):
        self.is_archived = False
        self.archived_at = None
        self.archived_by = None
        self.statut = 'actif'
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'nom': self.nom,
            'description': self.description,
            'type_controle': self.type_controle,
            'frequence': self.frequence,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'efficacite': self.efficacite,
            'efficacite_label': self.get_efficacite_label(),
            'nb_constats_ouverts': self.get_nb_constats_ouverts(),
            'nb_constats_total': self.get_nb_constats_total(),
            'nb_campagnes': self.get_nb_campagnes(),
            'risque_id': self.risque_id,
            'risque_reference': self.risque.reference if self.risque else None,
            'responsable': self.responsable.username if self.responsable else None,
            'date_derniere_execution': self.date_derniere_execution.isoformat() if self.date_derniere_execution else None,
            'date_prochaine_execution': self.date_prochaine_execution.isoformat() if self.date_prochaine_execution else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'is_archived': self.is_archived,
            'client_id': self.client_id
        }
    
    def __repr__(self):
        return f'<ControleProcessus {self.reference}: {self.nom}>'

# -------------------- ETAPE PROCESSUS --------------------
# ============================================
# CLASSE ETAPE PROCESSUS - CORRIGÉE
# ============================================

class EtapeProcessus(db.Model):
    __tablename__ = 'etape_processus'
    
    id = db.Column(db.Integer, primary_key=True)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'), nullable=False)
    ordre = db.Column(db.Integer, nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    duree_estimee = db.Column(db.String(50))
    inputs = db.Column(db.Text)
    outputs = db.Column(db.Text)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # CHAMPS POUR L'ORGANIGRAMME FLUIDE
    type_etape = db.Column(db.String(20), default='action')
    position_x = db.Column(db.Integer, default=0)
    position_y = db.Column(db.Integer, default=0)
    couleur = db.Column(db.String(20), default='#007bff')
    largeur = db.Column(db.Integer, default=120)
    hauteur = db.Column(db.Integer, default=60)
    
    # TIMESTAMPS POUR SYNCHRO
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # STATUT
    statut = db.Column(db.String(50), default='actif')
    is_archived = db.Column(db.Boolean, default=False)
    
    # ============================================
    # CONTRAINTE UNIQUE COMPOSITE
    # ============================================
    __table_args__ = (
        db.UniqueConstraint('nom', 'processus_id', name='uix_etape_nom_processus'),
    )
    
    # ============================================
    # RELATIONS
    # ============================================
    
    # Relation vers Processus
    processus = db.relationship(
        'Processus',
        back_populates='etapes_associees',
        foreign_keys=[processus_id]
    )
    
    # Relation vers User
    responsable = db.relationship(
        'User',
        backref='etapes_responsables',
        foreign_keys=[responsable_id]
    )
    
    # 🔥 RELATION VERS SOUS_ETAPES - CORRIGÉE
    sous_etapes = db.relationship(
        'SousEtapeProcessus',
        back_populates='etape_parente',  # ← Correspond à la relation dans SousEtapeProcessus
        lazy=True,
        cascade='all, delete-orphan'
    )
    
    # Relation vers ControleProcessus via table de liaison
    controles = db.relationship(
        'ControleProcessus',
        secondary='etape_controle',
        backref='etapes_associees',
        lazy='dynamic'
    )
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def get_statut_label(self):
        labels = {
            'actif': '✅ Actif',
            'inactif': '⛔ Inactif',
            'en_cours': '🔄 En cours',
            'termine': '✅ Terminé'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        css = {
            'actif': 'success',
            'inactif': 'secondary',
            'en_cours': 'warning',
            'termine': 'info'
        }
        return css.get(self.statut, 'secondary')
    
    def get_type_etape_label(self):
        labels = {
            'action': '⚡ Action',
            'decision': '⚖️ Décision',
            'controle': '🔍 Contrôle',
            'attente': '⏳ Attente',
            'fin': '🏁 Fin'
        }
        return labels.get(self.type_etape, self.type_etape)
    
    def get_nb_sous_etapes(self):
        return len(self.sous_etapes) if self.sous_etapes else 0
    
    def get_nb_controles(self):
        return self.controles.count() if hasattr(self, 'controles') else 0
    
    def get_sous_etapes_ordonnees(self):
        if self.sous_etapes:
            return sorted(self.sous_etapes, key=lambda se: se.ordre)
        return []
    
    def to_dict(self):
        return {
            'id': self.id,
            'nom': self.nom,
            'description': self.description,
            'ordre': self.ordre,
            'type_etape': self.type_etape,
            'type_etape_label': self.get_type_etape_label(),
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'duree_estimee': self.duree_estimee,
            'position_x': self.position_x,
            'position_y': self.position_y,
            'couleur': self.couleur,
            'processus_id': self.processus_id,
            'processus_nom': self.processus.nom if self.processus else None,
            'responsable_id': self.responsable_id,
            'responsable_nom': self.responsable.username if self.responsable else None,
            'nb_sous_etapes': self.get_nb_sous_etapes(),
            'nb_controles': self.get_nb_controles(),
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'is_archived': self.is_archived,
            'client_id': self.client_id
        }
    
    def __repr__(self):
        return f'<EtapeProcessus {self.nom} (ordre: {self.ordre})>'


# ============================================
# TABLE DE LIAISON ETAPE-CONTROLE
# ============================================

etape_controle = db.Table('etape_controle',
    db.Column('etape_id', db.Integer, db.ForeignKey('etape_processus.id'), primary_key=True),
    db.Column('controle_id', db.Integer, db.ForeignKey('controle_processus.id'), primary_key=True)
)


# ============================================
# CLASSE PROCESSUS - CORRIGÉE
# ============================================
class Processus(db.Model):
    __tablename__ = 'processus'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'))
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'))
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    version = db.Column(db.String(20))
    statut = db.Column(db.String(20), default='actif')
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # NOUVEAUX CHAMPS POUR SYNCHRONISATION
    a_besoin_sync = db.Column(db.Boolean, default=True)
    derniere_sync_organigramme = db.Column(db.DateTime)
    nb_etapes = db.Column(db.Integer, default=0)
    nb_liens = db.Column(db.Integer, default=0)

    # CHAMPS POUR ORGANIGRAMME FLUIDE
    largeur_canvas = db.Column(db.Integer, default=2000)
    hauteur_canvas = db.Column(db.Integer, default=1500)
    zoom_par_defaut = db.Column(db.Float, default=1.0)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ============================================
    # CONTRAINTES UNIQUES
    # ============================================
    __table_args__ = (
        db.UniqueConstraint('nom', 'client_id', name='uix_processus_nom_client'),
    )
    
    # ============================================
    # RELATIONS
    # ============================================
    
    direction = db.relationship(
        'Direction',
        foreign_keys=[direction_id],
        backref='processus_direction',
        lazy=True
    )
    
    service = db.relationship(
        'Service',
        foreign_keys=[service_id],
        backref='processus_service',
        lazy=True
    )
    
    responsable = db.relationship(
        'User',
        foreign_keys=[responsable_id],
        backref='processus_responsable',
        lazy=True
    )
    
    # 🔥 RELATION VERS ETAPES
    etapes_associees = db.relationship(
        'EtapeProcessus',
        back_populates='processus',
        lazy=True,
        cascade='all, delete-orphan',
        foreign_keys='EtapeProcessus.processus_id'
    )
    
    # 🔥 RELATION VERS ZONES RISQUE
    zones_risque = db.relationship(
        'ZoneRisqueProcessus',
        back_populates='processus',
        lazy=True,
        cascade='all, delete-orphan'
    )
    
    # 🔥 RELATION VERS CONTROLES - SUPPRIMÉE
    # La colonne 'processus_id' n'existe pas dans ControleProcessus
    # Si vous voulez lier Processus et ControleProcessus, ajoutez la colonne dans ControleProcessus
    
    # 🔥 RELATION VERS LIENS
    liens = db.relationship(
        'LienProcessus',
        back_populates='processus',
        lazy=True,
        cascade='all, delete-orphan',
        foreign_keys='LienProcessus.processus_id'
    )
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES
    # ============================================
    
    @property
    def nb_etapes_total(self):
        return len(self.etapes_associees) if self.etapes_associees else 0
    
    @property
    def nb_etapes_actives(self):
        if self.etapes_associees:
            return len([e for e in self.etapes_associees if e.statut == 'actif'])
        return 0
    
    @property
    def nb_zones_risque(self):
        return len(self.zones_risque) if self.zones_risque else 0
    
    @property
    def nb_liens_total(self):
        return len(self.liens) if self.liens else 0
    
    @property
    def statut_label(self):
        labels = {
            'actif': '✅ Actif',
            'inactif': '⛔ Inactif',
            'en_construction': '🔄 En construction',
            'obsolete': '📦 Obsolète'
        }
        return labels.get(self.statut, self.statut)
    
    @property
    def statut_css(self):
        css = {
            'actif': 'success',
            'inactif': 'secondary',
            'en_construction': 'warning',
            'obsolete': 'dark'
        }
        return css.get(self.statut, 'secondary')
    
    @property
    def progression_globale(self):
        if not self.etapes_associees:
            return 0
        
        total = len(self.etapes_associees)
        if total == 0:
            return 0
        
        termines = len([e for e in self.etapes_associees if e.statut == 'termine'])
        return int((termines / total) * 100)
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def get_etapes_ordonnees(self):
        if self.etapes_associees:
            return sorted(self.etapes_associees, key=lambda e: e.ordre)
        return []
    
    def get_etapes_actives(self):
        if self.etapes_associees:
            return [e for e in self.etapes_associees if e.statut == 'actif']
        return []
    
    def get_etapes_terminees(self):
        if self.etapes_associees:
            return [e for e in self.etapes_associees if e.statut == 'termine']
        return []
    
    def ajouter_etape(self, nom, ordre=None, description=None, **kwargs):
        if ordre is None:
            ordre = self.nb_etapes_total + 1
        
        etape = EtapeProcessus(
            nom=nom,
            ordre=ordre,
            description=description,
            processus_id=self.id,
            client_id=self.client_id,
            **kwargs
        )
        
        self.etapes_associees.append(etape)
        self.nb_etapes = self.nb_etapes_total
        return etape
    
    def ajouter_zone_risque(self, nom, description=None, niveau_risque='moyen'):
        from models import ZoneRisqueProcessus
        
        zone = ZoneRisqueProcessus(
            nom=nom,
            description=description,
            niveau_risque=niveau_risque,
            processus_id=self.id,
            client_id=self.client_id
        )
        
        self.zones_risque.append(zone)
        return zone
    
    def to_dict(self, include_etapes=False):
        data = {
            'id': self.id,
            'nom': self.nom,
            'description': self.description,
            'statut': self.statut,
            'statut_label': self.statut_label,
            'statut_css': self.statut_css,
            'progression_globale': self.progression_globale,
            'nb_etapes': self.nb_etapes_total,
            'nb_etapes_actives': self.nb_etapes_actives,
            'nb_zones_risque': self.nb_zones_risque,
            'nb_liens': self.nb_liens_total,
            'direction_id': self.direction_id,
            'direction_nom': self.direction.nom if self.direction else None,
            'service_id': self.service_id,
            'service_nom': self.service.nom if self.service else None,
            'responsable_id': self.responsable_id,
            'responsable_nom': self.responsable.username if self.responsable else None,
            'version': self.version,
            'a_besoin_sync': self.a_besoin_sync,
            'derniere_sync_organigramme': self.derniere_sync_organigramme.isoformat() if self.derniere_sync_organigramme else None,
            'largeur_canvas': self.largeur_canvas,
            'hauteur_canvas': self.hauteur_canvas,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'client_id': self.client_id
        }
        
        if include_etapes and self.etapes_associees:
            data['etapes'] = [e.to_dict() for e in self.get_etapes_ordonnees()]
        
        return data
    
    def __repr__(self):
        return f'<Processus {self.nom}>'

veille_risques = db.Table('veille_risques',
    db.Column('veille_id', db.Integer, 
              db.ForeignKey('veille_reglementaire.id', ondelete='CASCADE'), 
              primary_key=True),
    db.Column('risque_id', db.Integer, 
              db.ForeignKey('risques.id', ondelete='CASCADE'), 
              primary_key=True),
    db.Column('type_lien', db.String(50), default='impact'),
    db.Column('date_association', db.DateTime, default=datetime.utcnow),
    db.Column('associe_par', db.Integer, db.ForeignKey('user.id'))
)

# ============================================
# ORGANISMES RÉGULATEURS (défini AVANT VeilleReglementaire)
# ============================================

veille_organismes = db.Table('veille_organismes',
    db.Column('veille_id', db.Integer, 
              db.ForeignKey('veille_reglementaire.id', ondelete='CASCADE'), 
              primary_key=True),
    db.Column('organisme_id', db.Integer, 
              db.ForeignKey('organismes_regulateurs.id', ondelete='CASCADE'), 
              primary_key=True),
    db.Column('date_association', db.DateTime, default=datetime.utcnow)
)
# ============================================
# TABLE D'ASSOCIATION : VEILLE ↔ PÔLES
# ============================================

veille_poles = db.Table('veille_poles',
    db.Column('veille_id', 
              db.Integer, 
              db.ForeignKey('veille_reglementaire.id', ondelete='CASCADE'), 
              primary_key=True),
    db.Column('pole_id', 
              db.Integer, 
              db.ForeignKey('poles.id', ondelete='CASCADE'), 
              primary_key=True),
    db.Column('impact', db.String(20), default='moyen'),  # faible, moyen, eleve
    db.Column('date_association', db.DateTime, default=datetime.utcnow)
)
class OrganismeRegulateur(db.Model):
    """Organisme émetteur de réglementations"""
    __tablename__ = 'organismes_regulateurs'
    
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    nom_complet = db.Column(db.String(300))
    description = db.Column(db.Text)
    site_web = db.Column(db.String(300))
    pays = db.Column(db.String(100))
    type_organisme = db.Column(db.String(50))
    
    email_contact = db.Column(db.String(200))
    telephone = db.Column(db.String(20))
    
    logo = db.Column(db.String(500))
    couleur = db.Column(db.String(20), default='#3b82f6')
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))    # ✅ AJOUTER CETTE LIGNE
    is_active = db.Column(db.Boolean, default=True)
    
    # Relations
    veilles = db.relationship(
        'VeilleReglementaire',
        secondary=veille_organismes,
        back_populates='organismes'
    )
    createur = db.relationship('User', foreign_keys=[created_by])   # ✅ AJOUTER CETTE LIGNE
    
    __table_args__ = (
        db.UniqueConstraint('code', 'client_id', name='uix_organisme_code_client'),
    )
    
    def __repr__(self):
        return f'<Organisme {self.code}: {self.nom}>'
# -------------------- VEILLE REGLEMENTAIRE --------------------
class VeilleReglementaire(db.Model):
    """Veille réglementaire avec workflow d'archivage et multi-tenant"""
    __tablename__ = 'veille_reglementaire'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Informations principales
    titre = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text)
    reference = db.Column(db.String(100))
    type_reglementation = db.Column(db.String(100))
    organisme_emetteur = db.Column(db.String(200))
    
    # Dates
    date_publication = db.Column(db.Date)
    date_application = db.Column(db.Date)
    
    # Statut et impact
    statut = db.Column(db.String(20), default='en_vigueur')
    impact_estime = db.Column(db.String(20))
    
    # État
    is_active = db.Column(db.Boolean, default=True)
    is_archived = db.Column(db.Boolean, default=False)
    
    # Archivage (nouveau)
    archived_at = db.Column(db.DateTime, nullable=True)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    archive_reason = db.Column(db.String(500), nullable=True)
    
    # Traçabilité
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    metadonnees = db.Column(db.JSON, default=dict)
    source_type = db.Column(db.String(50))  # 'legifrance', 'laws_africa', 'manuel'
    source_id = db.Column(db.String(255))   # JORFTEXT, LEGIARTI, FRBR URI...
    source_url = db.Column(db.String(500))  # URL directe vers la source
    source_hash = db.Column(db.String(64))  # SHA256 du contenu pour détecter les modifs
    date_derniere_sync = db.Column(db.DateTime)
    # ✅ Rattachement organisationnel
    pays_id = db.Column(db.Integer, db.ForeignKey('pays.id'), nullable=True)
    pole_id = db.Column(db.Integer, db.ForeignKey('poles.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=True)
    
    # Relations
    pays = db.relationship('Pays', foreign_keys=[pays_id], backref='veilles_reglementaires')
    pole = db.relationship('Pole', foreign_keys=[pole_id], backref='veilles_reglementaires')
    direction = db.relationship('Direction', foreign_keys=[direction_id], backref='veilles_reglementaires')
    service = db.relationship('Service', foreign_keys=[service_id], backref='veilles_reglementaires')
    
    @property
    def perimetre_applicable(self):
        """Retourne le périmètre d'application lisible"""
        if self.service_id and self.service:
            return f"Service : {self.service.nom}"
        elif self.direction_id and self.direction:
            return f"Direction : {self.direction.nom}"
        elif self.pole_id and self.pole:
            return f"Pôle : {self.pole.nom}"
        elif self.pays_id and self.pays:
            return f"Pays : {self.pays.nom}"
        return "Global (toute l'organisation)"
    
    @property
    def perimetre_type(self):
        """Retourne le type de périmètre"""
        if self.service_id:
            return 'service'
        elif self.direction_id:
            return 'direction'
        elif self.pole_id:
            return 'pole'
        elif self.pays_id:
            return 'pays'
        return 'global'
    
    @property
    def perimetre_couleur(self):
        """Retourne la couleur associée au périmètre"""
        couleurs = {
            'service': 'info',
            'direction': 'primary',
            'pole': 'warning',
            'pays': 'success',
            'global': 'secondary'
        }
        return couleurs.get(self.perimetre_type, 'secondary')
    # ============================================
    # RELATIONS
    # ============================================
    createur = db.relationship(
        'User', 
        back_populates='veilles_crees', 
        foreign_keys=[created_by]
    )
    archiviste = db.relationship(
        'User', 
        foreign_keys=[archived_by]
    )
    actions = db.relationship(
        'ActionConformite', 
        back_populates='veille', 
        lazy='dynamic',
        cascade='all, delete-orphan'
    )
    documents = db.relationship(
        'VeilleDocument', 
        back_populates='veille', 
        lazy='dynamic',
        cascade='all, delete-orphan'
    )
    workflow_approbation = db.relationship(
        'VeilleWorkflowApprobation',
        back_populates='veille',
        uselist=False,
        cascade='all, delete-orphan'
    )
    organismes = db.relationship(
        'OrganismeRegulateur',
        secondary=veille_organismes,
        back_populates='veilles',
        lazy='select'
    )
    risques_associes = db.relationship(
        'Risque',
        secondary=veille_risques,
        backref=db.backref('veilles_associees', lazy='dynamic'),
        lazy='select'
    )
    poles_associes = db.relationship(
        'Pole',
        secondary=veille_poles,
        backref=db.backref('veilles_associees', lazy='dynamic'),
        lazy='select'
    )
    
    def creer_risque_depuis_veille(self, user_id, cartographie_id=None):
        """Crée automatiquement un risque à partir de cette veille"""
        from models import Risque
        
        annee = datetime.now().year
        count = Risque.query.filter(Risque.reference.like(f'RSQ-{annee}-%')).count()
        reference = f'RSQ-{annee}-{(count + 1):04d}'
        
        risque = Risque(
            reference=reference,
            intitule=f"Non-conformité à {self.titre}",
            description=(
                f"Risque de non-conformité à la réglementation '{self.titre}' "
                f"({self.reference or 'sans réf'}).\n\n{self.description or ''}"
            ),
            categorie='Conformité',
            type_risque='Réglementaire',
            cartographie_id=cartographie_id,
            client_id=self.client_id,
            created_by=user_id,
            statut='actif'
        )
        
        db.session.add(risque)
        db.session.flush()
        
        self.risques_associes.append(risque)
        db.session.commit()
        
        return risque
    # ============================================
    # PROPRIÉTÉS CALCULÉES
    # ============================================
    @property
    def organismes_noms(self):
        """Retourne les noms des organismes séparés par des virgules"""
        if not self.organismes:
            return self.organisme_emetteur or '-'
        return ', '.join([o.nom for o in self.organismes])
    @property
    def actions_actives(self):
        """Retourne les actions actives (non archivées)"""
        return self.actions.filter_by(is_archived=False).all()
    
    @property
    def actions_archivees(self):
        """Retourne les actions archivées"""
        return self.actions.filter_by(is_archived=True).all()
    
    @property
    def nb_actions_actives(self):
        """Nombre d'actions actives"""
        return self.actions.filter_by(is_archived=False).count()
    
    @property
    def nb_actions_archivees(self):
        """Nombre d'actions archivées"""
        return self.actions.filter_by(is_archived=True).count()
    
    @property
    def nb_documents(self):
        """Nombre de documents"""
        return self.documents.count()
    
    @property
    def days_until_application(self):
        """Nombre de jours avant application"""
        if not self.date_application:
            return None
        return (self.date_application - _aujourdhui()).days
    
    @property
    def statut_label(self):
        """Libellé du statut"""
        labels = {
            'en_vigueur': '✅ En vigueur',
            'projet': '📝 Projet',
            'abroge': '⛔ Abrogé',
            'suspendu': '⏸️ Suspendu'
        }
        return labels.get(self.statut, self.statut)
    
    @property
    def statut_css(self):
        """Classe CSS pour le statut"""
        css = {
            'en_vigueur': 'success',
            'projet': 'warning',
            'abroge': 'secondary',
            'suspendu': 'info'
        }
        return css.get(self.statut, 'secondary')
    
    @property
    def impact_label(self):
        """Libellé de l'impact"""
        labels = {
            'eleve': '🔴 Élevé',
            'moyen': '🟡 Moyen',
            'faible': '🟢 Faible'
        }
        return labels.get(self.impact_estime, '⚪ Non évalué')
    
    @property
    def impact_css(self):
        """Classe CSS pour l'impact"""
        css = {
            'eleve': 'danger',
            'moyen': 'warning',
            'faible': 'success'
        }
        return css.get(self.impact_estime, 'secondary')
    
    __table_args__ = (
        db.Index('ix_veille_client_statut', 'client_id', 'statut'),
        db.Index('ix_veille_date_application', 'date_application'),
        db.Index('ix_veille_archive_active', 'is_archived', 'is_active'),
        db.Index('ix_veille_impact', 'impact_estime'),
    )
    
    # ============================================
    # MÉTHODES D'ARCHIVAGE
    # ============================================
    def archiver(self, user_id, reason=None):
        """Archive la veille"""
        self.is_archived = True
        self.is_active = False
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.archive_reason = reason
        self.updated_at = datetime.utcnow()
    
    def restaurer(self):
        """Restaure une veille archivée"""
        self.is_archived = False
        self.is_active = True
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.updated_at = datetime.utcnow()
    
    def __repr__(self):
        return f'<VeilleReglementaire {self.id}: {self.titre[:50]}>'

# ============================================
# MENACES IGNORÉES (historique)
# ============================================

class MenaceIgnoree(db.Model):
    """Historique des menaces ignorées par l'utilisateur"""
    __tablename__ = 'menaces_ignorees'
    
    id = db.Column(db.Integer, primary_key=True)
    hash_menace = db.Column(db.String(64), nullable=False, index=True)
    titre = db.Column(db.String(500))
    source = db.Column(db.String(50))
    raison_ignore = db.Column(db.Text)
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    ignore_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    client = db.relationship('Client', foreign_keys=[client_id])
    utilisateur = db.relationship('User', foreign_keys=[ignore_par])
    
    __table_args__ = (
        db.UniqueConstraint('hash_menace', 'client_id', name='uix_menace_ignoree'),
    )
    
    def __repr__(self):
        return f'<MenaceIgnoree {self.hash_menace}>'

class VeilleCommentaire(db.Model):
    """Commentaires collaboratifs sur une veille"""
    __tablename__ = 'veille_commentaires'
    
    id = db.Column(db.Integer, primary_key=True)
    veille_id = db.Column(db.Integer, db.ForeignKey('veille_reglementaire.id'), nullable=False)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    contenu = db.Column(db.Text, nullable=False)
    parent_id = db.Column(db.Integer, db.ForeignKey('veille_commentaires.id'))
    mentions = db.Column(db.JSON, default=list)
    is_edited = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    
    veille = db.relationship('VeilleReglementaire', backref='commentaires_collab')
    utilisateur = db.relationship('User')
    parent = db.relationship('VeilleCommentaire', remote_side=[id], backref='reponses')


class VeilleFavori(db.Model):
    """Favoris utilisateur"""
    __tablename__ = 'veille_favoris'
    
    id = db.Column(db.Integer, primary_key=True)
    veille_id = db.Column(db.Integer, db.ForeignKey('veille_reglementaire.id'), nullable=False)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    veille = db.relationship('VeilleReglementaire', backref='favoris_users')
    utilisateur = db.relationship('User')
    
    __table_args__ = (
        db.UniqueConstraint('veille_id', 'utilisateur_id', name='uix_favori'),
    )
class MatriceConformite(db.Model):
    """Matrice de conformité veille × organisation"""
    __tablename__ = 'matrice_conformite'
    
    id = db.Column(db.Integer, primary_key=True)
    veille_id = db.Column(db.Integer, db.ForeignKey('veille_reglementaire.id'), nullable=False)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'))
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'))
    
    statut_conformite = db.Column(db.String(20))  # conforme, partiel, non_conforme, na
    commentaire = db.Column(db.Text)
    preuves = db.Column(db.Text)
    
    evalue_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_evaluation = db.Column(db.DateTime, default=datetime.utcnow)
    prochaine_evaluation = db.Column(db.Date)
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    
    veille = db.relationship('VeilleReglementaire', backref='matrices_conformite')
    direction = db.relationship('Direction')
    service = db.relationship('Service')
    evaluateur = db.relationship('User', foreign_keys=[evalue_par])
# -------------------- ACTION CONFORMITE --------------------
class ActionConformite(db.Model):
    """Action de conformité liée à une veille"""
    __tablename__ = 'action_conformite'
    
    id = db.Column(db.Integer, primary_key=True)
    veille_id = db.Column(db.Integer, db.ForeignKey('veille_reglementaire.id'), nullable=False)
    
    description = db.Column(db.Text, nullable=False)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Dates
    date_echeance = db.Column(db.Date)
    date_accomplissement = db.Column(db.Date)
    
    # Statut
    statut = db.Column(db.String(20), default='a_faire')  # a_faire, en_cours, termine
    commentaire = db.Column(db.Text)
    
    # État
    is_active = db.Column(db.Boolean, default=True)
    is_archived = db.Column(db.Boolean, default=False)
    
    # Archivage (nouveau)
    archived_at = db.Column(db.DateTime, nullable=True)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Traçabilité
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ============================================
    # RELATIONS
    # ============================================
    veille = db.relationship('VeilleReglementaire', back_populates='actions')
    responsable = db.relationship(
        'User', 
        back_populates='actions_conformite', 
        foreign_keys=[responsable_id]
    )
    archiviste = db.relationship('User', foreign_keys=[archived_by])
    __table_args__ = (
        db.Index('ix_action_veille_statut', 'veille_id', 'statut'),
        db.Index('ix_action_echeance', 'date_echeance'),
        db.Index('ix_action_archived', 'is_archived'),
    )
    # ============================================
    # PROPRIÉTÉS CALCULÉES
    # ============================================
    @property
    def statut_label(self):
        """Libellé du statut"""
        labels = {
            'a_faire': '📝 À faire',
            'en_cours': '🔄 En cours',
            'termine': '✅ Terminé'
        }
        return labels.get(self.statut, self.statut)
    
    @property
    def statut_css(self):
        """Classe CSS pour le statut"""
        css = {
            'a_faire': 'warning',
            'en_cours': 'info',
            'termine': 'success'
        }
        return css.get(self.statut, 'secondary')
    
    @property
    def est_en_retard(self):
        """Vérifie si l'action est en retard"""
        if self.statut == 'termine':
            return False
        if not self.date_echeance:
            return False
        return self.date_echeance < _aujourdhui()
    
    @property
    def jours_retard(self):
        """Nombre de jours de retard"""
        if not self.est_en_retard:
            return 0
        return (_aujourdhui() - self.date_echeance).days
    
    @property
    def jours_restants(self):
        """Nombre de jours restants avant échéance"""
        if self.statut == 'termine' or not self.date_echeance:
            return None
        delta = (self.date_echeance - _aujourdhui()).days
        return delta if delta >= 0 else 0
    
    # ============================================
    # MÉTHODES D'ARCHIVAGE
    # ============================================
    def archiver(self, user_id=None):
        """Archive l'action"""
        self.is_archived = True
        self.is_active = False
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.updated_at = datetime.utcnow()
    
    def restaurer(self):
        """Restaure une action archivée"""
        self.is_archived = False
        self.is_active = True
        self.archived_at = None
        self.archived_by = None
        self.updated_at = datetime.utcnow()
    
    def __repr__(self):
        return f'<ActionConformite {self.id}: {self.description[:30]}>'

# ============================================
# WORKFLOW D'APPROBATION VEILLE
# ============================================

class VeilleWorkflowApprobation(db.Model):
    """Workflow d'approbation d'une veille réglementaire"""
    __tablename__ = 'veille_workflow_approbation'
    
    id = db.Column(db.Integer, primary_key=True)
    veille_id = db.Column(
        db.Integer, 
        db.ForeignKey('veille_reglementaire.id', ondelete='CASCADE'), 
        nullable=False,
        unique=True
    )
    
    # Étape actuelle
    etape_actuelle = db.Column(db.String(50), default='brouillon')
    # Valeurs : brouillon, en_relecture, approuvee, en_vigueur, rejetee
    
    # Approbateurs désignés
    approbateur_niveau1_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    approbateur_niveau2_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Dates clés
    date_envoi_relecture = db.Column(db.DateTime)
    date_approbation_n1 = db.Column(db.DateTime)
    date_approbation_n2 = db.Column(db.DateTime)
    date_rejet = db.Column(db.DateTime)
    
    # Commentaires
    commentaire_relecture = db.Column(db.Text)
    commentaire_approbation_n1 = db.Column(db.Text)
    commentaire_approbation_n2 = db.Column(db.Text)
    commentaire_rejet = db.Column(db.Text)
    
    # Historique JSON
    historique_etapes = db.Column(db.JSON, default=list)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    veille = db.relationship(
        'VeilleReglementaire', 
        back_populates='workflow_approbation'
    )
    approbateur_n1 = db.relationship('User', foreign_keys=[approbateur_niveau1_id])
    approbateur_n2 = db.relationship('User', foreign_keys=[approbateur_niveau2_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def get_etape_label(self):
        labels = {
            'brouillon': '📝 Brouillon',
            'en_relecture': '🔍 En relecture',
            'approuvee': '✅ Approuvée (N1)',
            'en_vigueur': '🟢 En vigueur',
            'rejetee': '❌ Rejetée'
        }
        return labels.get(self.etape_actuelle, self.etape_actuelle)
    
    def get_couleur_etape(self):
        couleurs = {
            'brouillon': 'secondary',
            'en_relecture': 'warning',
            'approuvee': 'info',
            'en_vigueur': 'success',
            'rejetee': 'danger'
        }
        return couleurs.get(self.etape_actuelle, 'secondary')
    
    def get_etape_icone(self):
        icones = {
            'brouillon': 'fa-pen',
            'en_relecture': 'fa-eye',
            'approuvee': 'fa-stamp',
            'en_vigueur': 'fa-check-double',
            'rejetee': 'fa-times'
        }
        return icones.get(self.etape_actuelle, 'fa-question-circle')
    
    def get_progression_pourcentage(self):
        progression = {
            'brouillon': 0,
            'en_relecture': 33,
            'approuvee': 66,
            'en_vigueur': 100,
            'rejetee': 0
        }
        return progression.get(self.etape_actuelle, 0)
    
    def _ajouter_historique(self, ancienne, nouvelle, user_id, commentaire):
        if not self.historique_etapes:
            self.historique_etapes = []
        
        user = User.query.get(user_id)
        self.historique_etapes.append({
            'date': datetime.utcnow().isoformat(),
            'ancienne_etape': ancienne,
            'nouvelle_etape': nouvelle,
            'utilisateur_id': user_id,
            'utilisateur_nom': user.username if user else 'Système',
            'commentaire': commentaire
        })
        marquer_json_modifie(self, 'historique_etapes')
    
    # ============================================
    # TRANSITIONS
    # ============================================
    
    def envoyer_en_relecture(self, user_id, commentaire=None):
        if self.etape_actuelle != 'brouillon':
            return False, "Seul un brouillon peut être envoyé en relecture"
        
        ancien = self.etape_actuelle
        self.etape_actuelle = 'en_relecture'
        self.date_envoi_relecture = datetime.utcnow()
        self.commentaire_relecture = commentaire
        self._ajouter_historique(ancien, self.etape_actuelle, user_id, commentaire)
        self.updated_at = datetime.utcnow()
        return True, "Veille envoyée en relecture"
    
    def approuver_niveau1(self, user_id, commentaire=None):
        if self.etape_actuelle != 'en_relecture':
            return False, "La veille doit être en relecture"
        
        ancien = self.etape_actuelle
        self.etape_actuelle = 'approuvee'
        self.date_approbation_n1 = datetime.utcnow()
        self.approbateur_niveau1_id = user_id
        self.commentaire_approbation_n1 = commentaire
        self._ajouter_historique(ancien, self.etape_actuelle, user_id, commentaire)
        self.updated_at = datetime.utcnow()
        return True, "Veille approuvée niveau 1"
    
    def approuver_niveau2(self, user_id, commentaire=None):
        if self.etape_actuelle != 'approuvee':
            return False, "La veille doit être approuvée niveau 1"
        
        ancien = self.etape_actuelle
        self.etape_actuelle = 'en_vigueur'
        self.date_approbation_n2 = datetime.utcnow()
        self.approbateur_niveau2_id = user_id
        self.commentaire_approbation_n2 = commentaire
        self._ajouter_historique(ancien, self.etape_actuelle, user_id, commentaire)
        self.updated_at = datetime.utcnow()
        
        # Mettre à jour le statut de la veille
        if self.veille:
            self.veille.statut = 'en_vigueur'
        
        return True, "Veille approuvée niveau 2"
    
    def rejeter(self, user_id, raison):
        if self.etape_actuelle not in ['en_relecture', 'approuvee']:
            return False, "Aucune relecture en cours"
        
        if not raison or len(raison.strip()) < 5:
            return False, "Veuillez fournir une raison (min 5 caractères)"
        
        ancien = self.etape_actuelle
        self.etape_actuelle = 'rejetee'
        self.date_rejet = datetime.utcnow()
        self.commentaire_rejet = raison
        self._ajouter_historique(ancien, self.etape_actuelle, user_id, raison)
        self.updated_at = datetime.utcnow()
        return True, "Veille rejetée"
    
    # ============================================
    # PERMISSIONS
    # ============================================
    
    def peut_approuver_n1(self, user):
        if self.etape_actuelle != 'en_relecture':
            return False
        
        veille = self.veille
        # Le manager du pôle concerné
        if veille.pole and veille.pole.responsable_id == user.id:
            return True
        # Le manager de la direction concernée
        if veille.direction and veille.direction.responsable_id == user.id:
            return True
        # L'admin client
        if user.is_client_admin:
            return True
        return False    
    def peut_approuver_n2(self, user):
        if self.etape_actuelle != 'approuvee':
            return False
        if user.role == 'super_admin' or getattr(user, 'is_client_admin', False):
            return True
        if self.approbateur_niveau2_id == user.id:
            return True
        return user.has_permission('can_approve_veille')
    
    def peut_rejeter(self, user):
        if self.etape_actuelle not in ['en_relecture', 'approuvee']:
            return False
        if user.role == 'super_admin' or getattr(user, 'is_client_admin', False):
            return True
        if user.id in [self.approbateur_niveau1_id, self.approbateur_niveau2_id]:
            return True
        return user.has_permission('can_approve_veille')
    
    def __repr__(self):
        return f'<VeilleWorkflow {self.veille_id} - {self.etape_actuelle}>'

# -------------------- VEILLE DOCUMENT --------------------
class VeilleDocument(db.Model):
    """Document attaché à une veille"""
    __tablename__ = 'veille_document'
    
    id = db.Column(db.Integer, primary_key=True)
    veille_id = db.Column(db.Integer, db.ForeignKey('veille_reglementaire.id'), nullable=False)
    
    nom_fichier = db.Column(db.String(255), nullable=False)  # Nom unique sur disque
    nom_original = db.Column(db.String(255), nullable=False)  # Nom d'origine
    type_fichier = db.Column(db.String(255))  # Extension
    taille = db.Column(db.Integer)  # En octets
    
    # Traçabilité
    uploaded_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ============================================
    # RELATIONS
    # ============================================
    veille = db.relationship('VeilleReglementaire', back_populates='documents')
    uploader = db.relationship('User', back_populates='documents_veille')
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES
    # ============================================
    @property
    def taille_formatee(self):
        """Taille formatée (Ko, Mo)"""
        if not self.taille:
            return "0 o"
        if self.taille < 1024:
            return f"{self.taille} o"
        elif self.taille < 1024 * 1024:
            return f"{self.taille / 1024:.1f} Ko"
        else:
            return f"{self.taille / (1024 * 1024):.1f} Mo"
    
    @property
    def icon_class(self):
        """Icône selon le type"""
        icons = {
            'pdf': 'fa-file-pdf text-danger',
            'doc': 'fa-file-word text-primary',
            'docx': 'fa-file-word text-primary',
            'xls': 'fa-file-excel text-success',
            'xlsx': 'fa-file-excel text-success',
            'ppt': 'fa-file-powerpoint text-warning',
            'pptx': 'fa-file-powerpoint text-warning',
            'jpg': 'fa-file-image text-info',
            'jpeg': 'fa-file-image text-info',
            'png': 'fa-file-image text-info'
        }
        return icons.get((self.type_fichier or '').lower(), 'fa-file text-secondary')
    
    def __repr__(self):
        return f'<VeilleDocument {self.id}: {self.nom_original}>'

# ============================================
# LISTENERS SQLALCHEMY
# ============================================
# ⚠️ À PLACER TOUT À LA FIN DE models.py
# APRÈS la définition de VeilleReglementaire et VeilleAuditTrail

from sqlalchemy import event
import os


# ============================================
# LISTENER : Audit Trail Veille Réglementaire
# ============================================

@event.listens_for(VeilleReglementaire, 'before_update')
def veille_before_update(mapper, connection, target):
    """
    Capture les modifications avant update pour alimenter VeilleAuditTrail.
    
    ⚠️ Placé à la fin de models.py pour éviter les imports circulaires.
    """
    from sqlalchemy.orm import Session
    
    # Essayer d'obtenir les infos de contexte Flask (sans crasher si absent)
    user_id = None
    ip_address = None
    user_agent = None
    
    try:
        from flask import request, g, has_request_context
        if has_request_context():
            user_id = getattr(g, 'user_id', None)
            ip_address = request.remote_addr
            user_agent = request.user_agent.string[:500] if request.user_agent else None
    except Exception:
        # Pas dans un contexte Flask (ex: script CLI) → on continue sans
        pass
    
    # Créer une session séparée pour lire l'ancien état
    session = Session(bind=connection)
    
    try:
        old_state = session.query(VeilleReglementaire).get(target.id)
        
        if not old_state:
            return  # Nouvel enregistrement, rien à comparer
        
        champs_a_surveiller = [
            'titre', 'statut', 'impact_estime',
            'date_application', 'date_publication',
            'description', 'reference',
            'type_reglementation', 'organisme_emetteur'
        ]
        
        for champ in champs_a_surveiller:
            old_value = getattr(old_state, champ, None)
            new_value = getattr(target, champ, None)
            
            # Ne logger que si la valeur a changé
            if old_value != new_value:
                trail = VeilleAuditTrail(
                    veille_id=target.id,
                    action='update',
                    champ_modifie=champ,
                    ancienne_valeur=str(old_value) if old_value is not None else None,
                    nouvelle_valeur=str(new_value) if new_value is not None else None,
                    utilisateur_id=user_id,
                    ip_address=ip_address,
                    user_agent=user_agent,
                    client_id=target.client_id
                )
                session.add(trail)
        
        session.commit()
        
    except Exception as e:
        session.rollback()
        _journal(f"⚠️ Erreur audit trail veille {target.id}: {e}")
    finally:
        session.close()


@event.listens_for(VeilleReglementaire, 'after_insert')
def veille_after_insert(mapper, connection, target):
    """Log la création d'une veille"""
    from sqlalchemy.orm import Session
    
    user_id = None
    ip_address = None
    user_agent = None
    
    try:
        from flask import request, g, has_request_context
        if has_request_context():
            user_id = getattr(g, 'user_id', None)
            ip_address = request.remote_addr
            user_agent = request.user_agent.string[:500] if request.user_agent else None
    except Exception:
        pass
    
    session = Session(bind=connection)
    try:
        trail = VeilleAuditTrail(
            veille_id=target.id,
            action='create',
            champ_modifie=None,
            ancienne_valeur=None,
            nouvelle_valeur=f"Veille créée : {target.titre}",
            utilisateur_id=user_id,
            ip_address=ip_address,
            user_agent=user_agent,
            client_id=target.client_id
        )
        session.add(trail)
        session.commit()
    except Exception as e:
        session.rollback()
        _journal(f"⚠️ Erreur audit trail create veille {target.id}: {e}")
    finally:
        session.close()
# -------------------- AUDIT --------------------
# -------------------- AUDIT --------------------
# models.py - Classe Audit (COMPLÈTE AVEC TOUTES LES MODIFICATIONS)

# models.py - Classe Audit (COMPLÈTE AVEC CORRECTIONS)
# ============================================
# MODÈLE AUDIT - CORRIGÉ ET COMPLET
# ============================================
# ============================================
# VEILLE AUDIT TRAIL (Journal d'audit)
# ============================================

class VeilleAuditTrail(db.Model):
    """Journal d'audit pour toutes les actions sur les veilles"""
    __tablename__ = 'veille_audit_trail'
    
    id = db.Column(db.Integer, primary_key=True)
    veille_id = db.Column(
        db.Integer, 
        db.ForeignKey('veille_reglementaire.id', ondelete='CASCADE')
    )
    
    action = db.Column(db.String(50))  # create, update, archive, restore, delete, approve, reject
    champ_modifie = db.Column(db.String(100))
    ancienne_valeur = db.Column(db.Text)
    nouvelle_valeur = db.Column(db.Text)
    
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(500))
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    
    veille = db.relationship('VeilleReglementaire', backref='audit_trails')
    utilisateur = db.relationship('User', foreign_keys=[utilisateur_id])
    
    def get_action_label(self):
        labels = {
            'create': '🆕 Création',
            'update': '✏️ Modification',
            'archive': '📦 Archivage',
            'restore': '♻️ Restauration',
            'delete': '🗑️ Suppression',
            'approve': '✅ Approbation',
            'reject': '❌ Rejet'
        }
        return labels.get(self.action, self.action)
    
    def __repr__(self):
        return f'<AuditTrail {self.action} veille={self.veille_id}>'
# Statuts « réalisé » et « hors calcul » communs aux audits, recommandations, plans d'action et missions
# (l'application a employé plusieurs graphies au fil du temps : on les accepte toutes)
STATUTS_FINIS = {'termine', 'terminee', 'cloture', 'cloturee', 'clos', 'close', 'archive', 'realise', 'realisee', 'definitif'}
STATUTS_REALISES = {'termine', 'terminee', 'realise', 'realisee', 'mise_en_oeuvre', 'mis_en_oeuvre', 'implementee',
                    'cloture', 'cloturee', 'clos', 'close'}
STATUTS_EXCLUS = {'annule', 'annulee', 'rejete', 'rejetee', 'abandonne', 'abandonnee'}
SOUS_STATUTS_REDACTION = {'redaction', 'rapport', 'relecture', 'correction', 'validation'}


class Audit(db.Model):
    __tablename__ = 'audits'
    
    # ============================================
    # COLONNES
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    etat_rapport = db.Column(db.String(20), nullable=True)   # None/brouillon, provisoire, definitif
    rapport_provisoire_le = db.Column(db.DateTime, nullable=True)
    rapport_provisoire_par_id = db.Column(db.Integer, nullable=True)
    date_limite_reponses = db.Column(db.Date, nullable=True)
    rapport_definitif_le = db.Column(db.DateTime, nullable=True)
    rapport_definitif_par_id = db.Column(db.Integer, nullable=True)
    dossier_rouvert_le = db.Column(db.DateTime, nullable=True)       # dossier rouvert après le rapport définitif (egalyx/dossier_fige.py)
    dossier_rouvert_par_id = db.Column(db.Integer, nullable=True)
    dossier_rouvert_motif = db.Column(db.String(500), nullable=True)
    entite_auditable_id = db.Column(db.Integer, nullable=True, index=True)   # univers d'audit (egalyx/fonction_audit.py)
    redaction_rapport = db.Column(db.JSON, nullable=True)   # résumé exécutif et conclusion de la mission (egalyx/ia_audit.py)
    commentaires = db.Column(db.Text, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    reference = db.Column(db.String(50), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    type_audit = db.Column(db.String(50), nullable=False)
    
    # Dates
    date_debut_prevue = db.Column(db.Date)
    date_fin_prevue = db.Column(db.Date)
    date_debut_reelle = db.Column(db.Date)
    date_fin_reelle = db.Column(db.Date)
    
    # Statuts
    statut = db.Column(db.String(50), default='planifie')
    sous_statut = db.Column(db.String(50), default='planification')
    
    # Informations supplémentaires
    portee = db.Column(db.Text)
    objectifs = db.Column(db.Text)
    criteres = db.Column(db.Text)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus_activite.id'), nullable=True)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    equipe_audit_ids = db.Column(db.String(500))
    participants_ids = db.Column(db.String(500))
    observateurs_ids = db.Column(db.String(500))
    parties_prenantes = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    processus_concerne = db.Column(db.String(500))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Membres externes
    membres_externes = db.Column(db.JSON, nullable=True, default=list)
    
    # ============================================
    # 🔥 RELATIONS AVEC back_populates UNIQUES
    # ============================================
    
    # Mission associée
    mission_associee = db.relationship(
        'MissionAudit', 
        backref='audit_lie', 
        uselist=False,
        foreign_keys='MissionAudit.audit_id'
    )
    
    # Relations utilisateurs avec back_populates uniques
    createur = db.relationship(
        'User', 
        foreign_keys=[created_by],
        back_populates='audits_createur'
    )
    
    responsable = db.relationship(
        'User', 
        foreign_keys=[responsable_id],
        back_populates='audits_responsable'
    )
    
    archiveur = db.relationship(
        'User', 
        foreign_keys=[archived_by],
        back_populates='audits_archiveur'
    )
    
    # Processus
    processus = db.relationship(
        'ProcessusActivite', 
        backref='audits_associes',
        foreign_keys=[processus_id]
    )
    
    # Relations avec les autres modèles
    constatations = db.relationship(
        'Constatation', 
        back_populates='audit', 
        lazy=True, 
        cascade='all, delete-orphan'
    )
    
    recommandations = db.relationship(
        'Recommandation', 
        back_populates='audit', 
        lazy=True, 
        cascade='all, delete-orphan'
    )
    
    plans_action = db.relationship(
        'PlanAction', 
        back_populates='audit', 
        lazy=True, 
        cascade='all, delete-orphan'
    )
    
    audit_risques = db.relationship(
        'AuditRisque', 
        back_populates='audit', 
        lazy=True, 
        cascade='all, delete-orphan'
    )
    
    # 🔥 RELATION VERS DEMANDE REEVALUATION - AVEC NOM UNIQUE
    demandes_reevaluation = db.relationship(
        'DemandeReevaluation', 
        foreign_keys='DemandeReevaluation.audit_id',
        backref='audit_source_audit',
        lazy=True
    )
    
    # ============================================
    # CONTRAINTES
    # ============================================
    __table_args__ = (
        db.UniqueConstraint('reference', 'client_id', name='uix_audit_reference_client'),
    )
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES
    # ============================================
    
    @property
    def programme_associe(self):
        """Retourne le programme d'audit associé via la mission"""
        if self.mission_associee:
            return self.mission_associee.programme
        return None
    
    @property
    def processus_audite_display(self):
        """Retourne le nom du processus audité pour l'affichage"""
        if self.processus:
            return self.processus.nom
        elif self.processus_concerne:
            return self.processus_concerne
        return "Non spécifié"
    
    @property
    def taux_traitement_constats(self):
        """Part des constatations traitées : close = 100, en action = 50, à valider = 25, à analyser = 0."""
        constats = list(self.constatations or [])
        if not constats:
            return 0
        poids = {'clos': 100, 'close': 100, 'cloture': 100, 'en_action': 50, 'a_valider': 25}
        return round(sum(poids.get(c.statut or '', 0) for c in constats) / len(constats), 2)

    @property
    def progression_globale(self):
        """Avancement de la mission, phase par phase (voir STATUTS_* en tête de fichier) :
        planifiée 0 % (10 % si le travail est préparé) ; terrain 20 à 80 % selon les feuilles de travail ;
        rédaction 80 % ; rapport provisoire 90 % ; rapport définitif ou audit terminé 100 %."""
        statut = (self.statut or '').lower()
        if self.etat_rapport == 'definitif' or statut in STATUTS_FINIS:
            return 100
        if self.etat_rapport == 'provisoire':
            return 90
        if statut in ('en_validation', 'validation', 'rapport') or (self.sous_statut or '') in SOUS_STATUTS_REDACTION:
            return 80
        feuilles = [f for f in (getattr(self, 'feuilles_travail', None) or []) if not getattr(f, 'is_archived', False)]
        if feuilles:
            travail = sum(f.progression for f in feuilles) / (100.0 * len(feuilles))
        elif self.constatations:
            travail = self.taux_traitement_constats / 100.0
        else:
            travail = 0
        if statut in ('planifie', 'brouillon', '') and travail == 0:
            return 10 if feuilles else 0
        return round(20 + 60 * min(1, travail), 2)

    @property
    def taux_realisation_recommandations(self):
        """Recommandations réalisées / recommandations à mettre en œuvre (les rejetées et annulées ne comptent pas)."""
        recos = [r for r in (self.recommandations or []) if (r.statut or '') not in STATUTS_EXCLUS]
        if not recos:
            return 0
        faites = sum(1 for r in recos if (r.statut or '') in STATUTS_REALISES)
        return round(faites / len(recos) * 100, 2)

    @property
    def taux_realisation_plans(self):
        """Plans d'action terminés / plans d'action à réaliser (les annulés ne comptent pas)."""
        plans = [p for p in (self.plans_action or []) if (p.statut or '') not in STATUTS_EXCLUS]
        if not plans:
            return 0
        faits = sum(1 for p in plans if (p.statut or '') in STATUTS_REALISES)
        return round(faits / len(plans) * 100, 2)
    
    @property
    def score_global(self):
        """Score global de l'audit - Moyenne pondérée"""
        if not self.constatations and not self.recommandations and not self.plans_action:
            return 0
        
        poids = {
            'progression': 0.4,
            'recommandations': 0.4,
            'plans': 0.2
        }
        
        score = (
            self.taux_traitement_constats * poids['progression'] +
            self.taux_realisation_recommandations * poids['recommandations'] +
            self.taux_realisation_plans * poids['plans']
        )
        
        return min(round(score, 2), 100)
    
    @property
    def couleur_progression(self):
        """Retourne la couleur Bootstrap en fonction du score"""
        score = self.score_global
        if score >= 80:
            return 'success'
        elif score >= 60:
            return 'info'
        elif score >= 40:
            return 'warning'
        else:
            return 'danger'
    
    @property
    def pourcentage_completion(self):
        """Pourcentage de completion basé sur les dates"""
        if not self.date_debut_reelle or not self.date_fin_prevue:
            return 0
        
        if self.date_fin_reelle:
            return 100
        
        aujourdhui = _aujourdhui()
        
        if aujourdhui < self.date_debut_reelle:
            return 0
        
        if aujourdhui > self.date_fin_prevue:
            return 100
        
        duree_totale = (self.date_fin_prevue - self.date_debut_reelle).days
        duree_ecoulee = (aujourdhui - self.date_debut_reelle).days
        
        if duree_totale <= 0:
            return 100
        
        pourcentage = (duree_ecoulee / duree_totale) * 100
        return min(round(pourcentage, 2), 100)
    
    @property
    def progression(self):
        """Alias pour progression_globale (compatibilité)"""
        return self.progression_globale
    
    # ============================================
    # MÉTHODES STATIQUES
    # ============================================
    
    @staticmethod
    def generer_reference(client_id):
        """Génère une référence unique PAR CLIENT"""
        from datetime import datetime
        annee = datetime.now().year
        prefixe = f"AUD-{annee}-"
        
        count = Audit.query.filter(
            Audit.reference.like(f'{prefixe}%'),
            Audit.client_id == client_id
        ).count()
        
        return f"{prefixe}{(count + 1):04d}"
    
    # ============================================
    # MÉTHODES DE GESTION D'ÉQUIPE
    # ============================================
    
    def get_equipe_audit(self):
        """Retourne la liste des utilisateurs de l'équipe d'audit"""
        if self.equipe_audit_ids:
            try:
                ids = [int(id.strip()) for id in self.equipe_audit_ids.split(',') if id.strip()]
                if ids:
                    return User.query.filter(User.id.in_(ids)).all()
            except (ValueError, AttributeError):
                return []
        return []
    
    def get_equipe_complete(self):
        """Retourne l'équipe complète (internes + externes)"""
        equipe = []
        
        # Utilisateurs avec compte
        users = self.get_equipe_audit()
        for user in users:
            equipe.append({
                'id': user.id,
                'nom': user.nom or '',
                'prenom': user.prenom or '',
                'username': user.username,
                'email': user.email,
                'role': user.role,
                'department': user.department,
                'type': 'utilisateur'
            })
        
        # Membres externes
        if self.membres_externes:
            for membre in self.membres_externes:
                equipe.append({
                    'id': f"ext_{len(equipe)}",
                    'nom': membre.get('nom', ''),
                    'prenom': membre.get('prenom', ''),
                    'email': membre.get('email', ''),
                    'fonction': membre.get('fonction', ''),
                    'organisation': membre.get('organisation', ''),
                    'type': 'externe'
                })
        
        return equipe
    
    def ajouter_membre_externe(self, nom, prenom, email, fonction='', organisation=''):
        """Ajoute un membre externe à l'équipe"""
        if not self.membres_externes:
            self.membres_externes = []
        
        nouveau_membre = {
            'nom': nom,
            'prenom': prenom,
            'email': email,
            'fonction': fonction,
            'organisation': organisation
        }
        
        self.membres_externes.append(nouveau_membre)
        marquer_json_modifie(self, 'membres_externes')
        return nouveau_membre
    
    def supprimer_membre_externe(self, index):
        """Supprime un membre externe de l'équipe"""
        if self.membres_externes and 0 <= index < len(self.membres_externes):
            marquer_json_modifie(self, 'membres_externes')
            return self.membres_externes.pop(index)
        return None
    
    def supprimer_utilisateur_equipe(self, user_id):
        """Supprime un utilisateur de l'équipe"""
        if self.equipe_audit_ids:
            try:
                ids = [int(id.strip()) for id in self.equipe_audit_ids.split(',') if id.strip()]
                if user_id in ids:
                    ids.remove(user_id)
                    
                    if ids:
                        self.equipe_audit_ids = ','.join(str(id) for id in ids)
                    else:
                        self.equipe_audit_ids = ''
                    
                    return True
            except (ValueError, AttributeError):
                pass
        return False
    
    # ============================================
    # MÉTHODES DE GESTION DES PARTICIPANTS
    # ============================================
    
    def get_participants(self):
        """Retourne la liste des participants"""
        if self.participants_ids:
            try:
                ids = [int(id.strip()) for id in self.participants_ids.split(',') if id.strip()]
                if ids:
                    return User.query.filter(User.id.in_(ids)).all()
            except (ValueError, AttributeError):
                return []
        return []
    
    def get_observateurs(self):
        """Retourne la liste des observateurs"""
        if self.observateurs_ids:
            try:
                ids = [int(id.strip()) for id in self.observateurs_ids.split(',') if id.strip()]
                if ids:
                    return User.query.filter(User.id.in_(ids)).all()
            except (ValueError, AttributeError):
                return []
        return []
    
    # ============================================
    # 🔥 MÉTHODES POUR L'INTÉGRATION GRC
    # ============================================
    
    def get_risques_lies(self):
        """Retourne tous les risques liés à cet audit"""
        risques = []
        risques_ids = set()
        
        # Via les constatations
        for constat in self.constatations:
            if constat.risque_id and constat.risque_id not in risques_ids:
                risque = Risque.query.get(constat.risque_id)
                if risque and not risque.is_archived:
                    risques.append(risque)
                    risques_ids.add(constat.risque_id)
        
        # Via les recommandations
        for reco in self.recommandations:
            if reco.risque_id and reco.risque_id not in risques_ids:
                risque = Risque.query.get(reco.risque_id)
                if risque and not risque.is_archived:
                    risques.append(risque)
                    risques_ids.add(reco.risque_id)
        
        # Via les plans d'action
        for plan in self.plans_action:
            if plan.risque_id and plan.risque_id not in risques_ids:
                risque = Risque.query.get(plan.risque_id)
                if risque and not risque.is_archived:
                    risques.append(risque)
                    risques_ids.add(plan.risque_id)
        
        # Via la table d'association directe
        for audit_risque in self.audit_risques:
            if audit_risque.risque_id and audit_risque.risque_id not in risques_ids:
                risque = Risque.query.get(audit_risque.risque_id)
                if risque and not risque.is_archived:
                    risques.append(risque)
                    risques_ids.add(audit_risque.risque_id)
        
        return risques
    
    def get_demandes_reevaluation(self):
        """Retourne toutes les demandes de réévaluation liées à cet audit"""
        return DemandeReevaluation.query.filter_by(
            audit_id=self.id,
            client_id=self.client_id
        ).order_by(DemandeReevaluation.date_demande.desc()).all()
    
    def get_nb_demandes_reevaluation_en_attente(self):
        """Retourne le nombre de demandes de réévaluation en attente"""
        return DemandeReevaluation.query.filter_by(
            audit_id=self.id,
            statut='en_attente',
            client_id=self.client_id
        ).count()
    
    def get_risques_avec_contexte_grc(self):
        """Retourne les risques avec leur contexte GRC complet"""
        result = []
        for risque in self.get_risques_lies():
            # Récupérer les DMR
            dispositifs = DispositifMaitrise.query.filter_by(
                risque_id=risque.id,
                is_archived=False
            ).all()
            
            # Récupérer les contrôles
            controles = ControleProcessus.query.filter_by(
                risque_id=risque.id,
                statut='actif'
            ).all()
            
            # Récupérer les constats de cet audit pour ce risque
            constats = [c for c in self.constatations if c.risque_id == risque.id]
            
            result.append({
                'risque': risque,
                'derniere_evaluation': risque.derniere_evaluation,
                'dispositifs': dispositifs,
                'nb_dispositifs': len(dispositifs),
                'controles': controles,
                'nb_controles': len(controles),
                'constats': constats,
                'nb_constats': len(constats),
                'nb_constats_ouverts': len([c for c in constats if c.statut != 'clos'])
            })
        
        return result
    
    # ============================================
    # MÉTHODES DE GESTION DES STATUTS
    # ============================================
    
    def set_processus(self, processus_id=None, nom_manuel=None):
        """Définit le processus audité soit par ID soit par nom manuel"""
        if processus_id:
            self.processus_id = processus_id
            self.processus_concerne = None
        elif nom_manuel:
            self.processus_concerne = nom_manuel
            self.processus_id = None
    
    def get_statut_display(self):
        """Retourne le statut formaté pour l'affichage"""
        statuts = {
            'planifie': 'Planifié',
            'en_cours': 'En cours',
            'termine': 'Terminé',
            'suspendu': 'Suspendu',
            'annule': 'Annulé'
        }
        return statuts.get(self.statut, self.statut)
    
    def get_sous_statut_display(self):
        """Retourne le sous-statut formaté"""
        sous_statuts = {
            'planification': 'Planification',
            'preparation': 'Préparation',
            'execution': 'Exécution',
            'rapport': 'Rapport',
            'suivi': 'Suivi',
            'cloture': 'Clôture'
        }
        return sous_statuts.get(self.sous_statut, self.sous_statut)
    
    def update_progression(self):
        """Met à jour automatiquement le statut en fonction de la progression"""
        if self.date_fin_reelle:
            self.statut = 'termine'
        elif self.date_debut_reelle and not self.date_fin_reelle:
            self.statut = 'en_cours'
        
        # Mise à jour du sous-statut basé sur la progression
        progression = self.score_global
        if progression >= 90:
            self.sous_statut = 'cloture'
        elif progression >= 70:
            self.sous_statut = 'suivi'
        elif progression >= 40:
            self.sous_statut = 'rapport'
        elif progression >= 20:
            self.sous_statut = 'execution'
        elif progression > 0:
            self.sous_statut = 'preparation'
        else:
            self.sous_statut = 'planification'
    
    # ============================================
    # MÉTHODE DE REPRÉSENTATION
    # ============================================
    
    def __repr__(self):
        return f'<Audit {self.reference}: {self.titre}>'
    
    def to_dict(self):
        """Convertit l'audit en dictionnaire"""
        return {
            'id': self.id,
            'reference': self.reference,
            'titre': self.titre,
            'description': self.description,
            'type_audit': self.type_audit,
            'statut': self.statut,
            'sous_statut': self.sous_statut,
            'statut_display': self.get_statut_display(),
            'sous_statut_display': self.get_sous_statut_display(),
            'date_debut_prevue': self.date_debut_prevue.isoformat() if self.date_debut_prevue else None,
            'date_fin_prevue': self.date_fin_prevue.isoformat() if self.date_fin_prevue else None,
            'date_debut_reelle': self.date_debut_reelle.isoformat() if self.date_debut_reelle else None,
            'date_fin_reelle': self.date_fin_reelle.isoformat() if self.date_fin_reelle else None,
            'processus_audite': self.processus_audite_display,
            'responsable': self.responsable.username if self.responsable else None,
            'score_global': self.score_global,
            'progression_globale': self.progression_globale,
            'taux_realisation_recommandations': self.taux_realisation_recommandations,
            'taux_realisation_plans': self.taux_realisation_plans,
            'nb_constatations': len(self.constatations) if self.constatations else 0,
            'nb_recommandations': len(self.recommandations) if self.recommandations else 0,
            'nb_plans_action': len(self.plans_action) if self.plans_action else 0,
            'is_archived': self.is_archived,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }


# ============================================
# MODÈLE AUDIT RISQUE - CORRIGÉ
# ============================================

class AuditRisque(db.Model):
    __tablename__ = 'audit_risques'
    
    id = db.Column(db.Integer, primary_key=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=False)
    impact_audit = db.Column(db.String(50))
    commentaire = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations corrigées
    audit = db.relationship('Audit', back_populates='audit_risques')
    risque = db.relationship('Risque', backref='audit_associations')
    
    def __repr__(self):
        return f'<AuditRisque audit={self.audit_id} risque={self.risque_id}>'


# ============================================
# MODÈLE CONSTATATION - CORRIGÉ ET COMPLET
# ============================================

class Constatation(db.Model):
    __tablename__ = 'constatations'
    
    id = db.Column(db.Integer, primary_key=True)
    critere = db.Column(db.Text, nullable=True)   # 5C : référentiel / norme non respecté
    consequence = db.Column(db.Text, nullable=True)   # 5C : effet ou risque qui en découle
    reponse_audite = db.Column(db.Text, nullable=True)   # réponse du management au rapport provisoire
    position_audite = db.Column(db.String(20), nullable=True)   # accord / partiel / desaccord
    plan_audite = db.Column(db.Text, nullable=True)
    date_engagement = db.Column(db.Date, nullable=True)
    reponse_par_id = db.Column(db.Integer, nullable=True)
    reponse_le = db.Column(db.DateTime, nullable=True)
    feuille_source_id = db.Column(db.Integer, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    reference = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    type_constatation = db.Column(db.String(50), nullable=False)
    gravite = db.Column(db.String(50))
    criticite = db.Column(db.String(50))
    processus_concerne = db.Column(db.String(500))
    cause_racine = db.Column(db.Text)
    documents_justificatifs = db.Column(db.Text)
    statut = db.Column(db.String(50), default='a_analyser')
    fichiers_ids = db.Column(db.String(500))
    preuves = db.Column(db.Text)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    conclusion = db.Column(db.Text)
    commentaires = db.Column(db.Text)
    recommandations_immediates = db.Column(db.Text)
    
    # ============================================
    # 🔥 CHAMPS POUR LA LIAISON AVEC DMR ET CONTRÔLES
    # ============================================
    dispositif_id = db.Column(db.Integer, db.ForeignKey('dispositifs_maitrise.id'), nullable=True)
    controle_id = db.Column(db.Integer, db.ForeignKey('controle_processus.id'), nullable=True)
    
    # ============================================
    # 🔥 CHAMPS POUR LA RÉÉVALUATION
    # ============================================
    demande_reevaluation_id = db.Column(db.Integer, db.ForeignKey('demandes_reevaluation.id'), nullable=True)
    reevaluation_demandee = db.Column(db.Boolean, default=False)
    reevaluation_statut = db.Column(db.String(50), default='non_demandee')
    
    # ============================================
    # RELATIONS - CORRIGÉES AVEC back_populates
    # ============================================
    
    # Relations existantes
    audit = db.relationship('Audit', back_populates='constatations')
    risque = db.relationship('Risque', backref='constatations_risque')
    createur = db.relationship('User', foreign_keys=[created_by])
    recommandations = db.relationship('Recommandation', back_populates='constatation', lazy=True)
    
    # 🔥 RELATIONS CORRIGÉES - AVEC back_populates UNIQUES
    dispositif = db.relationship(
        'DispositifMaitrise', 
        foreign_keys=[dispositif_id], 
        back_populates='conteneur_constats_dispositif'
    )
    
    controle = db.relationship(
        'ControleProcessus', 
        foreign_keys=[controle_id], 
        back_populates='conteneur_constats_controle'
    )
    
    demande_reevaluation = db.relationship(
        'DemandeReevaluation', 
        foreign_keys=[demande_reevaluation_id], 
        backref='conteneur_constat_source'
    )
    
    # ============================================
    # CONTRAINTE UNIQUE COMPOSITE
    # ============================================
    __table_args__ = (
        db.UniqueConstraint('reference', 'client_id', name='uix_constatation_reference_client'),
    )
    
    # ============================================
    # MÉTHODE STATIQUE DE GÉNÉRATION
    # ============================================
    
    @staticmethod
    def generer_reference(client_id):
        """Génère une référence unique PAR CLIENT"""
        from datetime import datetime
        annee = datetime.now().year
        prefixe = f"CONST-{annee}-"
        
        count = Constatation.query.filter(
            Constatation.reference.like(f'{prefixe}%'),
            Constatation.client_id == client_id
        ).count()
        
        return f"{prefixe}{(count + 1):04d}"
    
    # ============================================
    # INITIALISATION
    # ============================================
    
    def __init__(self, **kwargs):
        """Initialise une constatation avec génération automatique de la référence"""
        if 'reference' not in kwargs and 'client_id' in kwargs and kwargs['client_id']:
            kwargs['reference'] = self.generer_reference(kwargs['client_id'])
        
        super().__init__(**kwargs)
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES
    # ============================================
    
    @property
    def get_preuves_list(self):
        """Retourne la liste des preuves"""
        if self.preuves:
            return [p.strip() for p in self.preuves.split(',') if p.strip()]
        return []
    
    @property
    def get_couleur_statut(self):
        """Couleur Bootstrap pour le statut"""
        couleurs = {
            'a_analyser': 'secondary',
            'a_valider': 'warning',
            'en_action': 'info',
            'clos': 'success'
        }
        return couleurs.get(self.statut, 'light')
    
    @property
    def couleur_criticite(self):
        """Couleur pour la criticité"""
        return {
            'mineure': 'info',
            'moyenne': 'warning',
            'majeure': 'danger',
            'critique': 'dark'
        }.get(self.criticite or 'mineure', 'secondary')
    
    @property
    def get_gravite_label(self):
        """Libellé de la gravité"""
        labels = {
            'faible': 'Faible',
            'moyenne': 'Moyenne',
            'elevee': 'Élevée',
            'critique': 'Critique'
        }
        return labels.get(self.gravite, 'Non définie')
    
    @property
    def get_statut_label(self):
        """Libellé du statut en français"""
        labels = {
            'a_analyser': 'À analyser',
            'a_valider': 'À valider',
            'en_action': 'En action',
            'clos': 'Clos'
        }
        return labels.get(self.statut, self.statut)
    
    @property
    def get_reevaluation_statut_label(self):
        """Libellé du statut de réévaluation"""
        labels = {
            'non_demandee': 'Non demandée',
            'demandee': '📤 Demandée',
            'en_cours': '🔄 En cours',
            'validee': '✅ Validée',
            'rejetee': '❌ Rejetée'
        }
        return labels.get(self.reevaluation_statut, self.reevaluation_statut)
    
    @property
    def get_reevaluation_statut_css(self):
        """Couleur CSS pour le statut de réévaluation"""
        css = {
            'non_demandee': 'secondary',
            'demandee': 'warning',
            'en_cours': 'info',
            'validee': 'success',
            'rejetee': 'danger'
        }
        return css.get(self.reevaluation_statut, 'secondary')
    
    # ============================================
    # MÉTHODES DE GESTION DES PREUVES
    # ============================================
    
    def ajouter_preuve(self, nom_fichier):
        """Ajoute une preuve à la constatation"""
        if not self.preuves:
            self.preuves = nom_fichier
        else:
            preuves_list = self.get_preuves_list
            if nom_fichier not in preuves_list:
                preuves_list.append(nom_fichier)
                self.preuves = ','.join(preuves_list)
        self.updated_at = datetime.utcnow()
    
    def supprimer_preuve(self, nom_fichier):
        """Supprime une preuve de la constatation"""
        if self.preuves:
            preuves_list = self.get_preuves_list
            if nom_fichier in preuves_list:
                preuves_list.remove(nom_fichier)
                self.preuves = ','.join(preuves_list) if preuves_list else None
                self.updated_at = datetime.utcnow()
                return True
        return False
    
    # ============================================
    # MÉTHODES D'ARCHIVAGE
    # ============================================
    
    def archiver(self, utilisateur_id=None):
        """Archive la constatation"""
        self.is_archived = True
        self.updated_at = datetime.utcnow()
        return self
    
    def restaurer(self):
        """Restaurer une constatation archivée"""
        self.is_archived = False
        self.updated_at = datetime.utcnow()
        return self
    @property
    def reevaluation_statut_label(self):
        """Libellé du statut de réévaluation"""
        labels = {
            'non_demandee': 'Non demandée',
            'demandee': '📤 Demandée',
            'en_cours': '🔄 En cours',
            'validee': '✅ Validée',
            'rejetee': '❌ Rejetée'
        }
        return labels.get(self.reevaluation_statut, self.reevaluation_statut or 'Non définie')
    
    @property
    def reevaluation_statut_css(self):
        """Couleur CSS pour le statut de réévaluation"""
        css = {
            'non_demandee': 'secondary',
            'demandee': 'warning',
            'en_cours': 'info',
            'validee': 'success',
            'rejetee': 'danger'
        }
        return css.get(self.reevaluation_statut, 'secondary')
    
    # Si vous voulez garder les anciens noms (avec get_)
    @property
    def get_reevaluation_statut_label(self):
        """Libellé du statut de réévaluation (alias)"""
        return self.reevaluation_statut_label
    
    @property
    def get_reevaluation_statut_css(self):
        """Couleur CSS pour le statut de réévaluation (alias)"""
        return self.reevaluation_statut_css
    
    # ============================================
    # 🔥 MÉTHODE DE DEMANDE DE RÉÉVALUATION
    # ============================================
    
    def demander_reevaluation(self, impact, probabilite, justification, user_id):
        """Demande une réévaluation du risque associé"""
        from models import DemandeReevaluation
        
        if not self.risque_id:
            return None
        
        demande = DemandeReevaluation(
            audit_id=self.audit_id,
            constat_id=self.id,
            risque_id=self.risque_id,
            titre=f"Réévaluation du risque {self.risque.reference}",
            justification=justification,
            impact_propose=impact,
            probabilite_propose=probabilite,
            demandeur_id=user_id,
            client_id=self.client_id,
            statut='en_attente'
        )
        demande.reference = demande.generer_reference()
        demande.calculer_score_propose()
        
        self.demande_reevaluation_id = demande.id
        self.reevaluation_demandee = True
        self.reevaluation_statut = 'demandee'
        self.updated_at = datetime.utcnow()
        
        return demande
    
    # ============================================
    # MÉTHODE DE CONVERSION
    # ============================================
    
    def to_dict(self):
        """Convertit la constatation en dictionnaire"""
        return {
            'id': self.id,
            'reference': self.reference,
            'description': self.description,
            'type_constatation': self.type_constatation,
            'gravite': self.gravite,
            'gravite_label': self.get_gravite_label,
            'criticite': self.criticite,
            'statut': self.statut,
            'statut_label': self.get_statut_label,
            'statut_couleur': self.get_couleur_statut,
            'risque_id': self.risque_id,
            'dispositif_id': self.dispositif_id,
            'controle_id': self.controle_id,
            'reevaluation_demandee': self.reevaluation_demandee,
            'reevaluation_statut': self.reevaluation_statut,
            'reevaluation_statut_label': self.get_reevaluation_statut_label(),
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<Constatation {self.reference}: {self.description[:50]}...>'


class DemandeContact(db.Model):
    """Modèle pour les demandes de contact - SANS clé étrangère problématique"""
    __tablename__ = 'demandes_contact'
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), unique=True, nullable=False)
    nom_complet = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), nullable=False)
    societe = db.Column(db.String(200))
    telephone = db.Column(db.String(50))
    sujet = db.Column(db.String(200))
    message = db.Column(db.Text, nullable=False)
    
    # Métadonnées
    ip_address = db.Column(db.String(50))
    user_agent = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Statut - SANS foreign key pour éviter l'erreur
    traite = db.Column(db.Boolean, default=False)
    traite_le = db.Column(db.DateTime)
    traite_par = db.Column(db.Integer)  # Juste l'ID, sans contrainte FK
    notes = db.Column(db.Text)
    
    def __repr__(self):
        return f'<DemandeContact {self.reference}>'

class FichierMetadata(db.Model):
    __tablename__ = 'fichiers_metadata'
    
    id = db.Column(db.Integer, primary_key=True)
    nom_fichier = db.Column(db.String(500), nullable=False)
    chemin = db.Column(db.String(1000), nullable=False)
    type_fichier = db.Column(db.String(255))
    taille = db.Column(db.Integer)  # en octets
    commentaire = db.Column(db.Text)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)  # AJOUTÉ
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    entite_type = db.Column(db.String(50))  # 'constatation', 'audit', 'recommandation'
    entite_id = db.Column(db.Integer)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    client = db.relationship('Client')  # AJOUTÉ
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    createur = db.relationship('User', foreign_keys=[created_by])

    
# -------------------- RECOMMANDATION - CORRIGÉ ET COMPLET --------------------
from datetime import datetime, timezone

# Dans votre modèle Recommandation :
class Recommandation(db.Model):
    __tablename__ = 'recommandations'
    
    id = db.Column(db.Integer, primary_key=True)
    demande_cloture_le = db.Column(db.DateTime, nullable=True)   # registre des recommandations : clôture demandée
    demande_cloture_par_id = db.Column(db.Integer, nullable=True)
    cloture_validee_le = db.Column(db.DateTime, nullable=True)
    cloture_validee_par_id = db.Column(db.Integer, nullable=True)
    motif_refus_cloture = db.Column(db.Text, nullable=True)
    reference = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    type_recommandation = db.Column(db.String(50), nullable=False)
    categorie = db.Column(db.String(50))
    delai_mise_en_oeuvre = db.Column(db.String(50))
    date_echeance = db.Column(db.Date)
    urgence = db.Column(db.Integer, default=1)
    impact_operationnel = db.Column(db.Integer, default=1)
    score_priorite = db.Column(db.Integer, default=0)
    statut = db.Column(db.String(50), default='a_traiter')
    taux_avancement = db.Column(db.Integer, default=0)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    constatation_id = db.Column(db.Integer, db.ForeignKey('constatations.id'))
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=True)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))  # CORRIGÉ
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),  # CORRIGÉ
                          onupdate=lambda: datetime.now(timezone.utc))  # CORRIGÉ
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    # Appréciation de l'auditeur (25/11/2026) : niveau + commentaire, voir egalyx/appreciation_reco.py
    appreciation = db.Column(db.String(30), nullable=True)
    appreciation_commentaire = db.Column(db.Text, nullable=True)
    appreciation_le = db.Column(db.DateTime, nullable=True)
    appreciation_par_id = db.Column(db.Integer, nullable=True)
    
    # Relations
    audit = db.relationship('Audit', back_populates='recommandations')
    constatation = db.relationship('Constatation', back_populates='recommandations')
    risque = db.relationship('Risque', backref='recommandations')
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    plan_action = db.relationship('PlanAction', back_populates='recommandation', uselist=False, lazy=True)
    historique = db.relationship('HistoriqueRecommandation', backref='recommandation', lazy=True, cascade='all, delete-orphan')
    client = db.relationship('Client')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.calculer_score_priorite()
    
    def calculer_score_priorite(self):
        """Calcule automatiquement le score de priorité"""
        score = (self.urgence * 0.4 + self.impact_operationnel * 0.6) * 20
        
        if self.risque and hasattr(self.risque, 'evaluations') and self.risque.evaluations:
            try:
                derniere_eval = sorted(self.risque.evaluations, key=lambda x: x.created_at)[-1]
                score += derniere_eval.score_risque * 0.2
            except (IndexError, AttributeError):
                pass
        
        self.score_priorite = min(100, int(score))
        return self.score_priorite
    
    @property
    def couleur_statut(self):
        couleurs = {
            'a_traiter': 'secondary',
            'en_cours': 'warning',
            'termine': 'success',
            'retarde': 'danger',
            'annule': 'dark'
        }
        return couleurs.get(self.statut, 'light')
    
    @property
    def est_en_retard(self):
        if not self.date_echeance or self.statut == 'termine':
            return False
        return datetime.now(timezone.utc).date() > self.date_echeance  # CORRIGÉ
    
    def changer_statut(self, nouveau_statut, utilisateur_id, commentaire=None):
        ancien_statut = self.statut
        self.statut = nouveau_statut
        
        historique = HistoriqueRecommandation(
            recommandation_id=self.id,
            action='changement_statut',
            details={
                'ancien_statut': ancien_statut,
                'nouveau_statut': nouveau_statut,
                'commentaire': commentaire,
                'date': datetime.now(timezone.utc).isoformat()  # CORRIGÉ
            },
            utilisateur_id=utilisateur_id
        )
        db.session.add(historique)
        
        if nouveau_statut == 'termine':
            self.taux_avancement = 100
    
    def mettre_a_jour_avancement(self, nouveau_taux, utilisateur_id):
        ancien_taux = self.taux_avancement
        self.taux_avancement = min(100, max(0, nouveau_taux))
        
        historique = HistoriqueRecommandation(
            recommandation_id=self.id,
            action='mise_a_jour_avancement',
            details={
                'ancien_taux': ancien_taux,
                'nouveau_taux': self.taux_avancement,
                'date': datetime.now(timezone.utc).isoformat()  # CORRIGÉ
            },
            utilisateur_id=utilisateur_id
        )
        db.session.add(historique)
        
        if self.taux_avancement == 100 and self.statut != 'termine':
            self.statut = 'termine'
    
    def __repr__(self):
        return f'<Recommandation {self.reference}: {self.description[:50]}...>'

# -------------------- HISTORIQUE RECOMMANDATION - CORRIGÉ --------------------
class HistoriqueRecommandation(db.Model):
    __tablename__ = 'historique_recommandations'
    
    id = db.Column(db.Integer, primary_key=True)
    recommandation_id = db.Column(db.Integer, db.ForeignKey('recommandations.id'), nullable=False)
    action = db.Column(db.String(50), nullable=False)  # creation, modification, changement_statut, changement_responsable, prolongation
    details = db.Column(db.JSON)  # Stocke les changements
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
   
    utilisateur = db.relationship('User')
    
    @property
    def get_action_display(self):
        """Retourne l'action formatée"""
        actions = {
            'creation': 'Création',
            'modification': 'Modification',
            'changement_statut': 'Changement de statut',
            'changement_responsable': 'Changement de responsable',
            'prolongation': 'Prolongation',
            'mise_a_jour_avancement': 'Mise à jour avancement'
        }
        return actions.get(self.action, self.action)
    
    def __repr__(self):
        return f'<HistoriqueReco {self.action} pour rec {self.recommandation_id}>'


# ============================================
# 1. DÉFINIR LES TABLES D'ASSOCIATION EN PREMIER
# ============================================

# Table d'association pour la relation plusieurs-à-plusieurs entre plans et audits
plan_audits = db.Table('plan_audits',
    db.Column('plan_id', db.Integer, db.ForeignKey('plans_action.id'), primary_key=True),
    db.Column('audit_id', db.Integer, db.ForeignKey('audits.id'), primary_key=True),
    db.Column('created_at', db.DateTime, default=datetime.utcnow),
    db.Column('created_by', db.Integer, db.ForeignKey('user.id'))
)


# models.py - Classe PlanAction (COMPLÈTE AVEC AJOUTS)

class PlanAction(db.Model):
    __tablename__ = 'plans_action'
    
    id = db.Column(db.Integer, primary_key=True)
    audits = db.relationship('Audit', secondary='plans_action_audits', lazy='select')   # plusieurs audits par plan
    reference = db.Column(db.String(50), nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    date_debut = db.Column(db.Date)
    date_fin_prevue = db.Column(db.Date)
    date_fin_reelle = db.Column(db.Date)
    statut = db.Column(db.String(50), default='en_attente')
    pourcentage_realisation = db.Column(db.Integer, default=0)
    efficacite = db.Column(db.String(50))
    score_efficacite = db.Column(db.Integer)
    commentaire_evaluation = db.Column(db.Text)
    priorite = db.Column(db.String(20), default='moyenne')
    espace_travail_actif = db.Column(db.Boolean, default=True)
    
    # Relations avec les dispositifs
    dispositifs = db.relationship('DispositifMaitrise', secondary='plan_dispositifs', back_populates='plans_action', lazy='dynamic')
    dispositif_id = db.Column(db.Integer, db.ForeignKey('dispositifs_maitrise.id'), nullable=True)
    dispositif = db.relationship('DispositifMaitrise', foreign_keys=[dispositif_id])
    
    # Relation avec le risque
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=True)
    risque = db.relationship('Risque', foreign_keys=[risque_id], backref='plans_action_principaux')
    
    # Relations avec les audits et recommandations
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=True)
    recommandation_id = db.Column(db.Integer, db.ForeignKey('recommandations.id'), nullable=True)
    constatations_ids = db.Column(db.String(500))
    
    # Relations utilisateurs
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Relations de navigation
    audit = db.relationship('Audit', back_populates='plans_action')
    recommandation = db.relationship('Recommandation', back_populates='plan_action')
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    # Sous-actions
    sous_actions = db.relationship('SousAction', backref='plan_action', lazy=True, cascade='all, delete-orphan', order_by='SousAction.created_at')
    
    # ============================================
    # 🔥 NOUVEAUX CHAMPS
    # ============================================
    controle_id = db.Column(db.Integer, db.ForeignKey('controle_processus.id'), nullable=True)
    demande_reevaluation_id = db.Column(db.Integer, db.ForeignKey('demandes_reevaluation.id'), nullable=True)
    recommandation_c2n_id = db.Column(db.Integer, db.ForeignKey('recommandations_c2n.id'), nullable=True)
    
    # ============================================
    # RELATIONS SUPPLÉMENTAIRES
    # ============================================
    controle = db.relationship('ControleProcessus', foreign_keys=[controle_id], backref='plans_action')
    demande_reevaluation = db.relationship('DemandeReevaluation', foreign_keys=[demande_reevaluation_id], backref='plans_action_genere')
    recommandation_c2n = db.relationship('RecommandationC2N', foreign_keys=[recommandation_c2n_id], backref='plan_action_genere')
    
    # Archivage
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.Text)
    statut_archive = db.Column(db.String(20), default='actif')
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    client = db.relationship('Client')
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    
    # ============================================
    # PROPRIÉTÉS
    # ============================================
    
    @property
    def progression_reelle(self):
        if not self.sous_actions:
            return self.pourcentage_realisation or 0
        sous_actions_actives = [sa for sa in self.sous_actions]
        if not sous_actions_actives:
            return 0
        total_progression = sum(sa.pourcentage_realisation or 0 for sa in sous_actions_actives)
        progression_calculee = round(total_progression / len(sous_actions_actives))
        if progression_calculee != self.pourcentage_realisation:
            self.pourcentage_realisation = progression_calculee
            try:
                db.session.commit()
            except:
                db.session.rollback()
        return progression_calculee

    @property
    def type_plan(self):
        if self.dispositifs.count() > 0:
            return 'dispositif'
        elif self.risque_id:
            return 'risque'
        elif self.audit_id:
            return 'audit'
        elif self.controle_id:
            return 'controle'
        elif self.demande_reevaluation_id:
            return 'reevaluation'
        else:
            return 'autre'
    
    @property
    def est_en_retard(self):
        if self.statut == 'termine':
            return False
        if not self.date_fin_prevue:
            return False
        return _aujourdhui() > self.date_fin_prevue

    @property
    def couleur_priorite(self):
        couleurs = {
            'faible': 'success',
            'moyenne': 'warning',
            'haute': 'danger',
            'critique': 'dark'
        }
        return couleurs.get(self.priorite, 'secondary')
    
    @property
    def couleur_statut(self):
        couleurs = {
            'en_attente': 'secondary',
            'en_cours': 'warning',
            'termine': 'success',
            'suspendu': 'info',
            'annule': 'danger'
        }
        return couleurs.get(self.statut, 'secondary')
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def archiver(self, user_id, reason=None):
        self.is_archived = True
        self.statut_archive = 'archive'
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        if reason:
            self.archive_reason = reason
        self.updated_at = datetime.utcnow()
        
    def desarchiver(self):
        self.is_archived = False
        self.statut_archive = 'actif'
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.updated_at = datetime.utcnow()
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'nom': self.nom,
            'description': self.description,
            'date_debut': self.date_debut.isoformat() if self.date_debut else None,
            'date_fin_prevue': self.date_fin_prevue.isoformat() if self.date_fin_prevue else None,
            'date_fin_reelle': self.date_fin_reelle.isoformat() if self.date_fin_reelle else None,
            'statut': self.statut,
            'pourcentage_realisation': self.pourcentage_realisation,
            'priorite': self.priorite,
            'type_plan': self.type_plan,
            'est_en_retard': self.est_en_retard,
            'couleur_statut': self.couleur_statut,
            'couleur_priorite': self.couleur_priorite,
            'is_archived': self.is_archived,
            'risque_id': self.risque_id,
            'dispositif_id': self.dispositif_id,
            'controle_id': self.controle_id,
            'demande_reevaluation_id': self.demande_reevaluation_id,
            'recommandation_c2n_id': self.recommandation_c2n_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<PlanAction {self.reference}: {self.nom}>'

# models.py - Classe DemandeReevaluation (NOUVELLE)

# models.py - Classe DemandeReevaluation (COMPLÈTE AVEC CORRECTIONS)

class DemandeReevaluation(db.Model):
    """Demande de réévaluation d'un risque issue d'un audit"""
    __tablename__ = 'demandes_reevaluation'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_demandes_reevaluation_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    
    # ============================================
    # LIENS AVEC LES OBJETS SOURCES
    # ============================================
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    constat_id = db.Column(db.Integer, db.ForeignKey('constatations.id'), nullable=True)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=False)
    
    # ============================================
    # INFORMATIONS DE LA DEMANDE
    # ============================================
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    justification = db.Column(db.Text)
    
    # ============================================
    # PROPOSITION DE RÉÉVALUATION
    # ============================================
    impact_propose = db.Column(db.Integer)
    probabilite_propose = db.Column(db.Integer)
    niveau_maitrise_propose = db.Column(db.Integer)
    score_propose = db.Column(db.Integer)
    niveau_risque_propose = db.Column(db.String(20))
    
    # ============================================
    # STATUT DU WORKFLOW
    # ============================================
    statut = db.Column(db.String(50), default='en_attente')
    # en_attente, en_cours, validee, rejetee, annulee
    
    # ============================================
    # DATES CLÉS
    # ============================================
    date_demande = db.Column(db.DateTime, default=datetime.utcnow)
    date_traitement = db.Column(db.DateTime)
    date_validation = db.Column(db.DateTime)
    
    # ============================================
    # ACTEURS
    # ============================================
    demandeur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    validateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # ============================================
    # RÉSULTAT
    # ============================================
    resultat = db.Column(db.Text)
    commentaire_validation = db.Column(db.Text)
    
    # ============================================
    # NOUVELLE ÉVALUATION CRÉÉE
    # ============================================
    nouvelle_evaluation_id = db.Column(db.Integer, db.ForeignKey('evaluations_risque.id'), nullable=True)
    
    # ============================================
    # RECOMMANDATIONS GÉNÉRÉES
    # ============================================
    recommandations_generees = db.Column(db.JSON, default=[])
    
    # ============================================
    # HISTORIQUE
    # ============================================
    historique_actions = db.Column(db.JSON, default=[])
    
    # ============================================
    # MÉTADONNÉES
    # ============================================
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ============================================
    # RELATIONS - CORRIGÉES AVEC DES NOMS UNIQUES
    # ============================================
    
    # audit_id - backref unique
    audit = db.relationship('Audit', 
                           foreign_keys=[audit_id], 
                           backref='demandes_reevaluation_issues_de_audit')
    
    # constat_id - backref unique
    constat = db.relationship('Constatation', 
                             foreign_keys=[constat_id], 
                             backref='demandes_reevaluation_issues_de_constat')
    
    # risque_id - backref unique
    risque = db.relationship('Risque', 
                            foreign_keys=[risque_id], 
                            backref='demandes_reevaluation_issues_de_risque')
    
    # demandeur_id - backref unique
    demandeur = db.relationship('User', 
                               foreign_keys=[demandeur_id], 
                               backref='demandes_reevaluation_demandees')
    
    # validateur_id - backref unique
    validateur = db.relationship('User', 
                                foreign_keys=[validateur_id], 
                                backref='demandes_reevaluation_validees')
    
    # nouvelle_evaluation_id - backref unique
    nouvelle_evaluation = db.relationship('EvaluationRisque', 
                                          foreign_keys=[nouvelle_evaluation_id], 
                                          backref='demande_reevaluation_source')
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def generer_reference(self):
        """Génère une référence unique"""
        annee = datetime.now().year
        count = DemandeReevaluation.query.filter(
            DemandeReevaluation.reference.like(f'REEVAL-{annee}-%'),
            DemandeReevaluation.client_id == self.client_id
        ).count()
        return f"REEVAL-{annee}-{count + 1:04d}"
    
    def calculer_score_propose(self):
        """
        Calcule la cotation proposée selon la règle unique (cotation.py).
        score_propose = score BRUT (impact × probabilité, colonne entière) ;
        niveau_risque_propose = niveau NET (après maîtrise proposée), le niveau de référence.
        """
        if self.impact_propose and self.probabilite_propose:
            c = _cotation.scores(self.impact_propose, self.probabilite_propose, self.niveau_maitrise_propose)
            self.score_propose = int(round(c['score_brut']))
            self.niveau_risque_propose = c['niveau_net']
        return self.score_propose

    def _get_niveau_risque(self, score):
        """Niveau d'un score (règle unique cotation.py)."""
        return _cotation.niveau(score)
    
    def valider(self, user_id, commentaire=None):
        """Valide la demande de réévaluation et crée l'évaluation"""
        if self.statut != 'en_attente':
            return False, "La demande n'est plus en attente"
        
        self.statut = 'validee'
        self.date_validation = datetime.utcnow()
        self.validateur_id = user_id
        self.commentaire_validation = commentaire
        
        # Créer la nouvelle évaluation
        nouvelle_eval = EvaluationRisque(
            risque_id=self.risque_id,
            impact_pre=self.impact_propose,
            probabilite_pre=self.probabilite_propose,
            niveau_maitrise_pre=self.niveau_maitrise_propose,
            score_risque=self.score_propose,
            niveau_risque=self.niveau_risque_propose,
            commentaire_pre_evaluation=f"Réévaluation issue de la demande {self.reference}\nJustification: {self.justification}",
            origine='audit',
            audit_id=self.audit_id,
            constat_id=self.constat_id,
            demande_reevaluation_id=self.id,
            created_by=user_id,
            client_id=self.client_id,
            statut_validation='en_attente'
        )
        db.session.add(nouvelle_eval)
        db.session.flush()
        
        self.nouvelle_evaluation_id = nouvelle_eval.id
        
        # Générer des recommandations automatiques
        self.recommandations_generees = self._generer_recommandations_auto()
        
        # Ajouter à l'historique
        self._ajouter_historique('validation', user_id, f"Demande validée par {User.query.get(user_id).username}")
        
        return True, nouvelle_eval
    
    def _generer_recommandations_auto(self):
        """Génère des recommandations automatiques"""
        recommandations = []
        
        # 1. Changement de niveau
        if self.risque and self.niveau_risque_propose:
            niveau_actuel = self.risque.niveau_criticite
            if niveau_actuel and self.niveau_risque_propose != niveau_actuel:
                recommandations.append({
                    'type': 'changement_niveau',
                    'message': f"Le risque passe de {niveau_actuel} à {self.niveau_risque_propose}",
                    'priorite': 'haute'
                })
        
        # 2. DMR insuffisants
        dmr_insuffisants = DispositifMaitrise.query.filter_by(
            risque_id=self.risque_id,
            is_archived=False
        ).filter(
            DispositifMaitrise.efficacite_reelle < 3
        ).all()
        
        for dmr in dmr_insuffisants:
            recommandations.append({
                'type': 'renforcer_dmr',
                'message': f"Renforcer le DMR {dmr.reference} - {dmr.nom}",
                'priorite': 'haute',
                'dmr_id': dmr.id
            })
        
        # 3. Contrôles faibles
        from models import ControleProcessus
        controles_faibles = ControleProcessus.query.filter_by(
            risque_id=self.risque_id,
            statut='actif'
        ).filter(
            ControleProcessus.efficacite < 3
        ).all()
        
        for controle in controles_faibles:
            recommandations.append({
                'type': 'renforcer_controle',
                'message': f"Renforcer le contrôle {controle.nom}",
                'priorite': 'moyenne',
                'controle_id': controle.id
            })
        
        return recommandations
    
    def rejeter(self, user_id, commentaire=None):
        """Rejette la demande de réévaluation"""
        if self.statut != 'en_attente':
            return False
        
        self.statut = 'rejetee'
        self.date_traitement = datetime.utcnow()
        self.validateur_id = user_id
        self.commentaire_validation = commentaire
        self._ajouter_historique('rejet', user_id, f"Demande rejetée: {commentaire}")
        return True
    
    def annuler(self, user_id, commentaire=None):
        """Annule la demande de réévaluation"""
        if self.statut not in ['en_attente', 'en_cours']:
            return False
        
        self.statut = 'annulee'
        self.date_traitement = datetime.utcnow()
        self.commentaire_validation = commentaire
        self._ajouter_historique('annulation', user_id, f"Demande annulée: {commentaire}")
        return True
    
    def _ajouter_historique(self, action, user_id, details):
        """Ajoute une entrée dans l'historique"""
        user_nom = User.query.get(user_id).username if user_id else 'Système'
        
        self.historique_actions.append({
            'date': datetime.utcnow().isoformat(),
            'action': action,
            'utilisateur_id': user_id,
            'utilisateur_nom': user_nom,
            'details': details
        })
        marquer_json_modifie(self, 'historique_actions')
    
    def get_statut_label(self):
        labels = {
            'en_attente': '⏳ En attente',
            'en_cours': '🔄 En cours',
            'validee': '✅ Validée',
            'rejetee': '❌ Rejetée',
            'annulee': '⛔ Annulée'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        css = {
            'en_attente': 'warning',
            'en_cours': 'info',
            'validee': 'success',
            'rejetee': 'danger',
            'annulee': 'dark'
        }
        return css.get(self.statut, 'secondary')
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'titre': self.titre,
            'description': self.description,
            'justification': self.justification,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'statut_css': self.get_statut_css(),
            'proposition': {
                'impact': self.impact_propose,
                'probabilite': self.probabilite_propose,
                'niveau_maitrise': self.niveau_maitrise_propose,
                'score': self.score_propose,
                'niveau_risque': self.niveau_risque_propose
            },
            'audit': {
                'id': self.audit_id,
                'reference': self.audit.reference if self.audit else None
            },
            'risque': {
                'id': self.risque_id,
                'reference': self.risque.reference if self.risque else None,
                'intitule': self.risque.intitule if self.risque else None
            },
            'demandeur': self.demandeur.username if self.demandeur else None,
            'validateur': self.validateur.username if self.validateur else None,
            'date_demande': self.date_demande.isoformat() if self.date_demande else None,
            'date_validation': self.date_validation.isoformat() if self.date_validation else None,
            'recommandations': self.recommandations_generees,
            'nouvelle_evaluation_id': self.nouvelle_evaluation_id,
            'historique': self.historique_actions,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def __repr__(self):
        return f'<DemandeReevaluation {self.reference}>'

# ============================================
# TABLE D'ASSOCIATION PLAN-DISPOSITIF
# ============================================
plan_dispositifs = db.Table('plan_dispositifs',
    db.Column('plan_id', db.Integer, db.ForeignKey('plans_action.id'), primary_key=True),
    db.Column('dispositif_id', db.Integer, db.ForeignKey('dispositifs_maitrise.id'), primary_key=True),
    db.Column('created_at', db.DateTime, default=datetime.utcnow),
    db.Column('created_by', db.Integer, db.ForeignKey('user.id'))
)




# ============================================
# ÉTAPE PLAN ACTION (pour compatibilité)
# ============================================
class EtapePlanAction(db.Model):
    __tablename__ = 'etapes_plan_action'
    
    id = db.Column(db.Integer, primary_key=True)
    plan_action_id = db.Column(db.Integer, db.ForeignKey('plans_action.id'), nullable=False)
    ordre = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text, nullable=False)
    date_echeance = db.Column(db.Date)
    statut = db.Column(db.String(50), default='a_faire')
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    responsable = db.relationship('User', foreign_keys=[responsable_id])
    
    @property
    def couleur_statut(self):
        """Couleur Bootstrap pour le statut"""
        couleurs = {
            'a_faire': 'secondary',
            'en_cours': 'warning',
            'termine': 'success',
            'retarde': 'danger'
        }
        return couleurs.get(self.statut, 'light')

# -------------------- SOUS ACTION - CORRIGÉ --------------------
class SousAction(db.Model):
    __tablename__ = 'sous_actions'
    
    id = db.Column(db.Integer, primary_key=True)
    commentaire = db.Column(db.Text, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    ordre = db.Column(db.Integer, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    plan_action_id = db.Column(db.Integer, db.ForeignKey('plans_action.id'), nullable=False)  # 'plans_action.id'
    reference = db.Column(db.String(50))
    description = db.Column(db.Text, nullable=False)
    date_debut = db.Column(db.Date)
    date_fin_prevue = db.Column(db.Date)
    date_fin_reelle = db.Column(db.Date)
    pourcentage_realisation = db.Column(db.Integer, default=0)
    statut = db.Column(db.String(50), default='a_faire')
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    responsable = db.relationship('User')
    
    @property
    def est_en_retard(self):
        """Vérifie si la sous-action est en retard"""
        if not self.date_fin_prevue or self.statut == 'termine':
            return False
        return _aujourdhui() > self.date_fin_prevue
    
    @property
    def couleur_statut(self):
        """Couleur Bootstrap pour le statut"""
        couleurs = {
            'a_faire': 'secondary',
            'en_cours': 'warning',
            'termine': 'success',
            'retarde': 'danger'
        }
        return couleurs.get(self.statut, 'light')

    @property
    def commentaires_recentes(self):
        """Retourne les commentaires spécifiques à cette sous-action"""
        return sorted(self.commentaires, key=lambda x: x.created_at, reverse=True)[:10]
    
    def terminer(self):
        """Termine la sous-action"""
        self.statut = 'termine'
        self.pourcentage_realisation = 100
        self.date_fin_reelle = _aujourdhui()
        self.updated_at = datetime.utcnow()



# -------------------- MATRICE MATURITE - CORRIGÉ --------------------
class MatriceMaturite(db.Model):
    __tablename__ = 'matrices_maturite'
    
    id = db.Column(db.Integer, primary_key=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)  # 'audits.id'
    exigence = db.Column(db.String(200), nullable=False)
    niveau_conformite = db.Column(db.String(50))  # conforme, partiellement_conforme, non_conforme, non_applicable
    commentaire = db.Column(db.Text)
    risques_associes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    audit = db.relationship('Audit', backref='matrices_maturite')
    
    @property
    def couleur_niveau(self):
        """Couleur Bootstrap pour le niveau de conformité"""
        couleurs = {
            'conforme': 'success',
            'partiellement_conforme': 'warning',
            'non_conforme': 'danger',
            'non_applicable': 'info'
        }
        return couleurs.get(self.niveau_conformite, 'secondary')

# -------------------- JOURNAL AUDIT - CORRIGÉ --------------------
class JournalAudit(db.Model):
    __tablename__ = 'journaux_audit'
    
    id = db.Column(db.Integer, primary_key=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id', ondelete='CASCADE'), nullable=False)  # AJOUT: ondelete='CASCADE'
    action = db.Column(db.String(100), nullable=False)
    details = db.Column(db.JSON)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    signature = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Relations - AJOUTER cascade
    audit = db.relationship('Audit', backref=db.backref('journal_entries', cascade='all, delete-orphan'))
    utilisateur = db.relationship('User')
    client = db.relationship('Client')
    
    @property
    def get_action_display(self):
        """Retourne l'action formatée"""
        actions = {
            'creation_constat': 'Création de constatation',
            'modification_reco': 'Modification de recommandation',
            'upload_fichier': 'Upload de fichier',
            'retard_plan': 'Retard de plan',
            'validation': 'Validation',
            'changement_statut': 'Changement de statut',
            'ajout_membre': 'Ajout de membre',
            'suppression_membre': 'Suppression de membre'
        }
        return actions.get(self.action, self.action)
    
    def creer_entree(self, audit_id, action, details, utilisateur_id):
        """Crée une entrée dans le journal"""
        self.audit_id = audit_id
        self.action = action
        self.details = details
        self.utilisateur_id = utilisateur_id
        self.created_at = datetime.utcnow()


# ============================================
# MODULE FEUILLES DE TRAVAIL (WORKPAPERS)
# ============================================

class FeuilleTravail(db.Model):
    """Feuille de travail pour une mission d'audit"""
    __tablename__ = 'feuilles_travail'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_feuilles_travail_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Liens
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    mission_id = db.Column(db.Integer, db.ForeignKey('missions_audit.id'), nullable=True)
    constatation_id = db.Column(db.Integer, db.ForeignKey('constatations.id'), nullable=True)
    
    # Type de feuille
    type_feuille = db.Column(db.String(50), default='standard')  # standard, checklist, test, analyse
    statut = db.Column(db.String(50), default='brouillon')  # brouillon, en_cours, termine, valide
    
    # Contenu structuré (JSON)
    contenu = db.Column(db.JSON, default={})
    
    # Références croisées
    procedure_id = db.Column(db.Integer, db.ForeignKey('controle_processus.id'), nullable=True)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=True)
    controle_id = db.Column(db.Integer, db.ForeignKey('controle_processus.id'), nullable=True)
    
    # Personnes
    preparee_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    verifiee_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    approuvee_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Dates
    date_preparation = db.Column(db.DateTime, default=datetime.utcnow)
    date_verification = db.Column(db.DateTime)
    date_approbation = db.Column(db.DateTime)
    
    # Documents joints
    pieces_jointes = db.Column(db.Text)
    
    # Métadonnées multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    
    # Relations
    audit = db.relationship('Audit', foreign_keys=[audit_id], backref='feuilles_travail')
    mission = db.relationship('MissionAudit', foreign_keys=[mission_id])
    constatation = db.relationship('Constatation', foreign_keys=[constatation_id])
    preparee_par = db.relationship('User', foreign_keys=[preparee_par_id])
    verifiee_par = db.relationship('User', foreign_keys=[verifiee_par_id])
    approuvee_par = db.relationship('User', foreign_keys=[approuvee_par_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    tests = db.relationship('TestControleFeuille', back_populates='feuille', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<FeuilleTravail {self.reference}>'
    
    def generer_reference(self):
        """Génère une référence unique et robuste"""
        annee = datetime.now().year
        prefixe = f"FT-{annee}-"
        
        # Trouver le dernier numéro utilisé
        dernier = FeuilleTravail.query.filter(
            FeuilleTravail.reference.like(f'{prefixe}%'),
            FeuilleTravail.client_id == self.client_id
        ).order_by(FeuilleTravail.id.desc()).first()
        
        if dernier and dernier.reference:
            try:
                # Extraire le numéro de la dernière référence
                numero = int(dernier.reference.split('-')[-1])
                nouveau_numero = numero + 1
            except (ValueError, IndexError):
                nouveau_numero = 1
        else:
            nouveau_numero = 1
        
        return f"{prefixe}{nouveau_numero:04d}"
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'titre': self.titre,
            'description': self.description,
            'type_feuille': self.type_feuille,
            'statut': self.statut,
            'contenu': self.contenu,
            'date_preparation': self.date_preparation.isoformat() if self.date_preparation else None
        }
    
    @property
    def progression(self):
        """Avancement de la feuille : part des tests réalisés, QUEL QUE SOIT leur résultat
        (un test non conforme est un test fait). Feuille terminée ou validée = 100 %."""
        if (self.statut or '') in ('termine', 'terminee', 'valide', 'validee'):
            return 100
        tests = list(self.tests or [])
        if not tests:
            # pas encore de tests : on garde l'avancement saisi à la main (curseur de la feuille)
            contenu = self.contenu if isinstance(self.contenu, dict) else {}
            try:
                return max(0, min(100, int(contenu.get('progression') or 0)))
            except (TypeError, ValueError):
                return 0
        faits = [t for t in tests if (t.resultat or '').strip().lower() not in ('', 'non_testé', 'non_teste', 'a_tester', 'en_cours')]
        return round(len(faits) / len(tests) * 100)



# ============================================
# TABLE D'ASSOCIATION TESTS ↔ RISQUES
# ============================================

test_risques = db.Table('test_risques',
    db.Column('test_id', db.Integer, db.ForeignKey('tests_controle_feuille.id'), primary_key=True),
    db.Column('risque_id', db.Integer, db.ForeignKey('risques.id'), primary_key=True),
    db.Column('created_at', db.DateTime, default=datetime.utcnow),
    db.Column('created_by', db.Integer, db.ForeignKey('user.id'))
)

# ============================================
# MODÈLE RISQUE (VERSION COMPLÈTE)
# ============================================

# models.py - Classe Risque (COMPLÈTE AVEC AJOUTS)

# models.py - Classe Risque (COMPLÈTE AVEC TOUTES LES COLONNES)

class Risque(db.Model):
    __tablename__ = 'risques'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_risques_client_reference'),)
    
    # ============================================
    # COLONNES DE BASE
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    processus_metier_associe_id = db.Column(db.Integer, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    updated_at = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    derniere_evaluation_date = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    dernier_score_risque = db.Column(db.Float, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    dernier_niveau_risque = db.Column(db.String(30), nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    cartographie_id = db.Column(db.Integer, db.ForeignKey('cartographie.id'))
    reference = db.Column(db.String(50), nullable=False)
    intitule = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text)
    processus_concerne = db.Column(db.String(200))
    categorie = db.Column(db.String(100))
    type_risque = db.Column(db.String(100))
    cause_racine = db.Column(db.Text)
    consequences = db.Column(db.Text)
    
    # ============================================
    # CRITICITÉ
    # ============================================
    niveau_criticite = db.Column(db.String(20), default='moyen')
    impact = db.Column(db.String(20), default='modere')
    probabilite = db.Column(db.String(20), default='possible')
    score_risque = db.Column(db.Integer)
    
    # ============================================
    # STATUT
    # ============================================
    statut = db.Column(db.String(20), default='actif')
    # valeurs: actif, en_validation, inactif, archive
    
    # ============================================
    # ARCHIVAGE
    # ============================================
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.Text)
    
    # ============================================
    # MULTI-TENANT
    # ============================================
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ============================================
    # AUDIT
    # ============================================
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # ============================================
    # MÉTADONNÉES POUR LA TRACABILITÉ
    # ============================================
    metadonnees = db.Column(db.JSON, default={
        'origine': None,
        'audit_reference': None,
        'demande_reevaluation_id': None,
        'date_proposition': None,
        'statut_validation': None
    })
    
    # ============================================
    # RELATIONS
    # ============================================
    
    cartographie = db.relationship('Cartographie', back_populates='risques')
    createur = db.relationship('User', foreign_keys=[created_by])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    evaluations = db.relationship('EvaluationRisque', back_populates='risque', lazy=True)
    kri = db.relationship('KRI', back_populates='risque', uselist=False, lazy=True)
    dispositifs_maitrise = db.relationship('DispositifMaitrise', back_populates='risque', cascade='all, delete-orphan', lazy=True)
    
    constatations = db.relationship('Constatation', backref='risque_principal', foreign_keys='Constatation.risque_id', lazy=True)
    plans_action = db.relationship('PlanAction', backref='risque_principal', foreign_keys='PlanAction.risque_id', lazy=True)
    demandes_reevaluation = db.relationship('DemandeReevaluation', backref='risque_principal', foreign_keys='DemandeReevaluation.risque_id', lazy=True)
    
    tests_associes = db.relationship(
        'TestControleFeuille',
        secondary='test_risques',
        back_populates='risques_associes',
        lazy='dynamic'
    )
    
    # ============================================
    # 🔥 PROPRIÉTÉS POUR L'ACCÈS À DIRECTION_ID ET SERVICE_ID
    # ============================================
    
    @property
    def direction_id(self):
        """
        Retourne l'ID de la direction via la cartographie.
        Utilisé pour le filtrage des opérateurs.
        """
        if self.cartographie:
            return self.cartographie.direction_id
        return None
    
    @property
    def service_id(self):
        """
        Retourne l'ID du service via la cartographie.
        Utilisé pour le filtrage des opérateurs.
        """
        if self.cartographie:
            return self.cartographie.service_id
        return None
    
    @property
    def direction(self):
        """Retourne l'objet Direction via la cartographie"""
        if self.cartographie and self.cartographie.direction:
            return self.cartographie.direction
        return None
    
    @property
    def service(self):
        """Retourne l'objet Service via la cartographie"""
        if self.cartographie and self.cartographie.service:
            return self.cartographie.service
        return None
    
    @property
    def direction_nom(self):
        """Retourne le nom de la direction"""
        if self.direction:
            return self.direction.nom
        return None
    
    @property
    def service_nom(self):
        """Retourne le nom du service"""
        if self.service:
            return self.service.nom
        return None
    
    # ============================================
    # PROPRIÉTÉS EXISTANTES
    # ============================================
    
    @property
    def derniere_evaluation(self):
        if self.evaluations:
            return max(self.evaluations, key=lambda x: x.created_at)
        return None
    
    @property
    def nb_constats_ouverts(self):
        return len([c for c in self.constatations if c.statut != 'clos'])
    
    @property
    def nb_demandes_reevaluation_en_attente(self):
        return len([d for d in self.demandes_reevaluation if d.statut == 'en_attente'])
    
    @property
    def nb_tests_associes(self):
        return self.tests_associes.count()
    
    @property
    def niveau_risque_label(self):
        labels = {
            'faible': '🟢 Faible',
            'moyen': '🟡 Moyen',
            'eleve': '🟠 Élevé',
            'critique': '🔴 Critique'
        }
        return labels.get(self.niveau_criticite, '🟡 Moyen')
    
    @property
    def statut_label(self):
        labels = {
            'actif': '✅ Actif',
            'en_validation': '🔄 En validation',
            'inactif': '⛔ Inactif',
            'archive': '📦 Archivé'
        }
        return labels.get(self.statut, self.statut)
    
    @property
    def statut_css(self):
        css = {
            'actif': 'success',
            'en_validation': 'warning',
            'inactif': 'secondary',
            'archive': 'dark'
        }
        return css.get(self.statut, 'secondary')
    
    # ============================================
    # MÉTHODES DE CALCUL
    # ============================================
    
    # Échelle unique 1 à 5 (identique aux évaluations). Les anciennes valeurs texte sont
    # converties selon le sens des libellés de l'outil (1 Négligeable … 5 Critique /
    # 1 Très rare … 5 Très probable). Les valeurs chiffrées ('4', 4) sont lues telles quelles :
    # avant, elles retombaient sur la valeur par défaut et tout risque saisi en chiffres valait 4 (faible).
    ECHELLE_IMPACT = {'negligeable': 1, 'mineur': 2, 'modere': 3, 'severe': 4, 'important': 4,
                      'majeur': 4, 'critique': 5}
    ECHELLE_PROBABILITE = {'tres_rare': 1, 'rare': 2, 'peu_probable': 2, 'possible': 3,
                           'probable': 4, 'frequente': 5, 'tres_probable': 5, 'certain': 5}
    NIVEAU_STOCKE = {'Faible': 'faible', 'Moyen': 'moyen', 'Élevé': 'eleve', 'Critique': 'critique'}

    @staticmethod
    def _note_1_5(valeur, echelle, defaut=3):
        if valeur is None or valeur == '':
            return defaut
        try:
            n = int(round(float(str(valeur).replace(',', '.'))))
            return min(5, max(1, n))
        except (TypeError, ValueError):
            cle = _cotation._sans_accent(str(valeur)).strip().lower().replace(' ', '_').replace('-', '_')
            return echelle.get(cle, defaut)

    def calculer_score_risque(self):
        """Score BRUT du risque : impact × probabilité, échelle 1 à 5 (1 à 25)."""
        self.score_risque = (self._note_1_5(self.impact, self.ECHELLE_IMPACT)
                             * self._note_1_5(self.probabilite, self.ECHELLE_PROBABILITE))
        return self.score_risque

    def calculer_niveau_criticite(self):
        """Niveau de criticité (règle unique cotation.py), stocké en minuscules sans accent."""
        if self.score_risque is None:
            self.calculer_score_risque()
        self.niveau_criticite = self.calculer_niveau_criticite_from_score(self.score_risque)
        return self.niveau_criticite

    @staticmethod
    def calculer_niveau_criticite_from_score(score):
        """Niveau à partir d'un score (règle unique) : 'faible' | 'moyen' | 'eleve' | 'critique'."""
        return Risque.NIVEAU_STOCKE.get(_cotation.niveau(score), 'faible')

    def get_couleur_criticite(self):
        """Couleur du niveau de criticité (palette unique cotation.py)."""
        return _cotation.style(self.niveau_criticite)['hex']
    
    # ============================================
    # MÉTHODES DE GESTION DES ORIGINES
    # ============================================
    
    def marquer_origine_audit(self, audit_id, demande_id=None):
        """Marque le risque comme issu d'un audit"""
        self.metadonnees['origine'] = 'audit'
        marquer_json_modifie(self, 'metadonnees')
        self.metadonnees['audit_reference'] = audit_id
        marquer_json_modifie(self, 'metadonnees')
        if demande_id:
            self.metadonnees['demande_reevaluation_id'] = demande_id
            marquer_json_modifie(self, 'metadonnees')
        self.metadonnees['date_proposition'] = datetime.utcnow().isoformat()
        marquer_json_modifie(self, 'metadonnees')
    
    # ============================================
    # MÉTHODES D'ARCHIVAGE
    # ============================================
    
    def archiver(self, user_id, reason=None):
        """Archive le risque"""
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.archive_reason = reason
        self.statut = 'archive'
    
    def restaurer(self):
        """Restaure un risque archivé"""
        self.is_archived = False
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.statut = 'actif'
    
    # ============================================
    # MÉTHODE DE CONVERSION
    # ============================================
    
    def to_dict(self):
        """Convertit en dictionnaire pour l'API"""
        return {
            'id': self.id,
            'reference': self.reference,
            'intitule': self.intitule,
            'description': self.description,
            'categorie': self.categorie,
            'type_risque': self.type_risque,
            'processus_concerne': self.processus_concerne,
            'niveau_criticite': self.niveau_criticite,
            'niveau_label': self.niveau_risque_label,
            'impact': self.impact,
            'probabilite': self.probabilite,
            'score_risque': self.score_risque,
            'statut': self.statut,
            'statut_label': self.statut_label,
            'couleur': self.get_couleur_criticite(),
            'nb_constats_ouverts': self.nb_constats_ouverts,
            'nb_demandes_reevaluation': self.nb_demandes_reevaluation_en_attente,
            'nb_tests_associes': self.nb_tests_associes,
            'cartographie_id': self.cartographie_id,
            'cartographie_nom': self.cartographie.nom if self.cartographie else None,
            'direction_id': self.direction_id,
            'direction_nom': self.direction_nom,
            'service_id': self.service_id,
            'service_nom': self.service_nom,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'is_archived': self.is_archived,
            'origine': self.metadonnees.get('origine') if self.metadonnees else None,
            'audit_reference': self.metadonnees.get('audit_reference') if self.metadonnees else None
        }
    
    def __repr__(self):
        return f'<Risque {self.reference}: {self.intitule[:50]}>'

# ============================================
# LISTENER SQLALCHEMY - POUR METTRE À JOUR LA CRITICITÉ
# ============================================

@db.event.listens_for(Risque, 'before_insert')
@db.event.listens_for(Risque, 'before_update')
def risque_before_save(mapper, connection, target):
    """Met à jour automatiquement la criticité avant la sauvegarde"""
    target.calculer_score_risque()
    target.calculer_niveau_criticite()

    
# ============================================
# MODÈLE TEST CONTROLE FEUILLE (AVEC MULTIPLES RISQUES)
# ============================================

class TestControleFeuille(db.Model):
    """Ligne de test de contrôle dans une feuille de travail"""
    __tablename__ = 'tests_controle_feuille'
    
    # ============================================
    # IDENTIFIANTS
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    risque_associe_id = db.Column(db.Integer, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    feuille_travail_id = db.Column(db.Integer, db.ForeignKey('feuilles_travail.id'), nullable=False)
    
    # ============================================
    # INFORMATIONS GÉNÉRALES
    # ============================================
    objet_test = db.Column(db.String(200), nullable=False)
    objectif_controle = db.Column(db.Text)
    reference_norme = db.Column(db.String(100))
    
    # ============================================
    # PROCÉDURE
    # ============================================
    procedure = db.Column(db.Text)
    criteres_acceptation = db.Column(db.Text)
    etapes_cles = db.Column(db.Text)
    
    # ============================================
    # ÉCHANTILLONNAGE
    # ============================================
    echantillon = db.Column(db.Text)
    methode_echantillonnage = db.Column(db.String(50))
    taille_echantillon = db.Column(db.Integer)
    population_totale = db.Column(db.Integer)
    periode_couverte = db.Column(db.String(200))
    taux_confiance = db.Column(db.Float)
    marge_erreur = db.Column(db.Float)
    
    # ============================================
    # RÉSULTATS
    # ============================================
    resultat = db.Column(db.String(50), default='non_testé')
    observations = db.Column(db.Text)
    ecart_constate = db.Column(db.Text)
    classification_anomalie = db.Column(db.String(50))
    impact_financier = db.Column(db.Float)
    impact_fonctionnel = db.Column(db.Text)
    cause_racine = db.Column(db.Text)
    
    # ============================================
    # 🔥 LIEN MANY-TO-MANY AVEC LES RISQUES
    # ============================================
    # Les champs de criticité sont calculés à partir des risques associés
    niveau_criticite = db.Column(db.String(20), default='moyen')
    probabilite_occurrence = db.Column(db.String(20), default='possible')
    gravite_impact = db.Column(db.String(20), default='modere')
    
    # ============================================
    # CORRECTIONS
    # ============================================
    correction_effectuee = db.Column(db.Boolean, default=False)
    date_correction = db.Column(db.Date)
    correction_commentaire = db.Column(db.Text)
    action_curative = db.Column(db.Text)
    action_preventive = db.Column(db.Text)
    responsable_correction_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # ============================================
    # PREUVES
    # ============================================
    preuves = db.Column(db.Text)
    url_preuves = db.Column(db.Text)
    lien_grille_controle = db.Column(db.String(500))
    
    # ============================================
    # APPROBATION
    # ============================================
    statut_revision = db.Column(db.String(50), default='brouillon')
    approuve_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    approuve_le = db.Column(db.DateTime)
    commentaire_revision = db.Column(db.Text)
    
    # ============================================
    # MÉTRIQUES
    # ============================================
    nb_erreurs_trouvees = db.Column(db.Integer, default=0)
    nb_elements_testes = db.Column(db.Integer, default=0)
    taux_reussite = db.Column(db.Float)
    temps_passe_minutes = db.Column(db.Integer)
    difficulte = db.Column(db.String(20))
    
    # ============================================
    # CHAMPS SYSTÈME
    # ============================================
    ordre = db.Column(db.Integer, default=0)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    is_archived = db.Column(db.Boolean, default=False)
    
    # ============================================
    # RELATIONS
    # ============================================
    feuille = db.relationship('FeuilleTravail', back_populates='tests')
    
    # 🔥 RELATION MANY-TO-MANY AVEC LES RISQUES
    risques_associes = db.relationship(
        'Risque',
        secondary=test_risques,
        back_populates='tests_associes',
        lazy='joined'
    )
    
    createur = db.relationship('User', foreign_keys=[created_by], lazy='joined')
    moderateur = db.relationship('User', foreign_keys=[updated_by], lazy='joined')
    approbateur = db.relationship('User', foreign_keys=[approuve_par_id], lazy='joined')
    responsable_correction = db.relationship('User', foreign_keys=[responsable_correction_id], lazy='joined')
    
    # Relation avec les erreurs
    erreurs = db.relationship('ErreurTest', back_populates='test', cascade='all, delete-orphan', order_by='ErreurTest.ordre')
    
    # ============================================
    # PROPRIÉTÉS
    # ============================================
    
    @property
    def a_risques_associes(self):
        return len(self.risques_associes) > 0
    
    @property
    def nb_risques_associes(self):
        return len(self.risques_associes)
    
    @property
    def niveau_label(self):
        labels = {
            'faible': '🟢 Faible',
            'moyen': '🟡 Moyen',
            'eleve': '🟠 Élevé',
            'critique': '🔴 Critique'
        }
        return labels.get(self.niveau_criticite, '🟡 Moyen')
    
    @property
    def resultat_label(self):
        labels = {
            'non_testé': '⏳ Non testé',
            'conforme': '✅ Conforme',
            'non_conforme': '❌ Non conforme',
            'partiellement_conforme': '⚠️ Partiellement conforme',
            'na': 'N/A'
        }
        return labels.get(self.resultat, '⏳ Non testé')
    
    @property
    def resultat_couleur(self):
        couleurs = {
            'non_testé': '#6b7280',
            'conforme': '#10b981',
            'non_conforme': '#ef4444',
            'partiellement_conforme': '#f59e0b',
            'na': '#6b7280'
        }
        return couleurs.get(self.resultat, '#6b7280')
    
    @property
    def niveau_criticite_max(self):
        """Retourne le niveau de criticité le plus élevé parmi les risques associés"""
        if not self.risques_associes:
            return 'moyen'
        
        niveaux = {'faible': 0, 'moyen': 1, 'eleve': 2, 'critique': 3}
        max_niveau = max(self.risques_associes, key=lambda r: niveaux.get(r.niveau_criticite, 0))
        return max_niveau.niveau_criticite if max_niveau else 'moyen'
    
    @property
    def risques_critiques(self):
        """Retourne les risques critiques associés"""
        return [r for r in self.risques_associes if r.niveau_criticite == 'critique']
    
    @property
    def risques_eleves(self):
        """Retourne les risques élevés associés"""
        return [r for r in self.risques_associes if r.niveau_criticite == 'eleve']

    # ============================================
    # MÉTHODES
    # ============================================
    
    def synchroniser_avec_risques(self):
        """Synchronise les champs de criticité avec les risques associés"""
        if self.risques_associes:
            # Prendre le niveau de criticité le plus élevé
            niveaux = {'faible': 0, 'moyen': 1, 'eleve': 2, 'critique': 3}
            risque_max = max(self.risques_associes, key=lambda r: niveaux.get(r.niveau_criticite, 0))
            if risque_max:
                self.niveau_criticite = risque_max.niveau_criticite
                self.probabilite_occurrence = risque_max.probabilite or 'possible'
                self.gravite_impact = risque_max.impact or 'modere'
        else:
            self.niveau_criticite = 'moyen'
            self.probabilite_occurrence = 'possible'
            self.gravite_impact = 'modere'
        
        self.updated_at = datetime.utcnow()
        return True

    def enregistrer_historique_risque_test(test_id, action, risque_id=None, ancien=None, nouveau=None, commentaire=None):
        """Enregistrer une modification dans l'historique"""
        historique = HistoriqueRisqueTest(
            test_id=test_id,
            action=action,
            risque_id=risque_id,
            ancienne_valeur=ancien,
            nouvelle_valeur=nouveau,
            commentaire=commentaire,
            created_by=current_user.id if hasattr(current_user, 'id') else None
        )
        db.session.add(historique)
        db.session.commit()
        return historique
    
    def ajouter_risque(self, risque_id):
        """Ajoute un risque au test"""
        risque = Risque.query.get(risque_id)
        if risque and risque not in self.risques_associes:
            self.risques_associes.append(risque)
            self.synchroniser_avec_risques()
            return True
        return False
    
    def retirer_risque(self, risque_id):
        """Retire un risque du test"""
        risque = Risque.query.get(risque_id)
        if risque and risque in self.risques_associes:
            self.risques_associes.remove(risque)
            self.synchroniser_avec_risques()
            return True
        return False
    
    def definir_risques(self, risque_ids):
        """Définit la liste complète des risques associés"""
        # Nettoyer les risques existants
        self.risques_associes.clear()
        
        # Ajouter les nouveaux risques
        for risque_id in risque_ids:
            risque = Risque.query.get(risque_id)
            if risque:
                self.risques_associes.append(risque)
        
        self.synchroniser_avec_risques()
        return True
    
    def calculer_taux_reussite(self):
        """Calcule le taux de réussite"""
        if self.nb_elements_testes and self.nb_elements_testes > 0:
            taux = ((self.nb_elements_testes - (self.nb_erreurs_trouvees or 0)) / self.nb_elements_testes) * 100
            self.taux_reussite = round(taux, 2)
        else:
            self.taux_reussite = None
        return self.taux_reussite
    
    def get_statut_global(self):
        """Détermine le statut global du test"""
        if not self.erreurs:
            return 'sans_erreur'
        
        if any(e.gravite == 'critique' for e in self.erreurs):
            return 'critique'
        if any(e.gravite == 'majeure' for e in self.erreurs):
            return 'majeur'
        return 'mineur'
    
    def to_dict(self, include_all=False):
        base_dict = {
            'id': self.id,
            'objet_test': self.objet_test,
            'procedure': self.procedure,
            'echantillon': self.echantillon,
            'resultat': self.resultat,
            'resultat_label': self.resultat_label,
            'resultat_couleur': self.resultat_couleur,
            'observations': self.observations,
            'ecart_constate': self.ecart_constate,
            'preuves': self.preuves.split(';') if self.preuves else [],
            'ordre': self.ordre,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'statut_revision': self.statut_revision,
            'taux_reussite': self.taux_reussite,
            'niveau_criticite': self.niveau_criticite,
            'niveau_label': self.niveau_label,
            'nb_erreurs_trouvees': self.nb_erreurs_trouvees,
            'nb_elements_testes': self.nb_elements_testes,
            'nb_risques_associes': self.nb_risques_associes,
            'risques_associes': [r.to_dict() for r in self.risques_associes]
        }
        
        if include_all:
            extra_dict = {
                'objectif_controle': self.objectif_controle,
                'reference_norme': self.reference_norme,
                'criteres_acceptation': self.criteres_acceptation,
                'etapes_cles': self.etapes_cles,
                'methode_echantillonnage': self.methode_echantillonnage,
                'taille_echantillon': self.taille_echantillon,
                'population_totale': self.population_totale,
                'periode_couverte': self.periode_couverte,
                'taux_confiance': self.taux_confiance,
                'marge_erreur': self.marge_erreur,
                'classification_anomalie': self.classification_anomalie,
                'impact_financier': self.impact_financier,
                'impact_fonctionnel': self.impact_fonctionnel,
                'cause_racine': self.cause_racine,
                'correction_effectuee': self.correction_effectuee,
                'date_correction': self.date_correction.isoformat() if self.date_correction else None,
                'correction_commentaire': self.correction_commentaire,
                'action_curative': self.action_curative,
                'action_preventive': self.action_preventive,
                'responsable_correction': self.responsable_correction.username if self.responsable_correction else None,
                'probabilite_occurrence': self.probabilite_occurrence,
                'gravite_impact': self.gravite_impact,
                'created_by': self.createur.username if self.createur else None,
                'updated_by': self.moderateur.username if self.moderateur else None,
                'is_archived': self.is_archived,
                'erreurs': [e.to_dict() for e in self.erreurs]
            }
            base_dict.update(extra_dict)
        
        return base_dict
    
    # ============================================
    # LISTENERS SQLALCHEMY
    # ============================================
    
    @staticmethod
    def before_update_listener(mapper, connection, target):
        """Listener exécuté avant la mise à jour d'un test"""
        target.calculer_taux_reussite()
        target.synchroniser_avec_risques()
    
    @staticmethod
    def before_insert_listener(mapper, connection, target):
        """Listener exécuté avant l'insertion d'un test"""
        target.calculer_taux_reussite()
        target.synchroniser_avec_risques()
        
        if target.ordre is None or target.ordre == 0:
            dernier = db.session.query(db.func.max(TestControleFeuille.ordre)).filter(
                TestControleFeuille.feuille_travail_id == target.feuille_travail_id
            ).scalar()
            target.ordre = (dernier or 0) + 1

class ErreurTest(db.Model):
    """
    Gestion des erreurs trouvées lors des tests de contrôle.
    Permet un suivi détaillé et structuré des anomalies.
    """
    __tablename__ = 'erreurs_tests'
    
    # ============================================
    # IDENTIFIANTS ET RELATIONS
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    test_id = db.Column(db.Integer, db.ForeignKey('tests_controle_feuille.id'), nullable=False)
    
    # ============================================
    # DESCRIPTION ET CLASSIFICATION
    # ============================================
    description = db.Column(db.Text, nullable=False)
    categorie = db.Column(db.String(50), default='autre')
    gravite = db.Column(db.String(20), default='moyenne')
    
    # ============================================
    # IMPACTS
    # ============================================
    impact_financier = db.Column(db.Float, default=0.0)
    impact_qualitatif = db.Column(db.Text)
    
    # ============================================
    # ÉTAT ET SUIVI
    # ============================================
    etat = db.Column(db.String(20), default='ouverte')
    
    # ============================================
    # CORRECTION
    # ============================================
    correction_proposee = db.Column(db.Text)
    correction_effectuee = db.Column(db.Boolean, default=False)
    date_correction = db.Column(db.Date)
    responsable_correction_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    commentaire_correction = db.Column(db.Text)
    
    # ============================================
    # PREUVES
    # ============================================
    preuves = db.Column(db.Text)
    
    # ============================================
    # ANALYSE APPROFONDIE
    # ============================================
    cause_racine = db.Column(db.Text)
    analyse_detaillee = db.Column(db.Text)
    
    # ============================================
    # CHAMPS SYSTÈME
    # ============================================
    ordre = db.Column(db.Integer, default=0)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # ============================================
    # RELATIONS
    # ============================================
    test = db.relationship('TestControleFeuille', back_populates='erreurs')
    createur = db.relationship('User', foreign_keys=[created_by], lazy='joined')
    moderateur = db.relationship('User', foreign_keys=[updated_by], lazy='joined')
    responsable_correction = db.relationship('User', foreign_keys=[responsable_correction_id], lazy='joined')
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def __repr__(self):
        return f'<ErreurTest {self.id}: {self.description[:50]}>'
    
    def to_dict(self):
        """Convertir en dictionnaire"""
        return {
            'id': self.id,
            'test_id': self.test_id,
            'description': self.description,
            'categorie': self.categorie,
            'gravite': self.gravite,
            'impact_financier': self.impact_financier,
            'impact_qualitatif': self.impact_qualitatif,
            'etat': self.etat,
            'correction_proposee': self.correction_proposee,
            'correction_effectuee': self.correction_effectuee,
            'date_correction': self.date_correction.isoformat() if self.date_correction else None,
            'responsable_correction': self.responsable_correction.username if self.responsable_correction else None,
            'responsable_correction_id': self.responsable_correction_id,
            'commentaire_correction': self.commentaire_correction,
            'preuves': self.preuves.split(';') if self.preuves else [],
            'cause_racine': self.cause_racine,
            'analyse_detaillee': self.analyse_detaillee,
            'ordre': self.ordre,
            'created_by': self.createur.username if self.createur else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'updated_by': self.moderateur.username if self.moderateur else None
        }
    
    def marquer_corrigee(self, responsable_id=None):
        """Marquer l'erreur comme corrigée"""
        self.etat = 'corrigee'
        self.correction_effectuee = True
        self.date_correction = _aujourdhui()
        if responsable_id:
            self.responsable_correction_id = responsable_id
        self.updated_at = datetime.utcnow()
    
    def marquer_fermee(self):
        """Marquer l'erreur comme fermée (vérifiée et clôturée)"""
        self.etat = 'fermee'
        self.updated_at = datetime.utcnow()
    
    def get_niveau_risque(self):
        """Calculer le niveau de risque en fonction de la gravité et de l'état"""
        matrice_risque = {
            'mineure': 1,
            'moyenne': 2,
            'majeure': 3,
            'critique': 4
        }
        
        facteur_etat = {
            'ouverte': 1.0,
            'en_cours': 0.8,
            'corrigee': 0.5,
            'verifiee': 0.3,
            'fermee': 0.1
        }
        
        base = matrice_risque.get(self.gravite, 2)
        facteur = facteur_etat.get(self.etat, 1.0)
        
        return round(base * facteur, 1)
    
    @staticmethod
    def get_gravite_badge(gravite):
        """Retourner le badge HTML pour la gravité"""
        badges = {
            'mineure': '<span class="badge bg-info">🟢 Mineure</span>',
            'moyenne': '<span class="badge bg-warning text-dark">🟡 Moyenne</span>',
            'majeure': '<span class="badge bg-danger">🟠 Majeure</span>',
            'critique': '<span class="badge bg-dark">🔴 Critique</span>'
        }
        return badges.get(gravite, '<span class="badge bg-secondary">Non définie</span>')
    
    @staticmethod
    def get_etat_badge(etat):
        """Retourner le badge HTML pour l'état"""
        badges = {
            'ouverte': '<span class="badge bg-secondary">📌 Ouverte</span>',
            'en_cours': '<span class="badge bg-primary">🔄 En cours</span>',
            'corrigee': '<span class="badge bg-success">✅ Corrigée</span>',
            'verifiee': '<span class="badge bg-info">🔍 Vérifiée</span>',
            'fermee': '<span class="badge bg-dark">🔒 Fermée</span>'
        }
        return badges.get(etat, '<span class="badge bg-secondary">Inconnu</span>')
    
    @staticmethod
    def get_categorie_label(categorie):
        """Retourner le label lisible pour la catégorie"""
        labels = {
            'documentaire': '📄 Documentaire',
            'calcul': '🧮 Calcul',
            'procedure': '📋 Procédure',
            'conformite': '⚖️ Conformité',
            'systeme': '💻 Système',
            'autre': '📌 Autre'
        }
        return labels.get(categorie, '📌 Autre')
    
    @staticmethod
    def get_couleur_gravite(gravite):
        """Retourner la couleur CSS pour une gravité"""
        couleurs = {
            'mineure': '#3b82f6',
            'moyenne': '#f59e0b',
            'majeure': '#ef4444',
            'critique': '#dc2626'
        }
        return couleurs.get(gravite, '#6b7280')
    
    @staticmethod
    def get_icone_etat(etat):
        """Retourner l'icône FontAwesome pour un état"""
        icones = {
            'ouverte': 'fa-circle',
            'en_cours': 'fa-spinner fa-spin',
            'corrigee': 'fa-check-circle',
            'verifiee': 'fa-search',
            'fermee': 'fa-lock'
        }
        return icones.get(etat, 'fa-circle')

class HistoriqueRisqueTest(db.Model):
    """Historique des modifications des risques associés aux tests"""
    __tablename__ = 'historique_risques_tests'
    
    id = db.Column(db.Integer, primary_key=True)
    test_id = db.Column(db.Integer, db.ForeignKey('tests_controle_feuille.id'), nullable=False)
    action = db.Column(db.String(20), nullable=False)  # 'ajout', 'retrait', 'modification'
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=True)
    ancienne_valeur = db.Column(db.JSON)  # Snapshot des anciennes valeurs
    nouvelle_valeur = db.Column(db.JSON)  # Snapshot des nouvelles valeurs
    commentaire = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    test = db.relationship('TestControleFeuille', foreign_keys=[test_id])
    risque = db.relationship('Risque', foreign_keys=[risque_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    def __repr__(self):
        return f'<HistoriqueRisqueTest {self.id}: {self.action} - {self.risque_id}>'

# ============================================
# AJOUTER LE LISTENER APRÈS LA DÉFINITION DE LA CLASSE
# ============================================
from sqlalchemy import event
event.listen(TestControleFeuille, 'before_update', TestControleFeuille.before_update_listener)
event.listen(TestControleFeuille, 'before_insert', TestControleFeuille.before_update_listener)

# ============================================
# MODÈLES AVANCÉS POUR FEUILLES DE TRAVAIL
# ============================================

class FeuilleTravailVersion(db.Model):
    """Historique des versions d'une feuille de travail"""
    __tablename__ = 'feuilles_travail_versions'
    
    id = db.Column(db.Integer, primary_key=True)
    feuille_travail_id = db.Column(db.Integer, db.ForeignKey('feuilles_travail.id'), nullable=False)
    version_numero = db.Column(db.Integer, nullable=False)
    
    # Snapshot du contenu
    contenu_snapshot = db.Column(db.JSON, nullable=False)
    tests_snapshot = db.Column(db.JSON)
    
    # Métadonnées de version
    version_commentaire = db.Column(db.Text)
    version_type = db.Column(db.String(50), default='modification')  # creation, modification, validation, rollback
    
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    feuille = db.relationship('FeuilleTravail', backref='versions')
    createur = db.relationship('User', foreign_keys=[created_by])
    
    __table_args__ = (db.UniqueConstraint('feuille_travail_id', 'version_numero', name='unique_version'),)


class ModeleFeuilleTravail(db.Model):
    """Modèles prédéfinis de feuilles de travail (bibliothèque professionnelle)"""
    __tablename__ = 'modeles_feuilles_travail'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_modeles_feuilles_travail_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    categorie = db.Column(db.String(100))  # Financier, Conformité, IT, Opérationnel, etc.
    
    # Template de contenu
    template_contenu = db.Column(db.JSON, default={})
    template_tests = db.Column(db.JSON, default=[])
    
    # Niveau de maturité recommandé
    niveau_maturite = db.Column(db.Integer, default=3)  # 1-5
    
    # Standards référencés
    normes = db.Column(db.JSON, default=[])  # ISO 9001, COSO, COBIT, etc.
    
    # Usage
    nb_utilisations = db.Column(db.Integer, default=0)
    note_moyenne = db.Column(db.Float, default=0)
    
    is_public = db.Column(db.Boolean, default=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<ModeleFeuilleTravail {self.reference}: {self.nom}>'


class ReferenceCroiseeFeuille(db.Model):
    """Références croisées entre feuilles de travail et autres entités"""
    __tablename__ = 'references_croisees_feuilles'
    
    id = db.Column(db.Integer, primary_key=True)
    feuille_travail_id = db.Column(db.Integer, db.ForeignKey('feuilles_travail.id'), nullable=False)
    
    # Type de référence
    type_reference = db.Column(db.String(50), nullable=False)  # constatation, recommandation, plan_action, risque, procedure, norme
    
    # ID de l'entité référencée
    entite_id = db.Column(db.Integer, nullable=False)
    
    # Métadonnées de la référence
    contexte = db.Column(db.Text)
    est_auto_genere = db.Column(db.Boolean, default=False)
    
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    feuille = db.relationship('FeuilleTravail', backref='references_croisees')
    
    __table_args__ = (db.UniqueConstraint('feuille_travail_id', 'type_reference', 'entite_id', name='unique_reference'),)


class CommentaireFeuille(db.Model):
    """Système de commentaires collaboratifs avec résolution"""
    __tablename__ = 'commentaires_feuille'
    
    id = db.Column(db.Integer, primary_key=True)
    feuille_travail_id = db.Column(db.Integer, db.ForeignKey('feuilles_travail.id'), nullable=False)
    
    # Position dans la feuille
    section = db.Column(db.String(100))  # general, test_{id}, preuve_{id}
    ligne = db.Column(db.Integer)
    colonne = db.Column(db.Integer)
    
    # Contenu
    contenu = db.Column(db.Text, nullable=False)
    
    # Métadonnées
    type_commentaire = db.Column(db.String(50), default='commentaire')  # commentaire, question, revision, approbation, rejet
    statut = db.Column(db.String(50), default='ouvert')  # ouvert, en_cours, resolu, ferme
    
    # Réponses et résolution
    reponse_a_id = db.Column(db.Integer, db.ForeignKey('commentaires_feuille.id'), nullable=True)
    resolution_commentaire = db.Column(db.Text)
    resolu_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    resolu_le = db.Column(db.DateTime)
    
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    feuille = db.relationship('FeuilleTravail', backref='commentaires')
    reponse_a = db.relationship('CommentaireFeuille', remote_side=[id], backref='reponses')
    createur = db.relationship('User', foreign_keys=[created_by])
    resolveur = db.relationship('User', foreign_keys=[resolu_par_id])


class FavoriFeuille(db.Model):
    """Favoris des auditeurs pour accès rapide"""
    __tablename__ = 'favoris_feuilles'
    
    id = db.Column(db.Integer, primary_key=True)
    feuille_travail_id = db.Column(db.Integer, db.ForeignKey('feuilles_travail.id'), nullable=False)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    ordre = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    feuille = db.relationship('FeuilleTravail')
    utilisateur = db.relationship('User', foreign_keys=[utilisateur_id])
    
    __table_args__ = (db.UniqueConstraint('feuille_travail_id', 'utilisateur_id', name='unique_favori'),)


class TagFeuille(db.Model):
    """Tags pour catégorisation avancée"""
    __tablename__ = 'tags_feuilles'
    
    id = db.Column(db.Integer, primary_key=True)
    feuille_travail_id = db.Column(db.Integer, db.ForeignKey('feuilles_travail.id'), nullable=False)
    tag = db.Column(db.String(100), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('feuille_travail_id', 'tag', name='unique_tag'),)

# ============================================
# MODULE PLAN DE DÉVELOPPEMENT DES AUDITEURS
# ============================================

# ============================================
# MODÈLES POUR LE DÉVELOPPEMENT DES AUDITEURS
# ============================================

class Competence(db.Model):
    """Compétence à développer"""
    __tablename__ = 'competences'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'code', name='uq_competences_client_code'),)
    
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    categorie = db.Column(db.String(50))  # Technique, Comportementale, Management, Normative
    description = db.Column(db.Text)
    niveau_requis = db.Column(db.Integer, default=2)  # 1: Débutant, 2: Intermédiaire, 3: Avancé, 4: Expert
    est_actif = db.Column(db.Boolean, default=True)
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    def __repr__(self):
        return f'<Competence {self.code}: {self.nom}>'
    
    def get_niveau_text(self):
        niveaux = {1: 'Débutant', 2: 'Intermédiaire', 3: 'Avancé', 4: 'Expert'}
        return niveaux.get(self.niveau_requis, 'Inconnu')


class EvaluationCompetence(db.Model):
    """Évaluation des compétences d'un auditeur"""
    __tablename__ = 'evaluations_competences'
    
    id = db.Column(db.Integer, primary_key=True)
    auditeur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    competence_id = db.Column(db.Integer, db.ForeignKey('competences.id'), nullable=False)
    
    # Niveaux d'évaluation
    niveau_actuel = db.Column(db.Integer, default=1)
    niveau_souhaite = db.Column(db.Integer, default=2)
    evaluation_superieur = db.Column(db.Integer)
    evaluation_auto = db.Column(db.Integer)
    
    # Écart et priorité
    ecart = db.Column(db.Integer)  # Calculé automatiquement
    priorite = db.Column(db.String(20), default='moyenne')  # basse, moyenne, haute, urgente
    
    # Commentaires
    commentaire_evaluateur = db.Column(db.Text)
    commentaire_auditeur = db.Column(db.Text)
    
    # Dates
    date_evaluation = db.Column(db.DateTime, default=datetime.utcnow)
    date_prochaine_evaluation = db.Column(db.DateTime)
    evaluateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Relations
    auditeur = db.relationship('User', foreign_keys=[auditeur_id])
    competence = db.relationship('Competence')
    evaluateur = db.relationship('User', foreign_keys=[evaluateur_id])
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    def __repr__(self):
        return f'<Evaluation {self.auditeur_id}/{self.competence_id}>'
    
    def calculer_ecart(self):
        self.ecart = self.niveau_souhaite - (self.evaluation_superieur or self.niveau_actuel)
        return self.ecart


class Formation(db.Model):
    """Formation disponible"""
    __tablename__ = 'formations'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_formations_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(20), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    objectifs = db.Column(db.Text)
    
    # Détails
    duree_heures = db.Column(db.Float)
    cout = db.Column(db.Float)
    formateur = db.Column(db.String(200))
    organisme = db.Column(db.String(200))
    
    # Type et catégorie
    type_formation = db.Column(db.String(50))  # presentiel, distanciel, e-learning, hybride
    categorie = db.Column(db.String(50))  # technique, soft_skills, management, normes
    
    # Compétences visées
    competences_visees = db.Column(db.Text)  # IDs séparés par des virgules
    
    # Dates
    date_debut = db.Column(db.Date)
    date_fin = db.Column(db.Date)
    date_limite_inscription = db.Column(db.Date)
    
    # Statut
    est_actif = db.Column(db.Boolean, default=True)
    places_disponibles = db.Column(db.Integer, default=0)
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    def __repr__(self):
        return f'<Formation {self.reference}: {self.titre}>'
    
    @staticmethod
    def generer_reference():
        annee = datetime.now().year
        count = Formation.query.filter(Formation.reference.like(f'FOR-{annee}-%')).count() + 1
        return f"FOR-{annee}-{count:04d}"


class InscriptionFormation(db.Model):
    """Inscription d'un auditeur à une formation"""
    __tablename__ = 'inscriptions_formation'
    
    id = db.Column(db.Integer, primary_key=True)
    formation_id = db.Column(db.Integer, db.ForeignKey('formations.id'), nullable=False)
    auditeur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    # Statut
    statut = db.Column(db.String(50), default='inscrit')  # inscrit, en_attente, termine, abandonne
    presence_confirmee = db.Column(db.Boolean, default=False)
    validation_obtenue = db.Column(db.Boolean, default=False)
    note_obtenue = db.Column(db.Float)
    
    # Évaluation de la formation
    satisfaction = db.Column(db.Integer)  # 1-5
    commentaire = db.Column(db.Text)
    
    # Dates
    date_inscription = db.Column(db.DateTime, default=datetime.utcnow)
    date_completion = db.Column(db.DateTime)
    
    # Relations
    formation = db.relationship('Formation')
    auditeur = db.relationship('User', foreign_keys=[auditeur_id])
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    def __repr__(self):
        return f'<Inscription {self.auditeur_id} -> {self.formation_id}>'


class PlanDeveloppementIndividuel(db.Model):
    """Plan de développement individuel (PDI)"""
    __tablename__ = 'plans_developpement'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_plans_developpement_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(20), nullable=False)
    auditeur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    annee = db.Column(db.Integer, nullable=False)
    
    # Objectifs
    objectifs_globaux = db.Column(db.Text)
    objectifs_smart = db.Column(db.Text)  # Spécifiques, Mesurables, Atteignables, Réalistes, Temporels
    
    # Actions
    actions_prevues = db.Column(db.Text)
    actions_realisees = db.Column(db.Text)
    
    # Compétences ciblées
    competences_cibles = db.Column(db.Text)  # IDs séparés par des virgules
    
    # Formations planifiées
    formations_prevues = db.Column(db.Text)  # IDs séparés par des virgules
    
    # Mentorat
    mentor_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    seances_mentorat = db.Column(db.Integer, default=0)
    
    # Suivi
    progression = db.Column(db.Integer, default=0)  # Pourcentage
    statut = db.Column(db.String(50), default='brouillon')  # brouillon, en_cours, termine, valide
    
    # Relecture et validation
    valide_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_validation = db.Column(db.DateTime)
    commentaire_validation = db.Column(db.Text)
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Relations
    auditeur = db.relationship('User', foreign_keys=[auditeur_id])
    mentor = db.relationship('User', foreign_keys=[mentor_id])
    validateur = db.relationship('User', foreign_keys=[valide_par_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    def __repr__(self):
        return f'<PDI {self.reference} - {self.auditeur_id}>'
    
    def generer_reference(self):
        return f"PDI-{self.annee}-{self.auditeur_id:04d}"
    
    def calculer_progression(self):
        """Calculer la progression basée sur les actions réalisées"""
        if self.actions_prevues and self.actions_realisees:
            prevues = len(self.actions_prevues.split(','))
            realisees = len(self.actions_realisees.split(','))
            self.progression = round((realisees / prevues) * 100) if prevues > 0 else 0
        return self.progression


class FeedbackAuditeur(db.Model):
    """Feedback 360° pour les auditeurs"""
    __tablename__ = 'feedbacks_auditeurs'
    
    id = db.Column(db.Integer, primary_key=True)
    auditeur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    evaluateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    mission_id = db.Column(db.Integer, db.ForeignKey('missions_audit.id'))
    
    # Catégories d'évaluation (1-5)
    qualite_travail = db.Column(db.Integer)
    respect_delais = db.Column(db.Integer)
    communication = db.Column(db.Integer)
    autonomie = db.Column(db.Integer)
    esprit_equipe = db.Column(db.Integer)
    rigueur = db.Column(db.Integer)
    
    # Commentaires
    points_forts = db.Column(db.Text)
    points_amelioration = db.Column(db.Text)
    commentaire_global = db.Column(db.Text)
    
    # Anonymat
    est_anonyme = db.Column(db.Boolean, default=True)
    
    # Dates
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    periode = db.Column(db.String(20))  # trimestre1, semestre1, annuel
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    def __repr__(self):
        return f'<Feedback {self.auditeur_id} par {self.evaluateur_id}>'
    
    def get_moyenne(self):
        notes = [self.qualite_travail, self.respect_delais, self.communication, 
                 self.autonomie, self.esprit_equipe, self.rigueur]
        notes_valides = [n for n in notes if n is not None]
        return round(sum(notes_valides) / len(notes_valides), 1) if notes_valides else 0

# -------------------- HISTORIQUE MODIFICATION --------------------
class HistoriqueModification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    entite_type = db.Column(db.String(50))
    entite_id = db.Column(db.Integer)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    modifications = db.Column(db.JSON)
    date_modification = db.Column(db.DateTime, default=datetime.utcnow)
    
    utilisateur = db.relationship('User')

# -------------------- ALERTE --------------------
class Alerte(db.Model):
    __tablename__ = 'alertes'
    
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(50))
    gravite = db.Column(db.String(20))
    titre = db.Column(db.String(200))
    description = db.Column(db.Text)
    entite_type = db.Column(db.String(50))
    entite_id = db.Column(db.Integer)
    est_lue = db.Column(db.Boolean, default=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    createur = db.relationship('User', backref='alertes_crees')

# ==================== MODÈLES POUR ORGANIGRAMME FLUIDE ====================

class ZoneRisqueOrganigramme(db.Model):
    """Zones de risque positionnées sur l'organigramme"""
    id = db.Column(db.Integer, primary_key=True)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'))
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    type_risque = db.Column(db.String(100))
    niveau_risque = db.Column(db.String(20), default='moyen')
    couleur = db.Column(db.String(20), default='#ffeb3b')
    etapes_associees = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    processus = db.relationship('Processus', backref='zones_risque_organigramme')

class PointDecision(db.Model):
    """Points de décision (losanges) pour les embranchements"""
    id = db.Column(db.Integer, primary_key=True)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'))
    etape_id = db.Column(db.Integer, db.ForeignKey('etape_processus.id'))
    question = db.Column(db.String(300), nullable=False)
    position_x = db.Column(db.Integer, default=0)
    position_y = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    processus = db.relationship('Processus', backref='points_decision')
    etape = db.relationship('EtapeProcessus', backref='points_decision')

# -------------------- MODÈLES AUDIT COMPLÉMENTAIRES --------------------

class LigneOrganisation(db.Model):
    __tablename__ = 'ligne_organisation'
    
    id = db.Column(db.Integer, primary_key=True)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'), nullable=False)
    type_ligne = db.Column(db.String(20), nullable=False)
    position_x = db.Column(db.Integer, default=0)
    position_y = db.Column(db.Integer, default=0)
    couleur = db.Column(db.String(7), default='#6c757d')
    epaisseur = db.Column(db.Integer, default=2)
    style = db.Column(db.String(20), default='solid')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    processus = db.relationship('Processus', backref=db.backref('lignes_organisation', lazy=True, cascade='all, delete-orphan'))

class TitreOrganisation(db.Model):
    __tablename__ = 'titre_organisation'
    
    id = db.Column(db.Integer, primary_key=True)
    processus_id = db.Column(db.Integer, db.ForeignKey('processus.id'), nullable=False)
    texte = db.Column(db.String(200), nullable=False)
    position_x = db.Column(db.Integer, default=0)
    position_y = db.Column(db.Integer, default=0)
    taille_police = db.Column(db.Integer, default=20)
    couleur = db.Column(db.String(7), default='#000000')
    gras = db.Column(db.Boolean, default=False)
    italique = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    processus = db.relationship('Processus', backref=db.backref('titres_organisation', lazy=True, cascade='all, delete-orphan'))

# -------------------- CONFIGURATIONS AUDIT --------------------

class ConfigurationAudit(db.Model):
    """Configuration des paramètres d'audit"""
    __tablename__ = 'configurations_audit'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'nom_config', name='uq_configurations_audit_client_nom_config'),)
    
    id = db.Column(db.Integer, primary_key=True)
    created_by = db.Column(db.Integer, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    nom_config = db.Column(db.String(100), nullable=False)
    type_audit = db.Column(db.String(50), nullable=False)
    duree_standard = db.Column(db.Integer, default=30)
    seuil_gravite_min = db.Column(db.Integer, default=3)
    seuil_gravite_max = db.Column(db.Integer, default=5)
    categories_audit = db.Column(db.JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class TemplateConstatation(db.Model):
    """Templates de constatations prédéfinies"""
    __tablename__ = 'templates_constatations'
    
    id = db.Column(db.Integer, primary_key=True)
    created_by = db.Column(db.Integer, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    reference = db.Column(db.String(50), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    type_constatation = db.Column(db.String(50), nullable=False)
    gravite_defaut = db.Column(db.String(20), default='moyenne')
    processus_concerne = db.Column(db.String(200))
    cause_racine_typique = db.Column(db.Text)
    recommandation_standard = db.Column(db.Text)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    est_actif = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class TemplateRecommandation(db.Model):
    """Templates de recommandations prédéfinies"""
    __tablename__ = 'templates_recommandations'
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    type_recommandation = db.Column(db.String(50), nullable=False)
    delai_mise_en_oeuvre_standard = db.Column(db.String(50))
    responsable_type = db.Column(db.String(50))
    est_actif = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

class ElementLogigramme(db.Model):
    __tablename__ = 'element_logigramme'
    id = db.Column(db.Integer, primary_key=True)
    activite_id = db.Column(db.Integer, db.ForeignKey('processus_activite.id'))
    type_element = db.Column(db.String(50))  # 'debut', 'fin', 'action', 'controle', 'risque', 'organisation'
    libelle = db.Column(db.String(200))
    description = db.Column(db.Text)
    position_x = db.Column(db.Integer)
    position_y = db.Column(db.Integer)
    
    # AJOUTEZ CES CHAMPS :
    width = db.Column(db.Integer, default=120)
    height = db.Column(db.Integer, default=60)
    couleur = db.Column(db.String(20), default='#007bff')
    
    style = db.Column(db.JSON)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    processus_activite = db.relationship('ProcessusActivite', back_populates='elements')
    
class LienLogigramme(db.Model):
    __tablename__ = 'lien_logigramme'
    id = db.Column(db.Integer, primary_key=True)
    activite_id = db.Column(db.Integer, db.ForeignKey('processus_activite.id'))
    element_source_id = db.Column(db.Integer, db.ForeignKey('element_logigramme.id'))
    element_cible_id = db.Column(db.Integer, db.ForeignKey('element_logigramme.id'))
    libelle = db.Column(db.String(200))
    
    # AJOUTEZ CES CHAMPS SI NÉCESSAIRE :
    type_lien = db.Column(db.String(50), default='sequence')
    label = db.Column(db.String(100))
    points = db.Column(db.JSON)  # Pour stocker les points de la ligne
    
    style = db.Column(db.JSON)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    processus_activite = db.relationship('ProcessusActivite', back_populates='liens')
    element_source = db.relationship('ElementLogigramme', foreign_keys=[element_source_id], backref='liens_sortants')
    element_cible = db.relationship('ElementLogigramme', foreign_keys=[element_cible_id], backref='liens_entrants')

# models.py - Ajouter ce modèle

class ClientConfiguration(db.Model):
    """Configuration spécifique à un client (couleurs, préférences, etc.)"""
    __tablename__ = 'client_configurations'
    
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, unique=True)
    couleurs = db.Column(db.JSON, default={})
    preferences = db.Column(db.JSON, default={})
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    client = db.relationship('Client', backref='configuration')
    
    def __repr__(self):
        return f'<ClientConfiguration client_id={self.client_id}>'
    
class ProcessusActivite(db.Model):
    __tablename__ = 'processus_activite'
    
    id = db.Column(db.Integer, primary_key=True)
    statut_validation = db.Column(db.String(20), nullable=True)   # brouillon (défaut), en_validation, valide
    version_courante = db.Column(db.Integer, nullable=True)        # dernière version validée (0 = jamais validé)
    proprietaire_id = db.Column(db.Integer, nullable=True)         # propriétaire de la procédure
    soumis_le = db.Column(db.DateTime, nullable=True)
    soumis_par_id = db.Column(db.Integer, nullable=True)
    valide_le = db.Column(db.DateTime, nullable=True)
    valide_par_id = db.Column(db.Integer, nullable=True)
    date_revue_prevue = db.Column(db.Date, nullable=True)          # revue annuelle de la procédure
    motif_rejet = db.Column(db.Text, nullable=True)
    acteurs = db.Column(db.JSON, nullable=True)                    # couloirs : liste ordonnée des acteurs
    processus_source_id = db.Column(db.Integer, nullable=True)   # ancien « Processus » converti en ce logigramme
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'))
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    # ⚠️ TEMPORAIREMENT: COMMENTEZ CETTE LIGNE ⚠️
    # archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Relations
    direction = db.relationship('Direction', backref='processus_activites')
    service = db.relationship('Service', backref='processus_activites')
    createur = db.relationship('User', foreign_keys=[created_by], backref='processus_activites_crees')
    # ⚠️ TEMPORAIREMENT: COMMENTEZ CETTE LIGNE AUSSI ⚠️
    # archiveur = db.relationship('User', foreign_keys=[archived_by], backref='processus_activites_archives')
    
    # CORRECTION: Utilisez les bons noms de classe
    elements = db.relationship('ElementLogigramme', back_populates='processus_activite', lazy=True, cascade='all, delete-orphan')
    liens = db.relationship('LienLogigramme', back_populates='processus_activite', lazy=True, cascade='all, delete-orphan')

    def archiver(self, user_id):
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        # self.archived_by = user_id  # Commenté temporairement
        self.updated_at = datetime.utcnow()
    
    def restaurer(self):
        """Méthode pour restaurer un logigramme archivé"""
        self.is_archived = False
        self.archived_at = None
        # self.archived_by = None  # Commenté temporairement
        self.updated_at = datetime.utcnow()

    def to_dict(self):
        return {
            'id': self.id,
            'nom': self.nom,
            'description': self.description,
            'direction_id': self.direction_id,
            'service_id': self.service_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'created_by': self.created_by,
            'is_archived': self.is_archived,
            'archived_at': self.archived_at.isoformat() if self.archived_at else None,
            # ⚠️ TEMPORAIREMENT: COMMENTEZ CETTE LIGNE ⚠️
            # 'archived_by': self.archived_by,
            'direction': self.direction.nom if self.direction else None,
            'service': self.service.nom if self.service else None
        }
    
class ParametreEvaluation(db.Model):
    """Stocke les paramètres d'évaluation"""
    __tablename__ = 'parametre_evaluation'
    
    id = db.Column(db.Integer, primary_key=True)
    categorie = db.Column(db.String(50), nullable=False)  # 'impact', 'probabilite', 'maitrise'
    niveau = db.Column(db.Integer, nullable=False)  # 1 à 5
    nom_court = db.Column(db.String(50), nullable=False)  # 'Négligeable', 'Mineur', etc.
    description_longue = db.Column(db.Text)  # Description détaillée
    couleur_hex = db.Column(db.String(7), default='#28a745')  # Code couleur hex
    ordre = db.Column(db.Integer, default=1)
    est_actif = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    __table_args__ = (
        db.UniqueConstraint('client_id', 'categorie', 'niveau', name='u_client_categorie_niveau'),   # par organisation
    )
    
    def __repr__(self):
        return f'<ParametreEvaluation {self.categorie} niveau {self.niveau}>'


class GuideEvaluation(db.Model):  # <-- Changez models.Model par db.Model
    """Stocke le contenu du guide d'évaluation"""
    __tablename__ = 'guide_evaluation'
    
    id = db.Column(db.Integer, primary_key=True)
    section = db.Column(db.String(100), nullable=False)  # 'phase1', 'phase2', 'phase3', 'matrice', 'conseils'
    titre = db.Column(db.String(200))
    contenu = db.Column(db.Text)
    ordre = db.Column(db.Integer, default=1)
    est_actif = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    def __repr__(self):
        return f'<GuideEvaluation {self.section}>'


# Modèle pour le journal d'activité
class JournalActivite(db.Model):
    """Modèle pour journaliser les activités des utilisateurs"""
    __tablename__ = 'journal_activite'
    
    id = db.Column(db.Integer, primary_key=True)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    action = db.Column(db.String(100), nullable=False)
    details = db.Column(db.Text)  # Renommez 'description' en 'details'
    entite_type = db.Column(db.String(50))
    entite_id = db.Column(db.Integer)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.Text)
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Relation
    utilisateur = db.relationship('User', back_populates='activites',
                                 foreign_keys=[utilisateur_id])
    
    def __repr__(self):
        return f'<JournalActivite {self.action} par utilisateur {self.utilisateur_id}>'


class PermissionTemplate(db.Model):
    __tablename__ = 'permission_templates'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'name', name='uq_permission_templates_client_name'),)
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    permissions = db.Column(db.JSON, nullable=False)
    role = db.Column(db.String(20), default='utilisateur')
    is_default = db.Column(db.Boolean, default=False)
    client_id = db.Column(db.Integer, nullable=True)  # ✅ Nullable pour SQLite
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# Modèle pour les logs système
class SystemLog(db.Model):
    """Modèle pour les logs système"""
    __tablename__ = 'system_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    level = db.Column(db.String(20))  # 'info', 'warning', 'error', 'critical'
    module = db.Column(db.String(50))
    message = db.Column(db.Text)
    details = db.Column(db.JSON)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    ip_address = db.Column(db.String(45))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<SystemLog {self.level} - {self.module}>'


# Modèle pour les sessions utilisateur
class UserSession(db.Model):
    """Modèle pour suivre les sessions utilisateur"""
    __tablename__ = 'user_sessions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    session_id = db.Column(db.String(100))
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.Text)
    login_time = db.Column(db.DateTime, default=datetime.utcnow)
    logout_time = db.Column(db.DateTime)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    is_active = db.Column(db.Boolean, default=True)
    
    # Relation
    user = db.relationship('User')
    
    def __repr__(self):
        return f'<UserSession {self.user_id} - {self.session_id}>'

# -------------------- CONFIGURATION DES CHAMPS DE RISQUE --------------------
class ConfigurationChampRisque(db.Model):
    __tablename__ = 'configuration_champs_risque'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'nom_technique', name='uq_configuration_champs_risque_client_nom_technique'),)
    
    id = db.Column(db.Integer, primary_key=True)
    nom_technique = db.Column(db.String(100), nullable=False)
    nom_affichage = db.Column(db.String(200), nullable=False)
    type_champ = db.Column(db.String(50), nullable=False)
    est_obligatoire = db.Column(db.Boolean, default=False)
    est_actif = db.Column(db.Boolean, default=True)
    ordre_affichage = db.Column(db.Integer, default=0)
    section = db.Column(db.String(50), default='general')
    aide_texte = db.Column(db.Text)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    valeurs_possibles = db.Column(db.JSON)
    regex_validation = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relation pour voir l'utilisation
    champs_personnalises = db.relationship('ChampPersonnaliseRisque', 
                                          backref='configuration', 
                                          lazy=True,
                                          foreign_keys='ChampPersonnaliseRisque.nom_technique',
                                          primaryjoin='ConfigurationChampRisque.nom_technique==ChampPersonnaliseRisque.nom_technique')
    
    def __repr__(self):
        return f'<ConfigurationChampRisque {self.nom_technique} ({self.nom_affichage})>'
    
    def to_dict(self):
        """Convertit l'objet en dictionnaire pour JSON"""
        return {
            'id': self.id,
            'nom_technique': self.nom_technique,
            'nom_affichage': self.nom_affichage,
            'type_champ': self.type_champ,
            'est_obligatoire': self.est_obligatoire,
            'est_actif': self.est_actif,
            'ordre_affichage': self.ordre_affichage,
            'section': self.section,
            'aide_texte': self.aide_texte,
            'valeurs_possibles': self.valeurs_possibles,
            'regex_validation': self.regex_validation,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @property
    def is_select_type(self):
        """Retourne True si le champ est de type liste déroulante ou multiple"""
        return self.type_champ in ['select', 'multiselect', 'radio']
    
    @property
    def is_text_type(self):
        """Retourne True si le champ est de type texte"""
        return self.type_champ in ['texte', 'textarea']
    
    def get_valeurs_possibles_list(self):
        """Retourne les valeurs possibles sous forme de liste"""
        if not self.valeurs_possibles:
            return []
        
        if isinstance(self.valeurs_possibles, list):
            return self.valeurs_possibles
        
        if isinstance(self.valeurs_possibles, dict):
            # Si c'est un dict avec format {valeur: label}, retourner les valeurs
            return list(self.valeurs_possibles.keys())
        
        # Si c'est une chaîne, essayer de la parser
        try:
            import json
            parsed = json.loads(self.valeurs_possibles)
            if isinstance(parsed, list):
                return parsed
            elif isinstance(parsed, dict):
                return list(parsed.keys())
        except:
            pass
        
        return []
    
    def get_valeurs_possibles_dict(self):
        """Retourne les valeurs possibles sous forme de dictionnaire {valeur: label}"""
        if not self.valeurs_possibles:
            return {}
        
        if isinstance(self.valeurs_possibles, dict):
            return self.valeurs_possibles
        
        if isinstance(self.valeurs_possibles, list):
            # Convertir la liste en dict avec les mêmes valeurs pour clés et labels
            return {item: item for item in self.valeurs_possibles}
        
        # Si c'est une chaîne, essayer de la parser
        try:
            import json
            parsed = json.loads(self.valeurs_possibles)
            if isinstance(parsed, dict):
                return parsed
            elif isinstance(parsed, list):
                return {item: item for item in parsed}
        except:
            pass
        
        return {}
    
    @classmethod
    def get_champs_actifs(cls):
        """Retourne tous les champs actifs triés par ordre d'affichage"""
        return cls.query.filter_by(est_actif=True)\
                        .order_by(cls.ordre_affichage, cls.nom_affichage)\
                        .all()
    
    @classmethod
    def get_champs_par_section(cls):
        """Retourne les champs actifs groupés par section"""
        champs = cls.get_champs_actifs()
        result = {}
        for champ in champs:
            section = champ.section or 'general'
            if section not in result:
                result[section] = []
            result[section].append(champ)
        return result

    
# -------------------- CONFIGURATION DES LISTES DÉROULANTES --------------------
class ConfigurationListeDeroulante(db.Model):
    __tablename__ = 'configuration_listes_deroulantes'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'nom_technique', name='uq_configuration_listes_deroulantes_client_nom_technique'),)
    
    id = db.Column(db.Integer, primary_key=True)
    nom_technique = db.Column(db.String(100), nullable=False)  # Ex: 'categories_risque', 'types_risque'
    nom_affichage = db.Column(db.String(200), nullable=False)  # Ex: 'Catégories de risque', 'Types de risque'
    est_multiple = db.Column(db.Boolean, default=False)  # Sélection multiple ou non
    valeurs = db.Column(db.JSON, nullable=False)  # Liste des valeurs [{'valeur': 'x', 'label': 'X'}]
    valeurs_par_defaut = db.Column(db.JSON)  # Valeurs sélectionnées par défaut
    est_actif = db.Column(db.Boolean, default=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<ConfigurationListe {self.nom_technique}>'


# -------------------- CHAMPS PERSONNALISÉS DE RISQUE --------------------
class ChampPersonnaliseRisque(db.Model):
    __tablename__ = 'champs_personnalises_risque'
    
    id = db.Column(db.Integer, primary_key=True)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=False)
    nom_technique = db.Column(db.String(100), nullable=False)
    type_valeur = db.Column(db.String(20), nullable=False)  # 'string', 'integer', 'boolean', 'date', 'json'
    valeur_string = db.Column(db.Text)
    valeur_integer = db.Column(db.Integer)
    valeur_boolean = db.Column(db.Boolean)
    valeur_date = db.Column(db.DateTime)
    valeur_json = db.Column(db.JSON)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relation
    risque = db.relationship('Risque', backref=db.backref('champs_personnalises', lazy=True))
    
    def get_valeur(self):
        """Retourne la valeur selon le type"""
        if self.type_valeur == 'string':
            return self.valeur_string
        elif self.type_valeur == 'integer':
            return self.valeur_integer
        elif self.type_valeur == 'boolean':
            return self.valeur_boolean
        elif self.type_valeur == 'date':
            return self.valeur_date
        elif self.type_valeur == 'json':
            return self.valeur_json
        return None
    
    def set_valeur(self, valeur):
        """Définit la valeur selon le type"""
        if isinstance(valeur, str):
            self.type_valeur = 'string'
            self.valeur_string = valeur
        elif isinstance(valeur, int):
            self.type_valeur = 'integer'
            self.valeur_integer = valeur
        elif isinstance(valeur, bool):
            self.type_valeur = 'boolean'
            self.valeur_boolean = valeur
        elif isinstance(valeur, datetime):
            self.type_valeur = 'date'
            self.valeur_date = valeur
        elif isinstance(valeur, (dict, list)):
            self.type_valeur = 'json'
            self.valeur_json = valeur
        else:
            self.type_valeur = 'string'
            self.valeur_string = str(valeur)


# -------------------- FICHIER RISQUE --------------------
class FichierRisque(db.Model):
    __tablename__ = 'fichiers_risque'
    
    id = db.Column(db.Integer, primary_key=True)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=False)
    nom_fichier = db.Column(db.String(255), nullable=False)
    chemin_fichier = db.Column(db.String(500), nullable=False)
    type_fichier = db.Column(db.String(255))
    taille = db.Column(db.Integer)  # En octets
    categorie = db.Column(db.String(100))  # 'document', 'image', 'analyse', 'autre'
    description = db.Column(db.Text)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Relations
    risque = db.relationship('Risque', backref=db.backref('fichiers', lazy=True))
    uploader = db.relationship('User', foreign_keys=[uploaded_by])
    
    def __repr__(self):
        return f'<FichierRisque {self.nom_fichier}>'

class FichierKRI(db.Model):
    __tablename__ = 'fichier_kri'
    
    id = db.Column(db.Integer, primary_key=True)
    kri_id = db.Column(db.Integer, db.ForeignKey('kri.id'))
    nom_fichier = db.Column(db.String(255), nullable=False)
    chemin_fichier = db.Column(db.String(500), nullable=False)
    type_fichier = db.Column(db.String(255))
    taille = db.Column(db.Integer)  # Taille en octets
    categorie = db.Column(db.String(50), default='document')
    description = db.Column(db.Text)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Relations
    kri = db.relationship('KRI', backref=db.backref('fichiers', lazy=True))
    uploader = db.relationship('User', foreign_keys=[uploaded_by])
    
# ========================
# MODÈLES QUESTIONNAIRE (à ajouter à la fin de models.py)
# ========================

class Questionnaire(db.Model):
    __tablename__ = 'questionnaire'
    
    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    code = db.Column(db.String(50), unique=True, nullable=False)
    instructions = db.Column(db.Text)
    est_actif = db.Column(db.Boolean, default=True)
    est_public = db.Column(db.Boolean, default=False)
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)
    date_modification = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    date_debut = db.Column(db.DateTime)
    date_fin = db.Column(db.DateTime)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    temps_estime = db.Column(db.Integer)  # en minutes
    redirection_url = db.Column(db.String(500))
    
    # Configuration
    autoriser_sauvegarde_partielle = db.Column(db.Boolean, default=True)
    afficher_barre_progression = db.Column(db.Boolean, default=True)
    afficher_numero_questions = db.Column(db.Boolean, default=True)
    randomiser_questions = db.Column(db.Boolean, default=False)
    randomiser_options = db.Column(db.Boolean, default=False)
    limit_une_reponse = db.Column(db.Boolean, default=False)
    collecter_email = db.Column(db.Boolean, default=False)
    collecter_nom = db.Column(db.Boolean, default=False)
    notification_email = db.Column(db.Boolean, default=False)
    email_notification = db.Column(db.String(255))
    confirmation_message = db.Column(db.Text)
    
    # Relations
    categories = db.relationship('QuestionnaireCategorie', back_populates='questionnaire', 
                               cascade='all, delete-orphan', lazy=True, order_by='QuestionnaireCategorie.ordre')
    reponses = db.relationship('ReponseQuestionnaire', back_populates='questionnaire', 
                              cascade='all, delete-orphan', lazy=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    createur = db.relationship('User', foreign_keys=[created_by], backref='questionnaires_crees')
    
    def generer_lien_public(self):
        """Génère un lien public unique pour le questionnaire"""
        return f"/questionnaires/{self.code}/repondre"
    
    def get_stats(self):
        """Retourne les statistiques du questionnaire"""
        total_reponses = len(self.reponses)
        reponses_completes = sum(1 for r in self.reponses if r.statut == 'complet')
        
        return {
            'total_reponses': total_reponses,
            'reponses_completes': reponses_completes,
            'taux_completion': (reponses_completes / total_reponses * 100) if total_reponses > 0 else 0
        }
    
    def __repr__(self):
        return f'<Questionnaire {self.titre}>'


class QuestionnaireCategorie(db.Model):
    __tablename__ = 'questionnaire_categorie'
    
    id = db.Column(db.Integer, primary_key=True)
    questionnaire_id = db.Column(db.Integer, db.ForeignKey('questionnaire.id', ondelete='CASCADE'), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    ordre = db.Column(db.Integer, default=0)
    
    # Relations
    questionnaire = db.relationship('Questionnaire', back_populates='categories')
    questions = db.relationship('Question', back_populates='categorie', 
                              cascade='all, delete-orphan', lazy=True, order_by='Question.ordre')
    
    def __repr__(self):
        return f'<Categorie {self.titre}>'

class Question(db.Model):
    __tablename__ = 'question'
    
    TYPES = {
        'text': 'Texte court',
        'textarea': 'Texte long',
        'radio': 'Choix unique',
        'checkbox': 'Choix multiple',
        'select': 'Liste déroulante',
        'date': 'Date',
        'email': 'Email',
        'number': 'Nombre',
        'range': 'Échelle',
        'matrix': 'Matrice',
        'file': 'Fichier',
        'rating': 'Évaluation',
        'yesno': 'Oui/Non'
    }
    
    id = db.Column(db.Integer, primary_key=True)
    categorie_id = db.Column(db.Integer, db.ForeignKey('questionnaire_categorie.id', ondelete='CASCADE'), nullable=False)
    texte = db.Column(db.Text, nullable=False)
    description = db.Column(db.Text)
    type = db.Column(db.String(20), nullable=False, default='text')
    ordre = db.Column(db.Integer, default=0)
    est_obligatoire = db.Column(db.Boolean, default=False)
    validation_regex = db.Column(db.String(500))
    message_validation = db.Column(db.String(500))
    placeholder = db.Column(db.String(200))
    taille_min = db.Column(db.Integer)
    taille_max = db.Column(db.Integer)
    valeurs_min = db.Column(db.Float)
    valeurs_max = db.Column(db.Float)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    pas = db.Column(db.Float)
    unite = db.Column(db.String(50))
    
    # Pour les questions de type évaluation
    echelle_min = db.Column(db.Integer, default=1)
    echelle_max = db.Column(db.Integer, default=5)
    libelle_min = db.Column(db.String(100))
    libelle_max = db.Column(db.String(100))
    
    # Relations
    categorie = db.relationship('QuestionnaireCategorie', back_populates='questions')
    options = db.relationship('OptionQuestion', back_populates='question', 
                            cascade='all, delete-orphan', lazy=True, order_by='OptionQuestion.ordre')
    reponses = db.relationship('ReponseQuestion', back_populates='question', 
                              cascade='all, delete-orphan', lazy=True)
    conditions = db.relationship('ConditionQuestion', 
                                foreign_keys='ConditionQuestion.question_id',
                                back_populates='question',
                                cascade='all, delete-orphan', lazy=True)
    
    def get_type_display(self):
        return self.TYPES.get(self.type, self.type)
    
    def __repr__(self):
        return f'<Question {self.texte[:50]}...>'

    
class OptionQuestion(db.Model):
    __tablename__ = 'option_question'
    
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id', ondelete='CASCADE'), nullable=False)
    valeur = db.Column(db.String(500), nullable=False)
    texte = db.Column(db.String(500), nullable=False)
    ordre = db.Column(db.Integer, default=0)
    score = db.Column(db.Float)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    est_autre = db.Column(db.Boolean, default=False)
    
    # Relation
    question = db.relationship('Question', back_populates='options')
    
    def __repr__(self):
        return f'<Option {self.texte}>'


class ConditionQuestion(db.Model):
    __tablename__ = 'condition_question'
    
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id', ondelete='CASCADE'), nullable=False)
    question_parent_id = db.Column(db.Integer, db.ForeignKey('question.id', ondelete='CASCADE'), nullable=False)
    operateur = db.Column(db.String(20), nullable=False)  # equals, not_equals, contains, greater_than, etc.
    valeur = db.Column(db.String(500), nullable=False)
    
    # Relations avec foreign_keys explicitement spécifiées
    question = db.relationship('Question', foreign_keys=[question_id], 
                               back_populates='conditions')
    question_parent = db.relationship('Question', foreign_keys=[question_parent_id])
    
    def __repr__(self):
        return f'<Condition {self.operateur} {self.valeur}>'

class ReponseQuestionnaire(db.Model):
    __tablename__ = 'reponse_questionnaire'
    
    id = db.Column(db.Integer, primary_key=True)
    questionnaire_id = db.Column(db.Integer, db.ForeignKey('questionnaire.id'), nullable=False)
    session_id = db.Column(db.String(100), nullable=False, index=True)
    date_debut = db.Column(db.DateTime, default=datetime.utcnow)
    date_fin = db.Column(db.DateTime)
    duree = db.Column(db.Integer)  # en secondes
    statut = db.Column(db.String(20), default='en_cours')  # en_cours, complet, abandonne
    ip_address = db.Column(db.String(45))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    user_agent = db.Column(db.Text)
    
    # Informations du répondant (si collectées)
    email_repondant = db.Column(db.String(255))
    nom_repondant = db.Column(db.String(255))
    autre_info = db.Column(db.JSON)
    
    # Relations
    questionnaire = db.relationship('Questionnaire', back_populates='reponses')
    reponses = db.relationship('ReponseQuestion', back_populates='reponse_questionnaire', 
                              cascade='all, delete-orphan', lazy=True)
    
    def __repr__(self):
        return f'<ReponseQuestionnaire #{self.id}>'


class ReponseQuestion(db.Model):
    __tablename__ = 'reponse_question'
    
    id = db.Column(db.Integer, primary_key=True)
    reponse_questionnaire_id = db.Column(db.Integer, db.ForeignKey('reponse_questionnaire.id', ondelete='CASCADE'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    valeur_texte = db.Column(db.Text)
    valeur_numerique = db.Column(db.Float)
    valeur_date = db.Column(db.DateTime)
    fichier_path = db.Column(db.String(500))
    fichier_nom = db.Column(db.String(255))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    fichier_taille = db.Column(db.Integer)
    date_reponse = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Pour les questions à choix multiples
    options_selectionnees = db.relationship('ReponseOption', back_populates='reponse_question',
                                          cascade='all, delete-orphan', lazy=True)
    
    # Relations
    reponse_questionnaire = db.relationship('ReponseQuestionnaire', back_populates='reponses')
    question = db.relationship('Question', back_populates='reponses')
    
    def get_valeur_formatee(self):
        """Retourne la valeur formatée pour l'affichage"""
        if self.valeur_texte:
            return self.valeur_texte
        elif self.valeur_numerique is not None:
            return str(self.valeur_numerique)
        elif self.valeur_date:
            return self.valeur_date.strftime('%d/%m/%Y %H:%M')
        elif self.fichier_path:
            return f"[Fichier] {self.fichier_nom}"
        return ""
    
    def __repr__(self):
        return f'<ReponseQuestion {self.question_id}>'


class ReponseOption(db.Model):
    __tablename__ = 'reponse_option'
    
    id = db.Column(db.Integer, primary_key=True)
    reponse_question_id = db.Column(db.Integer, db.ForeignKey('reponse_question.id', ondelete='CASCADE'), nullable=False)
    option_id = db.Column(db.Integer, db.ForeignKey('option_question.id'), nullable=False)
    texte_autre = db.Column(db.String(500))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    # Relations
    reponse_question = db.relationship('ReponseQuestion', back_populates='options_selectionnees')
    option = db.relationship('OptionQuestion')
    
    def __repr__(self):
        return f'<ReponseOption {self.option_id}>'

# -------------------- RECOMMANDATION GLOBALE --------------------
class RecommandationGlobale(db.Model):
    """Recommandations globales prédéfinies pour les rapports d'audit"""
    __tablename__ = 'recommandations_globales'
    
    id = db.Column(db.Integer, primary_key=True)
    texte = db.Column(db.Text, nullable=False)
    type_audit = db.Column(db.String(100))  # Type d'audit spécifique (optionnel)
    categorie = db.Column(db.String(100))  # Catégorie : securite, qualite, conformite, etc.
    priorite = db.Column(db.Integer, default=1)  # 1-5
    est_actif = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    createur = db.relationship('User', foreign_keys=[created_by])
    
    def __repr__(self):
        return f'<RecommandationGlobale {self.id}: {self.texte[:50]}...>'


class AnalyseIA(db.Model):
    """Modèle pour sauvegarder les analyses IA"""
    __tablename__ = 'analyse_ia'
    
    id = db.Column(db.Integer, primary_key=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)  # CORRECTION: 'audits.id'
    type_analyse = db.Column(db.String(100), nullable=False)
    resultat = db.Column(db.JSON, nullable=False)
    score_confiance = db.Column(db.Float, default=0.0)
    date_analyse = db.Column(db.DateTime, default=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    # CORRECTION: foreign_keys=[audit_id]
    audit = db.relationship('Audit', foreign_keys=[audit_id], backref='analyses_ia')
    
    utilisateur = db.relationship('User', foreign_keys=[created_by], backref='analyses_ia_crees')
    
    def __repr__(self):
        return f'<AnalyseIA {self.id} - Audit {self.audit_id}>'

class Notification(db.Model):
    __tablename__ = 'notification'
    
    # Types de notifications
    TYPE_CONSTATATION = 'nouvelle_constatation'
    TYPE_RECOMMANDATION = 'nouvelle_recommandation'
    TYPE_PLAN = 'nouveau_plan'
    TYPE_ECHEANCE = 'echeance'
    TYPE_RETARD = 'retard'
    TYPE_VALIDATION = 'validation_requise'
    TYPE_KRI_ALERTE = 'kri_alerte'
    TYPE_VEILLE = 'veille_nouvelle'
    TYPE_AUDIT_DEMARRE = 'audit_demarre'
    TYPE_AUDIT_TERMINE = 'audit_termine'
    TYPE_RISQUE_EVALUE = 'risque_evalue'
    TYPE_SYSTEME = 'systeme'
    TYPE_INFO = 'info'
    TYPE_SUCCESS = 'success'
    TYPE_WARNING = 'warning'
    TYPE_ERROR = 'error'
    TYPE_VEILLE_A_VALIDER = 'veille_a_valider'
    TYPE_VEILLE_A_APPROUVER = 'veille_a_approuver'
    TYPE_VEILLE_EN_VIGUEUR = 'veille_en_vigueur'
    TYPE_VEILLE_REJETEE = 'veille_rejetee'
    TYPE_VEILLE_FAVORI_EN_VIGUEUR = 'veille_favori_en_vigueur' 
    # Niveaux d'urgence
    URGENCE_NORMAL = 'normal'
    URGENCE_IMPORTANT = 'important'
    URGENCE_URGENT = 'urgent'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Informations de base
    type_notification = db.Column(db.String(50), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text)
    urgence = db.Column(db.String(20), default=URGENCE_NORMAL)
    
    # Destinataire
    destinataire_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Entité liée
    entite_type = db.Column(db.String(50))
    entite_id = db.Column(db.Integer)
    
    # Statut
    est_lue = db.Column(db.Boolean, default=False)
    est_envoyee_email = db.Column(db.Boolean, default=False)
    est_envoyee_push = db.Column(db.Boolean, default=False)
    
    # Métadonnées (NE PAS APPELER 'metadata' !)
    actions_possibles = db.Column(db.JSON, default=[])
    donnees_supplementaires = db.Column(db.JSON, default={})  # Renommé !
    expires_at = db.Column(db.DateTime)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)
    read_at = db.Column(db.DateTime)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)

    # Relations
    destinataire = db.relationship('User', back_populates='notifications_recues', foreign_keys=[destinataire_id])
    
    # Index
    __table_args__ = (
        db.Index('idx_notif_user_read', 'destinataire_id', 'est_lue'),
        db.Index('idx_notif_created', 'created_at'),
    )
    
    # Méthodes
    def to_dict(self, include_details=False):
        """Convertir en dictionnaire"""
        data = {
            'id': self.id,
            'type': self.type_notification,
            'titre': self.titre,
            'message': self.message,
            'urgence': self.urgence,
            'est_lue': self.est_lue,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'time_ago': self.get_time_ago(),
            'icon': self.get_icon(),
            'color': self.get_color(),
            'entite_type': self.entite_type,
            'entite_id': self.entite_id,
            'url': self.get_url(),
        }
        
        if include_details:
            data.update({
                'actions': self.actions_possibles or [],
                'donnees': self.donnees_supplementaires or {},  # Changé
                'read_at': self.read_at.isoformat() if self.read_at else None,
                'expires_at': self.expires_at.isoformat() if self.expires_at else None,
            })
        
        return data
    
    def get_icon(self):
        """Retourne l'icône selon le type"""
        icons = {
            self.TYPE_CONSTATATION: 'exclamation-circle',
            self.TYPE_RECOMMANDATION: 'lightbulb',
            self.TYPE_PLAN: 'tasks',
            self.TYPE_ECHEANCE: 'calendar-exclamation',
            self.TYPE_RETARD: 'clock',
            self.TYPE_VALIDATION: 'check-circle',
            self.TYPE_KRI_ALERTE: 'chart-line',
            self.TYPE_VEILLE: 'balance-scale',
            self.TYPE_AUDIT_DEMARRE: 'play-circle',
            self.TYPE_AUDIT_TERMINE: 'check-circle',
            self.TYPE_RISQUE_EVALUE: 'exclamation-triangle',
            self.TYPE_SYSTEME: 'cog',
            self.TYPE_INFO: 'info-circle',
            self.TYPE_SUCCESS: 'check-circle',
            self.TYPE_WARNING: 'exclamation-triangle',
            self.TYPE_ERROR: 'times-circle',
            'veille_a_valider': 'eye',
            'veille_a_approuver': 'stamp',
            'veille_en_vigueur': 'check-double',
            'veille_rejetee': 'times-circle',
            'veille_favori_en_vigueur': 'star', 
        }
        return icons.get(self.type_notification, 'bell')
    
    def get_color(self):
        """Retourne la couleur selon l'urgence"""
        colors = {
            self.URGENCE_URGENT: 'danger',
            self.URGENCE_IMPORTANT: 'warning',
            self.URGENCE_NORMAL: 'info',
            'veille_a_valider': 'warning',
            'veille_a_approuver': 'info',
            'veille_en_vigueur': 'success',
            'veille_rejetee': 'danger',
            'veille_favori_en_vigueur': 'warning',
        }
        return colors.get(self.urgence, 'secondary')
    
    def get_time_ago(self):
        """Retourne le temps écoulé formaté"""
        if not self.created_at:
            return "Récemment"
        
        now = datetime.utcnow()
        diff = now - self.created_at
        
        if diff.days > 365:
            years = diff.days // 365
            return f"{years} an{'s' if years > 1 else ''}"
        elif diff.days > 30:
            months = diff.days // 30
            return f"{months} mois"
        elif diff.days > 7:
            weeks = diff.days // 7
            return f"{weeks} semaine{'s' if weeks > 1 else ''}"
        elif diff.days > 0:
            return f"{diff.days} jour{'s' if diff.days > 1 else ''}"
        elif diff.seconds >= 3600:
            hours = diff.seconds // 3600
            return f"{hours} heure{'s' if hours > 1 else ''}"
        elif diff.seconds >= 60:
            minutes = diff.seconds // 60
            return f"{minutes} minute{'s' if minutes > 1 else ''}"
        else:
            return "À l'instant"
        
    # Dans models.py - Notification

    # entite_type → (endpoint, nom du paramètre) ; recette du 04/12/2026 : l'ancienne table d'adresses écrites à la main
    # en contenait une dizaine qui n'existaient pas (constatation, recommandation, questionnaire, ticket, C2N, PCA…)
    URLS_ENTITES = {
        'risque': ('detail_risque', 'id'), 'risque_evalue': ('detail_risque', 'id'),
        'cartographie': ('detail_cartographie', 'id'),
        'plan_action': ('detail_plan_action', 'plan_id'),
        'demande_reevaluation': ('detail_demande_reevaluation', 'demande_id'),
        'reevaluation_demandee': ('detail_demande_reevaluation', 'demande_id'),
        'reevaluation_validee': ('detail_demande_reevaluation', 'demande_id'),
        'reevalidation_annulee': ('detail_demande_reevaluation', 'demande_id'),
        'nouveau_risque_propose': ('detail_demande_reevaluation', 'demande_id'),
        'audit': ('detail_audit', 'id'), 'audit_satisfaction': ('satisfaction_audit.questionnaire', 'audit_id'),
        'recommandation': ('recommandations.fiche', 'reco_id'),
        'kri': ('detail_kri', 'kri_id'),
        'incident': ('detail_incident', 'id'), 'escalade_incident': ('detail_incident', 'id'),
        'veille': ('detail_veille', 'veille_id'), 'veille_reglementaire': ('detail_veille', 'veille_id'),
        'questionnaire': ('editer_questionnaire', 'id'),
        'processus': ('detail_processus', 'id'), 'logigramme': ('editer_logigramme', 'id'),
        'ticket': ('details_ticket', 'ticket_id'), 'support': ('details_ticket', 'ticket_id'),
        'dispositif': ('detail_dispositif', 'dispositif_id'),
        'plan_continuite': ('detail_plan_pca', 'plan_id'), 'pca': ('detail_plan_pca', 'plan_id'),
        'campagne': ('detail_campagne_controle', 'campagne_id'),
        'qualite': ('detail_plan_qualite', 'plan_id'),
    }
    URLS_SANS_ID = {'c2n': 'c2n_liste_planifications', 'controle_interne_n2': 'c2n_liste_planifications',
                    'tableau_bord': 'tableau_de_bord_strategique', 'user': 'profil_utilisateur',
                    'utilisateur': 'profil_utilisateur', 'mesure_kri': 'liste_kri'}

    def get_url(self):
        """Adresse de l'élément concerné : celle enregistrée avec la notification (donnees_supplementaires['url'],
        adresse interne seulement), sinon celle de l'entité ; « # » si aucune."""
        from flask import url_for
        extra = self.donnees_supplementaires if isinstance(self.donnees_supplementaires, dict) else {}
        url = extra.get('url') if extra else None
        if isinstance(url, str) and url.startswith('/') and not url.startswith('//'):
            return url
        if not self.entite_type:
            return '#'
        try:
            if self.entite_type == 'constatation' and self.entite_id:
                c = Constatation.query.get(self.entite_id)
                return url_for('detail_audit', id=c.audit_id) if c is not None and c.audit_id else '#'
            if self.entite_type in self.URLS_SANS_ID:
                return url_for(self.URLS_SANS_ID[self.entite_type])
            if self.entite_type in self.URLS_ENTITES and self.entite_id:
                endpoint, param = self.URLS_ENTITES[self.entite_type]
                kw = {param: self.entite_id}
                if endpoint == 'recommandations.fiche':
                    kw['source'] = 'audit'
                return url_for(endpoint, **kw)
        except Exception:  # noqa: BLE001  — route absente de cette installation
            return '#'
        return '#'


    
    def marquer_comme_lue(self):
        """Marquer la notification comme lue"""
        if not self.est_lue:
            self.est_lue = True
            self.read_at = datetime.utcnow()
            db.session.commit()
            return True
        return False
    
    def est_expiree(self):
        """Vérifier si la notification est expirée"""
        if self.expires_at:
            return datetime.utcnow() > self.expires_at
        return False
    
    @classmethod
    def get_types_display(cls):
        """Retourne les types avec leurs libellés"""
        return {
            cls.TYPE_CONSTATATION: "Nouvelle constatation",
            cls.TYPE_RECOMMANDATION: "Nouvelle recommandation",
            cls.TYPE_PLAN: "Nouveau plan d'action",
            cls.TYPE_ECHEANCE: "Échéance",
            cls.TYPE_RETARD: "Retard",
            cls.TYPE_VALIDATION: "Validation requise",
            cls.TYPE_KRI_ALERTE: "Alerte KRI",
            cls.TYPE_VEILLE: "Nouvelle veille réglementaire",
            cls.TYPE_AUDIT_DEMARRE: "Audit démarré",
            cls.TYPE_AUDIT_TERMINE: "Audit terminé",
            cls.TYPE_RISQUE_EVALUE: "Risque évalué",
            cls.TYPE_SYSTEME: "Système",
            cls.TYPE_INFO: "Information",
            cls.TYPE_SUCCESS: "Succès",
            cls.TYPE_WARNING: "Avertissement",
            cls.TYPE_ERROR: "Erreur",
        }

# -------------------- CLIENT / TENANT --------------------
class Client(db.Model):
    __tablename__ = 'clients'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(200), nullable=False)
    reference = db.Column(db.String(50), unique=True, nullable=False)
    signalement_public = db.Column(db.Boolean, default=False)      # lien public de signalement d'incidents activé
    signalement_jeton = db.Column(db.String(64), nullable=True)     # partie secrète de ce lien (régénérable)
    description = db.Column(db.Text)
    
    # Informations de contact
    contact_nom = db.Column(db.String(100))
    contact_email = db.Column(db.String(120))
    contact_telephone = db.Column(db.String(20))

    # Configuration
    domaine = db.Column(db.String(200), unique=True)
    sous_domaine = db.Column(db.String(200), unique=True)  # ← AJOUTÉ : sous-domaine pour multi-tenant
    logo = db.Column(db.String(500))
    theme_couleur = db.Column(db.String(50), default='#1A3C6B')
    langue = db.Column(db.String(10), default='fr')
    fuseau_horaire = db.Column(db.String(50), default='Europe/Paris')
    devise = db.Column(db.String(3), nullable=True)   # code ISO (EUR, XOF…) ; vide : devise de l'abonnement (egalyx/localisation.py)
    
    # Plan et limitations
    plan = db.Column(db.String(50), default='standard')  # standard, premium, enterprise
    max_utilisateurs = db.Column(db.Integer, default=10)
    max_risques = db.Column(db.Integer, default=1000)
    max_audits = db.Column(db.Integer, default=100)
    
    # Statut
    is_active = db.Column(db.Boolean, default=True)
    date_activation = db.Column(db.DateTime)
    date_expiration = db.Column(db.DateTime)
    
    # Sécurité
    api_key = db.Column(db.String(100), unique=True)
    secret_key = db.Column(db.String(100), unique=True)
    
    # Métriques
    nb_utilisateurs = db.Column(db.Integer, default=0)
    nb_risques = db.Column(db.Integer, default=0)
    nb_audits = db.Column(db.Integer, default=0)
    derniere_activite = db.Column(db.DateTime)

    # Formule d'abonnement
    formule_id = db.Column(db.Integer, db.ForeignKey('formules_abonnement.id'))
    # Modules activés pour ce client par le super admin ({code: bool}, voir egalyx/modules_client.py).
    # Vide = aucune restriction (formule + permissions).
    modules_actifs = db.Column(db.JSON)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ========== RELATIONS ==========
    # Relation avec User (propriétaire de la relation)
    users = db.relationship('User', back_populates='client', lazy='dynamic')
    utilisateurs = db.relationship('User', back_populates='client', lazy=True)
    
    # Relation avec FormuleAbonnement
    formule = db.relationship('FormuleAbonnement', back_populates='clients', foreign_keys=[formule_id])
    abonnements = db.relationship('AbonnementClient', back_populates='client', lazy=True)
    
    # Relation avec EnvironnementClient
    environnements = db.relationship('EnvironnementClient', back_populates='client', lazy=True)
    
    def __repr__(self):
        return f'<Client {self.nom} ({self.reference})>'
    
    def generer_identifiants_api(self):
        """Génère des clés API uniques"""
        import secrets
        self.api_key = secrets.token_urlsafe(32)
        self.secret_key = secrets.token_urlsafe(64)
        return self
    
    def verifier_limites(self):
        """Vérifie si le client dépasse ses limites"""
        return {
            'utilisateurs': self.nb_utilisateurs <= self.max_utilisateurs,
            'risques': self.nb_risques <= self.max_risques,
            'audits': self.nb_audits <= self.max_audits
        }
    
    def incrementer_metrique(self, metrique):
        """Incrémente une métrique"""
        if metrique == 'utilisateurs':
            self.nb_utilisateurs += 1
        elif metrique == 'risques':
            self.nb_risques += 1
        elif metrique == 'audits':
            self.nb_audits += 1
        self.derniere_activite = datetime.utcnow()
    
    def get_sous_domaine_complet(self):
        """Retourne le sous-domaine complet pour l'accès client"""
        if self.sous_domaine:
            return f"{self.sous_domaine}.egalyx.com"
        return None
    
    def to_dict(self):
        """Convertit le client en dictionnaire"""
        return {
            'id': self.id,
            'nom': self.nom,
            'reference': self.reference,
            'description': self.description,
            'contact_nom': self.contact_nom,
            'contact_email': self.contact_email,
            'contact_telephone': self.contact_telephone,
            'domaine': self.domaine,
            'sous_domaine': self.sous_domaine,
            'sous_domaine_complet': self.get_sous_domaine_complet(),
            'plan': self.plan,
            'max_utilisateurs': self.max_utilisateurs,
            'max_risques': self.max_risques,
            'max_audits': self.max_audits,
            'is_active': self.is_active,
            'nb_utilisateurs': self.nb_utilisateurs,
            'nb_risques': self.nb_risques,
            'nb_audits': self.nb_audits,
            'formule_id': self.formule_id,
            'formule_nom': self.formule.nom if self.formule else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

# -------------------- ENVIRONNEMENT CLIENT --------------------
class EnvironnementClient(db.Model):
    __tablename__ = 'environnements_client'
    
    id = db.Column(db.Integer, primary_key=True)
    date_maintenance = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    
    # Serveur/Sous-domaine
    sous_domaine = db.Column(db.String(100), unique=True)
    url_acces = db.Column(db.String(500))
    
    # Base de données
    db_host = db.Column(db.String(200))
    db_name = db.Column(db.String(100))
    db_user = db.Column(db.String(100))
    # Secret chiffré en base (même colonne « db_password ») ; lecture/écriture en clair via la propriété
    _db_password = db.Column('db_password', db.String(500))

    # Configuration serveur
    server_ip = db.Column(db.String(50))
    server_port = db.Column(db.Integer, default=22)
    server_ssh_user = db.Column(db.String(50))
    _server_ssh_key = db.Column('server_ssh_key', db.Text)
    
    # Statut
    statut = db.Column(db.String(20), default='actif')  # actif, suspendu, en_maintenance, supprime
    date_provision = db.Column(db.DateTime)
    date_suspension = db.Column(db.DateTime)
    
    # Ressources
    cpu_alloue = db.Column(db.String(50), default='1 core')
    ram_alloue = db.Column(db.String(50), default='1GB')
    stockage_alloue = db.Column(db.String(50), default='10GB')
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    client = db.relationship('Client', back_populates='environnements')

    # Secrets : chiffrés à l'écriture, déchiffrés à la lecture
    @property
    def db_password(self):
        return dechiffrer_secret(self._db_password)

    @db_password.setter
    def db_password(self, valeur):
        self._db_password = chiffrer_secret(valeur)

    @property
    def server_ssh_key(self):
        return dechiffrer_secret(self._server_ssh_key)

    @server_ssh_key.setter
    def server_ssh_key(self, valeur):
        self._server_ssh_key = chiffrer_secret(valeur)

    def __repr__(self):
        return f'<Environnement {self.nom} pour client {self.client_id}>'

    def get_db_connection_string(self):
        """Chaîne de connexion à la base (mot de passe déchiffré, à ne jamais afficher ni journaliser)."""
        from urllib.parse import quote_plus
        return f"postgresql://{self.db_user}:{quote_plus(self.db_password or '')}@{self.db_host}/{self.db_name}"

    def provisionner_serveur(self):
        """Déclenche le provisionnement du serveur (à brancher sur Ansible/Terraform)."""
        raise NotImplementedError("Provisionnement automatique non disponible")

# -------------------- JOURNAL ACTIVITÉ CLIENT --------------------
class JournalActiviteClient(db.Model):
    __tablename__ = 'journal_activite_client'
    
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    action = db.Column(db.String(100), nullable=False)
    details = db.Column(db.JSON)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    client = db.relationship('Client')
    utilisateur = db.relationship('User')
    
    def __repr__(self):
        return f'<JournalActiviteClient {self.action} pour client {self.client_id}>'

    
class ClientDataFilter:
    """Filtre automatiquement TOUTES les requêtes par client"""
    
    # Modèles qui doivent être filtrés par client_id
    CLIENT_MODELS = [
        User, Direction, Service, Cartographie, Risque, EvaluationRisque,
        KRI, MesureKRI, Processus, EtapeProcessus, SousEtapeProcessus, 
        LienProcessus, ZoneRisqueProcessus, ControleProcessus, 
        VeilleReglementaire, ActionConformite, Audit, Constatation, 
        Recommandation, PlanAction, EtapePlanAction, HistoriqueModification,
        Alerte, ZoneRisqueOrganigramme, PointDecision, LigneOrganisation,
        TitreOrganisation, ConfigurationAudit, TemplateConstatation,
        TemplateRecommandation, ProcessusActivite, ElementLogigramme,
        LienLogigramme, VeilleDocument, ParametreEvaluation,
        GuideEvaluation, JournalActivite, PermissionTemplate,
        SystemLog, Notification, ConfigurationChampRisque,
        ConfigurationListeDeroulante, ChampPersonnaliseRisque,
        FichierRisque, FichierKRI, AuditRisque, SousAction,
        JournalAudit, HistoriqueRecommandation, MatriceMaturite,
        Questionnaire, QuestionnaireCategorie, Question, OptionQuestion,
        ConditionQuestion, ReponseQuestionnaire, ReponseQuestion,
        ReponseOption, CampagneEvaluation, AnalyseIA, FichierMetadata,
        RecommandationGlobale
    ]
    
    @classmethod
    def apply_client_filter(cls, query, model_class):
        """Applique automatiquement le filtre client_id à une requête"""
        
        # 1. SUPER ADMIN : PAS DE FILTRE
        if current_user.is_authenticated and current_user.role == 'super_admin':
            return query
        
        # 2. USER NON CONNECTÉ : PAS DE FILTRE (arrivera à la page login)
        if not current_user.is_authenticated:
            return query
        
        # 3. USER CONNECTÉ AVEC CLIENT_ID
        client_id = current_user.client_id
        
        # 4. FILTRER PAR CLIENT_ID DIRECT
        if hasattr(model_class, 'client_id'):
            return query.filter(model_class.client_id == client_id)
        
        # 5. FILTRER PAR CREATED_BY (utilisateur du client)
        if hasattr(model_class, 'created_by'):
            # Récupérer tous les utilisateurs du même client
            user_ids = cls._get_client_user_ids(client_id)
            return query.filter(model_class.created_by.in_(user_ids))
        
        # 6. FILTRER PAR RELATIONS
        # Pour les modèles qui n'ont pas client_id mais sont liés à un modèle qui en a
        filter_map = cls._get_filter_mappings(model_class, client_id)
        if filter_map:
            return query.filter(*filter_map)
        
        # 7. PAR DÉFAUT : retourner la requête originale
        return query
    
    @staticmethod
    def _get_client_user_ids(client_id):
        """Récupère tous les IDs d'utilisateurs d'un client"""
        user_ids = User.query.filter_by(client_id=client_id).with_entities(User.id).all()
        return [uid[0] for uid in user_ids] if user_ids else [-1]  # [-1] pour éviter les résultats
    
    @classmethod
    def _get_filter_mappings(cls, model_class, client_id):
        """Mappage des relations pour filtrer indirectement"""
        mappings = {
            # Mappages spécifiques si nécessaire
        }
        
        return mappings.get(model_class)

# ====================
# MODÈLES FORMULES
# ====================

class ModeleLettreMission(db.Model):
    """En-tête et e-mail d'accompagnement d'une lettre de mission, propres à une organisation.

    Gérés par le super admin (egalyx/lettre_mission.py) ; l'auditeur choisit le modèle de chaque lettre.
    """
    __tablename__ = 'modeles_lettre_mission'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    nom = db.Column(db.String(120), nullable=False)
    est_defaut = db.Column(db.Boolean, default=False)
    actif = db.Column(db.Boolean, default=True)
    # en-tête
    logo_url = db.Column(db.String(500))                 # vide : logo de l'organisation
    logo_position = db.Column(db.String(10), default='gauche')   # gauche, centre, droite, aucun
    couleur = db.Column(db.String(20), default='#1A3C6B')
    titre_entete = db.Column(db.String(200))             # ex. « Direction de l'Audit Interne »
    lignes_entete = db.Column(db.Text)                   # une ligne par information (adresse, téléphone…)
    mention_haut = db.Column(db.String(200))             # ex. « CONFIDENTIEL »
    pied_page = db.Column(db.Text)
    pied_position = db.Column(db.String(10), default='centre')   # gauche, centre, droite : pied de page et numéro de page
    afficher_titre = db.Column(db.Boolean, default=True)  # titre de l'en-tête (ex. « SODEMI ») affiché ou non
    signature = db.Column(db.Text)                       # bloc de signature (nom, fonction)
    # e-mail d'accompagnement ; variables : {reference} {objet} {audit} {organisation} {date_debut} {date_fin} {emetteur} {destinataire}
    objet_email = db.Column(db.String(250))
    message_email = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    modifie_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)


class FormuleAbonnement(db.Model):
    """Formule d'abonnement standard/prémium"""
    __tablename__ = 'formules_abonnement'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.Text)
    prix_mensuel = db.Column(db.Float, default=0)
    prix_annuel = db.Column(db.Float, default=0)
    
    # Limites
    max_utilisateurs = db.Column(db.Integer, default=10)
    max_risques = db.Column(db.Integer, default=1000)
    max_audits = db.Column(db.Integer, default=100)
    max_processus = db.Column(db.Integer, default=50)
    max_logigrammes = db.Column(db.Integer, default=20)
    
    # Stockage
    stockage_upload = db.Column(db.Integer, default=1024)
    stockage_documents = db.Column(db.Integer, default=512)
    
    # Features activées
    features = db.Column(db.JSON, default={
        'risques': True,
        'kri': True,
        'audit': True,
        'veille_reglementaire': False,
        'logigrammes': False,
        'ia_analyse': False,
        'reports_avances': False,
        'multi_sites': False,
        'api_avancee': False,
        'sauvegardes_auto': False,
        'support_prioritaire': False,
        'custom_domain': False,
        'sso': False,
        'import_export': True,
        'workflow': False,
        'notifications': True
    })
    
    # Modules accessibles - UTILISEZ LES NOMS EXACTS DE LA BASE DE DONNÉES
    modules = db.Column(db.JSON, default={
        # ==================== MODULES STANDARD ====================
        'cartographie': True,           # Cartographie des risques
        'matrices_risque': True,        # Matrices de risque
        'suivi_kri': True,              # Indicateurs KRI
        'audit_interne': True,          # Audit interne
        'plans_action': True,           # Plans d'action
        'tickets_support': True,        # Tickets support
        
        # ==================== MODULES PREMIUM ====================
        'veille_reglementaire': False,   # Veille règlementaire
        'gestion_processus': False,      # Gestion des processus (Logigrammes)
        'qualite': False,                # Plans Qualité
        'campagnes_controle': False,     # Campagnes de contrôle
        'questionnaires_avances': False, # Questionnaires avancés
        'programme_audit': False,        # Programme d'audit
        'reporting_avance': False,       # Reporting avancé
        
        # ==================== MODULES ENTERPRISE ====================
        'analyse_ia': False,             # Analyse IA
        'tableaux_bord': False,          # Tableaux de bord personnalisables
        'pca': False,                    # Plan de continuité d'activité
        'incidents': False,              # Gestion des incidents
        'multi_sites': False,            # Multi-sites
        'api_avancee': False,            # API avancée
        'sso': False,                    # SSO
        'custom_domain': False           # Domaine personnalisé
    })
    
    # Rôles autorisés
    roles_autorises = db.Column(db.JSON, default=['utilisateur', 'auditeur', 'manager'])
    
    # Permissions par défaut pour cette formule
    permissions_template = db.Column(db.JSON, default={
        # ==================== PERMISSIONS DE BASE ====================
        'can_view_dashboard': True,
        'can_view_reports': True,
        'can_view_departments': True,
        'can_view_users_list': True,
        'can_view_notifications': True,
        'can_view_action_plans': True,
        'can_view_tickets': True,
        
        # ==================== GESTION RISQUES ====================
        'can_manage_risks': True,
        'can_validate_risks': True,
        'can_manage_kri': True,
        
        # ==================== GESTION AUDIT ====================
        'can_manage_audit': True,
        'can_confirm_evaluations': True,
        'can_manage_action_plans': True,
        
        # ==================== PERMISSIONS PREMIUM ====================
        'can_manage_regulatory': False,      # Veille
        'can_manage_logigram': False,        # Logigrammes
        'can_manage_quality': False,         # Plans Qualité
        'can_manage_campaigns': False,       # Campagnes de contrôle
        'can_manage_questionnaires': False,  # Questionnaires
        'can_manage_audit_program': False,   # Programme d'audit
        'can_export_data': False,            # Export (Premium)
        
        # ==================== PERMISSIONS ENTERPRISE ====================
        'can_manage_bcp': False,             # PCA
        'can_manage_incidents': False,       # Incidents
        'can_use_ia_analysis': False,        # IA
        'can_view_dashboard_advanced': False,# Dashboard avancé
        'can_manage_api': False,             # API
        'can_manage_sso': False,             # SSO
        'can_manage_custom_domain': False,   # Domaine personnalisé
        
        # ==================== GESTION UTILISATEURS ====================
        'can_edit_users': False,
        'can_create_users': False,
        'can_deactivate_users': False,
        'can_delete_users': False,
        'can_manage_users': False,
        'can_manage_permissions': False,
        'can_block_users': False,
        
        # ==================== ADMINISTRATION ====================
        'can_manage_settings': False,
        'can_manage_departments': False,
        'can_access_all_departments': False,
        'can_delete_data': False,
        'can_archive_data': False,
        
        # ==================== SYSTÈME ====================
        'can_manage_clients': False,
        'can_provision_servers': False
    })
    
    is_active = db.Column(db.Boolean, default=True)
    is_public = db.Column(db.Boolean, default=True)
    ordre_affichage = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    clients = db.relationship('Client', back_populates='formule')
    
    def __repr__(self):
        return f'<Formule {self.nom} ({self.code})>'
    
    def get_features_list(self):
        """Retourne la liste des features activées"""
        return [k for k, v in self.features.items() if v]
    
    def get_modules_list(self):
        """Retourne la liste des modules accessibles"""
        return [k for k, v in self.modules.items() if v]
    
    def get_module_status(self, module_code):
        """
        Retourne le statut d'un module avec gestion des alias
        Pour résoudre le problème de mapping
        """
        # Mapping des alias vers les noms réels de la base de données
        module_alias_map = {
            # Alias courants → Noms réels dans la base
            'veille': 'veille_reglementaire',
            'processus': 'gestion_processus', 
            'logigrammes': 'gestion_processus',
            'ia_analyse': 'analyse_ia',
            'tableaux_bord_personnalisables': 'tableaux_bord',
            
            # Autres alias
            'questionnaires': 'questionnaires',
            'organigramme': 'organigramme',
            'portail_fournisseurs': 'portail_fournisseurs',
            'reporting_avance': 'reporting_avance',
            'matrices_risque': 'matrices_risque',
            'plans_action': 'plans_action',
            'risques': 'cartographie',
            'cartographie': 'cartographie',
            'audit_interne': 'audit_interne',
            'suivi_kri': 'suivi_kri'
        }
        
        # Convertir l'alias en nom réel
        real_module = module_alias_map.get(module_code, module_code)
        
        # Vérifier si le module existe dans la base
        exists = real_module in self.modules
        is_active = self.modules.get(real_module, False) if exists else False
        
        return {
            'alias': module_code,
            'real_name': real_module,
            'is_active': is_active,
            'exists': exists,
            'value': self.modules.get(real_module) if exists else None
        }
    
    def can_access_module(self, module_code):
        """
        Vérifie si la formule permet d'accéder à un module
        Version corrigée avec gestion des alias
        """
        module_info = self.get_module_status(module_code)
        
        if not module_info['exists']:
            _journal(f"⚠️ Module '{module_code}' (réel: '{module_info['real_name']}') non trouvé dans {list(self.modules.keys())}")
            return False
        
        return module_info['is_active']
    
    def can_use_feature(self, feature_code):
        """Vérifie si la formule permet d'utiliser une feature"""
        return self.features.get(feature_code, False)
    
    def get_role_permissions(self, role):
        """Retourne les permissions pour un rôle spécifique dans cette formule"""
        if role not in self.roles_autorises:
            return {}
        
        # Copie des permissions de base
        base_permissions = self.permissions_template.copy()
        
        # Ajustements selon le rôle
        role_adjustments = {
            'admin': {
                'can_manage_users': True,
                'can_manage_settings': True,
                'can_manage_permissions': True,
                'can_edit_users': True,
                'can_view_users_list': True,
                'can_manage_departments': True,
                'can_delete_data': True,
                'can_archive_data': True
            },
            'manager': {
                'can_manage_risks': True,
                'can_manage_kri': True,
                'can_manage_audit': True,
                'can_view_reports': True,
                'can_export_data': True,
                'can_validate_risks': True
            },
            'auditeur': {
                'can_manage_audit': True,
                'can_view_reports': True,
                'can_view_departments': True
            },
            'utilisateur': {
                'can_view_dashboard': True,
                'can_view_reports': True,
                'can_view_departments': True,
                'can_view_users_list': True
            },
            'compliance': {
                'can_manage_regulatory': True,
                'can_view_reports': True,
                'can_export_data': True
            },
            'consultant': {
                'can_view_reports': True,
                'can_view_departments': True
            }
        }
        
        if role in role_adjustments:
            for perm, value in role_adjustments[role].items():
                if perm in base_permissions:
                    # Appliquer l'ajustement seulement si la permission existe
                    base_permissions[perm] = value
        
        # S'assurer que les permissions liées aux modules sont correctes
        self.synchronize_module_permissions()
        
        return base_permissions
    
    def synchronize_module_permissions(self):
        """
        Synchronise automatiquement les permissions avec les modules activés
        Doit être appelé avant de retourner les permissions
        """
        # Mapping module → permissions
        module_permission_map = {
            'veille_reglementaire': ['can_manage_regulatory'],
            'gestion_processus': ['can_manage_logigram'],
            'analyse_ia': ['can_use_ia_analysis'],
            'suivi_kri': ['can_manage_kri'],
            'audit_interne': ['can_manage_audit', 'can_confirm_evaluations'],
            'cartographie': ['can_manage_risks', 'can_validate_risks'],
            'reporting_avance': ['can_export_data', 'can_view_reports'],
            'tableaux_bord': ['can_view_dashboard']
        }
        
        for module_name, permissions in module_permission_map.items():
            is_module_active = self.modules.get(module_name, False)
            
            for permission in permissions:
                if permission in self.permissions_template:
                    # Si le module est activé, activer la permission
                    if is_module_active:
                        self.permissions_template[permission] = True
                        marquer_json_modifie(self, 'permissions_template')
                    # Si le module est désactivé, désactiver la permission
                    else:
                        self.permissions_template[permission] = False
                        marquer_json_modifie(self, 'permissions_template')
    
    def check_module_permission_sync(self):
        """Vérifie la synchronisation entre modules et permissions"""
        issues = []
        
        # Vérifier les modules problématiques
        problem_modules = {
            'veille_reglementaire': 'can_manage_regulatory',
            'gestion_processus': 'can_manage_logigram',
            'analyse_ia': 'can_use_ia_analysis',
            'tableaux_bord': 'can_view_dashboard'
        }
        
        for module_name, permission in problem_modules.items():
            module_active = self.modules.get(module_name, False)
            permission_active = self.permissions_template.get(permission, False)
            
            if module_active != permission_active:
                issues.append({
                    'module': module_name,
                    'permission': permission,
                    'module_active': module_active,
                    'permission_active': permission_active,
                    'status': 'INCOHERENT'
                })
        
        return issues
    
    def fix_module_permission_sync(self):
        """Corrige automatiquement la synchronisation modules/permissions"""
        issues = self.check_module_permission_sync()
        
        if issues:
            _journal(f"🔧 Correction des incohérences pour formule {self.nom}:")
            
            for issue in issues:
                module_active = self.modules.get(issue['module'], False)
                self.permissions_template[issue['permission']] = module_active
                marquer_json_modifie(self, 'permissions_template')
                _journal(f"  🔄 {issue['permission']} = {module_active} (module: {issue['module']})")
            
            return True
        
        return False

    
    def get_permissions_list(self):
        """
        Retourne la liste des permissions activées dans le template
        Format: ['permission1', 'permission2', ...]
        """
        if not self.permissions_template:
            return []
        
        # Retourner les clés des permissions qui sont True
        return [permission for permission, is_active in self.permissions_template.items() if is_active]
    
    # Alternative : Méthode qui retourne toutes les permissions avec leur statut
    def get_permissions_with_status(self):
        """
        Retourne toutes les permissions avec leur statut
        Format: {'permission1': True, 'permission2': False, ...}
        """
        return self.permissions_template.copy() if self.permissions_template else {}
    
    # Méthode pour vérifier si une permission spécifique est activée
    def has_permission(self, permission_name):
        """
        Vérifie si une permission spécifique est activée dans la formule
        """
        if not self.permissions_template:
            return False
        
        return self.permissions_template.get(permission_name, False)
    
    # Méthode pour activer/désactiver une permission
    def set_permission(self, permission_name, is_active):
        """
        Active ou désactive une permission spécifique
        """
        if not self.permissions_template:
            self.permissions_template = {}
        
        self.permissions_template[permission_name] = is_active
        marquer_json_modifie(self, 'permissions_template')
        self.updated_at = datetime.utcnow()
        return self
    
    def get_usage_stats(self, client_id=None):
        """Retourne les statistiques d'utilisation"""
        from models import User, Risque, Audit, Processus, ProcessusActivite
        
        if client_id:
            # Pour un client spécifique
            users_count = User.query.filter_by(client_id=client_id, is_active=True).count()
            risks_count = Risque.query.filter_by(client_id=client_id, is_archived=False).count()
            audits_count = Audit.query.filter_by(client_id=client_id, is_archived=False).count()
            processes_count = Processus.query.filter_by(client_id=client_id).count()
            logigrammes_count = ProcessusActivite.query.filter_by(client_id=client_id).count()
        else:
            # Pour tous les clients de cette formule
            users_count = sum(client.nb_utilisateurs or 0 for client in self.clients)
            risks_count = sum(client.nb_risques or 0 for client in self.clients)
            audits_count = sum(client.nb_audits or 0 for client in self.clients)
            processes_count = 0
            logigrammes_count = 0
        
        stats = {
            'utilisateurs': {
                'current': users_count,
                'limit': self.max_utilisateurs,
                'percent': min((users_count / max(self.max_utilisateurs, 1)) * 100, 100)
            },
            'risques': {
                'current': risks_count,
                'limit': self.max_risques,
                'percent': min((risks_count / max(self.max_risques, 1)) * 100, 100)
            },
            'audits': {
                'current': audits_count,
                'limit': self.max_audits,
                'percent': min((audits_count / max(self.max_audits, 1)) * 100, 100)
            },
            'processus': {
                'current': processes_count,
                'limit': self.max_processus,
                'percent': min((processes_count / max(self.max_processus, 1)) * 100, 100)
            },
            'logigrammes': {
                'current': logigrammes_count,
                'limit': self.max_logigrammes,
                'percent': min((logigrammes_count / max(self.max_logigrammes, 1)) * 100, 100)
            }
        }
        
        # Ajouter des classes de couleur
        for key, data in stats.items():
            if data['percent'] >= 90:
                data['color_class'] = 'danger'
            elif data['percent'] >= 70:
                data['color_class'] = 'warning'
            else:
                data['color_class'] = 'success'
        
        return stats
    
    def next_level_name(self):
        """Retourne le nom de la formule supérieure"""
        # Logique simple pour trouver la formule suivante
        if self.code == 'standard':
            return 'Premium'
        elif self.code == 'premium':
            return 'Enterprise'
        else:
            return None
    
    def get_problematic_modules_diagnostic(self):
        """Diagnostic des modules problématiques"""
        diagnostic = []
        
        # Modules à vérifier
        modules_to_check = [
            ('veille', 'veille_reglementaire', 'can_manage_regulatory'),
            ('processus', 'gestion_processus', 'can_manage_logigram'),
            ('ia_analyse', 'analyse_ia', 'can_use_ia_analysis'),
            ('tableaux_bord_personnalisables', 'tableaux_bord', 'can_view_dashboard')
        ]
        
        for alias, real_name, permission in modules_to_check:
            # Vérifier l'alias
            alias_exists = alias in self.modules
            alias_value = self.modules.get(alias, 'N/A') if alias_exists else None
            
            # Vérifier le nom réel
            real_exists = real_name in self.modules
            real_value = self.modules.get(real_name, 'N/A') if real_exists else None
            
            # Vérifier la permission
            permission_value = self.permissions_template.get(permission, False)
            
            # Déterminer le statut
            if not real_exists:
                status = '❌ MODULE MANQUANT'
            elif alias_exists and alias_value != real_value:
                status = '⚠️ ALIAS INCOHERENT'
            elif real_value != permission_value:
                status = '⚠️ PERMISSION DESYNCHRONISEE'
            else:
                status = '✅ OK'
            
            diagnostic.append({
                'alias': alias,
                'real_name': real_name,
                'permission': permission,
                'alias_exists': alias_exists,
                'alias_value': alias_value,
                'real_exists': real_exists,
                'real_value': real_value,
                'permission_value': permission_value,
                'status': status,
                'needs_fix': status != '✅ OK'
            })
        
        return diagnostic
    
    def fix_problematic_modules(self):
        """Corrige les modules problématiques"""
        fixes_applied = 0
        
        # Correction des noms
        name_corrections = {
            'veille': 'veille_reglementaire',
            'processus': 'gestion_processus',
            'ia_analyse': 'analyse_ia',
            'tableaux_bord_personnalisables': 'tableaux_bord'
        }
        
        for old_name, new_name in name_corrections.items():
            if old_name in self.modules:
                # Transférer la valeur
                self.modules[new_name] = self.modules[old_name]
                marquer_json_modifie(self, 'modules')
                # Supprimer l'ancien
                del self.modules[old_name]
                marquer_json_modifie(self, 'modules')
                fixes_applied += 1
                _journal(f"  🔄 Renommage: {old_name} → {new_name}")
        
        # Synchronisation des permissions
        permission_sync = {
            'veille_reglementaire': 'can_manage_regulatory',
            'gestion_processus': 'can_manage_logigram',
            'analyse_ia': 'can_use_ia_analysis',
            'tableaux_bord': 'can_view_dashboard'
        }
        
        for module_name, permission in permission_sync.items():
            if module_name in self.modules:
                module_active = self.modules[module_name]
                current_permission = self.permissions_template.get(permission, False)
                
                if module_active != current_permission:
                    self.permissions_template[permission] = module_active
                    marquer_json_modifie(self, 'permissions_template')
                    fixes_applied += 1
                    _journal(f"  🔄 Permission: {permission} = {module_active}")
        
        if fixes_applied > 0:
            self.updated_at = datetime.utcnow()
        
        return fixes_applied


class AbonnementClient(db.Model):
    """Historique et détails d'abonnement d'un client"""
    __tablename__ = 'abonnements_client'
    
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    formule_id = db.Column(db.Integer, db.ForeignKey('formules_abonnement.id'), nullable=False)
    
    # Période
    date_debut = db.Column(db.Date, nullable=False)
    date_fin = db.Column(db.Date)
    periode = db.Column(db.String(20), default='mensuel')
    
    # Statut
    statut = db.Column(db.String(20), default='actif')
    is_renouvellement_auto = db.Column(db.Boolean, default=True)
    
    # Paiement
    montant = db.Column(db.Float)
    devise = db.Column(db.String(3), default='EUR')
    methode_paiement = db.Column(db.String(50))
    reference_paiement = db.Column(db.String(100))
    date_prochain_paiement = db.Column(db.Date)
    
    # Customisation
    customisations = db.Column(db.JSON, default={})
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    client = db.relationship('Client', back_populates='abonnements')
    formule = db.relationship('FormuleAbonnement')
    
    def __repr__(self):
        return f'<Abonnement {self.client.nom} - {self.formule.nom}>'
    
    def is_active(self):
        """Vérifie si l'abonnement est actif"""
        today = _aujourdhui()
        return (self.statut == 'actif' and 
                self.date_debut <= today and 
                (self.date_fin is None or self.date_fin >= today))
    
    def jours_restants(self):
        """Retourne le nombre de jours restants"""
        if not self.date_fin:
            return float('inf')
        today = _aujourdhui()
        return (self.date_fin - today).days

# models.py - Classe FichierRapport complète
class FichierRapport(db.Model):
    """Fichiers attachés aux rapports d'audit"""
    __tablename__ = 'fichiers_rapport'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # CORRECTION DES CLÉS ÉTRANGÈRES :
    # Vérifiez le nom exact des tables dans votre base de données
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)  # 'user.id' si c'est le bon nom
    
    # Informations sur le fichier
    nom_fichier = db.Column(db.String(255), nullable=False)
    chemin = db.Column(db.String(500), nullable=False)
    type_fichier = db.Column(db.String(255))
    taille = db.Column(db.Integer)  # en octets
    description = db.Column(db.Text)
    extension = db.Column(db.String(10))
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # CORRECTIONS DES RELATIONS :
    # Relation avec Audit
    audit = db.relationship('Audit', 
                           backref=db.backref('fichiers_rapport', lazy='dynamic', cascade='all, delete-orphan'))
    
    # Relation avec User - version simple sans foreign_keys si le nom est correct
    uploader = db.relationship('User', backref='fichiers_uploads')
    
    # Relation avec Client
    client = db.relationship('Client', backref='fichiers_rapport')
    
    def __init__(self, **kwargs):
        super(FichierRapport, self).__init__(**kwargs)
        # Déterminer l'extension si elle n'est pas fournie
        if self.nom_fichier and not self.extension:
            self.extension = self.nom_fichier.split('.')[-1].lower() if '.' in self.nom_fichier else ''
        if self.nom_fichier and not self.type_fichier:
            self.determiner_type_fichier()
    
    def determiner_type_fichier(self):
        """Détermine le type de fichier basé sur l'extension"""
        if not self.nom_fichier:
            self.type_fichier = 'unknown'
            return
        
        ext = self.nom_fichier.split('.')[-1].lower() if '.' in self.nom_fichier else ''
        
        type_map = {
            'pdf': 'document',
            'doc': 'document',
            'docx': 'document',
            'xls': 'excel',
            'xlsx': 'excel',
            'ppt': 'powerpoint',
            'pptx': 'powerpoint',
            'jpg': 'image',
            'jpeg': 'image',
            'png': 'image',
            'gif': 'image',
            'txt': 'texte',
            'csv': 'donnees',
            'zip': 'archive',
            'rar': 'archive',
            '7z': 'archive',
            'xml': 'donnees',
            'json': 'donnees'
        }
        
        self.type_fichier = type_map.get(ext, 'autre')
    
    @property
    def taille_formatee(self):
        """Retourne la taille formatée (KB, MB, GB)"""
        if not self.taille:
            return "0 B"
        
        size = float(self.taille)
        units = ['B', 'KB', 'MB', 'GB', 'TB']
        unit_index = 0
        
        while size >= 1024 and unit_index < len(units) - 1:
            size /= 1024.0
            unit_index += 1
        
        return f"{size:.1f} {units[unit_index]}"
    
    def __repr__(self):
        return f'<FichierRapport {self.nom_fichier} pour audit {self.audit_id}>'
        
    @property
    def est_image(self):
        """Vérifie si le fichier est une image"""
        image_extensions = ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp']
        return self.extension.lower() in image_extensions
    
    @property
    def est_document(self):
        """Vérifie si le fichier est un document"""
        doc_extensions = ['pdf', 'doc', 'docx', 'odt', 'rtf']
        return self.extension.lower() in doc_extensions
    
    @property
    def est_tableur(self):
        """Vérifie si le fichier est un tableur"""
        spreadsheet_extensions = ['xls', 'xlsx', 'ods', 'csv']
        return self.extension.lower() in spreadsheet_extensions
    
    @property
    def est_presentation(self):
        """Vérifie si le fichier est une présentation"""
        presentation_extensions = ['ppt', 'pptx', 'odp']
        return self.extension.lower() in presentation_extensions
    
    @property
    def est_archive(self):
        """Vérifie si le fichier est une archive"""
        archive_extensions = ['zip', 'rar', '7z', 'tar', 'gz']
        return self.extension.lower() in archive_extensions
    
    @property
    def date_upload_formatee(self):
        """Retourne la date d'upload formatée"""
        if not self.created_at:
            return "Date inconnue"
        
        now = datetime.utcnow()
        delta = now - self.created_at
        
        if delta.days == 0:
            if delta.seconds < 60:
                return "À l'instant"
            elif delta.seconds < 3600:
                minutes = delta.seconds // 60
                return f"Il y a {minutes} minute{'s' if minutes > 1 else ''}"
            else:
                heures = delta.seconds // 3600
                return f"Il y a {heures} heure{'s' if heures > 1 else ''}"
        elif delta.days == 1:
            return "Hier"
        elif delta.days < 7:
            return f"Il y a {delta.days} jour{'s' if delta.days > 1 else ''}"
        else:
            return self.created_at.strftime('%d/%m/%Y')
    
    @property
    def url_download(self):
        """Retourne l'URL de téléchargement"""
        return f"/fichier-rapport-audit/{self.id}/telecharger"
    
    @property
    def url_delete(self):
        """Retourne l'URL de suppression"""
        return f"/fichier-rapport-audit/{self.id}/supprimer"
    
    @property
    def icon_class(self):
        """Retourne la classe CSS de l'icône FontAwesome"""
        icon_map = {
            'pdf': 'fa-file-pdf text-danger',
            'doc': 'fa-file-word text-primary',
            'docx': 'fa-file-word text-primary',
            'xls': 'fa-file-excel text-success',
            'xlsx': 'fa-file-excel text-success',
            'ppt': 'fa-file-powerpoint text-warning',
            'pptx': 'fa-file-powerpoint text-warning',
            'jpg': 'fa-file-image text-info',
            'jpeg': 'fa-file-image text-info',
            'png': 'fa-file-image text-info',
            'gif': 'fa-file-image text-info',
            'bmp': 'fa-file-image text-info',
            'webp': 'fa-file-image text-info',
            'txt': 'fa-file-alt text-secondary',
            'csv': 'fa-file-csv text-success',
            'zip': 'fa-file-archive text-dark',
            'rar': 'fa-file-archive text-dark',
            '7z': 'fa-file-archive text-dark',
            'tar': 'fa-file-archive text-dark',
            'gz': 'fa-file-archive text-dark',
            'xml': 'fa-file-code text-warning',
            'json': 'fa-file-code text-warning'
        }
        
        return icon_map.get(self.extension.lower(), 'fa-file text-secondary')
    
    @property
    def type_display(self):
        """Retourne le type de fichier en français"""
        type_map = {
            'pdf': 'Document PDF',
            'doc': 'Document Word',
            'docx': 'Document Word',
            'xls': 'Feuille de calcul Excel',
            'xlsx': 'Feuille de calcul Excel',
            'ppt': 'Présentation PowerPoint',
            'pptx': 'Présentation PowerPoint',
            'jpg': 'Image JPEG',
            'jpeg': 'Image JPEG',
            'png': 'Image PNG',
            'gif': 'Image GIF',
            'bmp': 'Image BMP',
            'webp': 'Image WebP',
            'txt': 'Fichier texte',
            'csv': 'Données CSV',
            'zip': 'Archive ZIP',
            'rar': 'Archive RAR',
            '7z': 'Archive 7-Zip',
            'tar': 'Archive TAR',
            'gz': 'Archive GZIP',
            'xml': 'Fichier XML',
            'json': 'Fichier JSON'
        }
        
        return type_map.get(self.extension.lower(), f'Fichier .{self.extension.upper()}')
    
    @property
    def badge_color(self):
        """Retourne la couleur du badge selon le type de fichier"""
        color_map = {
            'pdf': 'danger',
            'doc': 'primary',
            'docx': 'primary',
            'xls': 'success',
            'xlsx': 'success',
            'ppt': 'warning',
            'pptx': 'warning',
            'jpg': 'info',
            'jpeg': 'info',
            'png': 'info',
            'gif': 'info',
            'bmp': 'info',
            'webp': 'info',
            'txt': 'secondary',
            'csv': 'success',
            'zip': 'dark',
            'rar': 'dark',
            '7z': 'dark',
            'tar': 'dark',
            'gz': 'dark',
            'xml': 'warning',
            'json': 'warning'
        }
        
        return color_map.get(self.extension.lower(), 'secondary')
    
    def can_delete(self, user):
        """Vérifie si un utilisateur peut supprimer ce fichier"""
        if not user.is_authenticated:
            return False
        
        # Super admin peut tout supprimer
        if user.role == 'super_admin':
            return True
        
        # Admin client peut supprimer
        if user.role == 'admin':
            return True
        
        # L'uploader peut supprimer son propre fichier
        if self.uploaded_by == user.id:
            return True
        
        # Le créateur de l'audit peut supprimer
        if self.audit and self.audit.created_by == user.id:
            return True
        
        # Le responsable de l'audit peut supprimer
        if self.audit and self.audit.responsable_id == user.id:
            return True
        
        # Membre de l'équipe d'audit peut supprimer
        if self.audit and self.audit.equipe_audit_ids:
            equipe_ids = [int(id_str.strip()) for id_str in self.audit.equipe_audit_ids.split(',') if id_str.strip()]
            if user.id in equipe_ids:
                return True
        
        return False
    
    def can_download(self, user):
        """Vérifie si un utilisateur peut télécharger ce fichier"""
        if not user.is_authenticated:
            return False
        
        # Vérifier l'accès au client
        if user.client_id != self.client_id and user.role != 'super_admin':
            return False
        
        # Si l'utilisateur a accès à l'audit, il peut télécharger les fichiers
        audit = self.audit
        if not audit:
            return False
        
        # Permissions basées sur l'audit
        if user.role == 'super_admin':
            return True
        
        if user.id == audit.created_by or user.id == audit.responsable_id:
            return True
        
        if audit.equipe_audit_ids:
            equipe_ids = [int(id_str.strip()) for id_str in audit.equipe_audit_ids.split(',') if id_str.strip()]
            if user.id in equipe_ids:
                return True
        
        # Observateurs peuvent télécharger
        if audit.observateurs_ids:
            observateur_ids = [int(id_str.strip()) for id_str in audit.observateurs_ids.split(',') if id_str.strip()]
            if user.id in observateur_ids:
                return True
        
        return False
    
    @classmethod
    def get_by_audit(cls, audit_id, user=None):
        """Récupère tous les fichiers d'un audit avec filtrage client"""
        query = cls.query.filter_by(audit_id=audit_id)
        
        # Filtrer par client si l'utilisateur n'est pas super admin
        if user and user.role != 'super_admin':
            if hasattr(cls, 'client_id'):
                query = query.filter(cls.client_id == user.client_id)
        
        return query.order_by(cls.created_at.desc()).all()
    
    @classmethod
    def get_recent_files(cls, limit=10, user=None):
        """Récupère les fichiers récents"""
        query = cls.query
        
        # Filtrer par client si l'utilisateur n'est pas super admin
        if user and user.role != 'super_admin':
            if hasattr(cls, 'client_id'):
                query = query.filter(cls.client_id == user.client_id)
        
        return query.order_by(cls.created_at.desc()).limit(limit).all()
    
    @classmethod
    def get_total_size_by_audit(cls, audit_id):
        """Calcule la taille totale des fichiers d'un audit"""
        total = db.session.query(db.func.sum(cls.taille)).filter_by(audit_id=audit_id).scalar()
        return total or 0
    
    @classmethod
    def get_stats_by_type(cls, user=None):
        """Retourne des statistiques par type de fichier"""
        query = cls.query
        
        # Filtrer par client si l'utilisateur n'est pas super admin
        if user and user.role != 'super_admin':
            if hasattr(cls, 'client_id'):
                query = query.filter(cls.client_id == user.client_id)
        
        stats = query.with_entities(
            cls.type_fichier,
            db.func.count(cls.id).label('count'),
            db.func.sum(cls.taille).label('total_size')
        ).group_by(cls.type_fichier).all()
        
        return [
            {
                'type': stat.type_fichier or 'inconnu',
                'count': stat.count,
                'total_size': stat.total_size or 0,
                'total_size_formatted': cls.format_size(stat.total_size or 0)
            }
            for stat in stats
        ]
    
    @staticmethod
    def format_size(size_bytes):
        """Formatte une taille en octets"""
        if not size_bytes:
            return "0 B"
        
        size = float(size_bytes)
        units = ['B', 'KB', 'MB', 'GB', 'TB']
        unit_index = 0
        
        while size >= 1024 and unit_index < len(units) - 1:
            size /= 1024.0
            unit_index += 1
        
        return f"{size:.1f} {units[unit_index]}"
    
    def to_dict(self):
        """Convertit l'objet en dictionnaire pour API"""
        return {
            'id': self.id,
            'audit_id': self.audit_id,
            'audit_reference': self.audit.reference if self.audit else None,
            'nom_fichier': self.nom_fichier,
            'chemin': self.chemin,
            'type_fichier': self.type_fichier,
            'extension': self.extension,
            'taille': self.taille,
            'taille_formatee': self.taille_formatee,
            'description': self.description,
            'uploaded_by': self.uploaded_by,
            'uploader_username': self.uploader.username if self.uploader else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'date_upload_formatee': self.date_upload_formatee,
            'icon_class': self.icon_class,
            'type_display': self.type_display,
            'badge_color': self.badge_color,
            'url_download': self.url_download,
            'url_delete': self.url_delete,
            'est_image': self.est_image,
            'est_document': self.est_document,
            'est_tableur': self.est_tableur,
            'est_presentation': self.est_presentation,
            'est_archive': self.est_archive
        }
    
    @classmethod
    def create_from_upload(cls, audit_id, file, description=None, uploaded_by=None):
        """Crée un nouveau fichier à partir d'un upload"""
        from werkzeug.utils import secure_filename
        import os
        
        if not file or not hasattr(file, 'filename'):
            raise ValueError("Fichier invalide")
        
        # Sécuriser le nom du fichier
        nom_fichier = secure_filename(file.filename)
        
        # Déterminer le chemin de stockage
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
        nom_unique = f"{timestamp}_{nom_fichier}"
        
        # Créer le dossier si nécessaire
        upload_dir = os.path.join('static', 'uploads', 'rapports_audit', str(audit_id))
        os.makedirs(upload_dir, exist_ok=True)
        
        chemin_complet = os.path.join(upload_dir, nom_unique)
        
        # Sauvegarder le fichier
        file.save(chemin_complet)
        
        # Créer l'objet FichierRapport
        fichier = cls(
            audit_id=audit_id,
            nom_fichier=nom_fichier,
            chemin=chemin_complet.replace('\\', '/'),  # Normaliser pour Windows/Linux
            taille=os.path.getsize(chemin_complet),
            description=description,
            uploaded_by=uploaded_by
        )
        
        # Déterminer le client_id depuis l'audit
        from models import Audit
        audit = Audit.query.get(audit_id)
        if audit and hasattr(audit, 'client_id'):
            fichier.client_id = audit.client_id
        
        return fichier
    
    def delete_file(self):
        """Supprime le fichier physique et l'entrée en base"""
        import os
        
        # Supprimer le fichier physique
        if os.path.exists(self.chemin):
            try:
                os.remove(self.chemin)
            except Exception as e:
                _journal(f"Erreur suppression fichier physique {self.chemin}: {e}")
        
        # Supprimer l'entrée en base
        db.session.delete(self)
        db.session.commit()
        
        return True
    
    def get_preview_url(self):
        """Retourne l'URL de prévisualisation si applicable (pour images)"""
        if self.est_image:
            # Pour les images, on peut retourner le chemin direct
            return self.chemin.replace('static/', '/static/')
        elif self.est_document and self.extension == 'pdf':
            # Pour les PDF, on pourrait utiliser un visualiseur PDF
            return f"/pdf-viewer?file={self.id}"
        return None




# models.py - Classe DispositifMaitrise (VERSION CORRIGÉE)

# models.py - Classe DispositifMaitrise (COMPLÈTE AVEC CORRECTIONS)

# models.py - Classe DispositifMaitrise (CORRIGÉE)
class DispositifMaitrise(db.Model):
    __tablename__ = 'dispositifs_maitrise'
    
    id = db.Column(db.Integer, primary_key=True)
    plan_action_id = db.Column(db.Integer, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=False)
    reference = db.Column(db.String(50), nullable=False)
    nom = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text)
    type_dispositif = db.Column(db.String(100))
    nature = db.Column(db.String(100))
    frequence = db.Column(db.String(100))
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'))
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'))
    commentaire_evaluation = db.Column(db.Text)
    reduction_risque_pourcentage = db.Column(db.Float, default=0.0)
    
    # Évaluation du dispositif
    efficacite_attendue = db.Column(db.Integer)
    efficacite_reelle = db.Column(db.Integer)
    couverture = db.Column(db.Integer)
    date_mise_en_place = db.Column(db.Date)
    date_derniere_verification = db.Column(db.Date)
    prochaine_verification = db.Column(db.Date)
    
    # Statut
    statut = db.Column(db.String(50), default='actif')
    justification_statut = db.Column(db.Text)
    
    # Liens avec audit
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'))
    
    # Traçabilité
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    
    # ============================================
    # CONTRAINTE UNIQUE COMPOSITE
    # ============================================
    __table_args__ = (
        db.UniqueConstraint('reference', 'client_id', name='uix_dispositif_reference_client'),
    )
    
    # ============================================
    # RELATIONS - AVEC back_populates UNIQUES
    # ============================================
    
    risque = db.relationship('Risque', back_populates='dispositifs_maitrise')
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    direction = db.relationship('Direction')
    service = db.relationship('Service')
    audit = db.relationship('Audit')
    
    # 🔥 RELATION plusieurs-à-plusieurs avec PlanAction
    plans_action = db.relationship('PlanAction',
                                   secondary='plan_dispositifs',
                                   back_populates='dispositifs',
                                   lazy='dynamic')
    
    createur = db.relationship('User', foreign_keys=[created_by])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    client = db.relationship('Client')
    
    # 🔥 RELATION AVEC CONSTATATIONS - back_populates UNIQUE
    conteneur_constats_dispositif = db.relationship(
        'Constatation', 
        foreign_keys='Constatation.dispositif_id',
        back_populates='dispositif',
        lazy=True
    )
    
    documents = db.relationship('DocumentDispositif', back_populates='dispositif', cascade='all, delete-orphan')
    verifications = db.relationship('VerificationDispositif', back_populates='dispositif', cascade='all, delete-orphan')
    
    # ============================================
    # MÉTHODE STATIQUE DE GÉNÉRATION
    # ============================================
    
    @staticmethod
    def generer_reference(client_id):
        """Génère une référence unique PAR CLIENT"""
        from datetime import datetime
        annee = datetime.now().year
        prefixe = f"DISP-{annee}-"
        
        count = DispositifMaitrise.query.filter(
            DispositifMaitrise.reference.like(f'{prefixe}%'),
            DispositifMaitrise.client_id == client_id
        ).count()
        
        return f"{prefixe}{(count + 1):04d}"
    
    # ============================================
    # INITIALISATION
    # ============================================
    
    def __init__(self, **kwargs):
        """Initialise avec génération automatique de la référence"""
        if 'reference' not in kwargs and 'client_id' in kwargs and kwargs['client_id']:
            kwargs['reference'] = self.generer_reference(kwargs['client_id'])
        
        super().__init__(**kwargs)
    
    # ============================================
    # MÉTHODES DE CALCUL DE RÉDUCTION
    # ============================================
    
    def get_reduction_risque_conforme(self):
        """
        Calcul conforme ISO 31000 avec logique réaliste
        Un dispositif parfait (5/5 + 5/5) devrait approcher la réduction max du type
        """
        if not self.efficacite_reelle or not self.couverture:
            return 0.0
        
        # 1. RÉDUCTION MAX PAR TYPE (normes sectorielles)
        reduction_max_par_type = {
            'Préventif': 75,
            'Détectif': 60,
            'Correctif': 45,
            'Dirigeant': 30
        }
        
        # 2. SCORE DE BASE SUR 100 (efficacité 60%, couverture 40%)
        efficacite_norm = self.efficacite_reelle / 5
        couverture_norm = self.couverture / 5
        score_base = (efficacite_norm * 60) + (couverture_norm * 40)
        
        # 3. APPLIQUER LE SCORE À LA RÉDUCTION MAX
        type_dispositif = self.type_dispositif or 'Correctif'
        reduction_max = reduction_max_par_type.get(type_dispositif, 45)
        reduction_calcul = (score_base / 100) * reduction_max
        
        # 4. FACTEURS MODÉRATEURS
        facteurs = {
            'nature': {
                'Automatique': 1.0,
                'Technique': 0.95,
                'Procédurale': 0.85,
                'Organisationnelle': 0.80,
                'Humaine': 0.75,
                None: 0.85
            },
            'frequence': {
                'Permanente': 1.0,
                'Continue': 0.95,
                'Temps réel': 0.95,
                'Quotidienne': 0.90,
                'Hebdomadaire': 0.85,
                'Mensuelle': 0.75,
                'Trimestrielle': 0.65,
                'Annuelle': 0.55,
                'Exceptionnelle': 0.45,
                None: 0.75
            }
        }
        
        facteur_nature = facteurs['nature'].get(self.nature or 'Procédurale', 0.85)
        facteur_frequence = facteurs['frequence'].get(self.frequence or 'Mensuelle', 0.75)
        
        # 5. RÉDUCTION FINALE
        reduction_finale = reduction_calcul * facteur_nature * facteur_frequence
        
        # Garantir un minimum pour un dispositif parfait
        if self.efficacite_reelle == 5 and self.couverture == 5:
            reduction_finale = max(reduction_finale, reduction_max * 0.8)
        
        return round(min(reduction_finale, reduction_max), 1)
    
    def get_reduction_risque_detaille(self):
        """Retourne le calcul détaillé avec explications"""
        details = {}
        
        # 1. RÉDUCTION MAX PAR TYPE
        reduction_max_par_type = {
            'Préventif': 75,
            'Détectif': 60,
            'Correctif': 45,
            'Dirigeant': 30
        }
        
        type_dispositif = self.type_dispositif or 'Correctif'
        details['reduction_max_type'] = reduction_max_par_type.get(type_dispositif, 45)
        details['type'] = type_dispositif
        
        # 2. SCORES DE BASE
        details['efficacite'] = self.efficacite_reelle or 0
        details['couverture'] = self.couverture or 0
        details['efficacite_norm'] = (self.efficacite_reelle or 0) / 5
        details['couverture_norm'] = (self.couverture or 0) / 5
        
        # 3. SCORE PONDÉRÉ
        details['score_pondere'] = (details['efficacite_norm'] * 60) + (details['couverture_norm'] * 40)
        details['reduction_calcul'] = (details['score_pondere'] / 100) * details['reduction_max_type']
        
        # 4. FACTEURS MODÉRATEURS
        facteurs_nature = {
            'Automatique': 1.0, 'Technique': 0.98, 'Logiciel': 0.98,
            'Matériel': 0.97, 'Procédurale': 0.95, 'Organisationnelle': 0.92,
            'Humaine': 0.88, 'Manuel': 0.88, 'Mixte': 0.95
        }
        
        facteurs_frequence = {
            'Permanente': 1.0, 'Continue': 0.98, 'Temps réel': 0.98,
            'Quotidienne': 0.95, 'Hebdomadaire': 0.92, 'Mensuelle': 0.88,
            'Trimestrielle': 0.82, 'Semestrielle': 0.76, 'Annuelle': 0.70,
            'Exceptionnelle': 0.60
        }
        
        # Mapping des valeurs
        nature_map = {
            'manuel': 'Manuel', 'automatique': 'Automatique', 'technique': 'Technique',
            'procédurale': 'Procédurale', 'organisationnelle': 'Organisationnelle',
            'humaine': 'Humaine', 'mixte': 'Mixte'
        }
        
        frequence_map = {
            'permanent': 'Permanente', 'continu': 'Continue', 'temps réel': 'Temps réel',
            'quotidien': 'Quotidienne', 'hebdomadaire': 'Hebdomadaire', 'mensuel': 'Mensuelle',
            'trimestriel': 'Trimestrielle', 'semestriel': 'Semestrielle', 'annuel': 'Annuelle'
        }
        
        nature_normalisee = nature_map.get(str(self.nature).lower() if self.nature else '', 'Procédurale')
        frequence_normalisee = frequence_map.get(str(self.frequence).lower() if self.frequence else '', 'Mensuelle')
        
        details['nature'] = nature_normalisee
        details['frequence'] = frequence_normalisee
        details['facteur_nature'] = facteurs_nature.get(nature_normalisee, 0.92)
        details['facteur_frequence'] = facteurs_frequence.get(frequence_normalisee, 0.85)
        
        # 5. CALCUL FINAL
        facteur_global = (details['facteur_nature'] * details['facteur_frequence']) ** 0.5
        details['facteur_global'] = round(facteur_global, 3)
        details['reduction_finale'] = details['reduction_calcul'] * facteur_global
        
        # 6. BONUS POUR DISPOSITIF PARFAIT
        if details['efficacite'] == 5 and details['couverture'] == 5:
            seuil_min = details['reduction_max_type'] * 0.85
            if details['reduction_finale'] < seuil_min:
                details['reduction_finale'] = seuil_min
                details['bonus_applique'] = True
            details['garantie_minimum'] = True
        elif details['efficacite'] >= 4 and details['couverture'] >= 4:
            if details['reduction_finale'] < details['reduction_max_type'] * 0.7:
                details['reduction_finale'] = details['reduction_max_type'] * 0.7
                details['bonus_applique'] = True
            details['garantie_minimum'] = False
        else:
            details['garantie_minimum'] = False
            details['bonus_applique'] = False
        
        # 7. LIMITES
        details['reduction_finale'] = min(details['reduction_finale'], details['reduction_max_type'])
        details['reduction_finale'] = max(details['reduction_finale'], 0)
        details['reduction_finale'] = round(details['reduction_finale'], 1)
        
        # 8. NIVEAU D'IMPACT
        if details['reduction_finale'] >= details['reduction_max_type'] * 0.8:
            details['niveau_impact'] = 'TRÈS ÉLEVÉ'
            details['classe_impact'] = 'success'
            details['icone_impact'] = 'fa-check-circle'
        elif details['reduction_finale'] >= details['reduction_max_type'] * 0.6:
            details['niveau_impact'] = 'ÉLEVÉ'
            details['classe_impact'] = 'success'
            details['icone_impact'] = 'fa-check-circle'
        elif details['reduction_finale'] >= details['reduction_max_type'] * 0.4:
            details['niveau_impact'] = 'MODÉRÉ'
            details['classe_impact'] = 'warning'
            details['icone_impact'] = 'fa-exclamation-triangle'
        elif details['reduction_finale'] >= details['reduction_max_type'] * 0.2:
            details['niveau_impact'] = 'FAIBLE'
            details['classe_impact'] = 'danger'
            details['icone_impact'] = 'fa-times-circle'
        else:
            details['niveau_impact'] = 'TRÈS FAIBLE'
            details['classe_impact'] = 'danger'
            details['icone_impact'] = 'fa-times-circle'
        
        return details
    
    # ============================================
    # MÉTHODES DE GESTION DES PLANS D'ACTION
    # ============================================
    
    def get_plans_action(self):
        """Retourne tous les plans d'action liés à ce dispositif"""
        if hasattr(self, 'plans_action'):
            return self.plans_action.all()
        return []
    
    def get_plans_action_en_cours(self):
        """Retourne les plans d'action en cours"""
        return [p for p in self.get_plans_action() if p.statut == 'en_cours']
    
    def get_nb_plans_action(self):
        """Retourne le nombre total de plans d'action"""
        return len(self.get_plans_action())
    
    def get_nb_plans_action_en_cours(self):
        """Retourne le nombre de plans d'action en cours"""
        return len(self.get_plans_action_en_cours())
    
    # ============================================
    # MÉTHODES DE GESTION DES CONSTATS
    # ============================================
    
    def get_nb_constats_ouverts(self):
        """Retourne le nombre de constats ouverts liés à ce dispositif"""
        return len([c for c in self.conteneur_constats_dispositif if c.statut != 'clos'])
    
    def get_constats_ouverts(self):
        """Retourne la liste des constats ouverts"""
        return [c for c in self.conteneur_constats_dispositif if c.statut != 'clos']
    
    def get_nb_constats_total(self):
        """Retourne le nombre total de constats"""
        return len(self.conteneur_constats_dispositif)
    
    # ============================================
    # MÉTHODES D'ÉVALUATION
    # ============================================
    
    def get_niveau_efficacite(self):
        """Retourne le niveau d'efficacité basé sur l'écart entre attendu et réel"""
        if self.efficacite_attendue and self.efficacite_reelle:
            ecart = self.efficacite_attendue - self.efficacite_reelle
            if ecart <= 0:
                return 'Satisfaisant'
            elif ecart == 1:
                return 'À améliorer'
            else:
                return 'Insuffisant'
        return 'Non évalué'
    
    def get_efficacite_status(self):
        """Retourne le statut d'efficacité avec label et classe CSS"""
        if not self.efficacite_reelle:
            return {'label': 'Non évalué', 'class': 'secondary'}
        
        if self.efficacite_reelle >= 4:
            return {'label': 'Efficace', 'class': 'success'}
        elif self.efficacite_reelle >= 3:
            return {'label': 'Partiellement efficace', 'class': 'warning'}
        else:
            return {'label': 'Insuffisant', 'class': 'danger'}
    
    def get_impact_coso(self):
        """Retourne l'analyse d'impact selon les normes COSO"""
        if not self.efficacite_reelle:
            return {
                'niveau': 'Non évalué',
                'classe': 'secondary',
                'icone': 'fa-question-circle',
                'description': 'Évaluez le dispositif pour déterminer son impact',
                'action': 'Évaluation requise'
            }
        
        efficacite_pct = (self.efficacite_reelle / 5) * 100
        
        if efficacite_pct >= 90:
            return {
                'niveau': '🔒 CONTRÔLE ROBUSTE',
                'classe': 'success',
                'icone': 'fa-check-circle',
                'description': 'Automatisé ou formalisé, traçabilité complète',
                'action': 'Maintenir - Surveillance normale',
                'score': efficacite_pct,
                'etoiles': 5
            }
        elif efficacite_pct >= 70:
            return {
                'niveau': '✅ CONTRÔLE FORT',
                'classe': 'info',
                'icone': 'fa-check-circle',
                'description': 'Fiable mais avec quelques faiblesses mineures',
                'action': 'Optimiser - Améliorations mineures possibles',
                'score': efficacite_pct,
                'etoiles': 4
            }
        elif efficacite_pct >= 50:
            return {
                'niveau': '⚠️ CONTRÔLE MODÉRÉ',
                'classe': 'warning',
                'icone': 'fa-exclamation-triangle',
                'description': 'Des déficiences mais compensées',
                'action': 'Surveiller - Plan d\'action à prévoir',
                'score': efficacite_pct,
                'etoiles': 3
            }
        elif efficacite_pct >= 30:
            return {
                'niveau': '🔴 CONTRÔLE FAIBLE',
                'classe': 'danger',
                'icone': 'fa-times-circle',
                'description': 'Déficiences significatives',
                'action': 'CORRIGER - Plan d\'action urgent',
                'score': efficacite_pct,
                'etoiles': 2
            }
        else:
            return {
                'niveau': '⛔ CONTRÔLE INEXISTANT',
                'classe': 'dark',
                'icone': 'fa-times-circle',
                'description': 'Contrôle inexistant ou totalement inefficace',
                'action': 'CRÉER - Action immédiate',
                'score': efficacite_pct,
                'etoiles': 1
            }
    
    def get_matrice_criticite(self):
        """Analyse la criticité du dispositif selon plusieurs dimensions"""
        details = self.get_reduction_risque_detaille()
        
        score_efficacite = (self.efficacite_reelle or 0) * 20
        score_couverture = (self.couverture or 0) * 20
        score_urgence = 100 - ((score_efficacite + score_couverture) / 2)
        
        if self.risque:
            risque_initial = getattr(self.risque, 'niveau', 3)
        else:
            risque_initial = 3
        
        reduction = details['reduction_finale'] / 100
        risque_residuel = max(1, round(risque_initial * (1 - reduction)))
        
        facteurs_aggravants = []
        if self.date_derniere_verification:
            jours_depuis = (_aujourdhui() - self.date_derniere_verification).days
            if jours_depuis > 365:
                facteurs_aggravants.append("Non vérifié depuis plus d'un an")
        if self.statut != 'actif':
            facteurs_aggravants.append(f"Statut: {self.statut}")
        if not self.responsable:
            facteurs_aggravants.append("Aucun responsable assigné")
        
        return {
            'urgence': min(100, max(0, score_urgence)),
            'criticite': 'CRITIQUE' if score_urgence > 70 else 'ÉLEVÉE' if score_urgence > 50 else 'MODÉRÉE' if score_urgence > 30 else 'FAIBLE',
            'risque_initial': risque_initial,
            'risque_residuel': risque_residuel,
            'reduction_reelle': details['reduction_finale'],
            'facteurs_aggravants': facteurs_aggravants,
            'recommandation': self.get_recommandation_automatique()
        }
    
    def get_recommandation_automatique(self):
        """Génère une recommandation automatique basée sur l'analyse"""
        if not self.efficacite_reelle:
            return "🔴 ÉVALUATION REQUISE - Évaluez ce dispositif d'urgence"
        
        if self.efficacite_reelle < self.efficacite_attendue:
            if self.efficacite_attendue - self.efficacite_reelle >= 2:
                return "🔴 ACTION IMMÉDIATE - Écart critique, plan d'action urgent"
            else:
                return "🟠 AMÉLIORATION NÉCESSAIRE - Plan d'action à programmer"
        
        if self.prochaine_verification:
            jours_restants = (self.prochaine_verification - _aujourdhui()).days
            if jours_restants < 0:
                return f"🔴 VÉRIFICATION EN RETARD de {abs(jours_restants)} jours"
            elif jours_restants < 30:
                return f"🟠 VÉRIFICATION PROCHAINE dans {jours_restants} jours"
        
        return "🟢 CONFORME - Surveillance normale"
    
    # ============================================
    # MÉTHODES DE STATUT
    # ============================================
    
    def get_statut_label(self):
        """Retourne le libellé du statut"""
        labels = {
            'actif': '✅ Actif',
            'inactif': '⛔ Inactif',
            'en_cours': '🔄 En cours',
            'obsolete': '📦 Obsolète'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        """Retourne la classe CSS pour le statut"""
        css = {
            'actif': 'success',
            'inactif': 'secondary',
            'en_cours': 'warning',
            'obsolete': 'dark'
        }
        return css.get(self.statut, 'secondary')
    
    # ============================================
    # STRESS TEST
    # ============================================
    
    def stress_test(self, scenario='severe'):
        """Simule l'efficacité du dispositif dans des conditions extrêmes"""
        if not self.efficacite_reelle:
            return {'error': 'Dispositif non évalué'}
        
        details = self.get_reduction_risque_detaille()
        
        scenarios = {
            'modere': {
                'nom': '🌧️ Modéré',
                'facteur_efficacite': 0.8,
                'facteur_couverture': 0.85,
                'couleur': 'warning',
                'description': 'Perturbation modérée (panne partielle, absence temporaire)'
            },
            'severe': {
                'nom': '⚡ Sévère',
                'facteur_efficacite': 0.5,
                'facteur_couverture': 0.6,
                'couleur': 'danger',
                'description': 'Perturbation sévère (panne majeure, absence prolongée)'
            },
            'extreme': {
                'nom': '🔥 Extrême',
                'facteur_efficacite': 0.2,
                'facteur_couverture': 0.3,
                'couleur': 'dark',
                'description': 'Situation catastrophique (sinistre, crise majeure)'
            }
        }
        
        config = scenarios.get(scenario, scenarios['severe'])
        
        efficacite_stressee = (self.efficacite_reelle or 0) * config['facteur_efficacite']
        couverture_stressee = (self.couverture or 0) * config['facteur_couverture']
        
        efficacite_originale = self.efficacite_reelle
        couverture_originale = self.couverture
        
        self.efficacite_reelle = efficacite_stressee
        self.couverture = couverture_stressee
        
        details_stress = self.get_reduction_risque_detaille()
        
        self.efficacite_reelle = efficacite_originale
        self.couverture = couverture_originale
        
        reduction_normale = details['reduction_finale']
        reduction_stress = details_stress['reduction_finale']
        perte = reduction_normale - reduction_stress
        
        if perte < 10:
            resilience = "🛡️ EXCELLENTE"
            conseil = "Le dispositif résiste très bien au stress"
        elif perte < 25:
            resilience = "👍 BONNE"
            conseil = "Le dispositif résiste bien, mais des améliorations sont possibles"
        elif perte < 50:
            resilience = "⚠️ MODÉRÉE"
            conseil = "Le dispositif montre des faiblesses en conditions de stress"
        else:
            resilience = "🔴 FAIBLE"
            conseil = "Le dispositif est vulnérable - Plan de continuité recommandé"
        
        return {
            'scenario': config['nom'],
            'couleur': config['couleur'],
            'description_scenario': config['description'],
            'efficacite_normale': round(efficacite_originale, 1),
            'efficacite_stress': round(efficacite_stressee, 1),
            'couverture_normale': round(couverture_originale, 1),
            'couverture_stress': round(couverture_stressee, 1),
            'reduction_normale': reduction_normale,
            'reduction_stress': reduction_stress,
            'perte': round(perte, 1),
            'perte_pourcentage': round((perte / reduction_normale * 100) if reduction_normale > 0 else 0, 1),
            'resilience': resilience,
            'conseil': conseil,
            'risque_residuel': max(1, round(3 * (1 - reduction_stress/100)))
        }
    
    def stress_test_avance(self):
        """Version complète avec 15 scénarios de stress"""
        
        scenarios = {
            # CYBERSÉCURITÉ
            'cyber_ransomware': {
                'nom': '💣 Ransomware',
                'facteur_humain': 0.2,
                'facteur_technique': 0.1,
                'duree': '7 jours',
                'description': 'Chiffrement des données, systèmes bloqués, demande de rançon'
            },
            'cyber_ddos': {
                'nom': '🌐 DDoS',
                'facteur_humain': 0.8,
                'facteur_technique': 0.3,
                'duree': '48h',
                'description': 'Indisponibilité réseau, perte de connectivité externe'
            },
            'cyber_phishing': {
                'nom': '🎣 Phishing ciblé',
                'facteur_humain': 0.4,
                'facteur_technique': 0.6,
                'duree': '72h',
                'description': 'Compromission comptes utilisateurs, fuite de données'
            },
            'cyber_physique': {
                'nom': '🔌 Intrusion physique',
                'facteur_humain': 0.5,
                'facteur_technique': 0.4,
                'duree': '1 semaine',
                'description': 'Accès non autorisé aux serveurs, sabotage matériel'
            },
            
            # RESSOURCES HUMAINES
            'humain_grève': {
                'nom': '⚡ Grève générale',
                'facteur_humain': 0.2,
                'facteur_technique': 0.9,
                'duree': '2 semaines',
                'description': '80% du personnel absent, mouvements sociaux'
            },
            'humain_pandémie': {
                'nom': '🦠 Pandémie',
                'facteur_humain': 0.3,
                'facteur_technique': 0.8,
                'duree': '1 mois',
                'description': '50% d\'absentéisme, télétravail imposé'
            },
            'humain_départ_masse': {
                'nom': '🏃 Départs simultanés',
                'facteur_humain': 0.2,
                'facteur_technique': 0.7,
                'duree': '3 mois',
                'description': 'Perte des compétences clés, passation impossible'
            },
            'humain_erreur': {
                'nom': '❌ Erreur humaine majeure',
                'facteur_humain': 0.3,
                'facteur_technique': 0.8,
                'duree': '1 semaine',
                'description': 'Manipulation erronée, perte de données critique'
            },
            
            # TECHNIQUE & INFRASTRUCTURE
            'tech_panne_elec': {
                'nom': '⚡ Panne électrique',
                'facteur_humain': 0.9,
                'facteur_technique': 0.2,
                'duree': '72h',
                'description': 'Coupure générale, groupes électrogènes hors service'
            },
            'tech_incendie': {
                'nom': '🔥 Incendie',
                'facteur_humain': 0.6,
                'facteur_technique': 0.2,
                'duree': '1 mois',
                'description': 'Destruction partielle datacenter, perte matérielle'
            },
            'tech_panne_reseau': {
                'nom': '🌍 Panne réseau',
                'facteur_humain': 0.8,
                'facteur_technique': 0.3,
                'duree': '48h',
                'description': 'Fibre optique coupée, indisponibilité totale'
            },
            'tech_obsolescence': {
                'nom': '📉 Obsolescence',
                'facteur_humain': 0.7,
                'facteur_technique': 0.4,
                'duree': 'Permanent',
                'description': 'Matériel non supporté, vulnérabilités critiques'
            },
            
            # CATASTROPHES NATURELLES
            'naturel_inondation': {
                'nom': '🌊 Inondation',
                'facteur_humain': 0.5,
                'facteur_technique': 0.3,
                'duree': '3 semaines',
                'description': 'Locaux inaccessibles, matériel détruit'
            },
            'naturel_seisme': {
                'nom': '🏚️ Séisme',
                'facteur_humain': 0.4,
                'facteur_technique': 0.2,
                'duree': '2 mois',
                'description': 'Bâtiment endommagé, infrastructure instable'
            },
            'naturel_tempete': {
                'nom': '🌪️ Tempête',
                'facteur_humain': 0.6,
                'facteur_technique': 0.4,
                'duree': '1 semaine',
                'description': 'Dégâts toiture, lignes électriques coupées'
            },
            
            # FINANCIER
            'finance_crise': {
                'nom': '📉 Crise financière',
                'facteur_humain': 0.5,
                'facteur_technique': 0.6,
                'duree': '6 mois',
                'description': 'Budget réduit 50%, gel des investissements'
            },
            'finance_fournisseur': {
                'nom': '🏭 Faillite fournisseur',
                'facteur_humain': 0.6,
                'facteur_technique': 0.5,
                'duree': '3 mois',
                'description': 'Fournisseur critique en cessation d\'activité'
            },
            'finance_fraude': {
                'nom': '💰 Fraude interne',
                'facteur_humain': 0.3,
                'facteur_technique': 0.5,
                'duree': '1 mois',
                'description': 'Détournement de fonds, contrôles contournés'
            },
            
            # RÉGLEMENTAIRE
            'legal_conformite': {
                'nom': '📜 Nouvelle réglementation',
                'facteur_humain': 0.5,
                'facteur_technique': 0.5,
                'duree': '30 jours',
                'description': 'Mise en conformité urgente, risques de sanctions'
            },
            'legal_contentieux': {
                'nom': '⚖️ Contentieux majeur',
                'facteur_humain': 0.4,
                'facteur_technique': 0.6,
                'duree': '1 an',
                'description': 'Procès, gel des activités, saisie possible'
            },
            'legal_audit': {
                'nom': '🔍 Audit surprise',
                'facteur_humain': 0.4,
                'facteur_technique': 0.5,
                'duree': '1 semaine',
                'description': 'Contrôle inopiné, sanctions potentielles'
            }
        }
        
        # Si le dispositif n'est pas évalué
        if not self.efficacite_reelle:
            resultats = {}
            for key, scenario in scenarios.items():
                resultats[key] = {
                    'scenario': scenario['nom'],
                    'efficacite': 0,
                    'facteur': 0,
                    'duree': scenario['duree'],
                    'description': scenario['description']
                }
            return resultats
        
        # Calcul pour tous les scénarios
        resultats = {}
        for key, scenario in scenarios.items():
            # Ponderer selon la nature du dispositif
            nature = (self.nature or '').lower()
            
            if 'automatique' in nature or 'technique' in nature or 'logiciel' in nature:
                facteur_global = scenario['facteur_technique']
            elif 'humain' in nature or 'manuel' in nature or 'procédurale' in nature:
                facteur_global = scenario['facteur_humain']
            else:
                facteur_global = (scenario['facteur_humain'] + scenario['facteur_technique']) / 2
            
            efficacite_stress = (self.efficacite_reelle or 0) * facteur_global
            resultats[key] = {
                'scenario': scenario['nom'],
                'efficacite': round(efficacite_stress, 1),
                'facteur': round(facteur_global, 2),
                'duree': scenario['duree'],
                'description': scenario['description']
            }
        
        return resultats
    
    def get_score_resilience(self):
        """Calcule un score de résilience global"""
        try:
            tests = self.stress_test_avance()
            
            scores = []
            for resultat in tests.values():
                scores.append(resultat['efficacite'])
            
            if not scores:
                return "NON ÉVALUÉ", 0
            
            resilience_moyenne = sum(scores) / len(scores)
            
            if resilience_moyenne >= 4:
                return "🟢 EXCELLENTE", resilience_moyenne
            elif resilience_moyenne >= 3:
                return "🟡 BONNE", resilience_moyenne
            elif resilience_moyenne >= 2:
                return "🟠 MODÉRÉE", resilience_moyenne
            else:
                return "🔴 FAIBLE", resilience_moyenne
        except Exception as e:
            _journal(f"Erreur calcul résilience: {e}")
            return "ERREUR", 0
    
    # ============================================
    # MÉTHODE DE CONVERSION
    # ============================================
    
    def to_dict(self):
        """Convertit le dispositif en dictionnaire"""
        return {
            'id': self.id,
            'reference': self.reference,
            'nom': self.nom,
            'description': self.description,
            'type_dispositif': self.type_dispositif,
            'nature': self.nature,
            'frequence': self.frequence,
            'efficacite_attendue': self.efficacite_attendue,
            'efficacite_reelle': self.efficacite_reelle,
            'couverture': self.couverture,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'niveau_efficacite': self.get_niveau_efficacite(),
            'nb_constats_ouverts': self.get_nb_constats_ouverts(),
            'nb_plans_action': self.get_nb_plans_action(),
            'reduction_risque': self.reduction_risque_pourcentage,
            'risque_id': self.risque_id,
            'risque_reference': self.risque.reference if self.risque else None,
            'responsable': self.responsable.username if self.responsable else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def __repr__(self):
        return f'<DispositifMaitrise {self.reference}: {self.nom}>'

class DocumentDispositif(db.Model):
    __tablename__ = 'documents_dispositif'
    
    id = db.Column(db.Integer, primary_key=True)
    dispositif_id = db.Column(db.Integer, db.ForeignKey('dispositifs_maitrise.id'), nullable=False)
    nom_fichier = db.Column(db.String(300))
    type_document = db.Column(db.String(100))  # Procédure, Mode opératoire, Fiche de contrôle, etc.
    description = db.Column(db.Text)
    chemin_fichier = db.Column(db.String(500))
    taille = db.Column(db.Integer)  # En octets
    
    uploaded_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    
    # Relations
    dispositif = db.relationship('DispositifMaitrise', back_populates='documents')
    uploader = db.relationship('User')


class VerificationDispositif(db.Model):
    __tablename__ = 'verifications_dispositif'
    
    id = db.Column(db.Integer, primary_key=True)
    updated_at = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    dispositif_id = db.Column(db.Integer, db.ForeignKey('dispositifs_maitrise.id'), nullable=False)
    date_verification = db.Column(db.Date, nullable=False)
    type_verification = db.Column(db.String(100))  # Test, Observation, Revue documentaire
    resultat = db.Column(db.String(50))  # Conforme, Non conforme, À corriger
    commentaire = db.Column(db.Text)
    fichiers_preuves = db.Column(db.String(500))  # CSV de chemins de fichiers
    
    verificateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    
    # Relations
    dispositif = db.relationship('DispositifMaitrise', back_populates='verifications')
    verificateur = db.relationship('User')


class Article(db.Model):
    __tablename__ = 'articles'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Informations de base
    titre = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False)  # ← OBLIGATOIRE pour l'URL
    accroche = db.Column(db.String(300))
    contenu = db.Column(db.Text, nullable=False)
    excerpt = db.Column(db.String(300))  # Résumé pour les listings
    
    # Images
    image_principale = db.Column(db.String(500), default='/static/images/blog/default-article.jpg')
    image_og = db.Column(db.String(500), default='/static/images/blog/default-og.jpg')
    
    # Catégorie et tags
    categorie_id = db.Column(db.Integer, db.ForeignKey('categories.id'))
    categorie = db.relationship('Categorie', backref='articles')
    tags = db.Column(db.String(500))  # Stocké comme "tag1,tag2,tag3"
    
    # Auteur
    auteur_id = db.Column(db.Integer, db.ForeignKey('auteurs.id'))
    auteur = db.relationship('Auteur', backref='articles')
    
    # Dates (TRÈS IMPORTANT pour le sitemap)
    date_publication = db.Column(db.DateTime, default=datetime.utcnow)
    date_modification = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)  # ← OPTIONNEL mais RECOMMANDÉ
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Statistiques et statut
    est_publie = db.Column(db.Boolean, default=True)  # ← OBLIGATOIRE (pour filtrer)
    est_supprime = db.Column(db.Boolean, default=False)
    nb_vues = db.Column(db.Integer, default=0)
    temps_lecture = db.Column(db.Integer, default=5)  # en minutes
    
    # SEO
    meta_description = db.Column(db.String(300))
    meta_keywords = db.Column(db.String(500))
    
    def __repr__(self):
        return f'<Article {self.titre}>'
    
    @property
    def url(self):
        return f"/blog/{self.slug}"
    
    @property
    def tags_list(self):
        if self.tags:
            return self.tags.split(',')
        return []

class Auteur(db.Model):
    __tablename__ = 'auteurs'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    slug = db.Column(db.String(200), unique=True)
    email = db.Column(db.String(200))
    bio = db.Column(db.Text)
    bio_courte = db.Column(db.String(300))
    fonction = db.Column(db.String(200))
    image = db.Column(db.String(500), default='/static/images/authors/default.jpg')
    experience = db.Column(db.Integer, default=0)  # années d'expérience
    
    def __repr__(self):
        return f'{self.prenom} {self.nom}'
    
    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"


class Categorie(db.Model):
    __tablename__ = 'categories'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False, unique=True)
    slug = db.Column(db.String(200), unique=True)
    description = db.Column(db.String(500))
    
    def __repr__(self):
        return self.nom


class CommentairePlanAction(db.Model):
    __tablename__ = 'commentaires_plan_action'
    
    id = db.Column(db.Integer, primary_key=True)
    plan_action_id = db.Column(db.Integer, db.ForeignKey('plans_action.id'), nullable=False)
    sous_action_id = db.Column(db.Integer, db.ForeignKey('sous_actions.id'), nullable=True)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    contenu = db.Column(db.Text, nullable=False)
    type_contenu = db.Column(db.String(20), default='commentaire')  # commentaire, note, mise_a_jour
    est_prive = db.Column(db.Boolean, default=False)
    tags = db.Column(db.JSON)  # ['important', 'question', 'blocage', 'réussite']
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Relations
    plan_action = db.relationship('PlanAction', backref=db.backref('commentaires', lazy=True, cascade='all, delete-orphan'))
    sous_action = db.relationship('SousAction', backref=db.backref('commentaires', lazy=True))
    utilisateur = db.relationship('User')
    
    def to_dict(self):
        return {
            'id': self.id,
            'plan_action_id': self.plan_action_id,
            'sous_action_id': self.sous_action_id,
            'utilisateur': {
                'id': self.utilisateur.id,
                'username': self.utilisateur.username,
                'email': self.utilisateur.email,
                'avatar': f"https://ui-avatars.com/api/?name={self.utilisateur.username}&background=random"
            },
            'contenu': self.contenu,
            'type_contenu': self.type_contenu,
            'est_prive': self.est_prive,
            'tags': self.tags or [],
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'date_formatee': self.created_at.strftime('%d/%m/%Y à %H:%M'),
            'fichiers': [f.to_dict() for f in self.fichiers]
        }

class FichierPlanAction(db.Model):
    __tablename__ = 'fichiers_plan_action'
    
    id = db.Column(db.Integer, primary_key=True)
    commentaire_id = db.Column(db.Integer, db.ForeignKey('commentaires_plan_action.id'), nullable=True)
    plan_action_id = db.Column(db.Integer, db.ForeignKey('plans_action.id'), nullable=False)
    sous_action_id = db.Column(db.Integer, db.ForeignKey('sous_actions.id'), nullable=True)
    nom_fichier = db.Column(db.String(255), nullable=False)
    chemin = db.Column(db.String(500), nullable=False)
    type_fichier = db.Column(db.String(255))
    taille = db.Column(db.Integer)  # en octets
    description = db.Column(db.Text)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # Relations
    commentaire = db.relationship('CommentairePlanAction', backref=db.backref('fichiers', lazy=True, cascade='all, delete-orphan'))
    plan_action = db.relationship('PlanAction', backref=db.backref('fichiers', lazy=True))
    sous_action = db.relationship('SousAction', backref=db.backref('fichiers', lazy=True))
    uploader = db.relationship('User')
    
    def to_dict(self):
        return {
            'id': self.id,
            'nom_fichier': self.nom_fichier,
            'type_fichier': self.type_fichier,
            'taille': self.taille_formatee,
            'description': self.description,
            'uploaded_by': self.uploader.username,
            'uploaded_by_id': self.uploaded_by,
            'created_at': self.created_at.isoformat(),
            'date_formatee': self.created_at.strftime('%d/%m/%Y %H:%M'),
            'url_download': f"/plan-action/fichier/{self.id}/telecharger",
            'url_preview': self.get_preview_url(),
            'icon_class': self.icon_class,
            'extension': self.extension
        }
    
    @property
    def taille_formatee(self):
        if not self.taille:
            return "0 B"
        size = float(self.taille)
        units = ['B', 'KB', 'MB', 'GB', 'TB']
        unit_index = 0
        while size >= 1024 and unit_index < len(units) - 1:
            size /= 1024.0
            unit_index += 1
        return f"{size:.1f} {units[unit_index]}"
    
    @property
    def extension(self):
        if self.nom_fichier and '.' in self.nom_fichier:
            return self.nom_fichier.split('.')[-1].lower()
        return ''
    
    @property
    def icon_class(self):
        icons = {
            'pdf': 'fa-file-pdf text-danger',
            'doc': 'fa-file-word text-primary',
            'docx': 'fa-file-word text-primary',
            'xls': 'fa-file-excel text-success',
            'xlsx': 'fa-file-excel text-success',
            'ppt': 'fa-file-powerpoint text-warning',
            'pptx': 'fa-file-powerpoint text-warning',
            'jpg': 'fa-file-image text-info',
            'jpeg': 'fa-file-image text-info',
            'png': 'fa-file-image text-info',
            'gif': 'fa-file-image text-info',
            'txt': 'fa-file-alt text-secondary',
            'csv': 'fa-file-csv text-success',
            'zip': 'fa-file-archive text-dark',
            'rar': 'fa-file-archive text-dark',
            '7z': 'fa-file-archive text-dark'
        }
        return icons.get(self.extension, 'fa-file text-secondary')
    
    def get_preview_url(self):
        if self.extension in ['jpg', 'jpeg', 'png', 'gif']:
            return f"/static/uploads/plans_action/{self.plan_action_id}/{self.nom_fichier}"
        return None
# ==================== MODÈLES PROGRAMME AUDIT CORRIGÉS ====================

class ProgrammeAudit(db.Model):
    """Programme d'audit stratégique - Version complète"""
    __tablename__ = 'programmes_audit'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_programmes_audit_client_reference'),)
    
    # ============================================
    # IDENTIFICATION DE BASE
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    approuve_par_id = db.Column(db.Integer, nullable=True)
    motif_desapprobation = db.Column(db.Text, nullable=True)
    reference = db.Column(db.String(50), nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # ============================================
    # PÉRIODE ET PLANIFICATION
    # ============================================
    periode = db.Column(db.String(20), nullable=False)  # annuel, triennal
    annee_debut = db.Column(db.Integer, nullable=False)
    annee_fin = db.Column(db.Integer, nullable=False)
    
    # ============================================
    # STATUT ET WORKFLOW
    # ============================================
    statut = db.Column(db.String(20), default='en_elaboration')  # en_elaboration, actif, archive
    
    # ============================================
    # MÉTHODE DE GÉNÉRATION
    # ============================================
    methode_generation = db.Column(db.String(50), nullable=False)  # manuel, auto_risques, hybride
    
    # ============================================
    # CRITÈRES DE GÉNÉRATION (JSON)
    # ============================================
    criteres_generation = db.Column(db.JSON)
    
    # ============================================
    # CONFIGURATION DES RESSOURCES
    # ============================================
    frequence_audit = db.Column(db.String(20))  # annuelle, semestrielle, trimestrielle
    duree_moyenne_mission = db.Column(db.Integer, default=5)  # en jours (max 90)
    ressources_disponibles = db.Column(db.Integer, default=100)  # Jours/homme disponibles par an
    
    # ============================================
    # CONFIGURATION AVANCÉE
    # ============================================
    capacite_max_trimestre = db.Column(db.Integer, default=30)
    alerte_depassement = db.Column(db.Boolean, default=True)
    auto_repartition = db.Column(db.Boolean, default=True)
    
    # ============================================
    # DATES CLÉS DU WORKFLOW
    # ============================================
    date_approbation = db.Column(db.Date)
    date_mise_en_oeuvre = db.Column(db.Date)
    date_cloture = db.Column(db.Date)
    
    # ============================================
    # ORGANISATION CIBLE (FILTRES)
    # ============================================
    pays_id = db.Column(db.Integer, db.ForeignKey('pays.id'), nullable=True)
    pole_id = db.Column(db.Integer, db.ForeignKey('poles.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    
    # ============================================
    # MÉTADONNÉES
    # ============================================
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ============================================
    # ARCHIVAGE (SOFT DELETE)
    # ============================================
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.Text)
    
    # ============================================
    # RELATIONS
    # ============================================
    
    # Relations principales
    createur = db.relationship('User', foreign_keys=[created_by], backref='programmes_crees')
    archiveur = db.relationship('User', foreign_keys=[archived_by], backref='programmes_archives')
    client = db.relationship('Client', backref='programmes_audit')
    
    # Relations organisationnelles
    pays = db.relationship('Pays', foreign_keys=[pays_id], backref='programmes_audit')
    pole = db.relationship('Pole', foreign_keys=[pole_id], backref='programmes_audit')
    direction = db.relationship('Direction', foreign_keys=[direction_id], backref='programmes_audit')
    
    # Missions associées
    missions = db.relationship(
        'MissionAudit', 
        back_populates='programme', 
        cascade='all, delete-orphan',
        lazy='dynamic'
    )
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES - MISSIONS
    # ============================================
    
    @property
    def nb_missions(self):
        """Nombre total de missions non archivées"""
        return self.missions.filter_by(is_archived=False).count()
    
    def _missions_actives(self):
        return self.missions.filter_by(is_archived=False).all()

    @property
    def nb_missions_realisees(self):
        """Missions réalisées : statut « terminé » (toutes graphies) OU audit lié au rapport définitif / terminé."""
        return sum(1 for m in self._missions_actives() if m.statut_effectif == 'termine')
    
    @property
    def nb_missions_en_cours(self):
        """Missions en cours (y compris celles dont l'audit lié a démarré)."""
        return sum(1 for m in self._missions_actives() if m.statut_effectif == 'en_cours')
    
    @property
    def nb_missions_planifiees(self):
        """Nombre de missions planifiées"""
        return self.missions.filter_by(
            statut='planifie',
            is_archived=False
        ).count()
    
    @property
    def nb_missions_reportees(self):
        """Nombre de missions reportées"""
        return self.missions.filter_by(
            statut='reporte',
            is_archived=False
        ).count()
    
    @property
    def progression(self):
        """Avancement du programme (0-100 %) : moyenne de l'avancement des missions non annulées
        (mission réalisée = 100 %, sinon avancement de l'audit lié, sinon avancement saisi)."""
        missions = [m for m in self._missions_actives() if m.statut_effectif != 'annule']
        if not missions:
            return 0
        return int(round(sum(m.progression_effective for m in missions) / len(missions)))

    @property
    def taux_realisation(self):
        """Missions réalisées / missions prévues (hors annulées), en %."""
        missions = [m for m in self._missions_actives() if m.statut_effectif != 'annule']
        if not missions:
            return 0
        return round(sum(1 for m in missions if m.statut_effectif == 'termine') / len(missions) * 100, 1)
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES - RESSOURCES
    # ============================================
    
    @property
    def jours_audit_planifies(self):
        """Total des jours planifiés"""
        missions = self.missions.filter_by(is_archived=False).all()
        return sum(m.duree_estimee or 0 for m in missions)
    
    @property
    def jours_audit_realises(self):
        """Total des jours réellement travaillés"""
        missions = self.missions.filter(
            MissionAudit.duree_reelle.isnot(None),
            MissionAudit.is_archived == False
        ).all()
        return sum(m.duree_reelle or 0 for m in missions)
    
    @property
    def charge_par_annee(self):
        """Dictionnaire {année: charge}"""
        charge = {}
        for mission in self.missions.filter_by(is_archived=False).all():
            annee = mission.annee_prevue
            charge[annee] = charge.get(annee, 0) + (mission.duree_estimee or 0)
        return charge
    
    @property
    def charge_par_trimestre(self):
        """Dictionnaire {'année-Ttrimestre': charge}"""
        charge = {}
        for mission in self.missions.filter_by(is_archived=False).all():
            if mission.annee_prevue and mission.trimestre_prevue:
                key = f"{mission.annee_prevue}-T{mission.trimestre_prevue}"
                charge[key] = charge.get(key, 0) + (mission.duree_estimee or 0)
        return charge
    
    @property
    def charge_par_mois(self):
        """Dictionnaire {'année-mm': charge}"""
        charge = {}
        for mission in self.missions.filter_by(is_archived=False).all():
            if mission.annee_prevue and mission.mois_prevue:
                key = f"{mission.annee_prevue}-{mission.mois_prevue:02d}"
                charge[key] = charge.get(key, 0) + (mission.duree_estimee or 0)
        return charge
    
    @property
    def charge_par_semaine(self):
        """Dictionnaire {'année-Ssemaine': charge}"""
        charge = {}
        for mission in self.missions.filter_by(is_archived=False).all():
            if mission.annee_prevue and mission.semaine_prevue:
                key = f"{mission.annee_prevue}-S{mission.semaine_prevue:02d}"
                charge[key] = charge.get(key, 0) + (mission.duree_estimee or 0)
        return charge
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES - DÉPASSEMENTS
    # ============================================
    
    @property
    def depassement_capacite(self):
        """Liste des années où la capacité est dépassée"""
        if not self.ressources_disponibles:
            return []
        
        depassements = []
        for annee, charge in self.charge_par_annee.items():
            if charge > self.ressources_disponibles:
                depassements.append({
                    'annee': annee,
                    'charge': charge,
                    'capacite': self.ressources_disponibles,
                    'depassement': charge - self.ressources_disponibles,
                    'taux': int((charge / self.ressources_disponibles) * 100)
                })
        return depassements
    
    @property
    def depassement_trimestre(self):
        """Liste des trimestres où la capacité max est dépassée"""
        if not self.capacite_max_trimestre:
            return []
        
        depassements = []
        for mission in self.missions.filter_by(is_archived=False).all():
            if (mission.annee_prevue and mission.trimestre_prevue and 
                mission.duree_estimee and mission.duree_estimee > self.capacite_max_trimestre):
                depassements.append({
                    'mission': mission,
                    'annee': mission.annee_prevue,
                    'trimestre': mission.trimestre_prevue,
                    'duree': mission.duree_estimee,
                    'capacite': self.capacite_max_trimestre,
                    'depassement': mission.duree_estimee - self.capacite_max_trimestre
                })
        return depassements
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES - STATISTIQUES AVANCÉES
    # ============================================
    
    @property
    def missions_par_priorite(self):
        """Dictionnaire {priorite: count}"""
        missions = self.missions.filter_by(is_archived=False).all()
        return {
            'critique': len([m for m in missions if m.priorite == 'critique']),
            'elevee': len([m for m in missions if m.priorite == 'elevee']),
            'moyenne': len([m for m in missions if m.priorite == 'moyenne']),
            'faible': len([m for m in missions if m.priorite == 'faible'])
        }
    
    @property
    def missions_par_statut(self):
        """Dictionnaire {statut: count}"""
        return {
            'planifie': self.nb_missions_planifiees,
            'en_cours': self.nb_missions_en_cours,
            'termine': self.nb_missions_realisees,
            'reporte': self.nb_missions_reportees
        }
    
    @property
    def missions_liste(self):
        """Liste de toutes les missions non archivées"""
        return self.missions.filter_by(is_archived=False).all()
    
    @property
    def missions_avec_retard(self):
        """Liste des missions en retard"""
        return [m for m in self.missions_liste if m.est_en_retard]
    
    @property
    def taux_retard(self):
        """Pourcentage de missions en retard"""
        total = self.nb_missions
        if total == 0:
            return 0
        return int((len(self.missions_avec_retard) / total) * 100)
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES - BUDGET
    # ============================================
    
    @property
    def budget_total_estime(self):
        """Budget total estimé"""
        missions = self.missions.filter_by(is_archived=False).all()
        return sum(m.budget_estime or 0 for m in missions)
    
    @property
    def budget_total_reel(self):
        """Budget total réel"""
        missions = self.missions.filter_by(is_archived=False).all()
        return sum(m.budget_reel or 0 for m in missions)
    
    @property
    def ecart_budget(self):
        """Écart entre budget réel et estimé"""
        return self.budget_total_reel - self.budget_total_estime
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES - PROGRESSION DÉTAILLÉE
    # ============================================
    
    @property
    def peut_etre_approuve(self):
        """Vérifie si le programme peut être approuvé"""
        if self.statut != 'en_elaboration':
            return False
        if self.nb_missions == 0:
            return False
        return True
    
    @property
    def peut_etre_archive(self):
        """Vérifie si le programme peut être archivé"""
        if self.is_archived:
            return False
        if self.statut == 'actif' and self.nb_missions_realisees == self.nb_missions:
            return True
        return True
    
    @property
    def duree_totale_annees(self):
        """Durée totale du programme en années"""
        return self.annee_fin - self.annee_debut + 1
    
    @property
    def progression_par_annee(self):
        """Dictionnaire {annee: progression}"""
        progression = {}
        for annee in range(self.annee_debut, self.annee_fin + 1):
            missions_annee = [m for m in self.missions_liste if m.annee_prevue == annee]
            total = len(missions_annee)
            if total > 0:
                terminees = len([m for m in missions_annee if m.statut == 'termine'])
                progression[annee] = int((terminees / total) * 100)
            else:
                progression[annee] = 0
        return progression
    
    # ============================================
    # PROPRIÉTÉS D'ORGANISATION (FILTRES)
    # ============================================
    
    @property
    def organisation_complete(self):
        """Retourne la hiérarchie complète de l'organisation cible"""
        parties = []
        if self.pays:
            parties.append(self.pays.nom)
        if self.pole:
            parties.append(self.pole.nom)
        if self.direction:
            parties.append(self.direction.nom)
        return " > ".join(parties) if parties else "Non spécifiée"
    
    @property
    def pays_nom(self):
        """Nom du pays associé"""
        return self.pays.nom if self.pays else None
    
    @property
    def pole_nom(self):
        """Nom du pôle associé"""
        return self.pole.nom if self.pole else None
    
    @property
    def direction_nom(self):
        """Nom de la direction associée"""
        return self.direction.nom if self.direction else None
    
    # ============================================
    # MÉTHODES D'INSTANCE - WORKFLOW
    # ============================================
    
    def approuver(self, date_approbation=None, commentaire=None):
        """Approuve le programme"""
        self.statut = 'actif'
        self.date_approbation = date_approbation or _aujourdhui()
        self.date_mise_en_oeuvre = _aujourdhui()
        self.updated_at = datetime.now()
    
    def desapprouver(self, raison=None):
        """Désapprouve le programme"""
        self.statut = 'en_elaboration'
        self.date_approbation = None
        self.date_mise_en_oeuvre = None
        self.archive_reason = raison
        self.updated_at = datetime.now()
    
    # ============================================
    # MÉTHODES D'INSTANCE - ARCHIVAGE
    # ============================================
    
    def archiver(self, raison=None, user_id=None):
        """Archive le programme (soft delete)"""
        self.is_archived = True
        self.statut = 'archive'
        self.archived_at = datetime.now()
        self.archived_by = user_id
        self.archive_reason = raison
        self.updated_at = datetime.now()
    
    def restaurer(self):
        """Restaure un programme archivé"""
        self.is_archived = False
        self.statut = 'en_elaboration'
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.updated_at = datetime.now()
    
    # ============================================
    # MÉTHODES D'INSTANCE - CONFIGURATION
    # ============================================
    
    def mettre_a_jour_criteres(self, criteres):
        """Met à jour les critères de génération"""
        self.criteres_generation = criteres
        self.updated_at = datetime.now()
    
    def dupliquer(self, nouveau_nom=None, nouvel_utilisateur_id=None):
        """Crée une copie du programme avec décallage des années"""
        from copy import deepcopy
        
        nouveau_programme = ProgrammeAudit(
            reference=f"{self.reference}-COPY",
            nom=nouveau_nom or f"Copie de {self.nom}",
            description=self.description,
            periode=self.periode,
            annee_debut=self.annee_debut + 1,
            annee_fin=self.annee_fin + 1,
            methode_generation=self.methode_generation,
            criteres_generation=deepcopy(self.criteres_generation) if self.criteres_generation else None,
            frequence_audit=self.frequence_audit,
            duree_moyenne_mission=self.duree_moyenne_mission,
            ressources_disponibles=self.ressources_disponibles,
            capacite_max_trimestre=self.capacite_max_trimestre,
            alerte_depassement=self.alerte_depassement,
            auto_repartition=self.auto_repartition,
            pays_id=self.pays_id,
            pole_id=self.pole_id,
            direction_id=self.direction_id,
            statut='en_elaboration',
            client_id=self.client_id,
            created_by=nouvel_utilisateur_id or self.created_by
        )
        
        return nouveau_programme
    
    # ============================================
    # MÉTHODES D'INSTANCE - ANALYSE
    # ============================================
    
    def obtenir_charge_maximale(self):
        """Retourne la charge maximale sur une période"""
        charges = list(self.charge_par_annee.values())
        return max(charges) if charges else 0
    
    def obtenir_periode_plus_chargee(self):
        """Retourne la période (année) la plus chargée"""
        if not self.charge_par_annee:
            return None
        return max(self.charge_par_annee, key=self.charge_par_annee.get)
    
    # ============================================
    # MÉTHODES D'INSTANCE - STATISTIQUES COMPLÈTES
    # ============================================
    
    def obtenir_statistiques_completes(self):
        """Retourne un dictionnaire avec toutes les statistiques du programme"""
        return {
            'general': {
                'id': self.id,
                'reference': self.reference,
                'nom': self.nom,
                'statut': self.statut,
                'periode': self.periode,
                'annees': f"{self.annee_debut}-{self.annee_fin}",
                'methode': self.methode_generation,
                'organisation': self.organisation_complete,
                'pays': self.pays_nom,
                'pole': self.pole_nom,
                'direction': self.direction_nom
            },
            'missions': {
                'total': self.nb_missions,
                'planifiees': self.nb_missions_planifiees,
                'en_cours': self.nb_missions_en_cours,
                'terminees': self.nb_missions_realisees,
                'reportees': self.nb_missions_reportees,
                'en_retard': len(self.missions_avec_retard)
            },
            'progression': {
                'globale': self.progression,
                'par_annee': self.progression_par_annee,
                'taux_retard': self.taux_retard
            },
            'ressources': {
                'jours_planifies': self.jours_audit_planifies,
                'jours_realises': self.jours_audit_realises,
                'ressources_disponibles': self.ressources_disponibles,
                'depassements': self.depassement_capacite
            },
            'priorites': self.missions_par_priorite,
            'budget': {
                'estime': self.budget_total_estime,
                'reel': self.budget_total_reel,
                'ecart': self.ecart_budget
            },
            'chronologie': {
                'creation': self.created_at.isoformat() if self.created_at else None,
                'approbation': self.date_approbation.isoformat() if self.date_approbation else None,
                'mise_en_oeuvre': self.date_mise_en_oeuvre.isoformat() if self.date_mise_en_oeuvre else None,
                'cloture': self.date_cloture.isoformat() if self.date_cloture else None
            }
        }
    
    # ============================================
    # MÉTHODES DE SÉRIALISATION
    # ============================================
    
    def to_dict(self):
        """Convertit l'objet en dictionnaire pour l'API"""
        return {
            'id': self.id,
            'reference': self.reference,
            'nom': self.nom,
            'description': self.description,
            'periode': self.periode,
            'annee_debut': self.annee_debut,
            'annee_fin': self.annee_fin,
            'statut': self.statut,
            'methode_generation': self.methode_generation,
            'frequence_audit': self.frequence_audit,
            'duree_moyenne_mission': self.duree_moyenne_mission,
            'ressources_disponibles': self.ressources_disponibles,
            'organisation': {
                'pays_id': self.pays_id,
                'pays_nom': self.pays_nom,
                'pole_id': self.pole_id,
                'pole_nom': self.pole_nom,
                'direction_id': self.direction_id,
                'direction_nom': self.direction_nom,
                'complet': self.organisation_complete
            },
            'statistiques': {
                'nb_missions': self.nb_missions,
                'progression': self.progression,
                'missions_terminees': self.nb_missions_realisees,
                'taux_realisation': self.taux_realisation
            },
            'dates': {
                'approbation': self.date_approbation.isoformat() if self.date_approbation else None,
                'mise_en_oeuvre': self.date_mise_en_oeuvre.isoformat() if self.date_mise_en_oeuvre else None,
                'created_at': self.created_at.isoformat() if self.created_at else None,
                'updated_at': self.updated_at.isoformat() if self.updated_at else None
            },
            'is_archived': self.is_archived,
            'archived_at': self.archived_at.isoformat() if self.archived_at else None,
            'archive_reason': self.archive_reason
        }
    
    def to_dict_simple(self):
        """Version simplifiée pour les listes"""
        return {
            'id': self.id,
            'reference': self.reference,
            'nom': self.nom,
            'periode': self.periode,
            'annee_debut': self.annee_debut,
            'annee_fin': self.annee_fin,
            'statut': self.statut,
            'progression': self.progression,
            'nb_missions': self.nb_missions,
            'nb_missions_realisees': self.nb_missions_realisees,
            'organisation': self.organisation_complete
        }
    
    def __repr__(self):
        return f'<ProgrammeAudit {self.reference}: {self.nom} [{self.annee_debut}-{self.annee_fin}]>'
    
class MissionAudit(db.Model):
    __tablename__ = 'missions_audit'
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Liens
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=True)
    cartographie_id = db.Column(db.Integer, db.ForeignKey('cartographie.id'), nullable=True)
    programme_id = db.Column(db.Integer, db.ForeignKey('programmes_audit.id'), nullable=False)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=True)
    
    # Priorité et risque
    priorite = db.Column(db.String(20))
    niveau_risque_associe = db.Column(db.String(20))
    score_risque = db.Column(db.Integer)
    
    # Planification
    annee_prevue = db.Column(db.Integer, nullable=False)
    trimestre_prevue = db.Column(db.Integer)
    mois_prevue = db.Column(db.Integer)
    semaine_prevue = db.Column(db.Integer)
    date_debut_prevue = db.Column(db.Date)
    date_fin_prevue = db.Column(db.Date)
    duree_estimee = db.Column(db.Integer)
    
    # Exécution
    date_debut_reelle = db.Column(db.Date)
    date_fin_reelle = db.Column(db.Date)
    duree_reelle = db.Column(db.Integer)
    
    # Statut
    statut = db.Column(db.String(20), default='planifie')
    progression = db.Column(db.Integer, default=0)
    
    # Ressources
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    equipe_ids = db.Column(db.Text)
    budget_estime = db.Column(db.Float, nullable=True)
    budget_reel = db.Column(db.Float, nullable=True)
    
    # Commentaires
    commentaire_repli = db.Column(db.Text)
    notes_internes = db.Column(db.Text)
    contraintes = db.Column(db.Text)
    
    # Archivage
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.Text)
    
    # Métadonnées
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ========== RELATIONS SIMPLIFIÉES ==========
    # Relations principales
    programme = db.relationship('ProgrammeAudit', back_populates='missions')
    risque = db.relationship('Risque', backref='missions_audit_simple')
    cartographie = db.relationship('Cartographie', backref='missions_audit_simple')
    audit = db.relationship('Audit', backref='mission_origine_simple', foreign_keys=[audit_id])
    
    # Relations utilisateurs
    responsable = db.relationship('User', foreign_keys=[responsable_id], 
                                 backref='missions_responsable_simple')
    createur = db.relationship('User', foreign_keys=[created_by],
                              backref='missions_crees_simple')
    archiveur = db.relationship('User', foreign_keys=[archived_by],
                               backref='missions_archivees_simple')
    
    # ========== RELATIONS PLANS DE REPLI - CORRIGÉES ==========
    # Une mission peut être mission PRINCIPALE de plusieurs plans
    plans_repli_principaux = db.relationship(
        'PlanPluieAudit',
        foreign_keys='PlanPluieAudit.mission_principale_id',
        back_populates='mission_principale',
        cascade='all, delete-orphan',
        lazy='dynamic'
    )
    
    # Une mission peut être mission de REMPLACEMENT de plusieurs plans
    plans_repli_remplacement = db.relationship(
        'PlanPluieAudit',
        foreign_keys='PlanPluieAudit.mission_remplacement_id',
        back_populates='mission_remplacement',
        cascade='all, delete-orphan',
        lazy='dynamic'
    )
    
    # ========== PROPRIÉTÉS ==========
    @property
    def est_en_retard(self):
        if self.date_fin_prevue and self.statut_effectif not in ['termine', 'annule', 'reporte']:
            return _aujourdhui() > self.date_fin_prevue
        return False

    @property
    def statut_effectif(self):
        """Statut tenant compte de l'audit lié : rapport définitif ou audit terminé => mission réalisée ;
        audit démarré => mission en cours. Les graphies « realise », « realisee »… sont ramenées à « termine »."""
        statut = (self.statut or 'planifie').lower()
        if statut in STATUTS_FINIS:
            return 'termine'
        if statut in ('annulee',):
            return 'annule'
        audit = self.audit if self.audit_id else None
        if audit is not None and not getattr(audit, 'is_archived', False):
            if audit.etat_rapport == 'definitif' or (audit.statut or '').lower() in STATUTS_FINIS:
                return 'termine'
            if statut == 'planifie' and (audit.statut or '').lower() not in ('planifie', 'brouillon', ''):
                return 'en_cours'
        return statut

    @property
    def progression_effective(self):
        """Avancement de la mission : 100 % si réalisée, sinon celui de l'audit lié, sinon le champ saisi."""
        if self.statut_effectif == 'termine':
            return 100
        audit = self.audit if self.audit_id else None
        if audit is not None:
            return int(round(max(audit.progression_globale or 0, self.progression or 0)))
        return int(self.progression or 0)
    
    @property
    def jours_restants(self):
        if self.date_fin_prevue and self.statut_effectif not in ['termine', 'annule', 'reporte']:
            return max(0, (self.date_fin_prevue - _aujourdhui()).days)
        return 0
    
    @property
    def couleur_priorite(self):
        return {
            'critique': 'danger',
            'elevee': 'warning',
            'moyenne': 'info',
            'faible': 'secondary'
        }.get(self.priorite, 'secondary')
    
    @property
    def icone_statut(self):
        return {
            'planifie': 'fa-clock',
            'en_cours': 'fa-play-circle',
            'termine': 'fa-check-circle',
            'reporte': 'fa-calendar-times',
            'annule': 'fa-ban'
        }.get(self.statut, 'fa-question-circle')
    
    @property
    def plan_repli_actif(self):
        """Retourne le plan de repli actif si existant"""
        return self.plans_repli_principaux.filter_by(
            statut='actif',
            is_archived=False
        ).first()
    
    def __repr__(self):
        return f'<MissionAudit {self.reference}: {self.titre[:30]}>'
    

class PlanPluieAudit(db.Model):
    __tablename__ = 'plans_pluie_audit'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Missions liées - clés étrangères explicites
    mission_principale_id = db.Column(
        db.Integer, 
        db.ForeignKey('missions_audit.id', name='fk_plan_mission_principale'),
        nullable=True
    )
    mission_remplacement_id = db.Column(
        db.Integer, 
        db.ForeignKey('missions_audit.id', name='fk_plan_mission_remplacement'),
        nullable=True
    )
    
    # Conditions de déclenchement
    condition_type = db.Column(db.String(50))  # retard, indisponibilite, urgence
    condition_seuil = db.Column(db.Integer)
    condition_description = db.Column(db.Text)
    
    # Statut
    statut = db.Column(db.String(20), default='actif')  # actif, declenche, archive
    
    # Déclenchement
    date_declenchement = db.Column(db.DateTime)
    raison_declenchement = db.Column(db.String(100))
    commentaires_declenchement = db.Column(db.Text)
    
    # Archivage
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.Text)
    
    # Métadonnées
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ========== RELATIONS CORRIGÉES ==========
    # Relations avec MissionAudit - back_populates explicite
    mission_principale = db.relationship(
        'MissionAudit',
        foreign_keys=[mission_principale_id],
        back_populates='plans_repli_principaux',
        lazy='joined'
    )
    
    mission_remplacement = db.relationship(
        'MissionAudit',
        foreign_keys=[mission_remplacement_id],
        back_populates='plans_repli_remplacement',
        lazy='joined'
    )
    
    # Relations utilisateurs
    createur = db.relationship(
        'User',
        foreign_keys=[created_by],
        backref='plans_pluie_crees'
    )
    
    archiveur = db.relationship(
        'User',
        foreign_keys=[archived_by],
        backref='plans_pluie_archives'
    )
    
    client = db.relationship('Client', backref='plans_repli_audit_simple')
    
    # ========== PROPRIÉTÉS ==========
    @property
    def est_declenchable(self):
        """Vérifie si le plan peut être déclenché"""
        if self.statut != 'actif':
            return False
        if not self.mission_principale:
            return False
        if self.mission_principale.statut in ['termine', 'annule', 'archive']:
            return False
        return True
    
    @property
    def jours_retard_actuel(self):
        """Calcule le retard actuel de la mission principale"""
        if not self.mission_principale or not self.mission_principale.date_fin_prevue:
            return 0
        if self.mission_principale.statut in ['termine', 'annule']:
            return 0
        retard = (_aujourdhui() - self.mission_principale.date_fin_prevue).days
        return max(0, retard)
    
    @property
    def doit_etre_declenche(self):
        """Vérifie si les conditions de déclenchement sont remplies"""
        if not self.est_declenchable:
            return False
        
        if self.condition_type == 'retard':
            return self.jours_retard_actuel >= (self.condition_seuil or 15)
        
        return False
    
    def __repr__(self):
        return f'<PlanPluieAudit {self.id}: {self.nom}>'
    
class JournalAuditProgramme(db.Model):
    __tablename__ = 'journal_audit_programme'
    
    id = db.Column(db.Integer, primary_key=True)
    programme_id = db.Column(db.Integer, db.ForeignKey('programmes_audit.id'), nullable=False)
    action = db.Column(db.String(255), nullable=False)
    details = db.Column(db.Text)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    programme = db.relationship('ProgrammeAudit', backref='journal_audit')
    utilisateur = db.relationship('User', foreign_keys=[user_id])

# models.py - Ajoutez ceci avec vos autres modèles

class ActivityLog(db.Model):
    __tablename__ = 'activity_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    action_type = db.Column(db.String(100))
    description = db.Column(db.Text)
    entity_type = db.Column(db.String(50))
    entity_id = db.Column(db.Integer)
    ip_address = db.Column(db.String(50))
    user_agent = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relation
    user = db.relationship('User', backref='activities')
    
    def __repr__(self):
        return f'<ActivityLog {self.id}: {self.action_type}>'

# ============================================
# MODÈLES POUR COLLECTE MULTI-SOURCES
# ============================================

class SourceDonnee(db.Model):
    """Configuration d'une source de données externe"""
    __tablename__ = 'sources_donnees'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    # Type de source
    TYPE_SOURCE = [
        ('api', 'API REST'),
        ('base_donnees', 'Base de données'),
        ('fichier', 'Fichier (CSV/Excel)'),
        ('web_scraping', 'Web Scraping'),
        ('formulaire', 'Formulaire externe'),
        ('iot', 'Capteur IoT'),
        ('erp', 'ERP/CRM'),
        ('autre', 'Autre')
    ]
    type_source = db.Column(db.String(50), nullable=False)
    
    # Configuration de connexion (JSON)
    config_connexion = db.Column(db.JSON, nullable=False, default={})
    
    # Paramètres d'authentification (cryptés)
    auth_config = db.Column(db.JSON, nullable=True)
    
    # Fréquence de rafraîchissement (en secondes)
    frequence_rafraichissement = db.Column(db.Integer, default=86400)  # 24h par défaut
    
    # Dernière exécution
    derniere_execution = db.Column(db.DateTime)
    prochaine_execution = db.Column(db.DateTime)
    statut = db.Column(db.String(50), default='actif')  # actif, inactif, erreur
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    
    # Relations
    createur = db.relationship('User', foreign_keys=[created_by])
    kri_associes = db.relationship('SourceKRILink', back_populates='source', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<SourceDonnee {self.nom}>'
    
    def get_decrypted_auth(self):
        """Retourne les authentifiants déchiffrés"""
        if not self.auth_config:
            return None
        from utils.crypt_utils import decrypt_dict
        return decrypt_dict(self.auth_config)


class SourceKRILink(db.Model):
    """Liaison entre une source de données et un KRI"""
    __tablename__ = 'source_kri_links'
    
    id = db.Column(db.Integer, primary_key=True)
    source_id = db.Column(db.Integer, db.ForeignKey('sources_donnees.id'), nullable=False)
    kri_id = db.Column(db.Integer, db.ForeignKey('kri.id'), nullable=False)
    
    # Configuration de l'extraction
    chemin_donnee = db.Column(db.String(500))  # JSON path ou requête
    transformateur = db.Column(db.String(100))  # Nom du transformateur à appliquer
    mapping_config = db.Column(db.JSON, default={})  # Mapping des champs
    
    # Paramètres de validation
    seuil_min = db.Column(db.Float, nullable=True)
    seuil_max = db.Column(db.Float, nullable=True)
    validation_regles = db.Column(db.JSON, default={})
    
    # Active ou non
    est_actif = db.Column(db.Boolean, default=True)
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    source = db.relationship('SourceDonnee', back_populates='kri_associes')
    kri = db.relationship('KRI', backref='sources_associees')
    collectes = db.relationship('CollecteDonnee', back_populates='source_link', cascade='all, delete-orphan')
    
    __table_args__ = (
        db.UniqueConstraint('source_id', 'kri_id', name='unique_source_kri'),
    )
    
    def valider_valeur(self, valeur):
        """Valide une valeur selon les règles configurées"""
        resultat = {'valide': True, 'message': ''}
        
        if self.seuil_min is not None and valeur < self.seuil_min:
            resultat['valide'] = False
            resultat['message'] = f"Valeur {valeur} < seuil min {self.seuil_min}"
        
        if self.seuil_max is not None and valeur > self.seuil_max:
            resultat['valide'] = False
            resultat['message'] = f"Valeur {valeur} > seuil max {self.seuil_max}"
        
        return resultat


class CollecteDonnee(db.Model):
    """Historique des collectes automatiques"""
    __tablename__ = 'collectes_donnees'
    
    id = db.Column(db.Integer, primary_key=True)
    source_link_id = db.Column(db.Integer, db.ForeignKey('source_kri_links.id'), nullable=False)
    
    # Données collectées
    valeur = db.Column(db.Float, nullable=False)
    donnees_brutes = db.Column(db.JSON)  # Données originales pour audit
    metadonnees = db.Column(db.JSON)  # Métadonnées de la collecte
    
    # Statut de la collecte
    statut = db.Column(db.String(50), default='succes')  # succes, erreur, avertissement
    message = db.Column(db.Text)  # Message d'erreur ou d'avertissement
    
    # Dates
    date_collecte = db.Column(db.DateTime, default=datetime.utcnow)
    date_valeur = db.Column(db.DateTime)  # Date à laquelle la valeur est valide
    
    # Relations
    source_link = db.relationship('SourceKRILink', back_populates='collectes')
    
    # Créer une mesure KRI associée
    mesure_kri_id = db.Column(db.Integer, db.ForeignKey('mesure_kri.id'), nullable=True)
    mesure_kri = db.relationship('MesureKRI', backref='collecte_source')
    
    def creer_mesure_kri(self):
        """Crée une mesure KRI à partir de cette collecte"""
        if self.mesure_kri_id:
            return self.mesure_kri
        
        from models import MesureKRI
        
        mesure = MesureKRI(
            kri_id=self.source_link.kri_id,
            valeur=self.valeur,
            date_mesure=self.date_valeur or self.date_collecte,
            commentaire=f"Collecte auto: {self.source_link.source.nom}",
            created_by=self.source_link.source.created_by,
            client_id=self.source_link.kri.client_id
        )
        db.session.add(mesure)
        db.session.flush()
        self.mesure_kri_id = mesure.id
        return mesure


class TransformateurDonnee(db.Model):
    """Transformateurs de données personnalisables"""
    __tablename__ = 'transformateurs_donnees'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    
    TYPE_TRANSFORM = [
        ('formule', 'Formule mathématique'),
        ('python', 'Script Python'),
        ('moyenne', 'Moyenne mobile'),
        ('somme', 'Somme'),
        ('comptage', 'Comptage'),
        ('extraction', 'Extraction JSON'),
        ('agregation', 'Agrégation temporelle'),
        ('normalisation', 'Normalisation')
    ]
    type_transform = db.Column(db.String(50), nullable=False)
    
    # Code ou configuration
    code = db.Column(db.Text)  # Pour les scripts Python
    config = db.Column(db.JSON, default={})  # Pour les formules
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    createur = db.relationship('User', foreign_keys=[created_by])
    
    def appliquer(self, donnees, **kwargs):
        """Applique la transformation aux données"""
        if self.type_transform == 'formule':
            return self._appliquer_formule(donnees, **kwargs)
        elif self.type_transform == 'moyenne':
            return self._appliquer_moyenne(donnees, **kwargs)
        elif self.type_transform == 'somme':
            return sum(donnees) if isinstance(donnees, (list, tuple)) else donnees
        elif self.type_transform == 'comptage':
            return len(donnees) if isinstance(donnees, (list, tuple)) else 1
        return donnees
    
    def _appliquer_formule(self, donnees, **kwargs):
        """Applique une formule mathématique"""
        try:
            contexte = {'donnees': donnees, **kwargs}
            return eval(self.config.get('formule', 'donnees'), {"__builtins__": {}}, contexte)
        except Exception as e:
            raise ValueError(f"Erreur formule: {e}")
    
    def _appliquer_moyenne(self, donnees, **kwargs):
        """Calcule la moyenne"""
        if not isinstance(donnees, (list, tuple)):
            return donnees
        return sum(donnees) / len(donnees) if donnees else 0


class AlerteCollecte(db.Model):
    """Alertes liées aux collectes"""
    __tablename__ = 'alertes_collecte'
    
    id = db.Column(db.Integer, primary_key=True)
    collecte_id = db.Column(db.Integer, db.ForeignKey('collectes_donnees.id'), nullable=False)
    type_alerte = db.Column(db.String(50))  # anomalie, seuil, erreur
    niveau = db.Column(db.String(20))  # info, warning, danger
    message = db.Column(db.Text)
    traitee = db.Column(db.Boolean, default=False)
    traitee_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    traitee_le = db.Column(db.DateTime)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    collecte = db.relationship('CollecteDonnee', backref='alertes')
    traiteur = db.relationship('User', foreign_keys=[traitee_par])


# ============================================
# MODULE QUALITÉ - PLAN D'ASSURANCE QUALITÉ
# ============================================
# ============================================
# FICHIERS PLAN QUALITÉ (À PLACER AVANT PlanQualiteFonction)
# ============================================

class FichierPlanQualite(db.Model):
    """Fichiers attachés à un plan qualité"""
    __tablename__ = 'fichiers_plan_qualite'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Liaison
    plan_qualite_id = db.Column(db.Integer, db.ForeignKey('plans_qualite_fonction.id'), nullable=False)
    
    # Informations fichier
    nom_fichier = db.Column(db.String(255), nullable=False)
    nom_unique = db.Column(db.String(255), nullable=False, unique=True)
    chemin_fichier = db.Column(db.String(500), nullable=False)
    type_fichier = db.Column(db.String(255), nullable=False)
    taille = db.Column(db.Integer, nullable=False)
    
    # Métadonnées
    categorie = db.Column(db.String(50), default='document')
    description = db.Column(db.String(500), nullable=True)
    
    # Audit
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Relations
    plan_qualite = db.relationship('PlanQualiteFonction', back_populates='fichiers')
    uploader = db.relationship('User', foreign_keys=[uploaded_by])
    
    def __repr__(self):
        return f'<FichierPlanQualite {self.nom_fichier}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'nom_fichier': self.nom_fichier,
            'type_fichier': self.type_fichier,
            'taille': self.taille,
            'taille_formatee': self.get_taille_formatee(),
            'categorie': self.categorie,
            'description': self.description,
            'uploaded_at': self.uploaded_at.strftime('%d/%m/%Y %H:%M') if self.uploaded_at else '',
            'uploader': self.uploader.username if self.uploader else 'Inconnu'
        }
    
    def get_taille_formatee(self):
        if self.taille < 1024:
            return f"{self.taille} o"
        elif self.taille < 1024 * 1024:
            return f"{self.taille / 1024:.1f} Ko"
        else:
            return f"{self.taille / (1024 * 1024):.1f} Mo"


# ============================================
# PLAN QUALITÉ FONCTION (APRÈS FichierPlanQualite)
# ============================================

# ============================================
# MODULE QUALITÉ - PLAN D'ASSURANCE QUALITÉ
# VERSION ULTRA-PREMIUM - DÉPASSE LES STANDARDS BIG FOUR
# ============================================

class PlanQualiteFonction(db.Model):
    """Plan d'assurance et d'amélioration qualité - Version Ultra-Premium
    Conforme aux standards : ISO 9001:2025, COSO ERM, CMMI 3.0, EFQM 2025, IATF 16949, AS9100D
    """
    __tablename__ = 'plans_qualite_fonction'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_plans_qualite_fonction_client_reference'),)

    id = db.Column(db.Integer, primary_key=True)
    
    # ============================================
    # 1. IDENTIFICATION AVANCÉE
    # ============================================
    reference = db.Column(db.String(50), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    version = db.Column(db.String(20), default='1.0')
    statut_version = db.Column(db.String(20), default='brouillon')  # brouillon, en_relecture, approuve, valide, archive
    
    # Hiérarchie organisationnelle
    pole_id = db.Column(db.Integer, db.ForeignKey('poles.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=True)
    
    # ============================================
    # 2. PÉRIMÈTRE ET DÉLAIS (ISO 9001:2025)
    # ============================================
    date_debut = db.Column(db.Date, nullable=False)
    date_fin = db.Column(db.Date, nullable=False)
    annee_exercice = db.Column(db.Integer, nullable=False)
    periode_revue = db.Column(db.String(50), default='annuelle')  # annuelle, semestrielle, trimestrielle
    
    # ============================================
    # 3. ASSURANCE QUALITÉ (PRÉVENTIF) - ISO 9001:2025 Section 8
    # ============================================
    procedures_applicables = db.Column(db.Text, nullable=True)
    frequence_controles = db.Column(db.String(50), default='mensuel')
    responsable_conformite_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    documents_reference = db.Column(db.Text, nullable=True)
    controles_cles = db.Column(db.Text, nullable=True)
    niveau_maturite = db.Column(db.String(10), default='3')
    
    # NOUVEAU: Plan de contrôle qualité (IATF 16949)
    plan_controle = db.Column(db.JSON, default={
        'points_controle': [],
        'frequence': 'quotidienne',
        'methodes': [],
        'criteres_acceptation': [],
        'responsables': []
    })
    
    # NOUVEAU: Cartographie des processus qualité (ISO 9001:2025)
    processus_qualite = db.Column(db.JSON, default={
        'processus_metiers': [],
        'processus_support': [],
        'processus_pilotage': [],
        'interactions': []
    })
    
    # ============================================
    # 4. AMÉLIORATION QUALITÉ (CORRECTIF) - ISO 9001:2025 Section 10
    # ============================================
    objectifs_qualite = db.Column(db.JSON, default=[])
    indicateurs_cles = db.Column(db.JSON, default=[])
    
    # NOUVEAU: Plan d'amélioration continue (PDCA)
    plan_amelioration = db.Column(db.JSON, default={
        'cycle_pdca': [],
        'actions_amelioration': [],
        'innovations': [],
        'benchmarking': []
    })
    
    # NOUVEAU: Actions correctives et préventives (CAPA)
    actions_capa = db.Column(db.JSON, default={
        'correctives': [],
        'preventives': [],
        'efficacite': [],
        'delais': []
    })
    
    # ============================================
    # 5. REVUE ET AUDIT - ISO 19011:2025
    # ============================================
    date_prochaine_revue = db.Column(db.Date, nullable=True)
    date_derniere_revue = db.Column(db.Date, nullable=True)
    responsable_revue_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # NOUVEAU: Programme d'audit qualité
    programme_audit = db.Column(db.JSON, default={
        'audits_prevus': [],
        'audits_realises': [],
        'non_conformites': [],
        'observations': [],
        'points_forts': []
    })
    
    # NOUVEAU: Revue de direction (ISO 9001:2025 Section 9.3)
    revues_direction = db.Column(db.JSON, default={
        'ordre_jour': [],
        'participants': [],
        'decisions': [],
        'actions': [],
        'suivi': []
    })
    
    # ============================================
    # 6. GESTION DES RISQUES QUALITÉ (COSO ERM + ISO 31000)
    # ============================================
    
    # (Colonne « risques_qualite » retirée : elle était masquée par la propriété risques_qualite
    #  définie plus bas — SQLAlchemy ne l'a jamais enregistrée. La propriété, qui lit la cartographie
    #  des risques qualité, reste la seule source.)
    
    # NOUVEAU: Matrice d'appétence au risque
    apetence_risque = db.Column(db.JSON, default={
        'seuil_tolerance': 0.1,
        'seuil_critique': 0.3,
        'seuil_inacceptable': 0.5,
        'categories': []
    })
    
    # NOUVEAU: Plans de mitigation
    plans_mitigation = db.Column(db.JSON, default=[])
    
    # ============================================
    # 7. INDICATEURS DE PERFORMANCE (KPI & KRI)
    # ============================================
    
    # NOUVEAU: Tableau de bord stratégique (Balanced Scorecard)
    balanced_scorecard = db.Column(db.JSON, default={
        'financier': [],
        'clients': [],
        'processus_internes': [],
        'apprentissage': []
    })
    
    # NOUVEAU: Indicateurs avancés (IA/ML)
    indicateurs_ia = db.Column(db.JSON, default={
        'predictions': [],
        'alertes_precoces': [],
        'tendances': [],
        'anomalies': []
    })
    
    # NOUVEAU: Benchmarking sectoriel
    benchmarking = db.Column(db.JSON, default={
        'secteur': '',
        'meilleures_pratiques': [],
        'ecarts': [],
        'objectifs': []
    })
    
    # ============================================
    # 8. DOCUMENTS MAÎTRISÉS (ISO 9001:2025 Section 7.5)
    # ============================================
    
    # NOUVEAU: Système documentaire qualité
    systeme_documentaire = db.Column(db.JSON, default={
        'manuel_qualite': '',
        'procedures': [],
        'instructions': [],
        'enregistrements': [],
        'versions': []
    })
    
    # NOUVEAU: Gestion des versions (ISO 9001:2025)
    gestion_versions = db.Column(db.JSON, default={
        'historique': [],
        'modifications': [],
        'approbations': [],
        'diffusions': []
    })
    
    # ============================================
    # 9. COMPÉTENCES ET FORMATION (ISO 9001:2025 Section 7.2)
    # ============================================
    
    # NOUVEAU: Matrice des compétences qualité
    competences_qualite = db.Column(db.JSON, default={
        'exigences': [],
        'acquis': [],
        'ecarts': [],
        'plans_formation': []
    })
    
    # NOUVEAU: Certifications qualité
    certifications = db.Column(db.JSON, default={
        'certifications_obtenues': [],
        'certifications_ visees': [],
        'validites': [],
        'auditeurs': []
    })
    
    # ============================================
    # 10. SATISFACTION CLIENT (ISO 9001:2025 Section 9.1.2)
    # ============================================
    
    # NOUVEAU: Enquêtes de satisfaction
    satisfaction_client = db.Column(db.JSON, default={
        'enquetes': [],
        'taux_satisfaction': 0,
        'reclamations': [],
        'actions': []
    })
    
    # NOUVEAU: Gestion des réclamations
    gestion_reclamations = db.Column(db.JSON, default={
        'reclamations_recues': [],
        'traitees': [],
        'delais': [],
        'satisfaction': []
    })
    
    # ============================================
    # 11. VEILLE NORMATIVE ET RÉGLEMENTAIRE
    # ============================================
    
    # NOUVEAU: Conformité réglementaire
    conformite_reglementaire = db.Column(db.JSON, default={
        'exigences_legales': [],
        'exigences_reglementaires': [],
        'statut_conformite': [],
        'actions_mise_conformite': []
    })
    
    # NOUVEAU: Normes applicables
    normes_applicables = db.Column(db.JSON, default={
        'normes_actives': [],
        'normes_futures': [],
        'ecarts': [],
        'plan_migration': []
    })
    
    # ============================================
    # 12. MANAGEMENT ENVIRONNEMENTAL (ISO 14001)
    # ============================================
    
    # NOUVEAU: Aspects environnementaux
    aspects_environnementaux = db.Column(db.JSON, default={
        'impacts': [],
        'maitrise': [],
        'objectifs': [],
        'performances': []
    })
    
    # NOUVEAU: Développement durable (RSE/ESG)
    responsabilite_societale = db.Column(db.JSON, default={
        'engagements': [],
        'indicateurs_esg': [],
        'rapports': [],
        'certifications': []
    })
    
    # ============================================
    # 13. INNOVATION ET TRANSFORMATION DIGITALE
    # ============================================
    
    # NOUVEAU: Feuille de route innovation
    innovation = db.Column(db.JSON, default={
        'projets_innovation': [],
        'budget_rd': 0,
        'partenariats': [],
        'brevets': []
    })
    
    # NOUVEAU: Transformation digitale
    transformation_digitale = db.Column(db.JSON, default={
        'initiatives_digitale': [],
        'automatisation': [],
        'ia_ml': [],
        'industrie_4_0': []
    })
    
    # ============================================
    # 14. GESTION DES CRISES ET CONTINUITÉ (ISO 22301)
    # ============================================
    
    # NOUVEAU: Plan de continuité qualité
    continuite_activite = db.Column(db.JSON, default={
        'scenarios_crise': [],
        'plans_reprise': [],
        'exercices': [],
        'retours_experience': []
    })
    
    # NOUVEAU: Gestion des crises qualité
    gestion_crise = db.Column(db.JSON, default={
        'cellules_crise': [],
        'protocoles': [],
        'communications': [],
        'retours': []
    })
    
    # ============================================
    # 15. PILOTAGE STRATÉGIQUE (EFQM 2025)
    # ============================================
    
    # NOUVEAU: Vision et stratégie qualité
    vision_strategie = db.Column(db.JSON, default={
        'vision': '',
        'mission': '',
        'valeurs': [],
        'objectifs_strategiques': [],
        'feuille_route': []
    })
    
    # NOUVEAU: Excellence opérationnelle
    excellence_operationnelle = db.Column(db.JSON, default={
        'lean_six_sigma': [],
        'kaizen': [],
        '5S': [],
        'smed': [],
        'tpm': []
    })
    
    # ============================================
    # 16. INTELLIGENCE ARTIFICIELLE (IA/ML) AVANCÉE
    # ============================================
    
    # NOUVEAU: Analyse prédictive qualité
    analyse_prediction = db.Column(db.JSON, default={
        'modeles_ia': [],
        'predictions_conformite': [],
        'detection_anomalies': [],
        'optimisation': []
    })
    
    # NOUVEAU: Recommandations automatiques
    recommandations_ia = db.Column(db.JSON, default={
        'ameliorations': [],
        'optimisations': [],
        'alertes': [],
        'actions_auto': []
    })
    
    # ============================================
    # 17. ÉCONOMIE CIRCULAIRE ET DURABILITÉ
    # ============================================
    
    # NOUVEAU: Économie circulaire
    economie_circulaire = db.Column(db.JSON, default={
        'recyclage': [],
        'reutilisation': [],
        'reduction': [],
        'valorisation': []
    })
    
    # NOUVEAU: Bilan carbone qualité
    bilan_carbone = db.Column(db.JSON, default={
        'empreinte_carbone': 0,
        'objectifs_reduction': [],
        'compensations': [],
        'certifications': []
    })
    
    # ============================================
    # 18. SUPPLY CHAIN QUALITY (IATF 16949)
    # ============================================
    
    # NOUVEAU: Qualité fournisseurs
    qualite_fournisseurs = db.Column(db.JSON, default={
        'evaluations': [],
        'audits_fournisseurs': [],
        'non_conformites_fournisseurs': [],
        'plans_action': []
    })
    
    # NOUVEAU: Logistique qualité
    logistique_qualite = db.Column(db.JSON, default={
        'traçabilité': [],
        'conditionnement': [],
        'transport': [],
        'stockage': []
    })
    
    # ============================================
    # 19. CONFORMITÉ PRODUIT (CE, FDA, etc.)
    # ============================================
    
    # NOUVEAU: Conformité produit/service
    conformite_produit = db.Column(db.JSON, default={
        'certificats': [],
        'homologations': [],
        'essais': [],
        'validations': []
    })
    
    # NOUVEAU: Traçabilité produit
    tracabilite_produit = db.Column(db.JSON, default={
        'lots': [],
        'serie': [],
        'historique': [],
        'rappels': []
    })
    
    # ============================================
    # 20. COMPLIANCE ET ÉTHIQUE
    # ============================================
    
    # NOUVEAU: Programme de conformité
    programme_conformite = db.Column(db.JSON, default={
        'code_conduite': '',
        'chartes': [],
        'formations_ethique': [],
        'alertes': []
    })
    
    # NOUVEAU: Lutte anti-corruption
    anti_corruption = db.Column(db.JSON, default={
        'controles': [],
        'audits': [],
        'formations': [],
        'signalements': []
    })
    
    # ============================================
    # 21. WORKFLOW D'APPROBATION (MULTI-NIVEAUX)
    # ============================================
    
    # NOUVEAU: Approbateurs multiples
    workflow_approbation = db.Column(db.JSON, default={
        'niveaux': [
            {'niveau': 1, 'role': 'responsable_qualite', 'statut': 'pending', 'date': None},
            {'niveau': 2, 'role': 'directeur_qualite', 'statut': 'pending', 'date': None},
            {'niveau': 3, 'role': 'comite_qualite', 'statut': 'pending', 'date': None},
            {'niveau': 4, 'role': 'direction_generale', 'statut': 'pending', 'date': None}
        ],
        'commentaires': [],
        'historique': []
    })
    
    # ============================================
    # 22. STATUT ET VALIDATION
    # ============================================
    statut = db.Column(db.String(20), default='brouillon')
    est_valide = db.Column(db.Boolean, default=False)
    date_validation = db.Column(db.DateTime, nullable=True)
    valide_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    # Circuit de validation (egalyx/qualite.py) : brouillon → en_relecture → valide (par le valideur désigné)
    valideur_id = db.Column(db.Integer, nullable=True)
    soumis_le = db.Column(db.DateTime, nullable=True)
    soumis_par_id = db.Column(db.Integer, nullable=True)
    motif_renvoi = db.Column(db.Text, nullable=True)
    
    # NOUVEAU: Score de robustesse (0-100)
    score_robustesse = db.Column(db.Integer, default=0)
    
    # NOUVEAU: Niveau de certification
    niveau_certification = db.Column(db.String(20), default='base')  # base, silver, gold, platinum
    
    # ============================================
    # 23. ARCHIVAGE
    # ============================================
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime, nullable=True)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    archive_reason = db.Column(db.String(255), nullable=True)
    
    # NOUVEAU: Archivage intelligent
    retention_politique = db.Column(db.String(50), default='10_ans')  # 5_ans, 10_ans, permanent
    purge_auto = db.Column(db.Boolean, default=False)
    purge_date = db.Column(db.Date, nullable=True)
    
    # ============================================
    # 24. AUDIT ET MÉTADONNÉES
    # ============================================
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    updated_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # NOUVEAU: Temps de cycle
    temps_creation = db.Column(db.Float, default=0)  # secondes
    temps_validation = db.Column(db.Float, default=0)  # secondes
    temps_moyen_revue = db.Column(db.Float, default=0)  # jours
    
    # ============================================
    # 25. MULTI-TENANT
    # ============================================
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # ============================================
    # 26. RELATIONS
    # ============================================
    pole = db.relationship('Pole', foreign_keys=[pole_id])
    direction = db.relationship('Direction', foreign_keys=[direction_id])
    service = db.relationship('Service', foreign_keys=[service_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    updateur = db.relationship('User', foreign_keys=[updated_by])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    validateur = db.relationship('User', foreign_keys=[valide_par_id])
    responsable_conformite = db.relationship('User', foreign_keys=[responsable_conformite_id])
    responsable_revue = db.relationship('User', foreign_keys=[responsable_revue_id])
    
    actions_amelioration = db.relationship('ActionAmeliorationQualite', back_populates='plan_qualite', lazy=True)
    fichiers = db.relationship('FichierPlanQualite', back_populates='plan_qualite', lazy=True, cascade='all, delete-orphan')
    
    # NOUVEAU: Relations avancées
    non_conformites = db.relationship('NonConformite', back_populates='plan_qualite', lazy=True)
    audits_qualite = db.relationship('AuditQualite', back_populates='plan_qualite', lazy=True)
    formations = db.relationship('FormationQualite', back_populates='plan_qualite', lazy=True)
    reunions = db.relationship('ReunionQualite', back_populates='plan_qualite', lazy=True)
    
    # ============================================
    # 27. PROPRIÉTÉS CALCULÉES
    # ============================================
    # Ces méthodes devraient déjà être présentes dans votre modèle actuel :
    def calculer_progression(self):
        """Calcule la progression du plan basée sur les actions d'amélioration"""
        if not self.actions_amelioration:
            return 0
        total = len(self.actions_amelioration)
        if total == 0:
            return 0
        terminees = sum(1 for a in self.actions_amelioration if a.statut == 'terminee')
        return round((terminees / total) * 100, 1)

    def get_statut_css(self):
        """Retourne la classe CSS pour le statut"""
        if self.is_archived:
            return 'secondary'
        elif self.statut == 'actif':
            return 'success'
        elif self.statut == 'brouillon':
            return 'warning'
        elif self.statut == 'clos':
            return 'info'
        elif self.statut == 'annule':
            return 'danger'
        return 'secondary'
    
    @property
    def score_robustesse_calcule(self):
        """Calcule le score de robustesse du plan qualité (0-100)"""
        score = 0
        total = 0
        
        # 1. Structure (20%)
        if self.procedures_applicables:
            score += 5
        if self.controles_cles:
            score += 5
        if self.objectifs_qualite:
            score += 5
        if self.indicateurs_cles:
            score += 5
        total += 20
        
        # 2. Maturité (20%)
        try:
            niveau = int(self.niveau_maturite or 3)
            score += niveau * 4
            total += 20
        except:
            score += 12
            total += 20
        
        # 3. Actions (20%)
        total_actions = len(self.actions_amelioration) if self.actions_amelioration else 0
        if total_actions > 0:
            terminees = sum(1 for a in self.actions_amelioration if a.statut == 'terminee')
            score += (terminees / total_actions) * 20
        total += 20
        
        # 4. Revue (15%)
        if self.date_derniere_revue:
            score += 7.5
        if self.date_prochaine_revue and self.date_prochaine_revue > _aujourdhui():
            score += 7.5
        total += 15
        
        # 5. Validation (15%)
        if self.est_valide:
            score += 15
        total += 15
        
        # 6. Documents (10%)
        if self.fichiers and len(self.fichiers) > 0:
            score += min(10, len(self.fichiers))
        total += 10
        
        return round((score / total) * 100, 1) if total > 0 else 0
    
    @property
    def niveau_maturite_libelle(self):
        niveaux = {
            '1': 'Initial - Processus non maîtrisés',
            '2': 'Répétable - Dépend de l\'expérience',
            '3': 'Défini - Standardisé et documenté',
            '4': 'Géré - Mesuré et contrôlé',
            '5': 'Optimisé - Amélioration continue IA'
        }
        return niveaux.get(self.niveau_maturite, 'Non défini')
    
    @property
    def statut_validation_etapes(self):
        """Retourne l'état d'avancement de la validation"""
        etapes = []
        
        # Étape 1: Rédaction
        if self.created_at:
            etapes.append({'nom': 'Rédaction', 'statut': 'complete', 'date': self.created_at})
        else:
            etapes.append({'nom': 'Rédaction', 'statut': 'pending'})
        
        # Étape 2: Relecture
        if self.updated_at and self.updated_at != self.created_at:
            etapes.append({'nom': 'Relecture', 'statut': 'complete', 'date': self.updated_at})
        else:
            etapes.append({'nom': 'Relecture', 'statut': 'en_cours' if self.statut != 'brouillon' else 'pending'})
        
        # Étape 3: Approbation
        if self.est_valide and self.date_validation:
            etapes.append({'nom': 'Approbation', 'statut': 'complete', 'date': self.date_validation})
        else:
            etapes.append({'nom': 'Approbation', 'statut': 'en_cours' if self.statut == 'actif' else 'pending'})
        
        # Étape 4: Diffusion
        if self.is_archived:
            etapes.append({'nom': 'Archivage', 'statut': 'complete', 'date': self.archived_at})
        elif self.est_valide:
            etapes.append({'nom': 'Diffusion', 'statut': 'en_cours'})
        else:
            etapes.append({'nom': 'Diffusion', 'statut': 'pending'})
        
        return etapes


    def get_statut_revue(self):
        """Retourne le statut de la revue: non_planifie, retard, proche, ok"""
        from datetime import datetime, timedelta  # Import local
        
        if not self.date_prochaine_revue:
            return 'non_planifie'
        
        today = _aujourdhui()
        if self.date_prochaine_revue < today:
            return 'retard'
        elif self.date_prochaine_revue <= today + timedelta(days=30):
            return 'proche'
        else:
            return 'ok'
    
    def get_jours_restants_revue(self):
        """Retourne le nombre de jours restants avant la revue"""
        if not self.date_prochaine_revue:
            return None
        
        today = _aujourdhui()
        if self.date_prochaine_revue < today:
            return - (today - self.date_prochaine_revue).days
        else:
            return (self.date_prochaine_revue - today).days
        
    def get_niveau_maturite_label(self):
        """Retourne le libellé du niveau de maturité"""
        niveaux = {
            '1': 'Initial',
            '2': 'Répétable',
            '3': 'Défini',
            '4': 'Géré',
            '5': 'Optimisé'
        }
        return niveaux.get(self.niveau_maturite, 'Non défini')

    @property
    def risques_qualite(self):
        """Récupère tous les risques qualité de la cartographie pour ce plan"""
        from models import CartographieRisqueFonction
        
        risques = CartographieRisqueFonction.query.filter_by(
            client_id=self.client_id
        ).all()
        
        return [
            {
                'id': r.id,
                'zone': r.zone_risque_majeur,
                'pole': r.pole,
                'direction': r.direction,
                'impact': r.impact,
                'probabilite': r.probabilite,
                'niveau_maitrise': r.niveau_maitrise,
                'typologie': r.typologie_risque,
                'niveau': r.get_niveau_risque()[0],
                'couleur': r.get_niveau_risque()[1],
                'score': r.get_score_qualite(),
                'controles': {
                    'niveau_1': r.niveau_1,
                    'niveau_2': r.niveau_2,
                    'niveau_3': r.niveau_3
                },
                'annee': r.annee
            }
            for r in risques
        ]
    
    @property
    def statistiques_risques(self):
        """Statistiques sur les risques qualité"""
        risques = self.risques_qualite
        
        if not risques:
            return {
                'total': 0,
                'critiques': 0,
                'elevés': 0,
                'moyens': 0,
                'faibles': 0,
                'score_moyen': 0
            }
        
        return {
            'total': len(risques),
            'critiques': len([r for r in risques if r['niveau'] == 'Critique']),
            'elevés': len([r for r in risques if r['niveau'] == 'Élevé']),
            'moyens': len([r for r in risques if r['niveau'] == 'Moyen']),
            'faibles': len([r for r in risques if r['niveau'] == 'Faible']),
            'score_moyen': round(sum(r['score'] for r in risques) / len(risques), 1) if risques else 0
        }
    @property
    def indicateurs_performance(self):
        """Retourne les indicateurs de performance calculés"""
        actions = self.actions_amelioration if self.actions_amelioration else []
        total_actions = len(actions)
        
        if total_actions == 0:
            taux_realisation = 0
            taux_efficacite = 0
        else:
            terminees = sum(1 for a in actions if a.statut == 'terminee')
            taux_realisation = round((terminees / total_actions) * 100, 1)
            
            # Calcul de l'efficacité basé sur les commentaires de réalisation
            avec_commentaire = sum(1 for a in actions if a.commentaire_realisation)
            taux_efficacite = round((avec_commentaire / total_actions) * 100, 1)
        
        return {
            'taux_realisation': taux_realisation,
            'taux_efficacite': taux_efficacite,
            'nb_actions': total_actions,
            'nb_terminees': sum(1 for a in actions if a.statut == 'terminee'),
            'nb_en_cours': sum(1 for a in actions if a.statut == 'en_cours'),
            'nb_retard': sum(1 for a in actions if a.est_en_retard()),
            'score_global': self.calculer_progression()
        }
    
    @property
    def synthese_audit(self):
        """Synthèse des audits qualité"""
        audits = self.audits_qualite if hasattr(self, 'audits_qualite') else []
        
        return {
            'nb_audits_realises': len([a for a in audits if a.date_realise]),
            'nb_non_conformites': sum(a.nb_non_conformites for a in audits if a.date_realise),
            'taux_conformite': round(sum(a.taux_conformite for a in audits if a.date_realise) / max(len([a for a in audits if a.date_realise]), 1), 1),
            'dernier_audit': max([a.date_realise for a in audits if a.date_realise]) if audits else None
        }
    
    @property
    def conformite_normes(self):
        """Vérifie la conformité aux principales normes"""
        conformite = {
            'iso_9001': {'conforme': False, 'details': []},
            'iso_19011': {'conforme': False, 'details': []},
            'coso_erm': {'conforme': False, 'details': []},
            'cmmi': {'conforme': False, 'details': []}
        }
        
        # ISO 9001:2025 - Section 7.1 Ressources
        if self.responsable_conformite_id and self.responsable_conformite:
            conformite['iso_9001']['conforme'] = True
            conformite['iso_9001']['details'].append('Responsable conformité assigné')
        
        # ISO 9001:2025 - Section 7.5 Informations documentées
        if self.fichiers and len(self.fichiers) > 0:
            conformite['iso_9001']['details'].append(f'{len(self.fichiers)} documents maîtrisés')
        
        # ISO 9001:2025 - Section 9 Performance evaluation
        if self.indicateurs_cles and len(self.indicateurs_cles) > 0:
            conformite['iso_9001']['details'].append(f'{len(self.indicateurs_cles)} indicateurs de performance')
        
        # ISO 19011:2025 - Audit
        if self.date_prochaine_revue and self.responsable_revue_id:
            conformite['iso_19011']['conforme'] = True
            conformite['iso_19011']['details'].append('Programme d\'audit défini')
        
        # COSO ERM
        if hasattr(self, 'risques_qualite') and self.risques_qualite:
            conformite['coso_erm']['conforme'] = True
            conformite['coso_erm']['details'].append('Cartographie des risques qualité')
        
        # CMMI
        try:
            niveau = int(self.niveau_maturite or 3)
            if niveau >= 3:
                conformite['cmmi']['conforme'] = True
                conformite['cmmi']['details'].append(f'Niveau de maturité {niveau}')
        except:
            pass
        
        return conformite
    
    @property
    def roadmap_amelioration(self):
        """Feuille de route d'amélioration continue - Version DYNAMIQUE"""
        actions = []
        
        # Analyser les lacunes du plan
        if not self.responsable_conformite_id:
            actions.append("👉 Assigner un responsable conformité")
        
        if not self.date_prochaine_revue:
            actions.append("👉 Planifier la prochaine revue du plan")
        
        if not self.objectifs_qualite or len(self.objectifs_qualite) == 0:
            actions.append("👉 Définir des objectifs qualité SMART")
        
        if not self.indicateurs_cles or len(self.indicateurs_cles) == 0:
            actions.append("👉 Mettre en place des indicateurs KPI")
        
        if self.niveau_maturite and int(self.niveau_maturite) < 3:
            actions.append(f"👉 Améliorer le niveau de maturité ({self.niveau_maturite}/5 → 3/5)")
        
        # Compter les actions en retard
        actions_retard = sum(1 for a in self.actions_amelioration if a.est_en_retard())
        if actions_retard > 0:
            actions.append(f"👉 Traiter {actions_retard} action(s) en retard")
        
        # Compter les actions non terminées
        actions_non_terminees = sum(1 for a in self.actions_amelioration if a.statut != 'terminee')
        if actions_non_terminees > 0:
            actions.append(f"👉 Avancer sur {actions_non_terminees} action(s) en cours")
        
        # Construire la roadmap
        return {
            'prioritaire': [a for a in actions if '👉' in a][:3],
            'court_terme': [
                'Finaliser la documentation des procédures',
                'Former les équipes aux nouveaux processus'
            ] + ([f"⚡ {a.replace('👉 ', '')}" for a in actions[:2]] if actions else []),
            'moyen_terme': [
                'Automatiser les contrôles qualité',
                'Mettre en place le tableau de bord IA'
            ],
            'long_terme': [
                'Certification ISO 9001:2025',
                'Intégration complète des indicateurs prédictifs'
            ],
            'actions_urgentes': actions[:3] if actions else []
        }
    
    # ============================================
    # 28. MÉTHODES AVANCÉES
    # ============================================
    
    def calculer_robustesse(self):
        """Calcule et met à jour le score de robustesse"""
        self.score_robustesse = self.score_robustesse_calcule
        return self.score_robustesse
    
    def get_niveau_certification_recommande(self):
        """Retourne le niveau de certification recommandé"""
        if self.score_robustesse >= 90:
            return 'platinum'
        elif self.score_robustesse >= 75:
            return 'gold'
        elif self.score_robustesse >= 60:
            return 'silver'
        else:
            return 'base'
    
    def evaluer_conformite(self, norme='iso_9001'):
        """Évalue la conformité à une norme spécifique"""
        conformite = self.conformite_normes
        return conformite.get(norme, {'conforme': False, 'details': []})

    @property
    def score_robustesse_calcule(self):
        """Calcule le score de robustesse (0-100)"""
        score = 0
        total = 0
        
        # Structure (20%)
        if self.procedures_applicables:
            score += 5
        if self.controles_cles:
            score += 5
        if self.objectifs_qualite:
            score += 5
        if self.indicateurs_cles:
            score += 5
        total += 20
        
        # Maturité (20%)
        try:
            niveau = int(self.niveau_maturite or 3)
            score += niveau * 4
            total += 20
        except:
            score += 12
            total += 20
        
        # Actions (20%)
        total_actions = len(self.actions_amelioration) if self.actions_amelioration else 0
        if total_actions > 0:
            terminees = sum(1 for a in self.actions_amelioration if a.statut == 'terminee')
            score += (terminees / total_actions) * 20
        total += 20
        
        # Revue (15%)
        if self.date_derniere_revue:
            score += 7.5
        if self.date_prochaine_revue and self.date_prochaine_revue > _aujourdhui():
            score += 7.5
        total += 15
        
        # Validation (15%)
        if self.est_valide:
            score += 15
        total += 15
        
        # Documents (10%)
        if hasattr(self, 'fichiers') and self.fichiers and len(self.fichiers) > 0:
            score += min(10, len(self.fichiers))
        total += 10
        
        return round((score / total) * 100, 1) if total > 0 else 0
    
    @property
    def indicateurs_performance(self):
        """Retourne les indicateurs de performance calculés"""
        actions = self.actions_amelioration if self.actions_amelioration else []
        total_actions = len(actions)
        
        if total_actions == 0:
            taux_realisation = 0
            taux_efficacite = 0
            score_global = 0
        else:
            terminees = sum(1 for a in actions if a.statut == 'terminee')
            taux_realisation = round((terminees / total_actions) * 100, 1)
            
            avec_commentaire = sum(1 for a in actions if a.commentaire_realisation)
            taux_efficacite = round((avec_commentaire / total_actions) * 100, 1)
            
            # Score global = moyenne pondérée
            score_global = round((taux_realisation * 0.6 + taux_efficacite * 0.4), 1)
        
        return {
            'taux_realisation': taux_realisation,
            'taux_efficacite': taux_efficacite,
            'nb_actions': total_actions,
            'nb_terminees': sum(1 for a in actions if a.statut == 'terminee'),
            'nb_en_cours': sum(1 for a in actions if a.statut == 'en_cours'),
            'nb_retard': sum(1 for a in actions if hasattr(a, 'est_en_retard') and a.est_en_retard()),
            'score_global': score_global or self.calculer_progression()
        }
    
    def get_niveau_certification_recommande(self):
        """Retourne le niveau de certification recommandé"""
        score = self.score_robustesse_calcule
        if score >= 90:
            return 'platinum'
        elif score >= 75:
            return 'gold'
        elif score >= 60:
            return 'silver'
        else:
            return 'base'
    
    @property
    def conformite_normes(self):
        """Vérifie la conformité aux principales normes"""
        conformite = {
            'iso_9001': {'conforme': False, 'details': []},
            'iso_19011': {'conforme': False, 'details': []},
            'coso_erm': {'conforme': False, 'details': []},
            'cmmi': {'conforme': False, 'details': []}
        }
        
        # ISO 9001:2025
        if self.responsable_conformite_id and self.responsable_conformite:
            conformite['iso_9001']['conforme'] = True
            conformite['iso_9001']['details'].append('Responsable conformité assigné')
        
        if hasattr(self, 'fichiers') and self.fichiers and len(self.fichiers) > 0:
            conformite['iso_9001']['details'].append(f'{len(self.fichiers)} documents maîtrisés')
        
        if self.indicateurs_cles and len(self.indicateurs_cles) > 0:
            conformite['iso_9001']['details'].append(f'{len(self.indicateurs_cles)} indicateurs de performance')
        
        # ISO 19011:2025
        if self.date_prochaine_revue and self.responsable_revue_id:
            conformite['iso_19011']['conforme'] = True
            conformite['iso_19011']['details'].append("Programme d'audit défini")
        
        # COSO ERM
        if hasattr(self, 'risques_qualite') and self.risques_qualite:
            conformite['coso_erm']['conforme'] = True
            conformite['coso_erm']['details'].append('Cartographie des risques qualité')
        
        # CMMI
        try:
            niveau = int(self.niveau_maturite or 3)
            if niveau >= 3:
                conformite['cmmi']['conforme'] = True
                conformite['cmmi']['details'].append(f'Niveau de maturité {niveau}')
        except:
            pass
        
        return conformite
    
    @property
    def roadmap_amelioration(self):
        """Feuille de route d'amélioration continue"""
        return {
            'court_terme': [
                'Finaliser la documentation des procédures',
                'Former les équipes aux nouveaux processus'
            ],
            'moyen_terme': [
                'Automatiser les contrôles qualité',
                'Mettre en place le tableau de bord IA'
            ],
            'long_terme': [
                'Certification ISO 9001:2025',
                'Intégration complète des indicateurs prédictifs'
            ]
        }
    
    def generer_rapport_complet(self):
        """Génère un rapport complet d'évaluation"""
        return {
            'identification': {
                'reference': self.reference,
                'titre': self.titre,
                'version': getattr(self, 'version', '1.0'),
                'statut': self.statut
            },
            'performance': self.indicateurs_performance,
            'robustesse': {
                'score': self.score_robustesse_calcule,
                'niveau_recommande': self.get_niveau_certification_recommande()
            },
            'conformite': self.conformite_normes,
            'amelioration': self.roadmap_amelioration,
            'generated_at': datetime.utcnow().isoformat()
        }
    
    def generer_rapport_complet(self):
        """Génère un rapport complet d'évaluation du plan qualité"""
        return {
            'identification': {
                'reference': self.reference,
                'titre': self.titre,
                'version': self.version,
                'statut': self.statut
            },
            'performance': self.indicateurs_performance,
            'robustesse': {
                'score': self.score_robustesse_calcule,
                'niveau_recommande': self.get_niveau_certification_recommande()
            },
            'conformite': self.conformite_normes,
            'audit': self.synthese_audit,
            'amelioration': self.roadmap_amelioration,
            'validation': self.statut_validation_etapes,
            'generated_at': datetime.utcnow().isoformat()
        }
    
    def __repr__(self):
        return f'<PlanQualite {self.reference}: {self.titre}>'


# ============================================
# MODÈLES COMPLÉMENTAIRES ULTRA-PREMIUM
# ============================================

class NonConformite(db.Model):
    """Non-conformité qualité (ISO 9001:2025 Section 10.2)"""
    __tablename__ = 'non_conformites'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_non_conformites_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    plan_qualite_id = db.Column(db.Integer, db.ForeignKey('plans_qualite_fonction.id'), nullable=False)
    
    # Description
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    cause_racine = db.Column(db.Text)
    gravite = db.Column(db.String(20), default='majeure')
    
    # Traitement
    action_immediate = db.Column(db.Text)
    action_corrective = db.Column(db.Text)
    action_preventive = db.Column(db.Text)
    
    # Efficacité
    verification_efficacite = db.Column(db.Text)
    date_verification = db.Column(db.Date)
    efficace = db.Column(db.Boolean, default=False)
    
    # Clôture
    statut = db.Column(db.String(20), default='ouverte')
    date_ouverture = db.Column(db.DateTime, default=datetime.utcnow)
    date_cloture = db.Column(db.DateTime)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    verifie_par_id = db.Column(db.Integer, nullable=True)          # qui a vérifié l'efficacité
    echeance_traitement = db.Column(db.Date, nullable=True)
    
    # 🔥 AJOUTER CES CHAMPS
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Relations
    plan_qualite = db.relationship('PlanQualiteFonction', back_populates='non_conformites')
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    createur = db.relationship('User', foreign_keys=[created_by])


class AuditQualite(db.Model):
    """Audit qualité (ISO 19011:2025) - Version CORRIGÉE"""
    __tablename__ = 'audits_qualite'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_audits_qualite_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    plan_qualite_id = db.Column(db.Integer, db.ForeignKey('plans_qualite_fonction.id'), nullable=False)
    
    # ============================================
    # 1. INFORMATIONS GÉNÉRALES
    # ============================================
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)  # ← AJOUTER CETTE LIGNE
    type_audit = db.Column(db.String(50), default='interne')
    
    # ============================================
    # 2. PÉRIMÈTRE ET CRITÈRES
    # ============================================
    perimetre = db.Column(db.Text, nullable=True)
    criteres = db.Column(db.Text, nullable=True)
    objectifs_audit = db.Column(db.Text, nullable=True)
    
    # ============================================
    # 3. ÉQUIPE D'AUDIT
    # ============================================
    auditeur_principal_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    equipe_audit = db.Column(db.JSON, default=[])
    expert_technique_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # ============================================
    # 4. GRILLE ASSOCIÉE
    # ============================================
    grille_id = db.Column(db.Integer, db.ForeignKey('grilles_audit_qualite.id'), nullable=True)
    
    # ============================================
    # 5. PLANIFICATION
    # ============================================
    date_prevue = db.Column(db.Date, nullable=True)
    date_debut = db.Column(db.Date, nullable=True)
    date_fin = db.Column(db.Date, nullable=True)
    date_realise = db.Column(db.Date, nullable=True)
    duree_estimee = db.Column(db.Integer, nullable=True)  # en heures
    
    # ============================================
    # 6. RÉSULTATS
    # ============================================
    taux_conformite = db.Column(db.Float, default=0)
    nb_non_conformites = db.Column(db.Integer, default=0)
    nb_observations = db.Column(db.Integer, default=0)
    nb_points_forts = db.Column(db.Integer, default=0)
    nb_opportunites = db.Column(db.Integer, default=0)
    
    # ============================================
    # 7. CONCLUSION ET RECOMMANDATIONS
    # ============================================
    conclusion = db.Column(db.Text, nullable=True)
    recommandations = db.Column(db.JSON, default=[])
    actions_prioritaires = db.Column(db.JSON, default=[])
    
    # ============================================
    # 8. STATUT
    # ============================================
    statut = db.Column(db.String(20), default='planifie')
    niveau_conformite = db.Column(db.String(20), nullable=True)
    
    # ============================================
    # 9. MÉTADONNÉES
    # ============================================
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    
    # ============================================
    # RELATIONS
    # ============================================
    plan_qualite = db.relationship('PlanQualiteFonction', back_populates='audits_qualite')
    auditeur_principal = db.relationship('User', foreign_keys=[auditeur_principal_id])
    expert_technique = db.relationship('User', foreign_keys=[expert_technique_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    grille = db.relationship('GrilleAuditQualite', backref='audits')
    
    def __repr__(self):
        return f'<AuditQualite {self.reference}>'
    
class GrilleAuditQualite(db.Model):
    """Grille d'audit qualité prédéfinie (bibliothèque)"""
    __tablename__ = 'grilles_audit_qualite'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_grilles_audit_qualite_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    updated_at = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    reference = db.Column(db.String(50))
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Type de grille
    type_grille = db.Column(db.String(50), default='processus')  # processus, conformite, systeme
    
    # Questions d'audit (JSON)
    questions = db.Column(db.JSON, default=[])  # [{question, critere, ponderation}]
    
    # Référentiel associé
    referentiel = db.Column(db.String(100))  # ISO 9001, ISO 14001, etc.
    version = db.Column(db.String(20))
    
    # Usage
    nb_utilisations = db.Column(db.Integer, default=0)
    est_active = db.Column(db.Boolean, default=True)
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))

class ReponseAuditQualite(db.Model):
    """Réponses aux questions d'audit qualité"""
    __tablename__ = 'reponses_audit_qualite'
    
    id = db.Column(db.Integer, primary_key=True)
    audit_qualite_id = db.Column(db.Integer, db.ForeignKey('audits_qualite.id'))
    question_id = db.Column(db.Integer)  # ID dans la grille
    question = db.Column(db.Text)
    reponse = db.Column(db.Text)
    conforme = db.Column(db.Boolean, default=False)
    commentaire = db.Column(db.Text)
    preuve = db.Column(db.String(500))  # Lien vers preuve
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class PlanActionAudit(db.Model):
    """Plan d'action spécifique à un audit qualité"""
    __tablename__ = 'plans_action_audit_qualite'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_plans_action_audit_qualite_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    audit_qualite_id = db.Column(db.Integer, db.ForeignKey('audits_qualite.id'))
    reference = db.Column(db.String(50))
    intitule = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Source
    source = db.Column(db.String(50))  # non_conformite, observation, recommandation
    
    # Planification
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_echeance = db.Column(db.Date)
    priorite = db.Column(db.String(20), default='moyenne')
    
    # Suivi
    statut = db.Column(db.String(20), default='a_faire')
    pourcentage_realisation = db.Column(db.Integer, default=0)
    commentaire_realisation = db.Column(db.Text)
    
    # Efficacité
    verification_efficacite = db.Column(db.Text)
    date_verification = db.Column(db.Date)
    efficace = db.Column(db.Boolean, default=False)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))


class FormationQualite(db.Model):
    """Formation qualité (ISO 9001:2025 Section 7.2)"""
    __tablename__ = 'formations_qualite'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_formations_qualite_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    plan_qualite_id = db.Column(db.Integer, db.ForeignKey('plans_qualite_fonction.id'), nullable=False)
    
    # Identification
    intitule = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    objectifs = db.Column(db.JSON, default=[])
    
    # Organisation
    formateur = db.Column(db.String(200))
    participants = db.Column(db.JSON, default=[])
    duree_heures = db.Column(db.Float)
    
    # Dates
    date_formation = db.Column(db.Date)
    date_evaluation = db.Column(db.Date)  # ← AJOUTER CE CHAMP
    
    # Évaluation (CES CHAMPS DOIVENT EXISTER)
    satisfaction_moyenne = db.Column(db.Float, default=0)
    efficacite = db.Column(db.Float, default=0)  # ← Assurez-vous que c'est Float
    commentaires = db.Column(db.Text)  # ← AJOUTER CE CHAMP
    
    # Certification
    certification_obtenue = db.Column(db.Boolean, default=False)
    certification_nom = db.Column(db.String(200))
    certification_date = db.Column(db.Date)
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Relations
    plan_qualite = db.relationship('PlanQualiteFonction', back_populates='formations')
    createur = db.relationship('User', foreign_keys=[created_by])


class ReunionQualite(db.Model):
    """Réunion qualité / Revue de direction (ISO 9001:2025 Section 9.3)"""
    __tablename__ = 'reunions_qualite'
    
    id = db.Column(db.Integer, primary_key=True)
    plan_qualite_id = db.Column(db.Integer, db.ForeignKey('plans_qualite_fonction.id'), nullable=False)
    
    # Identification
    titre = db.Column(db.String(200), nullable=False)
    type_reunion = db.Column(db.String(50), default='revue_direction')
    
    # Organisation
    date_reunion = db.Column(db.DateTime, nullable=False)
    duree_minutes = db.Column(db.Integer)
    lieu = db.Column(db.String(200))
    visio_lien = db.Column(db.String(500))
    
    # Participants
    animateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    participants = db.Column(db.JSON, default=[])
    invites = db.Column(db.JSON, default=[])
    absents = db.Column(db.JSON, default=[])
    
    # Contenu
    ordre_jour = db.Column(db.JSON, default=[])
    compte_rendu = db.Column(db.Text)
    presentations = db.Column(db.JSON, default=[])
    
    # Décisions
    decisions = db.Column(db.JSON, default=[])
    actions = db.Column(db.JSON, default=[])
    points_bloquants = db.Column(db.JSON, default=[])
    
    # Suivi
    statut = db.Column(db.String(20), default='planifiee')
    
    # 🔥 AJOUTER CES CHAMPS MANQUANTS
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Relations
    plan_qualite = db.relationship('PlanQualiteFonction', back_populates='reunions')
    animateur = db.relationship('User', foreign_keys=[animateur_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    def __repr__(self):
        return f'<ReunionQualite {self.titre}>'


class CartographieRisqueFonction(db.Model):
    """Cartographie détaillée des risques par fonction d'assurance"""
    __tablename__ = 'cartographie_risques_fonction'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # ============================================
    # IDENTIFICATION
    # ============================================
    pole = db.Column(db.String(100), nullable=False)              # Pôle
    direction = db.Column(db.String(100), nullable=False)         # Direction
    direction_partie_prenante = db.Column(db.String(200))         # Direction partie prenante
    zone_risque_majeur = db.Column(db.String(200), nullable=False) # Zone de Risque majeur
    
    # ============================================
    # ÉVALUATION DU RISQUE
    # ============================================
    impact = db.Column(db.String(50), nullable=False)             # Impact (Fort à éviter, etc.)
    probabilite = db.Column(db.String(50), nullable=False)        # Probabilité (Certain, Probable, Possible)
    niveau_maitrise = db.Column(db.String(50), nullable=False)    # Niveau de maîtrise (Bonne, Faible, Insuffisante)
    typologie_risque = db.Column(db.String(100))                  # Typologie du risque
    
    # ============================================
    # NIVEAUX DE CONTRÔLE
    # ============================================
    niveau_1 = db.Column(db.Text)      # Niveau 1 - Contrôle opérationnel
    niveau_2 = db.Column(db.Text)      # Niveau 2 - Supervision
    niveau_3 = db.Column(db.Text)      # Niveau 3 - Contrôle indépendant
    controle_externe = db.Column(db.Text)  # Contrôle externe (Cours des comptes, DDFIP, etc.)
    controles_prestataires = db.Column(db.Text)  # Contrôles réalisés par prestataires externes
    
    # ============================================
    # HISTORIQUE ET PLANIFICATION
    # ============================================
    anciens_audits = db.Column(db.Text)   # Anciens audits en lien avec le risque
    plan_audit_annuel = db.Column(db.Text) # Plan d'audit annuel
    observations = db.Column(db.Text)      # Observations complémentaires
    
    # ============================================
    # FONCTIONS D'ASSURANCE
    # ============================================
    fonctions_assurance = db.Column(db.String(200))   # Fonctions d'assurance concernées
    pole_audit = db.Column(db.String(100))            # Pôle Audit (IG, etc.)
    pilote = db.Column(db.String(100))                # Pilote de l'action
    
    # ============================================
    # MÉTADONNÉES
    # ============================================
    annee = db.Column(db.Integer, nullable=False)     # Année de la cartographie
    statut = db.Column(db.String(20), default='actif') # actif, archive
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # 🔥 NOUVEAU : Lien avec le plan qualité (COSO ERM)
    plan_qualite_id = db.Column(db.Integer, db.ForeignKey('plans_qualite_fonction.id'), nullable=True)
    
    # Relations
    createur = db.relationship('User', foreign_keys=[created_by])
    
    # 🔥 NOUVELLE RELATION : Lien vers le plan qualité
    plan_qualite = db.relationship('PlanQualiteFonction', backref='risques_cartographie', foreign_keys=[plan_qualite_id])
    
    def __repr__(self):
        return f'<CartographieRisque {self.pole} - {self.zone_risque_majeur}>'
    
    def get_niveau_risque(self):
        """Calcule le niveau de risque global selon méthodologie COSO ERM"""
        # Scores d'impact
        impact_scores = {
            'Très fort à éviter': 5,
            'Fort à éviter': 4, 
            'Modéré': 3,
            'Faible': 2,
            'Très faible': 1
        }
        
        # Scores de probabilité
        probabilite_scores = {
            'Certain': 5,
            'Très probable': 5,
            'Probable': 4,
            'Possible': 3,
            'Peu probable': 2,
            'Très rare': 1
        }
        
        # Scores de maîtrise (inversés car meilleure maîtrise = risque plus faible)
        maitrise_scores = {
            'Excellent': 1,
            'Bonne': 2,
            'Suffisante': 3,
            'Faible': 4,
            'Insuffisante': 5
        }
        
        impact_score = impact_scores.get(self.impact, 3)
        probabilite_score = probabilite_scores.get(self.probabilite, 3)
        maitrise_score = maitrise_scores.get(self.niveau_maitrise, 3)
        
        # Calcul du score (ISO 31000)
        score_brut = impact_score + probabilite_score + maitrise_score
        score = score_brut / 3
        
        # Détermination du niveau
        if score <= 2:
            return 'Faible', 'success'
        elif score <= 3.5:
            return 'Moyen', 'warning'
        elif score <= 4.5:
            return 'Élevé', 'danger'
        else:
            return 'Critique', 'dark'
    
    def get_score_qualite(self):
        """Retourne un score de qualité du risque (0-100) pour COSO ERM"""
        impact_score = {'Très fort à éviter': 100, 'Fort à éviter': 80, 'Modéré': 60, 'Faible': 40, 'Très faible': 20}.get(self.impact, 50)
        probabilite_score = {'Certain': 100, 'Très probable': 90, 'Probable': 70, 'Possible': 50, 'Peu probable': 30, 'Très rare': 10}.get(self.probabilite, 50)
        maitrise_score = {'Excellent': 100, 'Bonne': 75, 'Suffisante': 50, 'Faible': 25, 'Insuffisante': 0}.get(self.niveau_maitrise, 50)
        
        # Moyenne pondérée
        return round((impact_score * 0.4 + probabilite_score * 0.3 + maitrise_score * 0.3), 1)
    
    def to_dict(self):
        """Convertit le risque en dictionnaire pour l'API"""
        niveau, couleur = self.get_niveau_risque()
        return {
            'id': self.id,
            'pole': self.pole,
            'direction': self.direction,
            'zone_risque_majeur': self.zone_risque_majeur,
            'impact': self.impact,
            'probabilite': self.probabilite,
            'niveau_maitrise': self.niveau_maitrise,
            'typologie_risque': self.typologie_risque,
            'niveau': niveau,
            'couleur': couleur,
            'score_qualite': self.get_score_qualite(),
            'annee': self.annee,
            'plan_qualite_id': self.plan_qualite_id,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
        
# ============================================
# ACTIONS AMÉLIORATION QUALITÉ
# ============================================

class ActionAmeliorationQualite(db.Model):
    """Action d'amélioration qualité liée à un plan"""
    __tablename__ = 'actions_amelioration_qualite'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_actions_amelioration_qualite_client_reference'),)

    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    intitule = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    
    plan_qualite_id = db.Column(db.Integer, db.ForeignKey('plans_qualite_fonction.id'), nullable=False)
    
    date_echeance = db.Column(db.Date, nullable=False)
    priorite = db.Column(db.String(20), default='moyenne')
    
    statut = db.Column(db.String(20), default='a_faire')
    pourcentage_realisation = db.Column(db.Integer, default=0)
    commentaire_realisation = db.Column(db.Text, nullable=True)
    
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    non_conformite_id = db.Column(db.Integer, nullable=True)       # action née d'une non-conformité
    audit_qualite_id = db.Column(db.Integer, nullable=True)        # ou d'un audit qualité
    
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime, nullable=True)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Relations
    plan_qualite = db.relationship('PlanQualiteFonction', back_populates='actions_amelioration')
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    
    def __repr__(self):
        return f'<ActionAmelioration {self.reference}: {self.intitule}>'
    
    def est_en_retard(self):
        if self.statut == 'terminee':
            return False
        if self.date_echeance and _aujourdhui() > self.date_echeance:
            return True
        return False

# models.py - Nouveau modèle

# models.py

class AnomalieDetectee(db.Model):
    """
    Anomalie détectée lors d'une exécution de contrôle C2N
    ou d'une campagne de contrôle terrain.
    
    Peut être liée à :
      - une exécution C2N (execution_id)
      - une campagne de contrôle (campagne_id)
    
    Le workflow :
      1. Saisie (statut='a_traiter')
      2. Analyse : confirmée ou écartée
      3. Conversion en NC (statut='convertie_en_nc')
    """
    __tablename__ = 'anomalies_detectees'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # ============================================
    # LIENS (un seul doit être renseigné)
    # ============================================
    execution_id = db.Column(
        db.Integer, 
        db.ForeignKey('execution_controle.id', ondelete='CASCADE'),
        nullable=True,
        index=True
    )
    campagne_id = db.Column(
        db.Integer, 
        db.ForeignKey('campagnes_controle.id', ondelete='CASCADE'),
        nullable=True,
        index=True
    )
    
    # ============================================
    # CONTENU DE L'ANOMALIE
    # ============================================
    motif = db.Column(db.Text, nullable=False)  # Ex: "Facture sans bon de commande"
    description = db.Column(db.Text)             # Détails complémentaires
    element_concerne = db.Column(db.String(200)) # Ex: "FAC-2026-0042", "Dossier 12"
    
    # ============================================
    # CLASSIFICATION
    # ============================================
    criticite = db.Column(db.String(20), default='mineur', index=True)
    # Valeurs : 'mineur', 'majeur', 'critique'
    
    nombre_ecarts = db.Column(db.Integer, default=1)
    
    # ============================================
    # WORKFLOW
    # ============================================
    statut = db.Column(db.String(20), default='a_traiter', index=True)
    # Valeurs : 'a_traiter', 'confirmee', 'ecartee', 'convertie_en_nc'
    
    # ============================================
    # LIEN VERS LA NON-CONFORMITÉ CRÉÉE
    # ============================================
    non_conformite_id = db.Column(
        db.Integer, 
        db.ForeignKey('non_conformites_c2n.id', ondelete='SET NULL'),
        nullable=True,
        index=True
    )
    
    # ============================================
    # ÉCARTEMENT
    # ============================================
    raison_ecartement = db.Column(db.Text)
    ecartee_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_ecartement = db.Column(db.DateTime)
    
    # ============================================
    # MULTI-TENANT + TRACABILITÉ
    # ============================================
    client_id = db.Column(
        db.Integer, 
        db.ForeignKey('clients.id'), 
        nullable=False,
        index=True
    )
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ============================================
    # RELATIONS
    # ============================================
    
    # Liens parents
    execution = db.relationship(
        'ExecutionControle',
        foreign_keys=[execution_id],
        backref=db.backref('anomalies', lazy='dynamic', cascade='all, delete-orphan')
    )
    
    campagne = db.relationship(
        'CampagneControle',
        foreign_keys=[campagne_id],
        backref=db.backref('anomalies', lazy='dynamic', cascade='all, delete-orphan')
    )
    
    # Lien vers la NC créée
    non_conformite = db.relationship(
        'NonConformiteC2N',
        foreign_keys=[non_conformite_id],
        backref=db.backref('anomalie_source', uselist=False)
    )
    
    # Utilisateurs
    createur = db.relationship(
        'User',
        foreign_keys=[created_by],
        backref='anomalies_creees'
    )
    
    ecartee_par = db.relationship(
        'User',
        foreign_keys=[ecartee_par_id],
        backref='anomalies_ecartees'
    )
    
    # ============================================
    # CONTRAINTES
    # ============================================
    __table_args__ = (
        # Un seul parent (execution OU campagne)
        db.CheckConstraint(
            '(execution_id IS NOT NULL AND campagne_id IS NULL) OR '
            '(execution_id IS NULL AND campagne_id IS NOT NULL)',
            name='check_anomalie_parent_unique'
        ),
        # Index composites pour les requêtes fréquentes
        db.Index('ix_anomalie_client_statut', 'client_id', 'statut'),
        db.Index('ix_anomalie_client_criticite', 'client_id', 'criticite'),
    )
    
    # ============================================
    # MÉTHODES D'AFFICHAGE
    # ============================================
    
    def get_criticite_label(self):
        """Retourne le libellé de la criticité"""
        labels = {
            'mineur': '🟡 Mineur',
            'majeur': '🟠 Majeur',
            'critique': '🔴 Critique'
        }
        return labels.get(self.criticite, self.criticite)
    
    def get_criticite_css(self):
        """Retourne la classe CSS pour la criticité"""
        css = {
            'mineur': 'warning',
            'majeur': 'orange',
            'critique': 'danger'
        }
        return css.get(self.criticite, 'secondary')
    
    def get_statut_label(self):
        """Retourne le libellé du statut"""
        labels = {
            'a_traiter': '⏳ À traiter',
            'confirmee': '✅ Confirmée',
            'ecartee': '❌ Écartée',
            'convertie_en_nc': '🔗 Convertie en NC'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        """Retourne la classe CSS pour le statut"""
        css = {
            'a_traiter': 'warning',
            'confirmee': 'info',
            'ecartee': 'secondary',
            'convertie_en_nc': 'success'
        }
        return css.get(self.statut, 'secondary')
    
    def get_parent_type(self):
        """Retourne le type de parent ('execution' ou 'campagne')"""
        if self.execution_id:
            return 'execution'
        elif self.campagne_id:
            return 'campagne'
        return None
    
    def get_parent(self):
        """Retourne l'objet parent (execution ou campagne)"""
        return self.execution or self.campagne
    
    def get_parent_reference(self):
        """Retourne la référence du parent"""
        if self.execution and self.execution.planification:
            return self.execution.planification.reference
        elif self.campagne:
            return self.campagne.reference
        return None
    
    # ============================================
    # MÉTHODES DE WORKFLOW
    # ============================================
    
    def confirmer(self):
        """Confirmer l'anomalie (elle est légitime)"""
        if self.statut != 'a_traiter':
            return False, "Seules les anomalies à traiter peuvent être confirmées"
        
        self.statut = 'confirmee'
        self.updated_at = datetime.utcnow()
        return True, "Anomalie confirmée"
    
    def ecarter(self, user_id, raison):
        """
        Écarter l'anomalie (elle n'est pas légitime)
        
        Args:
            user_id: ID de l'utilisateur qui écarte
            raison: Justification (min 5 caractères)
        """
        if self.statut not in ['a_traiter', 'confirmee']:
            return False, "Cette anomalie a déjà été traitée"
        
        if not raison or len(raison.strip()) < 5:
            return False, "Une raison détaillée est requise (min 5 caractères)"
        
        self.statut = 'ecartee'
        self.raison_ecartement = raison.strip()
        self.ecartee_par_id = user_id
        self.date_ecartement = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        
        return True, "Anomalie écartée"
    
    def convertir_en_nc(self, user_id):
        """
        Convertit l'anomalie en non-conformité C2N
        
        ⚠️ Vérifie que le parent est bien lié à C2N
        """
        if self.statut not in ['a_traiter', 'confirmee']:
            return False, "Cette anomalie a déjà été traitée", None
        
        if self.non_conformite_id:
            return False, "Cette anomalie a déjà une non-conformité liée", None
        
        # Vérifier le parent
        parent = self.get_parent()
        if not parent:
            return False, "Aucun parent (exécution ou campagne) associé", None
        
        # Vérifier le lien C2N selon le type de parent
        if self.execution_id:
            # Cas 1 : anomalie liée à une exécution C2N
            execution = self.execution
            planification = execution.planification if execution else None
            
            if not planification:
                return False, "L'exécution n'a pas de planification associée", None
        
        elif self.campagne_id:
            # Cas 2 : anomalie liée à une campagne
            campagne = self.campagne
            if not campagne.execution_c2n_id:
                return False, (
                    "La campagne n'est pas synchronisée avec C2N. "
                    "Synchronisez-la d'abord."
                ), None
        
        # Créer la NC
        from models import NonConformiteC2N
        
        # Déterminer l'execution_id à utiliser
        if self.execution_id:
            execution_id_for_nc = self.execution_id
        else:
            execution_id_for_nc = self.campagne.execution_c2n_id
        
        # Générer la référence
        count = NonConformiteC2N.query.filter_by(
            client_id=self.client_id
        ).count()
        
        nc = NonConformiteC2N(
            execution_id=execution_id_for_nc,
            reference=f"NC-{count + 1:05d}",
            description=self.motif,
            nombre_ecarts=self.nombre_ecarts,
            niveau_criticite=self.criticite,
            impact=(
                f"Anomalie détectée lors de "
                f"""{"l'exécution du contrôle " + (self.get_parent_reference() or '') if self.execution_id else 'la campagne ' + (self.campagne.reference if self.campagne else '')}"""
            ),
            cause_racine="À analyser",
            statut='ouvert',
            client_id=self.client_id,
            created_by=user_id
        )
        
        db.session.add(nc)
        db.session.flush()  # Pour avoir nc.id
        
        # Mettre à jour l'anomalie
        self.statut = 'convertie_en_nc'
        self.non_conformite_id = nc.id
        self.updated_at = datetime.utcnow()
        
        return True, f"Non-conformité {nc.reference} créée", nc
    
    def reinitialiser(self):
        """Réinitialiser l'anomalie (annuler la conversion ou l'écartement)"""
        # Si une NC est liée, on ne peut pas réinitialiser
        if self.non_conformite_id:
            return False, "Impossible de réinitialiser : une NC est déjà liée"
        
        self.statut = 'a_traiter'
        self.raison_ecartement = None
        self.ecartee_par_id = None
        self.date_ecartement = None
        self.updated_at = datetime.utcnow()
        
        return True, "Anomalie réinitialisée"
    
    # ============================================
    # SÉRIALISATION
    # ============================================
    
    def to_dict(self):
        """Convertit l'anomalie en dictionnaire pour l'API"""
        return {
            'id': self.id,
            'motif': self.motif,
            'description': self.description,
            'element_concerne': self.element_concerne,
            'criticite': self.criticite,
            'criticite_label': self.get_criticite_label(),
            'criticite_css': self.get_criticite_css(),
            'nombre_ecarts': self.nombre_ecarts,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'statut_css': self.get_statut_css(),
            
            # Liens
            'execution_id': self.execution_id,
            'campagne_id': self.campagne_id,
            'parent_type': self.get_parent_type(),
            'parent_reference': self.get_parent_reference(),
            
            # Non-conformité liée
            'non_conformite_id': self.non_conformite_id,
            'non_conformite_reference': (
                self.non_conformite.reference 
                if self.non_conformite else None
            ),
            
            # Écartement
            'raison_ecartement': self.raison_ecartement,
            'ecartee_par': (
                self.ecartee_par.username 
                if self.ecartee_par else None
            ),
            'date_ecartement': (
                self.date_ecartement.isoformat() 
                if self.date_ecartement else None
            ),
            
            # Méta
            'created_by': self.createur.username if self.createur else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }
    
    # ============================================
    # MÉTHODES STATIQUES
    # ============================================
    
    @staticmethod
    def get_stats_for_parent(parent_id, parent_type, client_id):
        """
        Retourne les statistiques des anomalies pour un parent donné
        
        Args:
            parent_id: ID de l'exécution ou de la campagne
            parent_type: 'execution' ou 'campagne'
            client_id: ID du client (multi-tenant)
        """
        query = AnomalieDetectee.query.filter_by(client_id=client_id)
        
        if parent_type == 'execution':
            query = query.filter_by(execution_id=parent_id)
        elif parent_type == 'campagne':
            query = query.filter_by(campagne_id=parent_id)
        else:
            return {
                'total': 0, 'a_traiter': 0, 'confirmees': 0,
                'ecartees': 0, 'converties': 0,
                'mineurs': 0, 'majeurs': 0, 'critiques': 0
            }
        
        anomalies = query.all()
        
        return {
            'total': len(anomalies),
            'a_traiter': len([a for a in anomalies if a.statut == 'a_traiter']),
            'confirmees': len([a for a in anomalies if a.statut == 'confirmee']),
            'ecartees': len([a for a in anomalies if a.statut == 'ecartee']),
            'converties': len([a for a in anomalies if a.statut == 'convertie_en_nc']),
            'mineurs': len([a for a in anomalies if a.criticite == 'mineur']),
            'majeurs': len([a for a in anomalies if a.criticite == 'majeur']),
            'critiques': len([a for a in anomalies if a.criticite == 'critique']),
        }
    
    @staticmethod
    def creer_depuis_execution(execution_id, user_id, client_id, anomalies_data):
        """
        Crée plusieurs anomalies à partir d'un formulaire d'exécution
        
        Args:
            execution_id: ID de l'exécution
            user_id: ID de l'utilisateur créateur
            client_id: ID du client
            anomalies_data: Liste de dicts {motif, criticite, element, ecarts, description}
        
        Returns:
            Liste des anomalies créées
        """
        anomalies_creees = []
        
        for data in anomalies_data:
            motif = (data.get('motif') or '').strip()
            if not motif:
                continue
            
            anomalie = AnomalieDetectee(
                execution_id=execution_id,
                motif=motif,
                description=data.get('description'),
                element_concerne=data.get('element'),
                criticite=data.get('criticite', 'mineur'),
                nombre_ecarts=int(data.get('ecarts', 1)),
                statut='a_traiter',
                client_id=client_id,
                created_by=user_id
            )
            db.session.add(anomalie)
            anomalies_creees.append(anomalie)
        
        return anomalies_creees
    
    @staticmethod
    def creer_depuis_campagne(campagne_id, user_id, client_id, motifs_list):
        """
        Crée des anomalies à partir des motifs d'une campagne
        
        Args:
            campagne_id: ID de la campagne
            user_id: ID de l'utilisateur créateur
            client_id: ID du client
            motifs_list: Liste de chaînes (motifs)
        
        Returns:
            Liste des anomalies créées
        """
        anomalies_creees = []
        
        for motif in motifs_list:
            motif = (motif or '').strip()
            if not motif:
                continue
            
            anomalie = AnomalieDetectee(
                campagne_id=campagne_id,
                motif=motif,
                criticite='mineur',
                nombre_ecarts=1,
                statut='a_traiter',
                client_id=client_id,
                created_by=user_id
            )
            db.session.add(anomalie)
            anomalies_creees.append(anomalie)
        
        return anomalies_creees
    
    def __repr__(self):
        return f'<AnomalieDetectee {self.id}: {self.motif[:40]}>'

class CampagneControle(db.Model):
    """Campagne de contrôle - Fiche de contrôle complète"""
    __tablename__ = 'campagnes_controle'
    
    id = db.Column(db.Integer, primary_key=True)
    date_debut_reelle = db.Column(db.Date, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    
    # ============================================
    # IDENTIFICATION
    # ============================================
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    reference = db.Column(db.String(50), nullable=False)
    
    # Organisation
    pole_id = db.Column(db.Integer, db.ForeignKey('poles.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=True)
    
    # ============================================
    # LIEN VERS CONTROLE_PROCESSUS
    # ============================================
    controle_id = db.Column(db.Integer, db.ForeignKey('controle_processus.id'), nullable=True)
    
    # ============================================
    # DATES ET STATUT
    # ============================================
    date_debut = db.Column(db.Date, nullable=False)
    date_fin = db.Column(db.Date, nullable=False)
    statut = db.Column(db.String(30), default='en_preparation')
    
    # ============================================
    # ACTEURS
    # ============================================
    createur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    valideur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    evaluateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # ============================================
    # VOLUMES PRÉVISIONNELS
    # ============================================
    volume_previsionnel = db.Column(db.Integer, default=0)
    nb_dossiers_prevus = db.Column(db.Integer, default=0)
    nb_dossiers_reglement = db.Column(db.Integer, default=0)
    
    # ============================================
    # RÉSULTATS DU CONTRÔLE
    # ============================================
    nb_dossiers_controles = db.Column(db.Integer, default=0)
    nb_anomalies = db.Column(db.Integer, default=0)
    nb_conformes = db.Column(db.Integer, default=0)
    taux_conformite = db.Column(db.Numeric(5, 2), default=0)
    
    # ============================================
    # LISTES (stockées en JSON)
    # ============================================
    dossiers_reglement_controles = db.Column(db.JSON, default=list)
    motifs_anomalie = db.Column(db.JSON, default=list)
    recommandations = db.Column(db.JSON, default=list)
    
    # ============================================
    # COMMENTAIRES ET CONCLUSIONS
    # ============================================
    commentaire_general = db.Column(db.Text)
    conclusion = db.Column(db.Text)
    actions_correctives = db.Column(db.Text)
    
    # ============================================
    # INTÉGRATION C2N
    # ============================================
    planification_c2n_id = db.Column(db.Integer, db.ForeignKey('planification_controles.id'), nullable=True)
    execution_c2n_id = db.Column(db.Integer, db.ForeignKey('execution_controle.id'), nullable=True)
    a_ete_planifiee_c2n = db.Column(db.Boolean, default=False)
    a_ete_executee_c2n = db.Column(db.Boolean, default=False)
    date_synchronisation_c2n = db.Column(db.DateTime, nullable=True)
    
    # ============================================
    # ARCHIVAGE
    # ============================================
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime, nullable=True)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    archive_reason = db.Column(db.String(255), nullable=True)

    # ===== Circuit de validation (egalyx/circuit_controle.py) =====
    # Ces champs étaient affectés par le code mais n'existaient pas en base : rien n'était enregistré.
    soumis_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_soumission = db.Column(db.DateTime, nullable=True)
    valide_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_validation = db.Column(db.DateTime, nullable=True)
    commentaire_validation = db.Column(db.Text, nullable=True)
    rejete_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_rejet = db.Column(db.DateTime, nullable=True)
    raison_rejet = db.Column(db.Text, nullable=True)
    rouvert_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_rouverture = db.Column(db.DateTime, nullable=True)
    raison_rouverture = db.Column(db.Text, nullable=True)
    historique_actions = db.Column(db.JSON, default=list)
    
    # ============================================
    # AUDIT
    # ============================================
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # ============================================
    # CONTRAINTE UNIQUE COMPOSITE
    # ============================================
    __table_args__ = (
        db.UniqueConstraint('reference', 'client_id', name='uix_campagne_reference_client'),
    )
    
    # ============================================
    # RELATIONS
    # ============================================
    
    # Relations organisationnelles
    pole = db.relationship('Pole', foreign_keys=[pole_id])
    direction = db.relationship('Direction', foreign_keys=[direction_id])
    service = db.relationship('Service', foreign_keys=[service_id])
    
    # Relations utilisateurs
    createur = db.relationship('User', foreign_keys=[createur_id])
    valideur = db.relationship('User', foreign_keys=[valideur_id])
    evaluateur = db.relationship('User', foreign_keys=[evaluateur_id])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    
    # 🔥 RELATION VERS CONTROLE_PROCESSUS - AVEC NOM UNIQUE
    controle = db.relationship(
        'ControleProcessus',
        foreign_keys=[controle_id],
        backref='campagnes_associees',  # ← Nom UNIQUE
        lazy=True
    )
    
    # Relations fichiers
    fichiers = db.relationship('FichierCampagneControle', back_populates='campagne', lazy=True, cascade='all, delete-orphan')
    
    # Relations C2N
    planification_c2n = db.relationship('PlanificationControle', foreign_keys=[planification_c2n_id])
    execution_c2n = db.relationship('ExecutionControle', foreign_keys=[execution_c2n_id])
    
    # ============================================
    # MÉTHODES STATIQUES
    # ============================================
    
    @staticmethod
    def generer_reference(client_id):
        from datetime import datetime
        annee = datetime.now().year
        prefixe = f"CAMP-{annee}-"
        
        count = CampagneControle.query.filter(
            CampagneControle.reference.like(f'{prefixe}%'),
            CampagneControle.client_id == client_id
        ).count()
        
        return f"{prefixe}{(count + 1):04d}"
    
    # ============================================
    # INITIALISATION
    # ============================================
    
    def __init__(self, **kwargs):
        if 'reference' not in kwargs and 'client_id' in kwargs and kwargs['client_id']:
            kwargs['reference'] = self.generer_reference(kwargs['client_id'])
        
        super().__init__(**kwargs)
    
    # ============================================
    # MÉTHODES DE STATUT
    # ============================================
    
    def get_statut_css(self):
        status_map = {
            'en_preparation': 'secondary',
            'en_cours': 'primary',
            'termine': 'success',
            'suspendu': 'warning',
            'annule': 'danger'
        }
        return status_map.get(self.statut, 'secondary')
    
    def get_statut_label(self):
        labels = {
            'en_preparation': 'En préparation',
            'en_cours': 'En cours',
            'termine': 'Terminé',
            'suspendu': 'Suspendu',
            'annule': 'Annulé'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_icone(self):
        icones = {
            'en_preparation': 'fa-clock',
            'en_cours': 'fa-spinner',
            'termine': 'fa-check-circle',
            'suspendu': 'fa-pause-circle',
            'annule': 'fa-times-circle'
        }
        return icones.get(self.statut, 'fa-question-circle')
    
    # ============================================
    # MÉTHODES DE CALCUL
    # ============================================
    
    def calculer_taux_conformite(self):
        if self.nb_dossiers_controles > 0:
            self.taux_conformite = round((self.nb_conformes / self.nb_dossiers_controles) * 100, 2)
        else:
            self.taux_conformite = 0
        return self.taux_conformite
    
    def get_avancement(self):
        if self.nb_dossiers_prevus > 0:
            return round((self.nb_dossiers_controles / self.nb_dossiers_prevus) * 100, 1)
        return 0
    
    def get_avancement_css(self):
        avancement = self.get_avancement()
        if avancement >= 80:
            return 'success'
        elif avancement >= 50:
            return 'warning'
        else:
            return 'danger'
    
    def get_taux_conformite_css(self):
        taux = float(self.taux_conformite) if self.taux_conformite else 0
        if taux >= 80:
            return 'success'
        elif taux >= 60:
            return 'warning'
        else:
            return 'danger'
    
    # ============================================
    # MÉTHODES DE GESTION
    # ============================================
    
    def archiver(self, user_id, raison=None):
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.archive_reason = raison
        self.statut = 'termine'
        self.updated_at = datetime.utcnow()
    
    def desarchiver(self):
        self.is_archived = False
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.statut = 'en_preparation'
        self.updated_at = datetime.utcnow()
    
    def ajouter_dossier_reglement_controle(self, dossier):
        if not self.dossiers_reglement_controles:
            self.dossiers_reglement_controles = []
        if dossier not in self.dossiers_reglement_controles:
            self.dossiers_reglement_controles.append(dossier)
            marquer_json_modifie(self, 'dossiers_reglement_controles')
            self.updated_at = datetime.utcnow()
    
    def ajouter_motif_anomalie(self, motif):
        if not self.motifs_anomalie:
            self.motifs_anomalie = []
        if motif not in self.motifs_anomalie:
            self.motifs_anomalie.append(motif)
            marquer_json_modifie(self, 'motifs_anomalie')
            self.updated_at = datetime.utcnow()
    
    def ajouter_recommandation(self, recommandation):
        if not self.recommandations:
            self.recommandations = []
        self.recommandations.append(recommandation)
        marquer_json_modifie(self, 'recommandations')
        self.updated_at = datetime.utcnow()
    
    # ============================================
    # MÉTHODES D'INTÉGRATION C2N
    # ============================================
    def synchroniser_anomalies(self, user_id):
        """
        Synchronise les AnomalieDetectee à partir de motifs_anomalie.
        
        - Crée les nouvelles anomalies absentes
        - Supprime les anomalies retirées (uniquement si 'a_traiter')
        - Ne touche PAS aux anomalies déjà traitées (converties, écartées)
        
        Args:
            user_id: ID de l'utilisateur qui effectue la sync
        
        Returns:
            dict: {'created': N, 'deleted': M}
        """
        # On compare les motifs saisis aux anomalies DÉJÀ EN BASE (et non la liste à elle-même :
        # l'ancienne version ne créait jamais rien, donc aucune non-conformité à la validation).
        def _texte(m):
            if isinstance(m, dict):
                m = m.get('motif') or m.get('libelle') or m.get('description') or ''
            return (m or '').strip()
        nouveaux_motifs = {t for t in (_texte(m) for m in (self.motifs_anomalie or [])) if t}
        existantes = AnomalieDetectee.query.filter_by(campagne_id=self.id, client_id=self.client_id).all()
        deja = {(a.motif or '').strip() for a in existantes}

        created = 0
        for motif in sorted(nouveaux_motifs - deja):
            db.session.add(AnomalieDetectee(
                campagne_id=self.id,
                motif=motif,
                criticite='mineur',
                nombre_ecarts=1,
                statut='a_traiter',
                client_id=self.client_id,
                created_by=user_id
            ))
            created += 1

        # Retirer les anomalies dont le motif a été effacé (uniquement si encore « à traiter »)
        deleted = 0
        for a in existantes:
            if (a.motif or '').strip() not in nouveaux_motifs and a.statut == 'a_traiter':
                db.session.delete(a)
                deleted += 1

        return {'created': created, 'deleted': deleted}
    
    def get_anomalies_stats(self):
        """Retourne les statistiques des anomalies"""
        from models import AnomalieDetectee
        
        anomalies = AnomalieDetectee.query.filter_by(
            campagne_id=self.id,
            client_id=self.client_id
        ).all()
        
        return {
            'total': len(anomalies),
            'a_traiter': len([a for a in anomalies if a.statut == 'a_traiter']),
            'confirmees': len([a for a in anomalies if a.statut == 'confirmee']),
            'ecartees': len([a for a in anomalies if a.statut == 'ecartee']),
            'converties': len([a for a in anomalies if a.statut == 'convertie_en_nc']),
            'critiques': len([a for a in anomalies if a.criticite == 'critique']),
            'majeurs': len([a for a in anomalies if a.criticite == 'majeur']),
            'mineurs': len([a for a in anomalies if a.criticite == 'mineur']),
        }
    
    def peut_etre_modifiee_par(self, user):
        """Vérifie si l'utilisateur peut modifier cette campagne"""
        # Admin / manager / responsable qualité : OK
        if user.has_permission('can_manage_audit'):
            return True
        
        # Opérateur : seulement si assigné et campagne non terminée
        if user.is_operateur:
            if self.statut == 'termine' or self.is_archived:
                return False
            
            if self.createur_id == user.id or self.evaluateur_id == user.id:
                return True
        
        return False
    def est_liee_a_c2n(self):
        return self.planification_c2n_id is not None or self.execution_c2n_id is not None
    
    def get_lien_c2n_type(self):
        if self.planification_c2n_id and self.execution_c2n_id:
            return 'complet'
        elif self.planification_c2n_id:
            return 'planification'
        elif self.execution_c2n_id:
            return 'execution'
        return 'aucun'
    
    def get_infos_c2n(self):
        return {
            'est_liee': self.est_liee_a_c2n(),
            'type_lien': self.get_lien_c2n_type(),
            'planification_id': self.planification_c2n_id,
            'execution_id': self.execution_c2n_id,
            'a_ete_planifiee': self.a_ete_planifiee_c2n,
            'a_ete_executee': self.a_ete_executee_c2n,
            'date_synchronisation': self.date_synchronisation_c2n.isoformat() if self.date_synchronisation_c2n else None
        }

    @property
    def organisation_nom(self):
        """Retourne le nom de l'organisation associée"""
        if self.pole_id and self.pole:
            return self.pole.nom
        elif self.direction_id and self.direction:
            return self.direction.nom
        elif self.service_id and self.service:
            return self.service.nom
        return "Non spécifiée"

    def get_statut_display(self):
        """Retourne le libellé du statut pour l'affichage"""
        statuts = {
            'en_preparation': 'En préparation',
            'en_cours': 'En cours',
            'termine': 'Terminé',
            'suspendu': 'Suspendu',
            'annule': 'Annulé'
        }
        return statuts.get(self.statut, self.statut)

    
    @property
    def organisation_type(self):
        """Retourne le type d'organisation ('pole', 'direction', 'service')"""
        if self.pole_id:
            return 'pole'
        elif self.direction_id:
            return 'direction'
        elif self.service_id:
            return 'service'
        return None
    
    @property
    def organisation_icone(self):
        """Retourne l'icône pour l'organisation"""
        if self.pole_id:
            return 'fa-building'
        elif self.direction_id:
            return 'fa-sitemap'
        elif self.service_id:
            return 'fa-users'
        return 'fa-building'
    
    def get_jours_restants(self):
        """Retourne le nombre de jours restants avant la date de fin"""
        if self.date_fin:
            delta = self.date_fin - _aujourdhui()
            return max(0, delta.days)
        return None
    
    # ============================================
    # MÉTHODE DE CONVERSION
    # ============================================
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'nom': self.nom,
            'description': self.description,
            'date_debut': self.date_debut.isoformat() if self.date_debut else None,
            'date_fin': self.date_fin.isoformat() if self.date_fin else None,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'statut_css': self.get_statut_css(),
            'statut_icone': self.get_statut_icone(),
            'avancement': self.get_avancement(),
            'avancement_css': self.get_avancement_css(),
            'taux_conformite': float(self.taux_conformite) if self.taux_conformite else 0,
            'taux_conformite_css': self.get_taux_conformite_css(),
            'nb_dossiers_prevus': self.nb_dossiers_prevus,
            'nb_dossiers_controles': self.nb_dossiers_controles,
            'nb_conformes': self.nb_conformes,
            'nb_anomalies': self.nb_anomalies,
            'nb_dossiers_reglement': self.nb_dossiers_reglement,
            'volume_previsionnel': self.volume_previsionnel,
            'controle_id': self.controle_id,
            'controle_nom': self.controle.nom if self.controle else None,
            'pole_id': self.pole_id,
            'direction_id': self.direction_id,
            'service_id': self.service_id,
            'createur': self.createur.username if self.createur else None,
            'valideur': self.valideur.username if self.valideur else None,
            'evaluateur': self.evaluateur.username if self.evaluateur else None,
            'commentaire_general': self.commentaire_general,
            'conclusion': self.conclusion,
            'actions_correctives': self.actions_correctives,
            'motifs_anomalie': self.motifs_anomalie or [],
            'recommandations': self.recommandations or [],
            'dossiers_reglement_controles': self.dossiers_reglement_controles or [],
            'is_archived': self.is_archived,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'integrations_c2n': self.get_infos_c2n()
        }
    
    def __repr__(self):
        return f'<CampagneControle {self.reference}: {self.nom}>'
# ============================================
# CLASSE FichierCampagneControle
# ============================================

class FichierCampagneControle(db.Model):
    """
    Fichiers attachés à une campagne de contrôle.
    
    ⚠️ IMPORTANT :
      - La colonne SQL réelle s'appelle `uploaded_at`
      - `created_at` et `updated_at` sont des PROPERTIES Python (alias)
      - Utilisez `uploaded_at` pour les tris SQL (order_by, filter)
      - Utilisez `created_at` dans les templates (compatibilité)
    """
    __tablename__ = 'fichiers_campagne_controle'
    
    # ============================================
    # CLÉS
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    campagne_id = db.Column(
        db.Integer, 
        db.ForeignKey('campagnes_controle.id', ondelete='CASCADE'), 
        nullable=False,
        index=True
    )
    
    # ============================================
    # MÉTADONNÉES FICHIER
    # ============================================
    nom_fichier = db.Column(db.String(255), nullable=False)       # Nom original
    nom_unique = db.Column(db.String(255), nullable=False, unique=True)  # Nom sur disque
    chemin_fichier = db.Column(db.String(500), nullable=False)    # Chemin complet
    type_fichier = db.Column(db.String(255), nullable=False)      # MIME type
    taille = db.Column(db.Integer, nullable=False)                # En octets
    
    categorie = db.Column(db.String(50), default='document')
    # Valeurs : 'document', 'rapport', 'preuve', 'autre'
    
    description = db.Column(db.String(500), nullable=True)
    
    # ============================================
    # TRAÇABILITÉ
    # ============================================
    # ⚠️ C'est LA colonne date réelle
    uploaded_at = db.Column(
        db.DateTime, 
        default=datetime.utcnow,
        nullable=False,
        index=True
    )
    
    uploaded_by = db.Column(
        db.Integer, 
        db.ForeignKey('user.id'), 
        nullable=False
    )
    
    # ============================================
    # MULTI-TENANT
    # ============================================
    client_id = db.Column(
        db.Integer, 
        db.ForeignKey('clients.id'), 
        nullable=False,
        index=True
    )
    
    # ============================================
    # RELATIONS
    # ============================================
    campagne = db.relationship(
        'CampagneControle', 
        back_populates='fichiers'
    )
    
    uploader = db.relationship(
        'User', 
        foreign_keys=[uploaded_by]
    )
    
    # ============================================
    # PROPRIÉTÉS ALIAS (pour compatibilité)
    # ============================================
    # ⚠️ Ce sont des PROPERTIES Python, pas des colonnes SQL
    # Utilisables UNIQUEMENT dans les templates et le code Python
    # PAS dans order_by() ou filter_by()
    
    @property
    def created_at(self):
        """
        Alias de `uploaded_at` pour compatibilité.
        
        ⚠️ NE FONCTIONNE PAS dans order_by() ou filter_by() 
        (qui nécessitent une vraie colonne SQL).
        """
        return self.uploaded_at
    
    @property
    def updated_at(self):
        """
        Alias de `uploaded_at` pour compatibilité.
        
        ⚠️ NE FONCTIONNE PAS dans order_by() ou filter_by().
        """
        return self.uploaded_at
    
    # ============================================
    # PROPRIÉTÉS UTILITAIRES
    # ============================================
    
    @property
    def extension(self):
        """Retourne l'extension du fichier en minuscules"""
        if self.nom_fichier and '.' in self.nom_fichier:
            return self.nom_fichier.rsplit('.', 1)[-1].lower()
        return ''
    
    @property
    def est_image(self):
        """Vrai si le fichier est une image"""
        return self.extension in ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp', 'svg']
    
    @property
    def est_pdf(self):
        """Vrai si le fichier est un PDF"""
        return self.extension == 'pdf'
    
    @property
    def est_document(self):
        """Vrai si le fichier est un document bureautique"""
        return self.extension in ['doc', 'docx', 'odt', 'rtf']
    
    @property
    def est_tableur(self):
        """Vrai si le fichier est un tableur"""
        return self.extension in ['xls', 'xlsx', 'ods', 'csv']
    
    @property
    def est_presentation(self):
        """Vrai si le fichier est une présentation"""
        return self.extension in ['ppt', 'pptx', 'odp']
    
    @property
    def est_archive(self):
        """Vrai si le fichier est une archive"""
        return self.extension in ['zip', 'rar', '7z', 'tar', 'gz']
    
    @property
    def icon_class(self):
        """Retourne la classe CSS FontAwesome pour l'icône"""
        icon_map = {
            'pdf': 'fa-file-pdf text-danger',
            'doc': 'fa-file-word text-primary',
            'docx': 'fa-file-word text-primary',
            'odt': 'fa-file-word text-primary',
            'xls': 'fa-file-excel text-success',
            'xlsx': 'fa-file-excel text-success',
            'ods': 'fa-file-excel text-success',
            'csv': 'fa-file-csv text-success',
            'ppt': 'fa-file-powerpoint text-warning',
            'pptx': 'fa-file-powerpoint text-warning',
            'jpg': 'fa-file-image text-info',
            'jpeg': 'fa-file-image text-info',
            'png': 'fa-file-image text-info',
            'gif': 'fa-file-image text-info',
            'svg': 'fa-file-image text-info',
            'webp': 'fa-file-image text-info',
            'txt': 'fa-file-alt text-secondary',
            'zip': 'fa-file-archive text-dark',
            'rar': 'fa-file-archive text-dark',
            '7z': 'fa-file-archive text-dark',
            'tar': 'fa-file-archive text-dark',
            'gz': 'fa-file-archive text-dark',
        }
        return icon_map.get(self.extension, 'fa-file text-secondary')
    
    @property
    def categorie_label(self):
        """Retourne le libellé de la catégorie"""
        labels = {
            'document': '📄 Document',
            'rapport': '📊 Rapport',
            'preuve': '✅ Preuve de contrôle',
            'autre': '📎 Autre',
        }
        return labels.get(self.categorie, self.categorie)
    
    @property
    def categorie_color(self):
        """Retourne la couleur Bootstrap pour la catégorie"""
        colors = {
            'document': 'primary',
            'rapport': 'info',
            'preuve': 'success',
            'autre': 'secondary',
        }
        return colors.get(self.categorie, 'secondary')
    
    @property
    def url_download(self):
        """URL de téléchargement du fichier"""
        return f"/controle/fichier/{self.id}/telecharger"
    
    @property
    def url_preview(self):
        """URL de prévisualisation (si image ou PDF)"""
        if self.est_image or self.est_pdf:
            return f"/controle/fichier/{self.id}/preview"
        return None
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def get_taille_formatee(self):
        """
        Retourne la taille du fichier formatée lisiblement.
        
        Exemples :
            512 → "512 o"
            2048 → "2.0 Ko"
            1572864 → "1.5 Mo"
        """
        if not self.taille:
            return "0 o"
        
        if self.taille < 1024:
            return f"{self.taille} o"
        elif self.taille < 1024 * 1024:
            return f"{self.taille / 1024:.1f} Ko"
        elif self.taille < 1024 * 1024 * 1024:
            return f"{self.taille / (1024 * 1024):.1f} Mo"
        else:
            return f"{self.taille / (1024 * 1024 * 1024):.2f} Go"
    
    def get_date_formatee(self):
        """Retourne la date d'upload formatée"""
        if not self.uploaded_at:
            return "Date inconnue"
        return self.uploaded_at.strftime('%d/%m/%Y à %H:%M')
    
    def get_date_relative(self):
        """
        Retourne la date d'upload en format relatif.
        
        Exemples :
            "Il y a 5 minutes"
            "Il y a 2 heures"
            "Hier"
            "Il y a 3 jours"
        """
        if not self.uploaded_at:
            return "Date inconnue"
        
        now = datetime.utcnow()
        delta = now - self.uploaded_at
        
        if delta.total_seconds() < 60:
            return "À l'instant"
        elif delta.total_seconds() < 3600:
            minutes = int(delta.total_seconds() // 60)
            return f"Il y a {minutes} minute{'s' if minutes > 1 else ''}"
        elif delta.total_seconds() < 86400:
            heures = int(delta.total_seconds() // 3600)
            return f"Il y a {heures} heure{'s' if heures > 1 else ''}"
        elif delta.days == 1:
            return "Hier"
        elif delta.days < 7:
            return f"Il y a {delta.days} jour{'s' if delta.days > 1 else ''}"
        elif delta.days < 30:
            semaines = delta.days // 7
            return f"Il y a {semaines} semaine{'s' if semaines > 1 else ''}"
        elif delta.days < 365:
            mois = delta.days // 30
            return f"Il y a {mois} mois"
        else:
            annees = delta.days // 365
            return f"Il y a {annees} an{'s' if annees > 1 else ''}"
    
    def to_dict(self):
        """
        Convertit le fichier en dictionnaire pour l'API / templates JS.
        """
        return {
            # Identifiants
            'id': self.id,
            'campagne_id': self.campagne_id,
            
            # Fichier
            'nom_fichier': self.nom_fichier,
            'nom_unique': self.nom_unique,
            'type_fichier': self.type_fichier,
            'extension': self.extension,
            'taille': self.taille,
            'taille_formatee': self.get_taille_formatee(),
            
            # Classification
            'categorie': self.categorie,
            'categorie_label': self.categorie_label,
            'categorie_color': self.categorie_color,
            'description': self.description,
            
            # Dates
            'uploaded_at': (
                self.uploaded_at.strftime('%d/%m/%Y %H:%M') 
                if self.uploaded_at else None
            ),
            'uploaded_at_iso': (
                self.uploaded_at.isoformat() 
                if self.uploaded_at else None
            ),
            'date_formatee': self.get_date_formatee(),
            'date_relative': self.get_date_relative(),
            
            # Uploader
            'uploader_id': self.uploaded_by,
            'uploader': (
                self.uploader.username 
                if self.uploader else 'Inconnu'
            ),
            
            # URLs utiles
            'url_download': self.url_download,
            'url_preview': self.url_preview,
            
            # Icône
            'icon_class': self.icon_class,
            
            # Flags
            'est_image': self.est_image,
            'est_pdf': self.est_pdf,
            'est_document': self.est_document,
            'est_tableur': self.est_tableur,
            'est_presentation': self.est_presentation,
            'est_archive': self.est_archive,
        }
    
    def __repr__(self):
        return f'<FichierCampagneControle {self.id}: {self.nom_fichier}>'

# ============================================
# MODULE PLAN DE CONTINUITÉ D'ACTIVITÉ (PCA)
# ============================================

class PlanContinuiteActivite(db.Model):
    """Plan de Continuité d'Activité - PCA"""
    __tablename__ = 'plans_continuite_activite'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_plans_continuite_activite_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    
    # ============================================
    # IDENTIFICATION
    # ============================================
    reference = db.Column(db.String(50), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    version = db.Column(db.String(20), default='1.0')
    
    # Périmètre
    pole_id = db.Column(db.Integer, db.ForeignKey('poles.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=True)
    processus_critiques = db.Column(db.JSON, default=[])  # Liste des processus critiques
    
    # ============================================
    # DATES
    # ============================================
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)
    date_mise_a_jour = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    date_validite = db.Column(db.Date)  # Date de fin de validité
    date_dernier_test = db.Column(db.Date)  # Date du dernier test
    date_prochain_test = db.Column(db.Date)  # Date du prochain test
    
    # ============================================
    # ACTEURS
    # ============================================
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    redacteur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    valideur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    equipe_pca = db.Column(db.JSON, default=[])  # Liste des membres de l'équipe PCA
    
    # ============================================
    # ANALYSE D'IMPACT (BIA)
    # ============================================
    bia_realisee = db.Column(db.Boolean, default=False)
    bia_date = db.Column(db.Date)
    delai_arret_max = db.Column(db.String(50))  # Délai d'arrêt maximal (RTO)
    perte_donnees_max = db.Column(db.String(50))  # Perte de données maximale (RPO)
    impacts_critiques = db.Column(db.JSON, default=[])  # Impacts critiques identifiés
    
    # ============================================
    # STRATÉGIES DE CONTINUITÉ
    # ============================================
    strategies = db.Column(db.JSON, default=[])  # Liste des stratégies
    sites_secours = db.Column(db.JSON, default=[])  # Sites de secours
    ressources_alternatives = db.Column(db.JSON, default=[])  # Ressources alternatives
    
    # ============================================
    # PROCÉDURES DE REPRISE
    # ============================================
    procedures_urgence = db.Column(db.Text)  # Procédures d'urgence
    procedures_reprise = db.Column(db.Text)  # Procédures de reprise
    procedures_retour_normal = db.Column(db.Text)  # Procédures de retour à la normale
    
    # ============================================
    # ÉQUIPES ET CONTACTS
    # ============================================
    cellule_crise = db.Column(db.JSON, default=[])  # Membres de la cellule de crise
    contacts_urgence = db.Column(db.JSON, default=[])  # Contacts d'urgence
    fournisseurs_critiques = db.Column(db.JSON, default=[])  # Fournisseurs critiques
    
    # ============================================
    # RESSOURCES CRITIQUES
    # ============================================
    ressources_critiques = db.Column(db.JSON, default=[])  # Ressources critiques (matériel, logiciel, données)
    duree_critique = db.Column(db.String(50))  # Durée critique de reprise
    
    # ============================================
    # EXERCICES ET TESTS
    # ============================================
    periodicite_test = db.Column(db.String(50), default='annuelle')  # Périodicité des tests
    dernier_test = db.Column(db.DateTime)
    prochain_test = db.Column(db.DateTime)
    resultats_tests = db.Column(db.JSON, default=[])  # Historique des tests
    
    # ============================================
    # STATUT
    # ============================================
    statut = db.Column(db.String(30), default='en_redaction')
    # Circuit de validation (egalyx/pca.py) : en_redaction → en_relecture → valide
    soumis_le = db.Column(db.DateTime, nullable=True)
    soumis_par_id = db.Column(db.Integer, nullable=True)
    valide_le = db.Column(db.DateTime, nullable=True)
    valide_par_id = db.Column(db.Integer, nullable=True)
    motif_renvoi = db.Column(db.Text, nullable=True)
    # Objectifs chiffrés (déduits du texte RTO / RPO) et liens avec le reste de l'outil
    rto_heures = db.Column(db.Float, nullable=True)
    rpo_heures = db.Column(db.Float, nullable=True)
    risque_ids = db.Column(db.JSON, nullable=True)
    processus_ids = db.Column(db.JSON, nullable=True)  # en_redaction, en_relecture, valide, obsolète, archive
    niveau_maturite = db.Column(db.Integer, default=1)  # 1-5
    
    # ============================================
    # ARCHIVAGE
    # ============================================
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.String(255))
    
    # ============================================
    # AUDIT
    # ============================================
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Relations
    pole = db.relationship('Pole', foreign_keys=[pole_id])
    direction = db.relationship('Direction', foreign_keys=[direction_id])
    service = db.relationship('Service', foreign_keys=[service_id])
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    redacteur = db.relationship('User', foreign_keys=[redacteur_id])
    valideur = db.relationship('User', foreign_keys=[valideur_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    archive_user = db.relationship('User', foreign_keys=[archived_by])
    
    actions = db.relationship('ActionPCA', back_populates='plan', lazy=True, cascade='all, delete-orphan')
    exercices = db.relationship('ExercicePCA', back_populates='plan', lazy=True, cascade='all, delete-orphan')
    documents = db.relationship('DocumentPCA', back_populates='plan', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<PCA {self.reference}: {self.titre}>'
    
    def get_maturite_label(self):
        labels = {1: 'Initial', 2: 'Répétable', 3: 'Défini', 4: 'Géré', 5: 'Optimisé'}
        return labels.get(self.niveau_maturite, 'Non défini')
    
    def get_statut_label(self):
        labels = {
            'en_redaction': 'En rédaction',
            'en_relecture': 'En relecture',
            'valide': 'Validé',
            'obsolète': 'Obsolète',
            'archive': 'Archivé'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        css = {
            'en_redaction': 'warning',
            'en_relecture': 'info',
            'valide': 'success',
            'obsolète': 'danger',
            'archive': 'secondary'
        }
        return css.get(self.statut, 'secondary')
    
    def get_taux_realisation(self):
        """Calcule le taux de complétion du PCA"""
        if not self.actions:
            return 0
        total = len(self.actions)
        terminees = len([a for a in self.actions if a.statut == 'termine'])
        return round((terminees / total * 100), 1) if total > 0 else 0
    
    def get_delais_conformite(self):
        """Vérifie si les délais sont conformes"""
        if self.delai_arret_max and self.duree_critique:
            # Logique de calcul
            return True
        return None
    
    def archiver(self, user_id, raison=None):
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.archive_reason = raison
        self.statut = 'archive'
    
    def desarchiver(self):
        self.is_archived = False
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.statut = 'en_redaction'


class ActionPCA(db.Model):
    """Actions du plan de continuité"""
    __tablename__ = 'actions_pca'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_actions_pca_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    plan_id = db.Column(db.Integer, db.ForeignKey('plans_continuite_activite.id'), nullable=False)
    
    intitule = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    phase = db.Column(db.String(50), default='preparation')  # preparation, crise, reprise, retour
    
    priorite = db.Column(db.String(20), default='moyenne')  # haute, moyenne, basse
    delai_execution = db.Column(db.String(50))  # délai d'exécution (en heures)
    
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    equipe = db.Column(db.JSON, default=[])  # Liste des membres impliqués
    
    date_debut = db.Column(db.Date)
    date_fin_prevue = db.Column(db.Date)
    date_fin_reelle = db.Column(db.Date)
    
    statut = db.Column(db.String(20), default='a_faire')  # a_faire, en_cours, termine, bloque
    pourcentage_realisation = db.Column(db.Integer, default=0)
    commentaire = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Relations
    plan = db.relationship('PlanContinuiteActivite', back_populates='actions')
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    def __repr__(self):
        return f'<ActionPCA {self.reference}>'


class ExercicePCA(db.Model):
    """Exercices et tests du PCA"""
    __tablename__ = 'exercices_pca'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_exercices_pca_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    plan_id = db.Column(db.Integer, db.ForeignKey('plans_continuite_activite.id'), nullable=False)
    
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    type_exercice = db.Column(db.String(50), default='table_top')  # table_top, technique, grandeur_nature
    
    date_exercice = db.Column(db.DateTime, nullable=False)
    duree = db.Column(db.String(50))  # durée en heures
    
    participants = db.Column(db.JSON, default=[])  # Liste des participants
    observateurs = db.Column(db.JSON, default=[])  # Liste des observateurs
    
    scenario = db.Column(db.Text)  # Scénario de l'exercice
    objectifs = db.Column(db.JSON, default=[])  # Objectifs de l'exercice
    
    resultats = db.Column(db.Text)  # Résultats de l'exercice
    points_forts = db.Column(db.JSON, default=[])
    axes_amelioration = db.Column(db.JSON, default=[])
    actions_correctives = db.Column(db.JSON, default=[])
    
    note = db.Column(db.Integer)  # Note sur 100
    statut = db.Column(db.String(20), default='planifie')
    duree_reprise_heures = db.Column(db.Float, nullable=True)      # temps réel de reprise constaté
    resultat_saisi_le = db.Column(db.DateTime, nullable=True)
    resultat_saisi_par_id = db.Column(db.Integer, nullable=True)  # planifie, realise, annule, reporte
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Relations
    plan = db.relationship('PlanContinuiteActivite', back_populates='exercices')
    createur = db.relationship('User', foreign_keys=[created_by])
    
    def __repr__(self):
        return f'<ExercicePCA {self.reference}>'


class ActivationPCA(db.Model):
    """Déclenchement réel du PCA (incident majeur, sinistre) : durée constatée comparée au RTO."""
    __tablename__ = 'activations_pca'
    id = db.Column(db.Integer, primary_key=True)
    plan_id = db.Column(db.Integer, db.ForeignKey('plans_continuite_activite.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    incident_id = db.Column(db.Integer, nullable=True)
    motif = db.Column(db.Text, nullable=False)
    debut = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    fin = db.Column(db.DateTime, nullable=True)
    bilan = db.Column(db.Text, nullable=True)
    declenche_par_id = db.Column(db.Integer, nullable=True)
    cloture_par_id = db.Column(db.Integer, nullable=True)

    def duree_heures(self):
        if not self.fin or not self.debut:
            return None
        return round((self.fin - self.debut).total_seconds() / 3600.0, 1)


class DocumentPCA(db.Model):
    """Documents attachés au PCA"""
    __tablename__ = 'documents_pca'
    
    id = db.Column(db.Integer, primary_key=True)
    plan_id = db.Column(db.Integer, db.ForeignKey('plans_continuite_activite.id'), nullable=False)
    
    nom_fichier = db.Column(db.String(255), nullable=False)
    nom_unique = db.Column(db.String(255), nullable=False, unique=True)
    chemin_fichier = db.Column(db.String(500), nullable=False)
    type_fichier = db.Column(db.String(255), nullable=False)
    taille = db.Column(db.Integer, nullable=False)
    
    categorie = db.Column(db.String(50), default='document')  # document, procedure, schema, rapport
    description = db.Column(db.String(500))
    
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Relations
    plan = db.relationship('PlanContinuiteActivite', back_populates='documents')
    uploader = db.relationship('User', foreign_keys=[uploaded_by])
    
    def get_taille_formatee(self):
        if self.taille < 1024:
            return f"{self.taille} o"
        elif self.taille < 1024 * 1024:
            return f"{self.taille / 1024:.1f} Ko"
        else:
            return f"{self.taille / (1024 * 1024):.1f} Mo"


# ========================
# MODÈLE INCIDENT (VERSION COMPLÈTE)
# ========================

class Incident(db.Model):
    """Gestion complète des incidents - Version Révolutionnaire"""
    __tablename__ = 'incidents'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_incidents_client_reference'),)
    
    # ==================== IDENTIFIANTS DE BASE ====================
    id = db.Column(db.Integer, primary_key=True)
    escalade_date = db.Column(db.DateTime, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    reference = db.Column(db.String(30), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # ==================== CLASSIFICATION ====================
    gravite = db.Column(db.String(20), default='moyenne')
    type_incident = db.Column(db.String(50))
    # ✅ AJOUT : 'en_attente_approbation' pour clarifier le flux
    statut = db.Column(db.String(20), default='ouvert', index=True)
    # Valeurs possibles : 'ouvert', 'en_cours', 'en_attente_approbation', 'resolu', 'ferme', 'rejete'
    
    # ==================== REPORTING ====================
    direction_associee = db.Column(db.String(200))
    service_associe = db.Column(db.String(200))
    fonction_associee = db.Column(db.String(100))
    source = db.Column(db.String(50), default='interne')
    
    # ==================== COÛTS ET IMPACTS ====================
    cout_estime = db.Column(db.Float, default=0.0)
    temps_arret = db.Column(db.Integer, default=0)
    impact_financier_reel = db.Column(db.Float)
    heures_impactees = db.Column(db.Integer)
    
    # ==================== FICHIERS JOINTS ====================
    fichiers_joints = db.Column(db.Text)
    fichiers_metadonnees = db.Column(db.Text)
    
    # ==================== ESCALADE ====================
    niveau_escalade = db.Column(db.Integer, default=1)
    escalation_auto = db.Column(db.Boolean, default=False)
    escalation_date = db.Column(db.DateTime)
    raison_escalade = db.Column(db.Text)
    delai_escalade_niveau2 = db.Column(db.Integer, default=48)
    delai_escalade_niveau3 = db.Column(db.Integer, default=72)
    notification_envoyee_niveau2 = db.Column(db.Boolean, default=False)
    notification_envoyee_niveau3 = db.Column(db.Boolean, default=False)
    derniere_action_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    # ==================== APPROBATION ====================
    approbation_requise = db.Column(db.Boolean, default=False)
    approbation_statut = db.Column(db.String(20), default='en_attente')
    approbation_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    approbation_date = db.Column(db.DateTime)
    commentaire_approbation = db.Column(db.Text)
    
    # ==================== DATES ====================
    date_occurrence = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    date_detection = db.Column(db.DateTime, default=datetime.utcnow)
    date_resolution = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ==================== SLA ====================
    sla_heures = db.Column(db.Integer, default=48)
    sla_date_limite = db.Column(db.DateTime)
    sla_viole = db.Column(db.Boolean, default=False)
    
    # ==================== 🔥 LIENS MÉTIER (DOUBLE RATTACHEMENT) 🔥 ====================
    # Facultatifs à la déclaration (incident « à qualifier ») ; le risque est exigé avant la résolution (egalyx/incidents.py)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=True)
    dispositif_id = db.Column(db.Integer, db.ForeignKey('dispositifs_maitrise.id'), nullable=True)
    plan_action_id = db.Column(db.Integer, db.ForeignKey('plans_action.id'))
    
    # ==================== ACTEURS ====================
    declare_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    responsable_resolution_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    superviseur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    directeur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # ==================== RÉSOLUTION ====================
    cause_racine = db.Column(db.Text)
    actions_correctives = db.Column(db.Text)
    lecons_apprises = db.Column(db.Text)
    commentaire_cloture = db.Column(db.Text)
    
    # ==================== IA ====================
    analyse_ia = db.Column(db.Text)
    ia_score_confiance = db.Column(db.Float, default=0)
    ia_recommandations = db.Column(db.Text)
    
    # ==================== MULTI-TENANT ====================
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), index=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    archive_reason = db.Column(db.String(200))
    
    # ==================== RELATIONS ====================
    risque = db.relationship('Risque', backref='incidents', foreign_keys=[risque_id])
    dispositif = db.relationship('DispositifMaitrise', backref='incidents', foreign_keys=[dispositif_id])
    plan_action = db.relationship('PlanAction', backref='incidents', foreign_keys=[plan_action_id])
    
    declare_par = db.relationship('User', foreign_keys=[declare_par_id], backref='incidents_declares')
    responsable = db.relationship('User', foreign_keys=[responsable_resolution_id], backref='incidents_responsables')
    superviseur = db.relationship('User', foreign_keys=[superviseur_id], backref='incidents_supervises')
    directeur = db.relationship('User', foreign_keys=[directeur_id], backref='incidents_directeur')
    approbateur = db.relationship('User', foreign_keys=[approbation_par_id])
    archiveur = db.relationship('User', foreign_keys=[archived_by])
    
    # ==================== PROPRIÉTÉS CALCULÉES ====================
    
    @property
    def a_impact_sur_risque(self):
        return self.risque_id is not None
    
    @property
    def a_impact_sur_dispositif(self):
        return self.dispositif_id is not None
    
    @property
    def impact_risque_coefficient(self):
        coefficients = {'critique': 1.0, 'elevee': 0.5, 'moyenne': 0.2, 'mineure': 0.05}
        return coefficients.get(self.gravite, 0)
    
    @property
    def impact_dispositif_points(self):
        coefficients = {'critique': 1.5, 'elevee': 0.8, 'moyenne': 0.3, 'mineure': 0.1}
        return coefficients.get(self.gravite, 0)
    
    # ==================== MÉTHODES D'IMPACT ====================
    
    def get_impact_total(self):
        return {
            'impact_risque': self.impact_risque_coefficient,
            'impact_dispositif': self.impact_dispositif_points,
            'impact_total': self.impact_risque_coefficient + self.impact_dispositif_points / 5,
            'conforme_norme': 'ISO 31000:2018'
        }
    
    def appliquer_impact_sur_dispositif(self):
        if not self.dispositif:
            return False
        
        ancienne_efficacite = self.dispositif.efficacite_reelle or 5
        nouvelle_efficacite = max(1, ancienne_efficacite - self.impact_dispositif_points)
        
        self.dispositif.efficacite_reelle = nouvelle_efficacite
        self.dispositif.commentaire_evaluation = (
            f"Réduction suite à l'incident {self.reference} ({self.get_gravite_label()}): "
            f"-{self.impact_dispositif_points} points (de {ancienne_efficacite} à {nouvelle_efficacite}/5)"
        )
        self.dispositif.updated_at = datetime.utcnow()
        
        try:
            historique = DispositifHistoriqueEfficacite(
                dispositif_id=self.dispositif.id,
                efficacite=nouvelle_efficacite,
                ancienne_efficacite=ancienne_efficacite,
                reduction=self.impact_dispositif_points,
                cause='incident',
                incident_id=self.id,
                commentaire=f"Incident {self.reference}: {self.get_gravite_label()}"
            )
            db.session.add(historique)
        except Exception as e:
            _journal(f"⚠️ Erreur historique: {e}")
        
        return {
            'ancienne_efficacite': ancienne_efficacite,
            'nouvelle_efficacite': nouvelle_efficacite,
            'perte': self.impact_dispositif_points
        }
    
    # ==================== GÉNÉRATION DE RÉFÉRENCE ====================
    
    def generer_reference(self):
        annee = datetime.utcnow().year
        dernier = Incident.query.filter(
            Incident.reference.like(f'INC-{annee}-%'),
            Incident.client_id == self.client_id
        ).order_by(Incident.reference.desc()).first()
        
        if dernier:
            try:
                parts = dernier.reference.split('-')
                num = int(parts[-1]) + 1 if len(parts) >= 3 else 1
            except (ValueError, IndexError):
                count = Incident.query.filter(
                    Incident.reference.like(f'INC-{annee}-%'),
                    Incident.client_id == self.client_id
                ).count()
                num = count + 1
        else:
            num = 1
        
        while True:
            nouvelle_ref = f"INC-{annee}-{num:03d}"
            existing = Incident.query.filter_by(reference=nouvelle_ref, client_id=self.client_id).first()
            if not existing:
                break
            num += 1
        
        return nouvelle_ref
    
    # ==================== MÉTHODES FICHIERS ====================
    
    def get_fichiers_joints_list(self):
        if not self.fichiers_joints:
            return []
        return [f.strip() for f in self.fichiers_joints.split(',') if f.strip()]
    
    def get_fichiers_metadonnees_dict(self):
        if not self.fichiers_metadonnees:
            return {}
        try:
            import json
            return json.loads(self.fichiers_metadonnees)
        except:
            return {}
    
    def ajouter_fichier(self, filename, metadata=None):
        import json
        fichiers = self.get_fichiers_joints_list()
        if filename not in fichiers:
            fichiers.append(filename)
            self.fichiers_joints = ','.join(fichiers)
        if metadata:
            metadonnees = self.get_fichiers_metadonnees_dict()
            metadonnees[filename] = metadata
            self.fichiers_metadonnees = json.dumps(metadonnees, ensure_ascii=False)
        self.updated_at = datetime.utcnow()
    
    def supprimer_fichier(self, filename):
        import json
        fichiers = self.get_fichiers_joints_list()
        if filename in fichiers:
            fichiers.remove(filename)
            self.fichiers_joints = ','.join(fichiers) if fichiers else None
            metadonnees = self.get_fichiers_metadonnees_dict()
            if filename in metadonnees:
                del metadonnees[filename]
                self.fichiers_metadonnees = json.dumps(metadonnees) if metadonnees else None
        self.updated_at = datetime.utcnow()
    
    def get_cout_total_estime(self):
        cout_total = self.cout_estime or 0
        if self.temps_arret and self.heures_impactees:
            cout_total += (self.temps_arret / 60) * 50 * (self.heures_impactees or 1)
        return round(cout_total, 2)
    
    # ==================== MÉTHODES D'ESCALADE ====================
    
    def escalader(self, raison=None, auto=False, user_id=None):
        from services.escalade_service import EscaladeService
        return EscaladeService.escalader(self, auto=auto, raison=raison, user_id=user_id)
    
    def retro_escalader(self, niveau_cible=1, raison=None):
        from services.escalade_service import EscaladeService
        return EscaladeService.retro_escalader(self, niveau_cible, raison)
    
    def verifier_sla(self):
        from services.escalade_service import EscaladeService
        return EscaladeService.verifier_et_escalader_auto(self)
    
    def restaurer_dispositif(self):
        if self.dispositif and self.statut in ['resolu', 'ferme']:
            ancienne_efficacite = self.dispositif.efficacite_reelle or 5
            nouvelle_efficacite = min(5, ancienne_efficacite + self.impact_dispositif_points)
            self.dispositif.efficacite_reelle = nouvelle_efficacite
            self.dispositif.commentaire_evaluation = (
                f"Rétablissement post-incident {self.reference}: "
                f"efficacité restaurée de {ancienne_efficacite} à {nouvelle_efficacite}/5"
            )
            self.dispositif.updated_at = datetime.utcnow()
            db.session.add(self.dispositif)
            return True
        return False
    
    def peut_escalader(self, user):
        if not user.is_authenticated:
            return False
        if user.role == 'super_admin':
            return True
        if self.niveau_escalade >= 3:
            return False
        if self.is_archived:
            return False
        if self.statut in ['ferme', 'resolu', 'rejete']:
            return False
        if self.responsable_resolution_id == user.id:
            return True
        if self.niveau_escalade == 1 and self.superviseur_id == user.id:
            return True
        if self.niveau_escalade == 2 and self.directeur_id == user.id:
            return True
        return False
    
    # ==================== MÉTHODES D'APPROBATION ====================
    
    def approuver(self, user_id, commentaire=None):
        """Approuver l'incident -> Fermé définitivement"""
        self.approbation_statut = 'approuve'
        self.approbation_par_id = user_id
        self.approbation_date = datetime.utcnow()
        self.commentaire_approbation = commentaire
        self.statut = 'ferme'
        self.date_resolution = datetime.utcnow()
        self.restaurer_dispositif()
        self.updated_at = datetime.utcnow()
    
    def rejeter(self, user_id, commentaire):
        """Rejeter l'incident -> Retour en cours pour corrections"""
        self.approbation_statut = 'rejete'
        self.approbation_par_id = user_id
        self.approbation_date = datetime.utcnow()
        self.commentaire_approbation = commentaire
        self.statut = 'en_cours'
        self.updated_at = datetime.utcnow()
    
    def soumettre_approbation(self):
        """Soumettre l'incident à approbation"""
        if self.approbation_requise and self.statut in ['en_cours', 'resolu']:
            self.statut = 'en_attente_approbation'
            self.approbation_statut = 'en_attente'
            self.updated_at = datetime.utcnow()
            return True
        return False
    
    def peut_approuver(self, user):
        if not user.is_authenticated:
            return False
        if user.role == 'super_admin':
            return True
        if not self.approbation_requise:
            return False
        if self.approbation_statut != 'en_attente':
            return False
        if self.superviseur_id == user.id:
            return True
        if self.directeur_id == user.id:
            return True
        return False
    
    # ==================== MÉTHODES D'ARCHIVAGE ====================
    
    def archiver(self, user_id, raison):
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.archive_reason = raison
        self.updated_at = datetime.utcnow()
    
    def desarchiver(self):
        self.is_archived = False
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.updated_at = datetime.utcnow()
    
    def supprimer_definitivement(self):
        import os
        for filename in self.get_fichiers_joints_list():
            filepath = os.path.join('static/uploads/incidents', f"incident_{self.id}_{filename}")
            if os.path.exists(filepath):
                try:
                    os.remove(filepath)
                except:
                    pass
        IncidentHistorique.query.filter_by(incident_id=self.id).delete()
        db.session.delete(self)
    
    def peut_archiver(self, user):
        if not user.is_authenticated:
            return False
        if user.role == 'super_admin' or user.is_client_admin:
            return True
        return False
    
    def peut_supprimer_definitivement(self, user):
        if not user.is_authenticated:
            return False
        if user.role == 'super_admin' or user.is_client_admin:
            return True
        return False
    
    def peut_modifier(self, user):
        if not user.is_authenticated:
            return False
        if user.role == 'super_admin' or user.is_client_admin:
            return True
        if user.id == self.created_by or user.id == self.responsable_resolution_id:
            return True
        return False
    
    def peut_reouvrir(self, user):
        """Vérifier si l'utilisateur peut réouvrir l'incident"""
        if not user.is_authenticated:
            return False
        if user.role == 'super_admin' or user.is_client_admin:
            return True
        if self.statut not in ['resolu', 'ferme']:
            return False
        if self.is_archived:
            return False
        if user.id == self.created_by or user.id == self.responsable_resolution_id:
            return True
        return False
    
    # ==================== MÉTHODES DE CALCUL ====================
    
    def get_delai_resolution(self):
        if self.date_resolution and self.date_occurrence:
            delta = self.date_resolution - self.date_occurrence
            return delta.days
        return None
    
    def get_heures_restantes_sla(self):
        if self.sla_date_limite and self.statut not in ['ferme', 'resolu']:
            delta = self.sla_date_limite - datetime.utcnow()
            return max(0, delta.total_seconds() / 3600)
        return None
    
    def get_delai_restant_escalade(self):
        maintenant = datetime.utcnow()
        if self.niveau_escalade == 1:
            date_limite = self.created_at + timedelta(hours=self.delai_escalade_niveau2)
            delta = date_limite - maintenant
            return max(0, delta.total_seconds() / 3600)
        elif self.niveau_escalade == 2:
            if self.escalation_date:
                date_limite = self.escalation_date + timedelta(hours=self.delai_escalade_niveau3)
            else:
                date_limite = self.created_at + timedelta(hours=self.delai_escalade_niveau3)
            delta = date_limite - maintenant
            return max(0, delta.total_seconds() / 3600)
        return 0
    
    # ==================== MÉTHODES DE LIBELLÉS ====================
    
    def get_gravite_label(self):
        labels = {'critique': 'Critique', 'elevee': 'Élevée', 'moyenne': 'Moyenne', 'mineure': 'Mineure'}
        return labels.get(self.gravite, self.gravite)
    
    def get_gravite_color(self):
        colors = {'critique': 'danger', 'elevee': 'warning', 'moyenne': 'info', 'mineure': 'success'}
        return colors.get(self.gravite, 'secondary')
    
    def get_type_label(self):
        labels = {
            'securite': 'Sécurité', 
            'conformite': 'Conformité', 
            'operationnel': 'Opérationnel', 
            'technique': 'Technique', 
            'juridique': 'Juridique'
        }
        return labels.get(self.type_incident, self.type_incident)
    
    # ✅ MÉTHODES STATUT COMPLÈTES AVEC 'en_attente_approbation'
    def get_statut_label(self):
        """Retourne le libellé du statut"""
        labels = {
            'ouvert': 'Ouvert',
            'en_cours': 'En cours',
            'en_attente_approbation': 'En attente d\'approbation',
            'resolu': 'Résolu',
            'ferme': 'Fermé',
            'rejete': 'Rejeté'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_color(self):
        """Retourne la couleur Bootstrap du statut"""
        colors = {
            'ouvert': 'danger',
            'en_cours': 'warning',
            'en_attente_approbation': 'info',
            'resolu': 'success',
            'ferme': 'secondary',
            'rejete': 'secondary'
        }
        return colors.get(self.statut, 'secondary')
    
    def get_statut_icon(self):
        """Retourne l'icône Font Awesome du statut"""
        icons = {
            'ouvert': 'fa-circle-exclamation',
            'en_cours': 'fa-spinner fa-spin',
            'en_attente_approbation': 'fa-clock',
            'resolu': 'fa-check-circle',
            'ferme': 'fa-check-double',
            'rejete': 'fa-times-circle'
        }
        return icons.get(self.statut, 'fa-circle')
    
    def get_statut_badge_class(self):
        """Retourne la classe CSS complète pour le badge"""
        return f"badge bg-{self.get_statut_color()} bg-opacity-10 text-{self.get_statut_color()}"
    
    def get_niveau_escalade_label(self):
        labels = {1: 'Niveau 1 (Support)', 2: 'Niveau 2 (Superviseur)', 3: 'Niveau 3 (Direction)'}
        return labels.get(self.niveau_escalade, f'Niveau {self.niveau_escalade}')
    
    def get_approbation_statut_label(self):
        labels = {'en_attente': 'En attente', 'approuve': 'Approuvé', 'rejete': 'Rejeté'}
        return labels.get(self.approbation_statut, self.approbation_statut)
    
    def get_approbation_statut_color(self):
        colors = {'en_attente': 'warning', 'approuve': 'success', 'rejete': 'danger'}
        return colors.get(self.approbation_statut, 'secondary')
    
    # ==================== MÉTHODES IA ====================
    
    def analyser_avec_ia(self):
        from services.incident_ia_service import IncidentIAService
        return IncidentIAService.analyser_incident(self)
    
    def predire_recurrence(self):
        from services.incident_ia_service import IncidentIAService
        return IncidentIAService.predire_recurrence(self)
    
    # ==================== MÉTHODES DE CONVERSION ====================
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'titre': self.titre,
            'description': self.description,
            'gravite': self.gravite,
            'gravite_label': self.get_gravite_label(),
            'type_incident': self.type_incident,
            'type_label': self.get_type_label(),
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'statut_color': self.get_statut_color(),
            'statut_icon': self.get_statut_icon(),
            'niveau_escalade': self.niveau_escalade,
            'niveau_escalade_label': self.get_niveau_escalade_label(),
            'delai_restant_escalade': self.get_delai_restant_escalade(),
            'date_occurrence': self.date_occurrence.isoformat() if self.date_occurrence else None,
            'date_resolution': self.date_resolution.isoformat() if self.date_resolution else None,
            'sla_heures': self.sla_heures,
            'sla_date_limite': self.sla_date_limite.isoformat() if self.sla_date_limite else None,
            'sla_viole': self.sla_viole,
            'heures_restantes_sla': self.get_heures_restantes_sla(),
            'direction_associee': self.direction_associee,
            'service_associe': self.service_associe,
            'risque_id': self.risque_id,
            'dispositif_id': self.dispositif_id,
            'plan_action_id': self.plan_action_id,
            'risque_reference': self.risque.reference if self.risque else None,
            'dispositif_reference': self.dispositif.reference if self.dispositif else None,
            'approbation_requise': self.approbation_requise,
            'approbation_statut': self.approbation_statut,
            'approbation_statut_label': self.get_approbation_statut_label(),
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'is_archived': self.is_archived,
            'impact_total': self.get_impact_total(),
            'peut_modifier': lambda user: self.peut_modifier(user),
            'peut_approuver': lambda user: self.peut_approuver(user),
            'peut_archiver': lambda user: self.peut_archiver(user),
            'peut_escalader': lambda user: self.peut_escalader(user),
            'peut_reouvrir': lambda user: self.peut_reouvrir(user)
        }
    
    def __repr__(self):
        return f'<Incident {self.reference}: {self.titre[:30]}>'
# ========================
# MODÈLE TICKET SUPPORT (NOUVEAU)
# ========================
# ========================
# MODÈLE TICKET SUPPORT AMÉLIORÉ
# ========================

class TicketSupport(db.Model):
    """Interface client pour déclarer des incidents"""
    __tablename__ = 'tickets_support'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_tickets_support_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    gravite_incident = db.Column(db.String(30), nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    reference = db.Column(db.String(30), nullable=False)
    
    # Informations client
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    client_nom = db.Column(db.String(200), nullable=False)
    client_email = db.Column(db.String(120), nullable=False)
    client_telephone = db.Column(db.String(20))
    client_societe = db.Column(db.String(200))
    
    # Direction/Service
    direction = db.Column(db.String(200))
    service = db.Column(db.String(200))
    fonction = db.Column(db.String(100))
    source = db.Column(db.String(50), default='formulaire')
    
    # Contenu
    sujet = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    pieces_jointes = db.Column(db.Text)
    pieces_jointes_metadonnees = db.Column(db.Text)
    
    # Priorité et statut
    priorite_client = db.Column(db.String(20), default='normale')
    statut = db.Column(db.String(20), default='nouveau')
    
    # ⚠️ UN SEUL LIEN : un ticket peut être converti en incident
    incident_id = db.Column(db.Integer, db.ForeignKey('incidents.id'))
    
    # Métadonnées
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    traite_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    declarant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)   # utilisateur connecté qui a signalé
    
    # ==================== RELATIONS ====================
    # ✅ Relation simple vers Incident (unidirectionnelle)
    incident = db.relationship('Incident', foreign_keys=[incident_id], uselist=False)
    traite_par = db.relationship('User', foreign_keys=[traite_par_id])
    
    # ==================== MÉTHODES ====================
    
    def generer_reference(self):
        """Génère une référence unique pour le ticket avec vérification"""
        annee = datetime.utcnow().year
        
        # Trouver le dernier numéro utilisé pour l'année courante
        dernier = TicketSupport.query.filter(
            TicketSupport.reference.like(f'TKT-{annee}-%')
        ).order_by(TicketSupport.reference.desc()).first()
        
        if dernier:
            # Extraire le numéro de la dernière référence
            try:
                num = int(dernier.reference.split('-')[-1]) + 1
            except (ValueError, IndexError):
                # Si le format est différent, compter simplement
                count = TicketSupport.query.filter(
                    TicketSupport.reference.like(f'TKT-{annee}-%')
                ).count()
                num = count + 1
        else:
            num = 1
        
        # S'assurer que la référence n'existe pas déjà (sécurité)
        while True:
            nouvelle_ref = f"TKT-{annee}-{num:04d}"
            existing = TicketSupport.query.filter_by(reference=nouvelle_ref).first()
            if not existing:
                break
            num += 1
        
        return nouvelle_ref
    
    def get_pieces_jointes_list(self):
        if not self.pieces_jointes:
            return []
        return [p.strip() for p in self.pieces_jointes.split(',') if p.strip()]
    
    def get_pieces_jointes_metadonnees_dict(self):
        if not self.pieces_jointes_metadonnees:
            return {}
        try:
            import json
            return json.loads(self.pieces_jointes_metadonnees)
        except:
            return {}
    
    def ajouter_piece_jointe(self, filename, metadata=None):
        import json
        
        pieces = self.get_pieces_jointes_list()
        if filename not in pieces:
            pieces.append(filename)
            self.pieces_jointes = ','.join(pieces)
        
        if metadata:
            metadonnees = self.get_pieces_jointes_metadonnees_dict()
            metadonnees[filename] = metadata
            self.pieces_jointes_metadonnees = json.dumps(metadonnees, ensure_ascii=False)
        
        self.updated_at = datetime.utcnow()
    
    def convertir_en_incident(self, user_id):
        """Convertit le ticket en incident avec transfert des fichiers"""
        from models import Incident, FichierMetadata
        import os
        import shutil
        from datetime import datetime
        
        # Récupérer la gravité depuis le formulaire si disponible
        gravite = getattr(self, 'gravite_incident', 'moyenne')
        
        # Nettoyer la description (enlever les balises HTML)
        description_clean = self.description
        if '<br>' in description_clean:
            description_clean = description_clean.replace('<br>', '\n')
        if '&nbsp;' in description_clean:
            description_clean = description_clean.replace('&nbsp;', ' ')
        
        # Créer l'incident
        incident = Incident(
            titre=self.sujet,
            description=f"Ticket support: {self.reference}\n\n{description_clean}",
            type_incident='technique',
            gravite=gravite,
            date_occurrence=self.created_at,
            declare_par_id=self.declarant_id or user_id,     # le déclarant d'origine reste le déclarant
            client_id=self.client_id,
            created_by=user_id,
            source='ticket',
            direction_associee=self.direction,
            service_associe=self.service,
            fonction_associee=self.fonction
        )
        incident.reference = incident.generer_reference()
        
        db.session.add(incident)
        db.session.flush()  # Pour obtenir l'ID de l'incident
        
        # ========== TRANSFÉRER LES FICHIERS JOINTS ==========
        pieces = self.get_pieces_jointes_list()
        upload_folder = 'static/uploads/incidents'
        os.makedirs(upload_folder, exist_ok=True)
        
        fichiers_transferes = []
        
        for filename in pieces:
            source_path = os.path.join('static/uploads/tickets', filename)
            
            # Vérifier si le fichier source existe
            if os.path.exists(source_path):
                # Générer un nouveau nom pour l'incident
                new_filename = f"incident_{incident.id}_{filename}"
                dest_path = os.path.join(upload_folder, new_filename)
                
                try:
                    # Copier le fichier
                    shutil.copy2(source_path, dest_path)
                    
                    # Ajouter le fichier à l'incident
                    incident.ajouter_fichier(new_filename, {
                        'nom_original': filename,
                        'taille': os.path.getsize(dest_path),
                        'type': 'application/octet-stream',
                        'source': 'ticket',
                        'ticket_reference': self.reference,
                        'uploaded_at': datetime.utcnow().isoformat()
                    })
                    
                    fichiers_transferes.append({
                        'source': filename,
                        'dest': new_filename,
                        'taille': os.path.getsize(dest_path)
                    })
                    
                    _journal(f"✅ Fichier transféré: {filename} → {new_filename}")
                    
                except Exception as e:
                    _journal(f"❌ Erreur transfert fichier {filename}: {e}")
            else:
                _journal(f"⚠️ Fichier source non trouvé: {source_path}")
        
        # Lier le ticket à l'incident (et garder la trace dans l'historique de l'incident)
        self.incident_id = incident.id
        self.statut = 'traite'
        self.updated_at = datetime.utcnow()
        db.session.add(IncidentHistorique(incident_id=incident.id, action='cree_depuis_signalement',
                                          details=f"Issu du signalement {self.reference} ({self.client_nom}).",
                                          utilisateur_id=user_id, created_at=datetime.utcnow()))
        
        db.session.commit()
        
        _journal(f"📊 Résumé conversion: {len(fichiers_transferes)} fichier(s) transféré(s)")
        
        return incident
    
    def get_statut_label(self):
        labels = {
            'nouveau': '🆕 Nouveau',
            'en_cours': '🔄 En cours',
            'traite': '✅ Traité',
            'archive': '📦 Archivé'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_color(self):
        colors = {
            'nouveau': 'danger',
            'en_cours': 'warning',
            'traite': 'success',
            'archive': 'secondary'
        }
        return colors.get(self.statut, 'secondary')
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'client_nom': self.client_nom,
            'client_email': self.client_email,
            'client_societe': self.client_societe,
            'direction': self.direction,
            'service': self.service,
            'sujet': self.sujet,
            'description': self.description,
            'priorite_client': self.priorite_client,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'pieces_jointes': self.get_pieces_jointes_list(),
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'incident_reference': self.incident.reference if self.incident else None
        }
    
    def __repr__(self):
        return f'<TicketSupport {self.reference}: {self.sujet[:30]}>'

# ========================
# SERVICE D'INTÉGRATION INCIDENT - DISPOSITIF
# ========================
class DispositifHistoriqueEfficacite(db.Model):
    """Historique des changements d'efficacité d'un dispositif"""
    __tablename__ = 'dispositif_historique_efficacite'
    
    id = db.Column(db.Integer, primary_key=True)
    dispositif_id = db.Column(db.Integer, db.ForeignKey('dispositifs_maitrise.id'), nullable=False)
    efficacite = db.Column(db.Float, nullable=False)
    ancienne_efficacite = db.Column(db.Float)
    reduction = db.Column(db.Float)
    date_changement = db.Column(db.DateTime, default=datetime.utcnow)
    cause = db.Column(db.String(50))  # 'evaluation', 'incident', 'plan_action', 'manuel'
    incident_id = db.Column(db.Integer, db.ForeignKey('incidents.id'))
    commentaire = db.Column(db.Text)
    
    # Relations
    dispositif = db.relationship('DispositifMaitrise', backref='historique_efficacite')
    incident = db.relationship('Incident', backref='impacts_dispositif')
    
    def __repr__(self):
        return f'<DispositifHistorique {self.dispositif_id}: {self.efficacite}/5>'
    
class IncidentDispositifService:
    """Service d'intégration conforme ISO 31000 / ISO 22301"""
    
    @staticmethod
    def evaluer_impact_sur_dispositif(incident_id, dispositif_id):
        """Évalue l'impact d'un incident sur un dispositif de maîtrise"""
        incident = Incident.query.get(incident_id)
        dispositif = DispositifMaitrise.query.get(dispositif_id)
        
        if not incident or not dispositif:
            return None
        
        # Calcul de l'impact selon la norme ISO 31000
        impact_scores = {
            'critique': 5,
            'elevee': 4,
            'moyenne': 3,
            'mineure': 2
        }
        
        impact_score = impact_scores.get(incident.gravite, 3)
        
        # Efficacité résiduelle du dispositif après incident
        efficacite_residuelle = max(0, (dispositif.efficacite_reelle or 3) - (impact_score / 5))
        
        # Recommandations
        if efficacite_residuelle < 2:
            recommandation = "URGENT: Renforcer immédiatement le dispositif"
            priorite = "haute"
        elif efficacite_residuelle < 3:
            recommandation = "À surveiller: Plan d'action correctif recommandé"
            priorite = "moyenne"
        else:
            recommandation = "Dispositif résilient - Surveillance normale"
            priorite = "basse"
        
        # Créer une alerte si nécessaire
        if priorite == "haute":
            from services.notification_service import NotificationService
            NotificationService.create(
                destinataire_id=dispositif.responsable_id,
                type_notif='warning',
                titre=f"Incident critique affectant {dispositif.reference}",
                message=f"L'incident {incident.reference} réduit l'efficacité du dispositif à {efficacite_residuelle:.1f}/5",
                entite_type='dispositif',
                entite_id=dispositif.id
            )
        
        return {
            'impact_score': impact_score,
            'efficacite_avant': dispositif.efficacite_reelle,
            'efficacite_apres': efficacite_residuelle,
            'perte_efficacite': round(dispositif.efficacite_reelle - efficacite_residuelle, 1) if dispositif.efficacite_reelle else 0,
            'recommandation': recommandation,
            'priorite': priorite,
            'conforme_norme': "ISO 31000:2018"
        }
    
    @staticmethod
    def synchroniser_incident_vers_dispositif(incident_id, dispositif_id):
        """Synchronise un incident vers un dispositif (création de plan d'action)"""
        from services.incident_ia_service import IncidentIAService
        
        evaluation = IncidentDispositifService.evaluer_impact_sur_dispositif(incident_id, dispositif_id)
        
        if evaluation and evaluation['priorite'] == 'haute':
            # Créer automatiquement un plan d'action
            incident = Incident.query.get(incident_id)
            dispositif = DispositifMaitrise.query.get(dispositif_id)
            
            from models import PlanAction
            plan = PlanAction(
                reference=f"PA-INC-{incident.id}-{dispositif.id}",
                nom=f"Renforcement dispositif {dispositif.reference} suite incident {incident.reference}",
                description=f"Suite à l'incident {incident.reference} ({incident.titre}), le dispositif {dispositif.reference} nécessite un renforcement.\n\n"
                           f"Impact: {evaluation['perte_efficacite']} points perdus\n"
                           f"Recommandation: {evaluation['recommandation']}",
                risque_id=dispositif.risque_id,
                dispositif_id=dispositif.id,
                priorite='haute',
                statut='en_cours',
                created_by=incident.declare_par_id or 1,
                client_id=incident.client_id
            )
            db.session.add(plan)
            db.session.commit()
            
            return {'plan_action_cree': plan.id, **evaluation}
        
        return evaluation


class IncidentDispositifIntegration:
    """Service d'intégration incident ↔ dispositif"""
    
    @staticmethod
    def evaluer_impact(incident, dispositif):
        """Évalue l'impact d'un incident sur un dispositif"""
        if not incident or not dispositif:
            return None
        
        # Score de gravité de l'incident (1-5)
        gravite_scores = {'mineure': 1, 'moyenne': 2, 'elevee': 4, 'critique': 5}
        score_incident = gravite_scores.get(incident.gravite, 2)
        
        # Facteur de réduction selon le type de dispositif
        facteurs_reduction = {
            'Préventif': 0.4,
            'Détectif': 0.6,
            'Correctif': 0.8
        }
        facteur = facteurs_reduction.get(dispositif.type_dispositif, 0.5)
        
        # Calcul de la réduction d'efficacité (0-2 points)
        reduction = round((score_incident / 5) * facteur * 2, 1)
        
        # Niveau d'impact
        if reduction >= 1.5:
            niveau_impact = 'critique'
            recommandation = "URGENT: Plan d'action correctif immédiat requis"
        elif reduction >= 0.8:
            niveau_impact = 'important'
            recommandation = "Plan d'action à programmer dans les 30 jours"
        elif reduction >= 0.3:
            niveau_impact = 'modere'
            recommandation = "Surveillance renforcée recommandée"
        else:
            niveau_impact = 'mineur'
            recommandation = "Pas d'action corrective immédiate"
        
        return {
            'reduction_efficacite': reduction,
            'niveau_impact': niveau_impact,
            'score_incident': score_incident,
            'recommandation': recommandation,
            'conforme_norme': 'ISO 31000:2018'
        }
    
    @staticmethod
    def lier_dispositif(incident_id, dispositif_id, user_id):
        """Lie un dispositif à un incident et évalue l'impact"""
        from models import Incident, DispositifMaitrise, IncidentHistorique
        from app import db
        
        incident = Incident.query.get(incident_id)
        dispositif = DispositifMaitrise.query.get(dispositif_id)
        
        if not incident or not dispositif:
            return {'success': False, 'error': 'Incident ou dispositif non trouvé'}
        
        # Vérifier la cohérence client
        if incident.client_id != dispositif.client_id:
            return {'success': False, 'error': 'Incohérence client'}
        
        # Lier le dispositif
        incident.dispositif_id = dispositif_id
        
        # Évaluer l'impact
        impact = IncidentDispositifIntegration.evaluer_impact(incident, dispositif)
        
        # Mettre à jour l'efficacité du dispositif si nécessaire
        if impact['reduction_efficacite'] > 0:
            ancienne_efficacite = dispositif.efficacite_reelle or 3
            nouvelle_efficacite = max(1, ancienne_efficacite - impact['reduction_efficacite'])
            dispositif.efficacite_reelle = nouvelle_efficacite
            dispositif.commentaire_evaluation = (
                f"Impact suite à l'incident {incident.reference}: "
                f"réduction de {impact['reduction_efficacite']} points"
            )
        
        # Journaliser
        historique = IncidentHistorique(
            incident_id=incident_id,
            action='lier_dispositif',
            details=f"Liaison avec dispositif {dispositif.reference}. Impact: {impact['reduction_efficacite']} points",
            utilisateur_id=user_id
        )
        db.session.add(historique)
        db.session.commit()
        
        return {
            'success': True,
            'impact': impact,
            'message': f"Dispositif lié avec succès - Impact: {impact['niveau_impact']}"
        }
    
# ========================
# MODÈLE HISTORIQUE INCIDENT (pour traçabilité)
# ========================
class IncidentHistorique(db.Model):
    """Historique des actions sur les incidents - Version corrigée sans conflit"""
    __tablename__ = 'incidents_historique'
    
    id = db.Column(db.Integer, primary_key=True)
    incident_id = db.Column(db.Integer, db.ForeignKey('incidents.id'), nullable=False)
    action = db.Column(db.String(100), nullable=False)
    details = db.Column(db.Text)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # ==================== RELATIONS SIMPLES ET SANS CONFLIT ====================
    # Relation simple UNIDIRECTIONNELLE (seulement depuis l'historique vers l'incident)
    incident = db.relationship('Incident', foreign_keys=[incident_id])
    utilisateur = db.relationship('User', foreign_keys=[utilisateur_id])
    
    # ==================== MÉTHODES ====================
    
    def get_action_label(self):
        """Retourne le libellé de l'action"""
        labels = {
            'creation': 'Création',
            'modification': 'Modification',
            'resolution': 'Résolution',
            'escalade_manuelle': 'Escalade manuelle',
            'escalade_auto': 'Escalade automatique',
            'escalade_niveau_2': 'Escalade niveau 2',
            'escalade_niveau_3': 'Escalade niveau 3',
            'retro_escalade': 'Rétro-escalade',
            'approbation_approuve': 'Approbation acceptée',
            'approbation_rejete': 'Approbation rejetée',
            'archivage': 'Archivage',
            'restauration': 'Restauration',
            'changement_responsable': 'Changement de responsable'
        }
        return labels.get(self.action, self.action.replace('_', ' ').title())
    
    def get_action_icon(self):
        """Retourne l'icône pour l'action"""
        icons = {
            'creation': 'fa-plus-circle',
            'modification': 'fa-edit',
            'resolution': 'fa-check-circle',
            'escalade_manuelle': 'fa-arrow-up',
            'escalade_auto': 'fa-arrow-up',
            'escalade_niveau_2': 'fa-arrow-up',
            'escalade_niveau_3': 'fa-arrow-up',
            'retro_escalade': 'fa-arrow-down',
            'approbation_approuve': 'fa-stamp',
            'approbation_rejete': 'fa-times-circle',
            'archivage': 'fa-archive',
            'restauration': 'fa-undo',
            'changement_responsable': 'fa-user-switch'
        }
        return icons.get(self.action, 'fa-info-circle')
    
    def get_action_color(self):
        """Retourne la couleur pour l'action"""
        colors = {
            'creation': 'success',
            'modification': 'primary',
            'resolution': 'success',
            'escalade_manuelle': 'warning',
            'escalade_auto': 'danger',
            'escalade_niveau_2': 'warning',
            'escalade_niveau_3': 'danger',
            'retro_escalade': 'info',
            'approbation_approuve': 'success',
            'approbation_rejete': 'danger',
            'archivage': 'secondary',
            'restauration': 'info',
            'changement_responsable': 'warning'
        }
        return colors.get(self.action, 'secondary')
    
    def get_formatted_date(self):
        """Retourne la date formatée"""
        if self.created_at:
            return self.created_at.strftime('%d/%m/%Y à %H:%M')
        return 'Date inconnue'
    
    def get_time_ago(self):
        """Retourne le temps écoulé depuis la création"""
        if not self.created_at:
            return "Récemment"
        
        now = datetime.utcnow()
        diff = now - self.created_at
        
        if diff.days > 365:
            years = diff.days // 365
            return f"il y a {years} an{'s' if years > 1 else ''}"
        elif diff.days > 30:
            months = diff.days // 30
            return f"il y a {months} mois"
        elif diff.days > 7:
            weeks = diff.days // 7
            return f"il y a {weeks} semaine{'s' if weeks > 1 else ''}"
        elif diff.days > 0:
            return f"il y a {diff.days} jour{'s' if diff.days > 1 else ''}"
        elif diff.seconds >= 3600:
            hours = diff.seconds // 3600
            return f"il y a {hours} heure{'s' if hours > 1 else ''}"
        elif diff.seconds >= 60:
            minutes = diff.seconds // 60
            return f"il y a {minutes} minute{'s' if minutes > 1 else ''}"
        else:
            return "À l'instant"
    
    def to_dict(self):
        """Convertit l'historique en dictionnaire"""
        return {
            'id': self.id,
            'incident_id': self.incident_id,
            'action': self.action,
            'action_label': self.get_action_label(),
            'action_icon': self.get_action_icon(),
            'action_color': self.get_action_color(),
            'details': self.details,
            'utilisateur_id': self.utilisateur_id,
            'utilisateur_nom': self.utilisateur.username if self.utilisateur else 'Système',
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'date_formatee': self.get_formatted_date(),
            'time_ago': self.get_time_ago()
        }
    
    def __repr__(self):
        return f'<IncidentHistorique {self.id}: {self.action} pour incident {self.incident_id}>'


# ============================================
# WORKFLOW D'APPROBATION POUR LES AUDITS
# ============================================

class WorkflowApprobation(db.Model):
    """Workflow d'approbation pour les audits avec approbateurs spécifiques"""
    __tablename__ = 'workflows_approbation'
    
    id = db.Column(db.Integer, primary_key=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    
    # Étape actuelle du workflow
    etape_actuelle = db.Column(db.String(50), default='brouillon')  # brouillon, en_relecture, approuve, valide, rejete
    historique_etapes = db.Column(db.JSON, default=[])
    
    # ============================================
    # APPROBATEURS SPÉCIFIQUES (NOUVEAU)
    # ============================================
    approbateur_niveau1_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    approbateur_niveau2_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    approbateur_niveau1_nom = db.Column(db.String(200), nullable=True)
    approbateur_niveau2_nom = db.Column(db.String(200), nullable=True)
    
    # Dates importantes
    date_envoi_relecture = db.Column(db.DateTime, nullable=True)
    date_approbation_niveau1 = db.Column(db.DateTime, nullable=True)
    date_approbation_niveau2 = db.Column(db.DateTime, nullable=True)
    date_rejet = db.Column(db.DateTime, nullable=True)
    date_validation_finale = db.Column(db.DateTime, nullable=True)
    
    # Commentaires
    commentaire_relecture = db.Column(db.Text, nullable=True)
    commentaire_approbation_niveau1 = db.Column(db.Text, nullable=True)
    commentaire_approbation_niveau2 = db.Column(db.Text, nullable=True)
    commentaire_rejet = db.Column(db.Text, nullable=True)
    
    # Notifications
    notification_envoyee_relecture = db.Column(db.Boolean, default=False)
    notification_envoyee_approbation_niveau1 = db.Column(db.Boolean, default=False)
    notification_envoyee_approbation_niveau2 = db.Column(db.Boolean, default=False)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    audit = db.relationship('Audit', backref='workflow_approbation', foreign_keys=[audit_id])
    approbateur_niveau1 = db.relationship('User', foreign_keys=[approbateur_niveau1_id], lazy='joined')
    approbateur_niveau2 = db.relationship('User', foreign_keys=[approbateur_niveau2_id], lazy='joined')
    createur = db.relationship('User', foreign_keys=[created_by], lazy='joined')
    
    # ============================================
    # MÉTHODES PRINCIPALES DU WORKFLOW
    # ============================================
    
    def envoyer_en_relecture(self, user_id, commentaire=None):
        """Envoyer l'audit en relecture (Niveau 1)"""
        from datetime import datetime
        
        if self.etape_actuelle != 'brouillon':
            raise ValueError("Seul un audit en brouillon peut être envoyé en relecture")
        
        ancienne_etape = self.etape_actuelle
        self.etape_actuelle = 'en_relecture'
        self.date_envoi_relecture = datetime.utcnow()
        self.commentaire_relecture = commentaire
        
        # Ajouter à l'historique
        self._ajouter_historique(ancienne_etape, 'en_relecture', user_id, commentaire)
        
        # Mettre à jour le statut de l'audit
        if self.audit:
            self.audit.statut = 'en_validation'
            self.audit.sous_statut = 'relecture'
        
        return True
    
    def approuver_niveau1(self, user_id, commentaire=None):
        """Approbation niveau 1 (responsable qualité)"""
        from datetime import datetime
        
        if self.etape_actuelle != 'en_relecture':
            raise ValueError("L'audit doit être en relecture pour être approuvé niveau 1")
        
        ancienne_etape = self.etape_actuelle
        self.etape_actuelle = 'approuve'
        self.date_approbation_niveau1 = datetime.utcnow()
        self.approbateur_niveau1_id = user_id
        self.commentaire_approbation_niveau1 = commentaire
        
        # Récupérer le nom de l'approbateur
        user = User.query.get(user_id)
        if user:
            self.approbateur_niveau1_nom = user.username
        
        self._ajouter_historique(ancienne_etape, 'approuve', user_id, commentaire)
        
        return True
    
    def approuver_niveau2(self, user_id, commentaire=None):
        """Approbation niveau 2 (direction) - Approbation finale"""
        from datetime import datetime
        
        if self.etape_actuelle != 'approuve' and self.etape_actuelle != 'en_relecture':
            raise ValueError("L'audit doit avoir été approuvé niveau 1")
        
        ancienne_etape = self.etape_actuelle
        self.etape_actuelle = 'valide'
        self.date_approbation_niveau2 = datetime.utcnow()
        self.approbateur_niveau2_id = user_id
        self.commentaire_approbation_niveau2 = commentaire
        
        # Récupérer le nom de l'approbateur
        user = User.query.get(user_id)
        if user:
            self.approbateur_niveau2_nom = user.username
        
        self._ajouter_historique(ancienne_etape, 'valide', user_id, commentaire)
        
        # Mettre à jour le statut de l'audit
        if self.audit:
            self.audit.statut = 'termine'
            self.audit.sous_statut = 'valide'
        
        return True
    
    def rejeter(self, user_id, raison):
        """Rejeter l'audit"""
        from datetime import datetime
        
        if self.etape_actuelle not in ['en_relecture', 'approuve']:
            raise ValueError("L'audit doit être en relecture ou en approbation pour être rejeté")
        
        ancienne_etape = self.etape_actuelle
        self.etape_actuelle = 'rejete'
        self.date_rejet = datetime.utcnow()
        self.commentaire_rejet = raison
        
        self._ajouter_historique(ancienne_etape, 'rejete', user_id, raison)
        
        # Remettre en brouillon pour correction
        if self.audit:
            self.audit.statut = 'planifie'
            self.audit.sous_statut = 'correction'
        
        return True
    
    def valider_final(self, user_id, commentaire=None):
        """Validation finale après corrections"""
        from datetime import datetime
        
        if self.etape_actuelle != 'rejete':
            raise ValueError("Seul un audit rejeté peut être validé finalement")
        
        ancienne_etape = self.etape_actuelle
        self.etape_actuelle = 'valide'
        self.date_validation_finale = datetime.utcnow()
        self.commentaire_approbation_niveau2 = commentaire
        
        self._ajouter_historique(ancienne_etape, 'valide', user_id, commentaire)
        
        if self.audit:
            self.audit.statut = 'termine'
            self.audit.sous_statut = 'valide'
        
        return True
    
    def _ajouter_historique(self, ancienne, nouvelle, user_id, commentaire):
        """Ajouter une entrée dans l'historique"""
        from models import User
        from datetime import datetime
        
        if not self.historique_etapes:
            self.historique_etapes = []
        
        # Récupérer le nom de l'utilisateur
        user = User.query.get(user_id)
        utilisateur_nom = user.username if user else 'Système'
        
        self.historique_etapes.append({
            'date': datetime.utcnow().isoformat(),
            'ancienne_etape': ancienne,
            'nouvelle_etape': nouvelle,
            'utilisateur_id': user_id,
            'utilisateur_nom': utilisateur_nom,
            'commentaire': commentaire
        })
        marquer_json_modifie(self, 'historique_etapes')
        
        # Garder seulement les 50 derniers
        if len(self.historique_etapes) > 50:
            self.historique_etapes = self.historique_etapes[-50:]
    
    # ============================================
    # MÉTHODES POUR LES APPROBATEURS SPÉCIFIQUES
    # ============================================
    
    def set_approbateur_niveau1(self, user_id):
        """Définit l'approbateur niveau 1"""
        from models import User
        
        self.approbateur_niveau1_id = user_id
        if user_id:
            user = User.query.get(user_id)
            self.approbateur_niveau1_nom = user.username if user else None
        else:
            self.approbateur_niveau1_nom = None
    
    def set_approbateur_niveau2(self, user_id):
        """Définit l'approbateur niveau 2"""
        from models import User
        
        self.approbateur_niveau2_id = user_id
        if user_id:
            user = User.query.get(user_id)
            self.approbateur_niveau2_nom = user.username if user else None
        else:
            self.approbateur_niveau2_nom = None
    
    def get_approbateur_niveau1(self):
        """Retourne l'objet User de l'approbateur niveau 1"""
        if self.approbateur_niveau1_id:
            return User.query.get(self.approbateur_niveau1_id)
        return None
    
    def get_approbateur_niveau2(self):
        """Retourne l'objet User de l'approbateur niveau 2"""
        if self.approbateur_niveau2_id:
            return User.query.get(self.approbateur_niveau2_id)
        return None
    
    def get_destinataires_alerte_niveau1(self):
        """Récupère les destinataires pour les alertes niveau 1"""
        # Priorité 1: Approbateur spécifique
        if self.approbateur_niveau1_id:
            user = User.query.get(self.approbateur_niveau1_id)
            return [user] if user else []
        
        # Priorité 2: Approbateurs par rôle
        return User.query.filter(
            User.client_id == self.client_id,
            User.is_active == True,
            User.role.in_(['admin', 'manager', 'responsable_qualite'])
        ).all()
    
    def get_destinataires_alerte_niveau2(self):
        """Récupère les destinataires pour les alertes niveau 2"""
        # Priorité 1: Approbateur spécifique
        if self.approbateur_niveau2_id:
            user = User.query.get(self.approbateur_niveau2_id)
            return [user] if user else []
        
        # Priorité 2: Approbateurs par rôle
        return User.query.filter(
            User.client_id == self.client_id,
            User.is_active == True,
            User.role.in_(['admin', 'directeur', 'direction', 'dg'])
        ).all()
    
    # ============================================
    # MÉTHODES D'AFFICHAGE POUR LES TEMPLATES
    # ============================================
    
    def get_etape_label(self):
        """Retourne le libellé de l'étape actuelle pour l'affichage"""
        labels = {
            'brouillon': '📝 Brouillon',
            'en_relecture': '🔍 En relecture',
            'approuve': '✅ Approuvé (Niveau 1)',
            'valide': '✓ Validé',
            'rejete': '❌ Rejeté'
        }
        return labels.get(self.etape_actuelle, self.etape_actuelle)
    
    def get_etape_label_simple(self):
        """Retourne le libellé simple (sans icône)"""
        labels = {
            'brouillon': 'Brouillon',
            'en_relecture': 'En relecture',
            'approuve': 'Approuvé Niveau 1',
            'valide': 'Validé',
            'rejete': 'Rejeté'
        }
        return labels.get(self.etape_actuelle, self.etape_actuelle)
    
    def get_couleur_etape(self):
        """Retourne la couleur Bootstrap pour l'étape"""
        couleurs = {
            'brouillon': 'secondary',
            'en_relecture': 'warning',
            'approuve': 'info',
            'valide': 'success',
            'rejete': 'danger'
        }
        return couleurs.get(self.etape_actuelle, 'secondary')
    
    def get_etape_icone(self):
        """Retourne l'icône FontAwesome pour l'étape"""
        icones = {
            'brouillon': 'fa-pen',
            'en_relecture': 'fa-eye',
            'approuve': 'fa-stamp',
            'valide': 'fa-check-double',
            'rejete': 'fa-times'
        }
        return icones.get(self.etape_actuelle, 'fa-question-circle')
    
    def get_etape_description(self):
        """Retourne la description de l'étape actuelle"""
        descriptions = {
            'brouillon': 'Rédaction en cours, l\'audit n\'est pas encore soumis à validation',
            'en_relecture': 'En attente de validation par le responsable qualité',
            'approuve': 'Validé niveau 1, en attente de la validation finale de la direction',
            'valide': 'Audit complètement validé et finalisé',
            'rejete': 'Audit rejeté, des corrections sont nécessaires'
        }
        return descriptions.get(self.etape_actuelle, 'Statut inconnu')
    
    def get_progression_pourcentage(self):
        """Retourne le pourcentage de progression du workflow"""
        progression = {
            'brouillon': 0,
            'en_relecture': 33,
            'approuve': 66,
            'valide': 100,
            'rejete': 0
        }
        return progression.get(self.etape_actuelle, 0)
    
    # ============================================
    # MÉTHODES DE VÉRIFICATION DES PERMISSIONS
    # ============================================
    
    def peut_approuver_niveau1(self, user):
        """Vérifie si l'utilisateur peut approuver niveau 1"""
        if not user.is_authenticated:
            return False
        if self.etape_actuelle != 'en_relecture':
            return False
        if user.role == 'super_admin':
            return True
        if user.is_client_admin:
            return True
        if self.approbateur_niveau1_id == user.id:
            return True
        if hasattr(user, 'has_permission') and user.has_permission('can_approve_audit_level1'):
            return True
        return False
    
    def peut_approuver_niveau2(self, user):
        """Vérifie si l'utilisateur peut approuver niveau 2"""
        if not user.is_authenticated:
            return False
        if self.etape_actuelle != 'approuve':
            return False
        if user.role == 'super_admin':
            return True
        if user.is_client_admin:
            return True
        if self.approbateur_niveau2_id == user.id:
            return True
        if hasattr(user, 'has_permission') and user.has_permission('can_approve_audit_level2'):
            return True
        return False
    
    def peut_rejeter(self, user):
        """Vérifie si l'utilisateur peut rejeter l'audit"""
        if not user.is_authenticated:
            return False
        if self.etape_actuelle not in ['en_relecture', 'approuve']:
            return False
        if user.role == 'super_admin':
            return True
        if user.is_client_admin:
            return True
        if self.approbateur_niveau1_id == user.id or self.approbateur_niveau2_id == user.id:
            return True
        return False
    
    def get_jours_dans_etape(self):
        """Retourne le nombre de jours passés dans l'étape actuelle"""
        from datetime import datetime
        
        date_reference = None
        if self.etape_actuelle == 'en_relecture':
            date_reference = self.date_envoi_relecture
        elif self.etape_actuelle == 'approuve':
            date_reference = self.date_approbation_niveau1
        elif self.etape_actuelle == 'rejete':
            date_reference = self.date_rejet
        elif self.etape_actuelle == 'valide':
            date_reference = self.date_approbation_niveau2 or self.date_validation_finale
        
        if date_reference:
            delta = datetime.utcnow() - date_reference
            return delta.days
        return 0
    
    def est_en_retard(self, seuil_jours=7):
        """Vérifie si l'étape actuelle dépasse le seuil de jours"""
        if self.etape_actuelle in ['en_relecture', 'approuve']:
            jours = self.get_jours_dans_etape()
            return jours > seuil_jours
        return False
    
    # ============================================
    # MÉTHODES DE SÉRIALISATION
    # ============================================
    
    def to_dict(self):
        """Convertit l'objet en dictionnaire pour l'API"""
        from models import User
        
        approbateur_niveau1_data = None
        if self.approbateur_niveau1_id:
            user = User.query.get(self.approbateur_niveau1_id)
            if user:
                approbateur_niveau1_data = {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'role': user.role
                }
        
        approbateur_niveau2_data = None
        if self.approbateur_niveau2_id:
            user = User.query.get(self.approbateur_niveau2_id)
            if user:
                approbateur_niveau2_data = {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'role': user.role
                }
        
        return {
            'id': self.id,
            'audit_id': self.audit_id,
            'etape_actuelle': self.etape_actuelle,
            'etape_label': self.get_etape_label(),
            'etape_couleur': self.get_couleur_etape(),
            'etape_icone': self.get_etape_icone(),
            'progression': self.get_progression_pourcentage(),
            'historique': self.historique_etapes,
            'dates': {
                'envoi_relecture': self.date_envoi_relecture.isoformat() if self.date_envoi_relecture else None,
                'approbation_niveau1': self.date_approbation_niveau1.isoformat() if self.date_approbation_niveau1 else None,
                'approbation_niveau2': self.date_approbation_niveau2.isoformat() if self.date_approbation_niveau2 else None,
                'rejet': self.date_rejet.isoformat() if self.date_rejet else None,
                'validation_finale': self.date_validation_finale.isoformat() if self.date_validation_finale else None
            },
            'commentaires': {
                'relecture': self.commentaire_relecture,
                'approbation_niveau1': self.commentaire_approbation_niveau1,
                'approbation_niveau2': self.commentaire_approbation_niveau2,
                'rejet': self.commentaire_rejet
            },
            'approbateurs': {
                'niveau1_id': self.approbateur_niveau1_id,
                'niveau1_nom': self.approbateur_niveau1_nom,
                'niveau1_data': approbateur_niveau1_data,
                'niveau2_id': self.approbateur_niveau2_id,
                'niveau2_nom': self.approbateur_niveau2_nom,
                'niveau2_data': approbateur_niveau2_data
            },
            'est_en_retard': self.est_en_retard(),
            'jours_dans_etape': self.get_jours_dans_etape(),
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<WorkflowApprobation {self.id} - Audit {self.audit_id} - {self.get_etape_label()}>'

# Modèle pour les clés API
# ============================================
# MODÈLE API KEY AVEC MULTI-TENANT
# ============================================



# ============================================
# MODÈLE POUR LES NOTIFICATIONS D'APPROBATION
# ============================================
class AlerteApprobation(db.Model):
    """Alertes d'approbation pour les audits"""
    __tablename__ = 'alertes_approbation'
    
    id = db.Column(db.Integer, primary_key=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False)
    
    # Type d'alerte
    type_alerte = db.Column(db.String(50), nullable=False)  # approbation_niveau1, approbation_niveau2, echeance, retard
    
    # Destinataire
    destinataire_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    # Message
    message = db.Column(db.Text, nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    
    # Statut
    est_lue = db.Column(db.Boolean, default=False)
    est_envoyee = db.Column(db.Boolean, default=False)
    
    # Dates
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)
    date_envoi = db.Column(db.DateTime)
    date_echeance = db.Column(db.DateTime)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Relations
    audit = db.relationship('Audit', backref='alertes_approbation')
    destinataire = db.relationship('User', foreign_keys=[destinataire_id])

# ============================================
# SERVICE D'ENVOI D'ALERTES D'APPROBATION
# ============================================
# 
# ✅ CORRECTION MAJEURE : gestion du contexte Flask
#
# PROBLÈME : APScheduler appelle `verifier_et_envoyer_alertes()` 
#            dans un thread séparé, SANS contexte Flask. Donc 
#            `db.session` lève une RuntimeError.
#
# SOLUTION : 
#   1. `verifier_et_envoyer_alertes()` crée le contexte avec 
#      `app.app_context()` puis délègue à `_executer_verification()`.
#   2. Toute la logique métier est dans `_executer_verification()`.
#   3. Les méthodes auxiliaires (`_creer_alerte_approbation`, etc.)
#      sont appelées depuis un contexte déjà actif.
#
# ============================================

# ============================================
# SERVICE D'ENVOI D'ALERTES D'APPROBATION
# ============================================
# 
# ✅ CORRECTION MAJEURE : gestion du contexte Flask
#
# PROBLÈME : APScheduler appelle `verifier_et_envoyer_alertes()` 
#            dans un thread séparé, SANS contexte Flask. Donc 
#            `db.session` lève une RuntimeError.
#
# SOLUTION : 
#   1. `verifier_et_envoyer_alertes()` crée le contexte avec 
#      `app.app_context()` puis délègue à `_executer_verification()`.
#   2. Toute la logique métier est dans `_executer_verification()`.
#   3. Les méthodes auxiliaires (`_creer_alerte_approbation`, etc.)
#      sont appelées depuis un contexte déjà actif.
#
# ✅ CORRECTION DÉDUPLICATION :
#   - 1 seule alerte NON LUE par (audit_id, destinataire_id, type_alerte)
#   - Pas de fenêtre temporelle (déduplication permanente)
#   - Réactivation au lieu de recréation si l'alerte avait été lue
#   - Invalidation automatique si le workflow a changé d'étape
#
# ✅ CORRECTION TRANSACTIONNELLE :
#   - Un SEUL commit à la fin de `_executer_verification()`
#   - Rollback global en cas d'erreur
#   - Plus de commits par alerte (performance ×10)
#
# ============================================


class ServiceAlerteApprobation:
    """
    Service pour gérer les alertes d'approbation d'audits.
    
    ⚠️ IMPORTANT : `verifier_et_envoyer_alertes()` est appelée 
    par APScheduler (pas de contexte Flask). Elle crée le contexte 
    elle-même avant d'appeler la logique métier interne.
    """
    
    # ============================================
    # POINT D'ENTRÉE PUBLIC (appelé par APScheduler)
    # ============================================
    
    @staticmethod
    def verifier_et_envoyer_alertes():
        """
        Point d'entrée appelé par APScheduler.
        
        Crée le contexte applicatif Flask et délègue 
        à `_executer_verification()`.
        
        Returns:
            int: Nombre d'alertes envoyées (créées ou réactivées)
        """
        # ⚠️ Import local pour éviter les imports circulaires
        # (app.py importe models.py, models.py ne doit pas importer app.py 
        #  au niveau module, mais peut le faire dans une fonction)
        from app import app
        
        with app.app_context():
            try:
                count = ServiceAlerteApprobation._executer_verification()
                return count
            except Exception as e:
                # Logger proprement, ne pas casser le scheduler
                import traceback
                _journal(f"❌ Erreur dans ServiceAlerteApprobation: {e}")
                traceback.print_exc()
                # Rollback en cas d'erreur
                try:
                    db.session.rollback()
                except Exception:
                    pass
                return 0
    
    # ============================================
    # LOGIQUE MÉTIER INTERNE (contexte déjà actif)
    # ============================================
    
    @staticmethod
    def _executer_verification():
        """
        Logique métier interne. Appelée uniquement depuis
        `verifier_et_envoyer_alertes()` avec un contexte déjà créé.
        
        ⚠️ Ne PAS appeler directement depuis APScheduler.
        
        ✅ Un SEUL commit à la fin (transaction globale).
        
        Returns:
            int: Nombre d'alertes créées ou réactivées
        """
        aujourdhui = _aujourdhui()
        alertes_traitees = 0
        
        # ============================================
        # 1. RÉCUPÉRER TOUS LES AUDITS ACTIFS
        # ============================================
        audits = Audit.query.filter_by(is_archived=False).all()
        
        _journal(f"🔍 Vérification des alertes d'approbation pour {len(audits)} audit(s)")
        
        try:
            for audit in audits:
                workflow = WorkflowApprobation.query.filter_by(audit_id=audit.id).first()
                if not workflow:
                    continue
                
                # ============================================
                # 2. ALERTES D'APPROBATION SELON L'ÉTAPE DU WORKFLOW
                # ============================================
                
                # --- Niveau 1 : En relecture ---
                if workflow.etape_actuelle == 'en_relecture':
                    approbateurs_niveau1 = User.query.filter(
                        User.client_id == audit.client_id,
                        User.is_active == True,
                        User.role.in_(['admin', 'manager', 'responsable_qualite'])
                    ).all()
                    
                    for approbateur in approbateurs_niveau1:
                        resultat = ServiceAlerteApprobation._creer_alerte_approbation(
                            audit=audit,
                            destinataire=approbateur,
                            type_alerte='approbation_niveau1',
                            titre=f"🔍 Audit à valider: {audit.reference}",
                            message=(
                                f"L'audit '{audit.titre}' est en attente "
                                f"de votre validation (Niveau 1)."
                            ),
                            workflow=workflow
                        )
                        if resultat:
                            alertes_traitees += 1
                
                # --- Niveau 2 : Approuvé par N1, en attente de validation finale ---
                elif workflow.etape_actuelle == 'approuve':
                    approbateurs_niveau2 = User.query.filter(
                        User.client_id == audit.client_id,
                        User.is_active == True,
                        User.role.in_(['admin', 'directeur', 'direction', 'dg'])
                    ).all()
                    
                    for approbateur in approbateurs_niveau2:
                        resultat = ServiceAlerteApprobation._creer_alerte_approbation(
                            audit=audit,
                            destinataire=approbateur,
                            type_alerte='approbation_niveau2',
                            titre=f"✅ Audit à approuver: {audit.reference}",
                            message=(
                                f"L'audit '{audit.titre}' est en attente "
                                f"de votre validation finale (Niveau 2)."
                            ),
                            workflow=workflow
                        )
                        if resultat:
                            alertes_traitees += 1
                
                # ============================================
                # 3. ALERTES D'ÉCHÉANCE POUR LES RECOMMANDATIONS (J-7)
                # ============================================
                
                echeances_proches = Recommandation.query.filter(
                    Recommandation.audit_id == audit.id,
                    Recommandation.date_echeance.isnot(None),
                    Recommandation.statut != 'termine',
                    Recommandation.date_echeance <= aujourdhui + timedelta(days=7),
                    Recommandation.date_echeance >= aujourdhui
                ).all()
                
                for reco in echeances_proches:
                    jours_restants = (reco.date_echeance - aujourdhui).days
                    responsable = reco.responsable
                    if responsable:
                        resultat = ServiceAlerteApprobation._creer_alerte_approbation(
                            audit=audit,
                            destinataire=responsable,
                            type_alerte='echeance',
                            titre=f"⚠️ Échéance dans {jours_restants} jour(s)",
                            message=(
                                f"La recommandation '{reco.description[:100]}...' "
                                f"arrive à échéance le "
                                f"{reco.date_echeance.strftime('%d/%m/%Y')}."
                            ),
                            workflow=workflow,
                            date_echeance=reco.date_echeance
                        )
                        if resultat:
                            alertes_traitees += 1
                
                # ============================================
                # 4. ALERTES DE RETARD POUR LES RECOMMANDATIONS
                # ============================================
                
                retards = Recommandation.query.filter(
                    Recommandation.audit_id == audit.id,
                    Recommandation.date_echeance.isnot(None),
                    Recommandation.statut != 'termine',
                    Recommandation.date_echeance < aujourdhui
                ).all()
                
                for reco in retards:
                    responsable = reco.responsable
                    if responsable:
                        jours_retard = (aujourdhui - reco.date_echeance).days
                        resultat = ServiceAlerteApprobation._creer_alerte_approbation(
                            audit=audit,
                            destinataire=responsable,
                            type_alerte='retard',
                            titre=f"🔴 RETARD de {jours_retard} jour(s)",
                            message=(
                                f"La recommandation '{reco.description[:100]}...' "
                                f"est en retard depuis le "
                                f"{reco.date_echeance.strftime('%d/%m/%Y')}."
                            ),
                            workflow=workflow,
                            date_echeance=reco.date_echeance,
                            jours_retard=jours_retard
                        )
                        if resultat:
                            alertes_traitees += 1
            
            # ============================================
            # 5. ✅ UN SEUL COMMIT POUR TOUT
            # ============================================
            db.session.commit()
            _journal(f"✅ Alertes d'approbation traitées : {alertes_traitees}")
            return alertes_traitees
        
        except Exception as e:
            db.session.rollback()
            import traceback
            _journal(f"❌ Erreur lors de la création des alertes : {e}")
            traceback.print_exc()
            return 0
    
    # ============================================
    # MÉTHODES AUXILIAIRES
    # ============================================
    
    @staticmethod
    def _get_approbateurs_niveau1(client_id):
        """Récupère les approbateurs niveau 1 (responsables qualité, managers, admins)"""
        return User.query.filter(
            User.client_id == client_id,
            User.is_active == True,
            User.role.in_(['admin', 'manager', 'responsable_qualite'])
        ).all()
    
    @staticmethod
    def _get_approbateurs_niveau2(client_id):
        """Récupère les approbateurs niveau 2 (direction)"""
        return User.query.filter(
            User.client_id == client_id,
            User.is_active == True,
            User.role.in_(['admin', 'directeur', 'direction', 'dg'])
        ).all()

    @staticmethod
    def _creer_alerte_approbation(
        audit, destinataire, type_alerte, titre, message, 
        workflow=None, date_echeance=None, jours_retard=None
    ):
        """
        Crée UNE SEULE alerte d'approbation par (audit, destinataire, type_alerte).
        
        ✅ DÉDUPLICATION PERMANENTE :
           - Pas de fenêtre temporelle
           - Si une alerte NON LUE existe déjà → on ne crée RIEN
           - Si une alerte LUE existe pour la même étape → on la remet à "non lue"
             au lieu d'en créer une nouvelle
           - Si l'étape du workflow a changé → on supprime les anciennes
           
        ⚠️ TRANSACTION : AUCUN commit ici. L'appelant (_executer_verification)
           gère le commit global.
        
        Returns:
            AlerteApprobation | None: L'alerte créée/réactivée, ou None si
            invalidée (workflow changé d'étape)
        """
        from datetime import datetime
        
        # ============================================
        # 0. INVALIDATION SI LE WORKFLOW A CHANGÉ D'ÉTAPE
        # ============================================
        if workflow:
            etape_attendue = {
                'approbation_niveau1': 'en_relecture',
                'approbation_niveau2': 'approuve',
            }.get(type_alerte)
            
            if etape_attendue and workflow.etape_actuelle != etape_attendue:
                # Le workflow n'est plus dans la bonne étape :
                # on supprime TOUTES les alertes de ce type pour cet audit
                AlerteApprobation.query.filter_by(
                    audit_id=audit.id,
                    type_alerte=type_alerte,
                    est_lue=False
                ).delete(synchronize_session=False)
                Notification.query.filter_by(
                    entite_type='audit',
                    entite_id=audit.id,
                    type_notification='alerte_approbation',
                    est_lue=False
                ).delete(synchronize_session=False)
                # ⚠️ Pas de commit ici — l'appelant s'en charge
                return None
        
        # ============================================
        # 1. CHERCHER UNE ALERTE EXISTANTE (LUE OU NON)
        # ============================================
        alerte_existante = AlerteApprobation.query.filter_by(
            audit_id=audit.id,
            destinataire_id=destinataire.id,
            type_alerte=type_alerte
        ).first()
        
        if alerte_existante:
            if alerte_existante.est_lue:
                # ✅ L'utilisateur l'avait lue, mais l'audit est toujours en attente :
                # on la remet à "non lue" au lieu d'en créer une nouvelle
                alerte_existante.est_lue = False
                alerte_existante.date_creation = datetime.utcnow()
                alerte_existante.titre = titre
                alerte_existante.message = message
                # ⚠️ Pas de commit ici
                return alerte_existante
            else:
                # ✅ Déjà non lue → on ne fait RIEN
                return alerte_existante
        
        # ============================================
        # 2. AUCUNE ALERTE EXISTANTE : CRÉATION
        # ============================================
        alerte = AlerteApprobation(
            audit_id=audit.id,
            destinataire_id=destinataire.id,
            type_alerte=type_alerte,
            titre=titre,
            message=message,
            client_id=audit.client_id,
            date_echeance=date_echeance
        )
        db.session.add(alerte)
        
        # Niveau d'urgence
        if type_alerte in ['retard', 'approbation_niveau2']:
            niveau_urgence = 'urgent'
        elif type_alerte == 'approbation_niveau1':
            niveau_urgence = 'important'
        else:
            niveau_urgence = 'normal'
        
        # Notification associée (une seule)
        notification_existante = Notification.query.filter_by(
            destinataire_id=destinataire.id,
            entite_type='audit',
            entite_id=audit.id,
            type_notification='alerte_approbation'
        ).first()
        
        if notification_existante:
            # Réactiver la notification existante
            notification_existante.est_lue = False
            notification_existante.titre = titre
            notification_existante.message = message
            notification_existante.urgence = niveau_urgence
            notification_existante.created_at = datetime.utcnow()
        else:
            notification = Notification(
                destinataire_id=destinataire.id,
                type_notification='alerte_approbation',
                titre=titre,
                message=message,
                urgence=niveau_urgence,
                entite_type='audit',
                entite_id=audit.id,
                client_id=audit.client_id
            )
            db.session.add(notification)
        
        # ⚠️ Pas de commit ici
        return alerte
    
    # ============================================
    # MÉTHODES DE LECTURE DES ALERTES
    # ============================================
    
    @staticmethod
    def get_alertes_non_lues(user_id, client_id=None):
        """
        Récupère les alertes non lues pour un utilisateur.
        
        Args:
            user_id: ID de l'utilisateur
            client_id: ID du client (optionnel, pour filtrage)
        
        Returns:
            list: Liste des AlerteApprobation
        """
        query = AlerteApprobation.query.filter(
            AlerteApprobation.destinataire_id == user_id,
            AlerteApprobation.est_lue == False
        )
        
        if client_id:
            query = query.filter(AlerteApprobation.client_id == client_id)
        
        return query.order_by(AlerteApprobation.date_creation.desc()).all()
    
    @staticmethod
    def get_alertes_par_type(user_id, type_alerte):
        """
        Récupère les alertes non lues d'un type spécifique.
        
        Args:
            user_id: ID de l'utilisateur
            type_alerte: Type d'alerte à filtrer
        
        Returns:
            list: Liste des AlerteApprobation
        """
        return AlerteApprobation.query.filter(
            AlerteApprobation.destinataire_id == user_id,
            AlerteApprobation.type_alerte == type_alerte,
            AlerteApprobation.est_lue == False
        ).order_by(AlerteApprobation.date_creation.desc()).all()
    
    @staticmethod
    def marquer_alerte_lue(alerte_id, user_id):
        """
        Marque une alerte comme lue.
        
        Args:
            alerte_id: ID de l'alerte
            user_id: ID de l'utilisateur (pour vérification)
        
        Returns:
            bool: True si succès, False sinon
        """
        alerte = AlerteApprobation.query.get(alerte_id)
        if not alerte:
            return False
        
        # Vérifier que l'alerte appartient à l'utilisateur
        if alerte.destinataire_id != user_id:
            return False
        
        alerte.est_lue = True
        db.session.commit()
        return True
    
    @staticmethod
    def marquer_toutes_alertes_lues(user_id, client_id=None):
        """
        Marque toutes les alertes d'un utilisateur comme lues.
        
        Args:
            user_id: ID de l'utilisateur
            client_id: ID du client (optionnel)
        
        Returns:
            int: Nombre d'alertes marquées comme lues
        """
        query = AlerteApprobation.query.filter(
            AlerteApprobation.destinataire_id == user_id,
            AlerteApprobation.est_lue == False
        )
        
        if client_id:
            query = query.filter(AlerteApprobation.client_id == client_id)
        
        count = query.update(
            {'est_lue': True}, 
            synchronize_session=False
        )
        db.session.commit()
        return count
    
    @staticmethod
    def get_statistiques_alertes(user_id, client_id=None):
        """
        Retourne les statistiques des alertes pour un utilisateur.
        
        Args:
            user_id: ID de l'utilisateur
            client_id: ID du client (optionnel)
        
        Returns:
            dict: Statistiques par type
        """
        query = AlerteApprobation.query.filter(
            AlerteApprobation.destinataire_id == user_id,
            AlerteApprobation.est_lue == False
        )
        
        if client_id:
            query = query.filter(AlerteApprobation.client_id == client_id)
        
        alertes = query.all()
        
        return {
            'total': len(alertes),
            'par_type': {
                'approbation_niveau1': len(
                    [a for a in alertes if a.type_alerte == 'approbation_niveau1']
                ),
                'approbation_niveau2': len(
                    [a for a in alertes if a.type_alerte == 'approbation_niveau2']
                ),
                'echeance': len(
                    [a for a in alertes if a.type_alerte == 'echeance']
                ),
                'retard': len(
                    [a for a in alertes if a.type_alerte == 'retard']
                )
            }
        }
# ============================================
# MODÈLES POUR LA BIBLIOTHÈQUE DE RISQUES AVEC SECTEUR ET DIRECTION
# ============================================

class SecteurActivite(db.Model):
    """Secteur d'activité (Banque, Assurance, Industrie, Santé, etc.)"""
    __tablename__ = 'secteurs_activite'
    
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    icone = db.Column(db.String(50), default='fa-building')
    couleur = db.Column(db.String(20), default='#3b82f6')
    ordre = db.Column(db.Integer, default=0)
    est_actif = db.Column(db.Boolean, default=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    directions = db.relationship('DirectionSecteur', back_populates='secteur', cascade='all, delete-orphan')
    risques = db.relationship('BibliothequeRisque', back_populates='secteur', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'code': self.code,
            'nom': self.nom,
            'description': self.description,
            'icone': self.icone,
            'couleur': self.couleur,
            'ordre': self.ordre,
            'nb_directions': len(self.directions),
            'nb_risques': len(self.risques)
        }
    
    def __repr__(self):
        return f'<SecteurActivite {self.code} - {self.nom}>'


class DirectionSecteur(db.Model):
    """Direction au sein d'un secteur (Finance, RH, IT, Commercial, etc.)"""
    __tablename__ = 'directions_secteur'
    
    id = db.Column(db.Integer, primary_key=True)
    secteur_id = db.Column(db.Integer, db.ForeignKey('secteurs_activite.id'), nullable=False)
    code = db.Column(db.String(20), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    ordre = db.Column(db.Integer, default=0)
    est_actif = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    secteur = db.relationship('SecteurActivite', back_populates='directions')
    risques = db.relationship('BibliothequeRisque', back_populates='direction', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'secteur_id': self.secteur_id,
            'code': self.code,
            'nom': self.nom,
            'description': self.description,
            'ordre': self.ordre,
            'nb_risques': len(self.risques)
        }
    
    def __repr__(self):
        return f'<DirectionSecteur {self.code} - {self.nom}>'


class BibliothequeRisque(db.Model):
    """Bibliothèque de risques prédéfinis - VERSION AVEC SECTEUR ET DIRECTION"""
    __tablename__ = 'bibliotheque_risques'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_bibliotheque_risques_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    intitule = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text)
    
    # Hiérarchie
    secteur_id = db.Column(db.Integer, db.ForeignKey('secteurs_activite.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('directions_secteur.id'), nullable=True)
    categorie = db.Column(db.String(100), nullable=False)
    sous_categorie = db.Column(db.String(100))
    
    # Niveaux par défaut
    impact_defaut = db.Column(db.Integer, default=3)
    probabilite_defaut = db.Column(db.Integer, default=3)
    niveau_criticite_defaut = db.Column(db.String(20), default='moyen')
    
    # Recommandations
    dispositifs_recommandes = db.Column(db.JSON, default=[])
    actions_recommandees = db.Column(db.JSON, default=[])
    kri_suggestions = db.Column(db.JSON, default=[])
    normes_associees = db.Column(db.JSON, default=[])
    
    # Mots-clés
    mots_cles = db.Column(db.JSON, default=[])
    
    # Usage
    nb_utilisations = db.Column(db.Integer, default=0)
    note_moyenne = db.Column(db.Float, default=0)
    
    # Statut
    est_publie = db.Column(db.Boolean, default=True)
    est_recommande = db.Column(db.Boolean, default=False)
    niveau_maturite = db.Column(db.Integer, default=1)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    secteur = db.relationship('SecteurActivite', back_populates='risques')
    direction = db.relationship('DirectionSecteur', back_populates='risques')
    createur = db.relationship('User', foreign_keys=[created_by])
    
    def __init__(self, **kwargs):
        super(BibliothequeRisque, self).__init__(**kwargs)
        if not self.reference:
            self.reference = self.generer_reference()
    
    def generer_reference(self):
        """Génère une référence unique"""
        prefix = "BR-"
        count = BibliothequeRisque.query.filter(
            BibliothequeRisque.reference.like(f'{prefix}%')
        ).count()
        return f"{prefix}{count + 1:04d}"
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'intitule': self.intitule,
            'description': self.description,
            'secteur_id': self.secteur_id,
            'secteur_nom': self.secteur.nom if self.secteur else None,
            'direction_id': self.direction_id,
            'direction_nom': self.direction.nom if self.direction else None,
            'categorie': self.categorie,
            'sous_categorie': self.sous_categorie,
            'impact_defaut': self.impact_defaut,
            'probabilite_defaut': self.probabilite_defaut,
            'niveau_criticite_defaut': self.niveau_criticite_defaut,
            'dispositifs_recommandes': self.dispositifs_recommandes,
            'actions_recommandees': self.actions_recommandees,
            'kri_suggestions': self.kri_suggestions,
            'nb_utilisations': self.nb_utilisations,
            'est_publie': self.est_publie,
            'mots_cles': self.mots_cles
        }
    
    def __repr__(self):
        return f'<BibliothequeRisque {self.reference} - {self.intitule[:50]}>'


class StatsBibliothequeRisque(db.Model):
    """Statistiques d'utilisation de la bibliothèque"""
    __tablename__ = 'stats_bibliotheque_risques'
    
    id = db.Column(db.Integer, primary_key=True)
    risque_bibliotheque_id = db.Column(db.Integer, db.ForeignKey('bibliotheque_risques.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    action = db.Column(db.String(50))  # 'consultation', 'creation', 'recommandation'
    date_action = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    risque_bibliotheque = db.relationship('BibliothequeRisque', backref='stats')
    
    def __repr__(self):
        return f'<StatsBibliothequeRisque {self.action} pour risque {self.risque_bibliotheque_id}>'




class ApiKey(db.Model):
    """Clés API pour l'accès aux API publiques"""
    __tablename__ = 'api_keys'
    
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    # Clés
    api_key = db.Column(db.String(64), unique=True, nullable=False)
    api_secret = db.Column(db.String(128), nullable=False)
    
    # Permissions
    permissions = db.Column(db.JSON, default={
        'read_audits': True,
        'write_audits': False,
        'read_constatations': True,
        'write_constatations': False,
        'read_recommandations': True,
        'write_recommandations': False,
        'read_plans_action': True,
        'write_plans_action': False,
        'read_risques': True,
        'write_risques': False,
        'read_kri': True,
        'write_kri': False,
        'read_veille': True,
        'write_veille': False
    })
    
    # Rate limiting
    rate_limit = db.Column(db.Integer, default=1000)  # Requêtes par heure
    rate_limit_window = db.Column(db.Integer, default=3600)  # Fenêtre en secondes
    
    # IP Whitelist (sécurité)
    ip_whitelist = db.Column(db.JSON, default=[])  # Liste des IP autorisées
    
    # Statistiques
    total_requests = db.Column(db.Integer, default=0)
    last_request_at = db.Column(db.DateTime)
    
    # Statut
    is_active = db.Column(db.Boolean, default=True)
    is_revoked = db.Column(db.Boolean, default=False)
    expires_at = db.Column(db.DateTime, nullable=True)
    
    # Audit
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    revoked_at = db.Column(db.DateTime)
    revoked_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    revoked_reason = db.Column(db.String(500))
    
    # Relations
    client = db.relationship('Client', backref='api_keys')
    createur = db.relationship('User', foreign_keys=[created_by], backref='api_keys_crees')
    revokeur = db.relationship('User', foreign_keys=[revoked_by], backref='api_keys_revoques')
    
    def generate_keys(self):
        """Générer une nouvelle paire de clés API"""
        import secrets
        self.api_key = secrets.token_urlsafe(32)
        self.api_secret = secrets.token_urlsafe(64)
        return self.api_key, self.api_secret
    
    def verify_signature(self, signature, method, path, body=''):
        """Vérifier la signature HMAC-SHA256"""
        import hmac
        import hashlib
        
        message = f"{method}\n{path}\n{body}\n{self.api_key}"
        expected = hmac.new(
            self.api_secret.encode(),
            message.encode(),
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(expected, signature)
    
    def has_permission(self, permission):
        """Vérifier si la clé a une permission"""
        return self.permissions.get(permission, False)
    
    def is_ip_allowed(self, ip):
        """Vérifier si l'IP est autorisée"""
        if not self.ip_whitelist:
            return True
        return ip in self.ip_whitelist
    
    def record_request(self):
        """Enregistrer une requête"""
        self.total_requests += 1
        self.last_request_at = datetime.utcnow()
        db.session.commit()
    
    def revoke(self, user_id, reason=None):
        """Révoquer la clé API"""
        self.is_active = False
        self.is_revoked = True
        self.revoked_at = datetime.utcnow()
        self.revoked_by = user_id
        self.revoked_reason = reason
    
    def to_dict(self, show_secret=False):
        data = {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'api_key': self.api_key,
            'permissions': self.permissions,
            'rate_limit': self.rate_limit,
            'total_requests': self.total_requests,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'last_request_at': self.last_request_at.isoformat() if self.last_request_at else None,
            'expires_at': self.expires_at.isoformat() if self.expires_at else None
        }
        if show_secret:
            data['api_secret'] = self.api_secret
        return data
    
    def __repr__(self):
        return f'<ApiKey {self.name} - {self.client.nom}>'


class ApiKeyUsageLog(db.Model):
    """Log des utilisations des clés API"""
    __tablename__ = 'api_key_usage_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    api_key_id = db.Column(db.Integer, db.ForeignKey('api_keys.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Requête
    method = db.Column(db.String(10), nullable=False)
    endpoint = db.Column(db.String(500), nullable=False)
    status_code = db.Column(db.Integer)
    response_time_ms = db.Column(db.Integer)
    
    # IP et User Agent
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(500))
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    api_key = db.relationship('ApiKey', backref='usage_logs')
    client = db.relationship('Client')

# ============================================
# SYSTÈME D'IMPORT DE DONNÉES
# ============================================

class ImportJob(db.Model):
    """Job d'import de données"""
    __tablename__ = 'import_jobs'
    
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    # Type d'import
    type_import = db.Column(db.String(50), nullable=False)  # risques, audits, constatations, etc.
    source = db.Column(db.String(50), default='excel')  # excel, csv, api
    
    # Fichier source
    fichier_nom = db.Column(db.String(500))
    fichier_chemin = db.Column(db.String(1000))
    
    # Traitement
    statut = db.Column(db.String(50), default='pending')  # pending, processing, completed, failed
    total_lignes = db.Column(db.Integer, default=0)
    lignes_traitees = db.Column(db.Integer, default=0)
    lignes_succes = db.Column(db.Integer, default=0)
    lignes_erreur = db.Column(db.Integer, default=0)
    
    # Résultats
    resultats = db.Column(db.JSON, default=[])
    erreurs = db.Column(db.JSON, default=[])
    
    # Mapping des colonnes
    mapping_colonnes = db.Column(db.JSON, default={})
    
    # Métadonnées
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    
    # Relations
    client = db.relationship('Client')
    createur = db.relationship('User', foreign_keys=[created_by])


class MappingTemplate(db.Model):
    """Templates de mapping pour les imports"""
    __tablename__ = 'mapping_templates'
    
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    type_import = db.Column(db.String(50), nullable=False)
    mapping = db.Column(db.JSON, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# ============================================
# MODÈLE POUR LES WEBHOOKS
# ============================================

class WebhookConfiguration(db.Model):
    """Configuration des webhooks pour les notifications externes"""
    __tablename__ = 'webhook_configurations'
    
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Nom et description
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    # URL de destination
    url = db.Column(db.String(500), nullable=False)
    
    # Type d'événements déclencheurs
    events = db.Column(db.JSON, default=[])  # ['audit.approuve', 'recommandation.echeance', etc.]
    
    # Format et authentification
    format = db.Column(db.String(20), default='json')  # json, form_encoded
    secret = db.Column(db.String(100), nullable=True)  # Secret pour signer les requêtes
    
    # Headers personnalisés
    custom_headers = db.Column(db.JSON, default={})
    
    # Statut
    is_active = db.Column(db.Boolean, default=True)
    
    # Statistiques
    total_sent = db.Column(db.Integer, default=0)
    total_success = db.Column(db.Integer, default=0)
    total_failed = db.Column(db.Integer, default=0)
    last_sent_at = db.Column(db.DateTime)
    last_error = db.Column(db.Text)
    
    # Audit
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Relations
    client = db.relationship('Client', backref='webhooks')
    createur = db.relationship('User', foreign_keys=[created_by])
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'url': self.url,
            'events': self.events,
            'is_active': self.is_active,
            'total_sent': self.total_sent,
            'total_success': self.total_success,
            'total_failed': self.total_failed,
            'last_sent_at': self.last_sent_at.isoformat() if self.last_sent_at else None,
            'last_error': self.last_error,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class WebhookDeliveryLog(db.Model):
    """Log des envois de webhooks"""
    __tablename__ = 'webhook_delivery_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    webhook_id = db.Column(db.Integer, db.ForeignKey('webhook_configurations.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Événement déclencheur
    event = db.Column(db.String(100), nullable=False)
    entite_type = db.Column(db.String(50))  # audit, recommandation, risque, etc.
    entite_id = db.Column(db.Integer)
    
    # Requête
    url = db.Column(db.String(500))
    payload = db.Column(db.JSON)
    response_status = db.Column(db.Integer)
    response_body = db.Column(db.Text)
    
    # Timing
    duration_ms = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Statut
    success = db.Column(db.Boolean, default=False)
    error_message = db.Column(db.Text)
    
    # Relations
    webhook = db.relationship('WebhookConfiguration', backref='delivery_logs')
    client = db.relationship('Client')
    
    def to_dict(self):
        return {
            'id': self.id,
            'event': self.event,
            'entite_type': self.entite_type,
            'entite_id': self.entite_id,
            'response_status': self.response_status,
            'duration_ms': self.duration_ms,
            'success': self.success,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'error_message': self.error_message
        }


class ActualisationCartographie(db.Model):
    __tablename__ = 'actualisations_cartographie'
    
    id = db.Column(db.Integer, primary_key=True)
    cartographie_id = db.Column(db.Integer, db.ForeignKey('cartographie.id'))
    campagne_id = db.Column(db.Integer, db.ForeignKey('campagnes_evaluation.id')) 
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_actualisation = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Statistiques
    nb_risques_total = db.Column(db.Integer)
    nb_risques_mis_a_jour = db.Column(db.Integer)
    nb_dispositifs_impactes = db.Column(db.Integer)
    nb_incidents_integres = db.Column(db.Integer)
    
    # Résultats
    nouveaux_critiques = db.Column(db.Integer)
    reduction_moyenne = db.Column(db.Float)
    
    # Métadonnées
    duree_ms = db.Column(db.Integer)
    statut = db.Column(db.String(20), default='success')  # success, partial, failed
    erreurs = db.Column(db.Text)  # JSON

# models.py - Ajoutez ces classes
class ProgrammeControle(db.Model):
    """Plan stratégique annuel de contrôle interne"""
    __tablename__ = 'programmes_controle'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_programmes_controle_client_reference'),)

    id = db.Column(db.Integer, primary_key=True)
    objectifs = db.Column(db.Text, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    reference = db.Column(db.String(20), nullable=False)
    annee = db.Column(db.Integer, nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    statut = db.Column(db.String(20), default='brouillon')  # brouillon, actif, archive
    
    # Relations
    missions = db.relationship('MissionControle', back_populates='programme', lazy='dynamic', cascade='all, delete-orphan')
    
    # Clés étrangères (multi-tenant)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class MissionControle(db.Model):
    """Mission de contrôle assignée à une Direction/Service"""
    __tablename__ = 'missions_controle'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_missions_controle_client_reference'),)

    id = db.Column(db.Integer, primary_key=True)
    date_fin_reelle = db.Column(db.Date, nullable=True)   # écrit par l'application mais absent de la base (recette nov. 2026)
    reference = db.Column(db.String(20), nullable=False)
    intitule = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Dates de planification
    date_debut = db.Column(db.Date, nullable=False)
    date_fin = db.Column(db.Date, nullable=False)
    
    # Workflow
    statut = db.Column(db.String(20), default='brouillon')  # brouillon, soumis, en_cours, termine, rejete
    niveau_escalade = db.Column(db.Integer, default=1)  # 1: Opérationnel, 2: Supervision, 3: Direction
    
    # Résultats
    taux_realisation = db.Column(db.Float, default=0.0)
    commentaire_general = db.Column(db.Text)
    validation_commentaire = db.Column(db.Text)
    
    # Relations
    programme_id = db.Column(db.Integer, db.ForeignKey('programmes_controle.id'))
    programme = db.relationship('ProgrammeControle', back_populates='missions')
    
    # Organisation cible
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'))
    direction = db.relationship('Direction')
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'))
    service = db.relationship('Service')
    
    # Responsables
    responsable_n1_id = db.Column(db.Integer, db.ForeignKey('user.id'))  # Exécutant
    responsable_n2_id = db.Column(db.Integer, db.ForeignKey('user.id'))  # Validateur (N+1)
    responsable_n1 = db.relationship('User', foreign_keys=[responsable_n1_id])
    responsable_n2 = db.relationship('User', foreign_keys=[responsable_n2_id])
    
    # Tâches associées
    taches = db.relationship('TacheControle', back_populates='mission', lazy='dynamic', cascade='all, delete-orphan')
    
    # Traçabilité
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class TacheControle(db.Model):
    """Tâche élémentaire de contrôle (Niveau 1)"""
    __tablename__ = 'taches_controle'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_taches_controle_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(20), nullable=False)
    intitule = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Typage (Clé pour les modules)
    type_tache = db.Column(db.String(30), nullable=False)  # controle, plan_action, qualite, reglementaire
    donnees_specifiques = db.Column(db.JSON)  # Stocke les champs spécifiques au type
    
    # Planification
    date_prevue = db.Column(db.Date, nullable=False)
    date_realisation = db.Column(db.Date)
    
    # Workflow & Résultats
    statut = db.Column(db.String(20), default='a_faire')  # a_faire, en_cours, termine, bloque
    resultat = db.Column(db.Text)  # Constate, observations, etc.
    preuves = db.Column(db.String(500))  # Chemin vers fichier
    
    # Relations
    mission_id = db.Column(db.Integer, db.ForeignKey('missions_controle.id'))
    mission = db.relationship('MissionControle', back_populates='taches')
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    responsable = db.relationship('User')
    
    # Traçabilité
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ValidationTrace(db.Model):
    """Traçabilité des actions de validation (Workflow)"""
    __tablename__ = 'validation_traces'

    id = db.Column(db.Integer, primary_key=True)
    entite_type = db.Column(db.String(50))  # 'mission' ou 'tache'
    entite_id = db.Column(db.Integer)
    action = db.Column(db.String(50))  # 'soumission', 'validation_n2', 'rejet'
    commentaire = db.Column(db.Text)
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    utilisateur = db.relationship('User')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'))

# ============================================
# MODÈLES C2N CORRIGÉS
# ============================================

class ReferentielControle(db.Model):
    """Référentiel des contrôles"""
    __tablename__ = 'referentiel_controles'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'code_controle', name='uq_referentiel_controles_client_code_controle'),)
    
    id = db.Column(db.Integer, primary_key=True)
    code_controle = db.Column(db.String(50), nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    processus = db.Column(db.String(100))
    metier = db.Column(db.String(100))
    objectif = db.Column(db.Text)
    risques_couverts = db.Column(db.Text)
    # Rattachement structuré à la cartographie (egalyx/c2n_cartographie.py) : identifiants des risques et des
    # dispositifs de maîtrise testés par ce contrôle ; fréquence d'exécution du contrôle (taille d'échantillon)
    risques_ids = db.Column(db.JSON)
    dispositifs_ids = db.Column(db.JSON)
    frequence_execution = db.Column(db.String(30))
    frequence = db.Column(db.String(20))
    
    # Clés étrangères
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_archived = db.Column(db.Boolean, default=False)
    
    # Relations SIMPLES
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    planifications = db.relationship('PlanificationControle', backref='referentiel', lazy='dynamic')


class PlanificationControle(db.Model):
    """Planification des contrôles - Version complète avec workflow"""
    __tablename__ = 'planification_controles'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_planification_controles_client_reference'),)
    
    # ============================================
    # IDENTIFICATION DE BASE
    # ============================================
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    annee = db.Column(db.Integer, nullable=False)
    mois = db.Column(db.Integer)
    perimetre = db.Column(db.String(500))
    date_prevue = db.Column(db.Date, nullable=False)
    statut = db.Column(db.String(20), default='a_faire', index=True)
    type_test = db.Column(db.String(20), default='efficacite')   # conception | efficacite | les_deux
    taille_echantillon = db.Column(db.Integer)                      # taille recommandée retenue
    version = db.Column(db.Integer, default=1, nullable=False)

    # ============================================
    # CLÉS ÉTRANGÈRES
    # ============================================
    referentiel_id = db.Column(db.Integer, db.ForeignKey('referentiel_controles.id'), nullable=False)
    execution_id = db.Column(db.Integer, db.ForeignKey('execution_controle.id'), nullable=True)
    controleur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # ============================================
    # ORGANISATION CIBLE
    # ============================================
    pays_id = db.Column(db.Integer, db.ForeignKey('pays.id'), nullable=True)
    pole_id = db.Column(db.Integer, db.ForeignKey('poles.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=True)
    organisation_manuel = db.Column(db.String(200), nullable=True)
    
    # ============================================
    # WORKFLOW DE VALIDATION
    # ============================================
    # Soumission
    soumis_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_soumission = db.Column(db.DateTime, nullable=True)
    commentaire_soumission = db.Column(db.Text, nullable=True)
    
    # Validation
    validateur_requis_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    valide_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_validation = db.Column(db.DateTime, nullable=True)
    commentaire_validation = db.Column(db.Text, nullable=True)
    
    # Rejet
    rejete_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_rejet = db.Column(db.DateTime, nullable=True)
    raison_rejet = db.Column(db.Text, nullable=True)
    
    # Réouverture
    rouvert_par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_rouverture = db.Column(db.DateTime, nullable=True)
    raison_rouverture = db.Column(db.Text, nullable=True)
    
    # ============================================
    # AUDIT TRAIL (HISTORIQUE JSON)
    # ============================================
    historique_actions = db.Column(db.JSON, default=[])
    
    # ============================================
    # TIMESTAMPS
    # ============================================
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ============================================
    # ARCHIVAGE
    # ============================================
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime, nullable=True)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    archive_reason = db.Column(db.Text, nullable=True)
    
    # ============================================
    # RELATIONS
    # ============================================
    # Relations existantes
    controleur = db.relationship('User', foreign_keys=[controleur_id], backref='planifications_controleur')
    createur = db.relationship('User', foreign_keys=[created_by], backref='planifications_creees')
    execution = db.relationship('ExecutionControle', backref='planification', uselist=False)
    archive_user = db.relationship('User', foreign_keys=[archived_by], backref='planifications_archivees')
    
    # Relations organisationnelles
    pays = db.relationship('Pays', foreign_keys=[pays_id], backref='planifications')
    pole = db.relationship('Pole', foreign_keys=[pole_id], backref='planifications')
    direction = db.relationship('Direction', foreign_keys=[direction_id], backref='planifications')
    service = db.relationship('Service', foreign_keys=[service_id], backref='planifications')
    
    # Relations workflow
    soumis_par = db.relationship('User', foreign_keys=[soumis_par_id], backref='planifications_soumises')
    validateur_requis = db.relationship('User', foreign_keys=[validateur_requis_id], backref='planifications_a_valider')
    valide_par = db.relationship('User', foreign_keys=[valide_par_id], backref='planifications_validees')
    rejete_par = db.relationship('User', foreign_keys=[rejete_par_id], backref='planifications_rejetees')
    rouvert_par = db.relationship('User', foreign_keys=[rouvert_par_id], backref='planifications_rouvertes')
    
    # ============================================
    # MÉTHODES D'AFFICHAGE
    # ============================================
    
    def get_statut_label(self):
        """Retourne le libellé du statut pour l'affichage"""
        labels = {
            'a_faire': '📋 À faire',
            'en_cours': '▶️ En cours',
            'soumis': '📤 Soumis',
            'valide': '✅ Validé',
            'rejete': '❌ Rejeté'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        """Retourne la classe CSS pour le statut"""
        css = {
            'a_faire': 'secondary',
            'en_cours': 'primary',
            'soumis': 'warning',
            'valide': 'success',
            'rejete': 'danger'
        }
        return css.get(self.statut, 'secondary')
    
    def get_statut_icone(self):
        """Retourne l'icône pour le statut"""
        icones = {
            'a_faire': 'fa-circle',
            'en_cours': 'fa-play-circle',
            'soumis': 'fa-paper-plane',
            'valide': 'fa-check-circle',
            'rejete': 'fa-times-circle'
        }
        return icones.get(self.statut, 'fa-question-circle')
    
    # ============================================
    # MÉTHODES DE TRANSITION (AVEC PERMISSIONS)
    # ============================================
    
    def _ajouter_historique(self, action, user_id, details, ancien_statut=None, nouveau_statut=None):
        """Ajoute une entrée dans l'historique des actions"""
        if not self.historique_actions:
            self.historique_actions = []
        
        # Récupérer le nom de l'utilisateur
        user = User.query.get(user_id)
        utilisateur_nom = user.username if user else 'Système'
        
        entry = {
            'date': datetime.utcnow().isoformat(),
            'action': action,
            'utilisateur_id': user_id,
            'utilisateur_nom': utilisateur_nom,
            'details': details,
            'ancien_statut': ancien_statut,
            'nouveau_statut': nouveau_statut
        }
        self.historique_actions.append(entry)
        marquer_json_modifie(self, 'historique_actions')
        
        # Garder seulement les 100 derniers
        if len(self.historique_actions) > 100:
            self.historique_actions = self.historique_actions[-100:]
    
    def _is_admin_or_manager(self, user):
        """Utilise le helper centralisé"""
        return user._is_admin_c2n()

    def _is_validateur(self, user):
        """Utilise les permissions centralisées"""
        return user.peut_valider_planification(self)

    def _is_controleur(self, user):
        """Vérifie si l'utilisateur est le contrôleur assigné"""
        return self.controleur_id == user.id
    
    # ============================================
    # TRANSITIONS D'ÉTAT
    # ============================================
    
    def demarrer(self, user):
        """Démarrer la planification (a_faire -> en_cours)"""
        if self.statut != 'a_faire':
            return False, "Seules les planifications 'À faire' peuvent être démarrées"
        
        if not self._is_controleur(user) and not self._is_admin_or_manager(user):
            return False, "Seul le contrôleur assigné peut démarrer la planification"
        
        ancien = self.statut
        self.statut = 'en_cours'
        self._ajouter_historique('demarrage', user.id, "Planification démarrée", ancien, self.statut)
        self.updated_at = datetime.utcnow()
        
        return True, "Planification démarrée avec succès"
    
    def soumettre(self, user, commentaire=None):
        if self.statut != 'en_cours':
            return False, "Seules les planifications 'En cours' peuvent être soumises"
        
        if not self._is_controleur(user):
            return False, "Seul le contrôleur assigné peut soumettre la planification"
        
        if self.execution_id is None:
            return False, "Veuillez d'abord créer une exécution de contrôle"
        
        ancien = self.statut
        self.statut = 'soumis'
        self.soumis_par_id = user.id
        self.date_soumission = datetime.utcnow()
        self.commentaire_soumission = commentaire
        self.version += 1  # ✅ Incrément
        self._ajouter_historique('soumission', user.id, commentaire or "Planification soumise", ancien, self.statut)
        self.updated_at = datetime.utcnow()
        
        return True, "Planification soumise à validation"
    
    def valider(self, user, commentaire=None):
        """Valider la planification (soumis -> valide)"""
        if self.statut != 'soumis':
            return False, "Seules les planifications soumises peuvent être validées"
        
        if self._is_controleur(user):
            return False, "Le contrôleur ne peut pas valider sa propre planification"
        
        if not self._is_validateur(user):
            return False, "Vous n'avez pas les droits pour valider cette planification"
        
        ancien = self.statut
        self.statut = 'valide'
        self.valide_par_id = user.id
        self.date_validation = datetime.utcnow()
        self.commentaire_validation = commentaire
        self._ajouter_historique('validation', user.id, commentaire or "Planification validée", ancien, self.statut)
        self.updated_at = datetime.utcnow()
        
        return True, "Planification validée avec succès"
    
    def rejeter(self, user, raison):
        """Rejeter la planification (soumis -> rejete)"""
        if self.statut != 'soumis':
            return False, "Seules les planifications soumises peuvent être rejetées"
        
        if self._is_controleur(user):
            return False, "Le contrôleur ne peut pas rejeter sa propre planification"
        
        if not self._is_validateur(user):
            return False, "Vous n'avez pas les droits pour rejeter cette planification"
        
        if not raison or len(raison.strip()) < 5:
            return False, "Veuillez fournir une raison détaillée du rejet (minimum 5 caractères)"
        
        ancien = self.statut
        self.statut = 'rejete'
        self.rejete_par_id = user.id
        self.date_rejet = datetime.utcnow()
        self.raison_rejet = raison
        self._ajouter_historique('rejet', user.id, raison, ancien, self.statut)
        self.updated_at = datetime.utcnow()
        
        return True, "Planification rejetée"
    
    def rouvrir(self, user, raison=None):
        """
        Rouvrir une planification validée ou rejetée (admin uniquement).
        ✅ Limite : 3 réouvertures maximum par planification.
        """
        if self.statut not in ['valide', 'rejete']:
            return False, "Seules les planifications validées ou rejetées peuvent être rouvertes"
        
        # ✅ Vérification du nombre de réouvertures
        nb_rouvertures = sum(
            1 for h in (self.historique_actions or [])
            if h.get('action') == 'reouverture'
        )
        
        if nb_rouvertures >= 3:
            return False, (
                "Limite de 3 réouvertures atteinte. "
                "Contactez un administrateur pour une intervention manuelle."
            )
        
        ancien = self.statut
        self.statut = 'a_faire'
        self.rouvert_par_id = user.id
        self.date_rouverture = datetime.utcnow()
        self.raison_rouverture = raison
        
        # Réinitialiser les champs de workflow
        self.soumis_par_id = None
        self.date_soumission = None
        self.commentaire_soumission = None
        self.valide_par_id = None
        self.date_validation = None
        self.commentaire_validation = None
        self.rejete_par_id = None
        self.date_rejet = None
        self.raison_rejet = None
        
        # ✅ Incrémenter la version
        self.version += 1
        
        self._ajouter_historique(
            'reouverture', user.id,
            raison or f"Planification rouverte ({nb_rouvertures + 1}/3)",
            ancien, self.statut
        )
        self.updated_at = datetime.utcnow()
        
        return True, f"Planification rouverte ({nb_rouvertures + 1}/3)"
    
    # ============================================
    # MÉTHODES DE PERMISSIONS (POUR LES TEMPLATES)
    # ============================================
    
    def peut_etre_demarre(self, user):
        """Vérifie si l'utilisateur peut démarrer"""
        if self.statut != 'a_faire':
            return False
        return self._is_controleur(user) or self._is_admin_or_manager(user)
    
    def peut_etre_soumis(self, user):
        """Vérifie si l'utilisateur peut soumettre"""
        if self.statut != 'en_cours':
            return False
        if self.execution_id is None:
            return False
        return self._is_controleur(user)
    
    def peut_etre_valide(self, user):
        """Vérifie si l'utilisateur peut valider"""
        if self.statut != 'soumis':
            return False
        if self._is_controleur(user):
            return False
        return self._is_validateur(user)
    
    def peut_etre_rejete(self, user):
        """Vérifie si l'utilisateur peut rejeter"""
        if self.statut != 'soumis':
            return False
        if self._is_controleur(user):
            return False
        return self._is_validateur(user)
    
    def peut_etre_rouvert(self, user):
        """Vérifie si l'utilisateur peut rouvrir"""
        if self.statut not in ['valide', 'rejete']:
            return False
        return self._is_admin_or_manager(user)
    
    # ============================================
    # PROPRIÉTÉS CALCULÉES
    # ============================================
    
    @property
    def progression(self):
        """Calcule la progression du workflow (0-100%)"""
        progression_map = {
            'a_faire': 0,
            'en_cours': 25,
            'soumis': 50,
            'valide': 100,
            'rejete': 0
        }
        return progression_map.get(self.statut, 0)
    
    @property
    def est_en_retard(self):
        """Vérifie si la planification est en retard"""
        if self.date_prevue and self.statut not in ['valide', 'rejete', 'archive']:
            return _aujourdhui() > self.date_prevue
        return False
    
    @property
    def jours_restants(self):
        """Retourne le nombre de jours restants avant la date prévue"""
        if self.date_prevue and self.statut not in ['valide', 'rejete', 'archive']:
            delta = self.date_prevue - _aujourdhui()
            return max(0, delta.days)
        return 0
    
    @property
    def referentiel(self):
        """Retourne le référentiel associé"""
        from models import ReferentielControle
        return ReferentielControle.query.get(self.referentiel_id)
    
    @property
    def organisation_complete(self):
        """Retourne le nom complet de l'organisation cible"""
        if self.organisation_manuel:
            return self.organisation_manuel
        elif self.service:
            return f"{self.service.nom} ({self.direction.nom if self.direction else ''})"
        elif self.direction:
            return self.direction.nom
        elif self.pole:
            return self.pole.nom
        elif self.pays:
            return self.pays.nom
        return "Non spécifiée"
    
    @property
    def organisation_hierarchie(self):
        """Retourne la hiérarchie complète de l'organisation"""
        parties = []
        if self.pays:
            parties.append(self.pays.nom)
        if self.pole:
            parties.append(self.pole.nom)
        if self.direction:
            parties.append(self.direction.nom)
        if self.service:
            parties.append(self.service.nom)
        if self.organisation_manuel:
            parties.append(self.organisation_manuel)
        return " > ".join(parties) if parties else "Non spécifiée"
    
    # ============================================
    # MÉTHODES D'ARCHIVAGE
    # ============================================
    
    def archiver(self, user_id, raison=None):
        """Archive la planification"""
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.archive_reason = raison
        self.updated_at = datetime.utcnow()
        return True
    
    def restaurer(self):
        """Restaure une planification archivée"""
        self.is_archived = False
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.updated_at = datetime.utcnow()
        return True
    
    # ============================================
    # MÉTHODES STATIQUES
    # ============================================
    
    @staticmethod
    def generer_reference(client_id, annee):
        """Génère une référence unique"""
        prefix = f"PLAN-{annee}-"
        
        count = PlanificationControle.query.filter(
            PlanificationControle.client_id == client_id,
            PlanificationControle.annee == annee,
            PlanificationControle.reference.like(f'{prefix}%')
        ).count()
        
        numero = count + 1
        reference = f"{prefix}{numero:04d}"
        
        while PlanificationControle.query.filter_by(reference=reference).first():
            numero += 1
            reference = f"{prefix}{numero:04d}"
        
        return reference
    
    @staticmethod
    def get_validateur_par_defaut(client_id, exclude_user_id=None):
        """Récupère le validateur par défaut pour un client"""
        from models import User
        
        query = User.query.filter(
            User.client_id == client_id,
            User.is_active == True,
            User.role.in_(['responsable_qualite', 'manager', 'admin'])
        )
        
        if exclude_user_id:
            query = query.filter(User.id != exclude_user_id)
        
        return query.order_by(
            db.case(
                (User.role == 'responsable_qualite', 1),
                (User.role == 'manager', 2),
                (User.role == 'admin', 3),
                else_=4
            )
        ).first()
    
    # ============================================
    # SÉRIALISATION
    # ============================================
    
    def to_dict(self, include_workflow=True):
        """Convertit l'objet en dictionnaire pour l'API"""
        base_dict = {
            'id': self.id,
            'reference': self.reference,
            'annee': self.annee,
            'mois': self.mois,
            'perimetre': self.perimetre,
            'date_prevue': self.date_prevue.isoformat() if self.date_prevue else None,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'statut_css': self.get_statut_css(),
            'progression': self.progression,
            'est_en_retard': self.est_en_retard,
            'jours_restants': self.jours_restants,
            'controleur': self.controleur.username if self.controleur else None,
            'controleur_id': self.controleur_id,
            'referentiel_id': self.referentiel_id,
            'referentiel_nom': self.referentiel.nom if self.referentiel else None,
            'execution_id': self.execution_id,
            'organisation': {
                'pays_id': self.pays_id,
                'pays_nom': self.pays.nom if self.pays else None,
                'pole_id': self.pole_id,
                'pole_nom': self.pole.nom if self.pole else None,
                'direction_id': self.direction_id,
                'direction_nom': self.direction.nom if self.direction else None,
                'service_id': self.service_id,
                'service_nom': self.service.nom if self.service else None,
                'manuel': self.organisation_manuel,
                'complet': self.organisation_complete,
                'hierarchie': self.organisation_hierarchie
            },
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'is_archived': self.is_archived
        }
        
        if include_workflow:
            base_dict.update({
                'workflow': {
                    'soumis_par': self.soumis_par.username if self.soumis_par else None,
                    'date_soumission': self.date_soumission.isoformat() if self.date_soumission else None,
                    'validateur_requis': self.validateur_requis.username if self.validateur_requis else None,
                    'valide_par': self.valide_par.username if self.valide_par else None,
                    'date_validation': self.date_validation.isoformat() if self.date_validation else None,
                    'commentaire_validation': self.commentaire_validation,
                    'rejete_par': self.rejete_par.username if self.rejete_par else None,
                    'date_rejet': self.date_rejet.isoformat() if self.date_rejet else None,
                    'raison_rejet': self.raison_rejet,
                    'rouvert_par': self.rouvert_par.username if self.rouvert_par else None,
                    'date_rouverture': self.date_rouverture.isoformat() if self.date_rouverture else None,
                    'historique': self.historique_actions[-20:] if self.historique_actions else []
                }
            })
        
        return base_dict
    
    def __repr__(self):
        return f'<PlanificationControle {self.reference}>'

# ============================================
# JOURNAL D'AUDIT C2N CENTRALISÉ
# ============================================

class JournalAuditC2N(db.Model):
    """
    Journal d'audit centralisé pour toutes les actions C2N.
    Permet une vue globale de qui a fait quoi et quand.
    """
    __tablename__ = 'journal_audit_c2n'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Qui
    utilisateur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    utilisateur_nom = db.Column(db.String(100), nullable=False)  # Snapshot du nom
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(500))
    
    # Quoi
    action = db.Column(db.String(50), nullable=False, index=True)
    # valeurs : 'creation', 'modification', 'demarrage', 'soumission', 
    #           'validation', 'rejet', 'reouverture', 'annulation',
    #           'execution', 'anomalie_creation', 'anomalie_modification',
    #           'anomalie_ecartement', 'nc_creation', 'recommandation_creation'
    
    # Sur quoi
    entite_type = db.Column(db.String(50), nullable=False, index=True)
    # valeurs : 'planification', 'execution', 'anomalie', 'non_conformite', 'recommandation', 'plan_action'
    
    entite_id = db.Column(db.Integer, nullable=False, index=True)
    entite_reference = db.Column(db.String(50))  # Snapshot de la référence
    
    # Détails
    ancien_statut = db.Column(db.String(30))
    nouveau_statut = db.Column(db.String(30))
    details = db.Column(db.JSON, default={})  # Champs modifiés, commentaires, etc.
    
    # Quand
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)
    
    # Multi-tenant
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    
    # ============================================
    # RELATIONS
    # ============================================
    utilisateur = db.relationship('User', foreign_keys=[utilisateur_id])
    client = db.relationship('Client')
    
    # ============================================
    # INDEX COMPOSITES
    # ============================================
    __table_args__ = (
        db.Index('ix_journal_c2n_client_date', 'client_id', 'created_at'),
        db.Index('ix_journal_c2n_entite', 'entite_type', 'entite_id'),
        db.Index('ix_journal_c2n_action_date', 'action', 'created_at'),
    )
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    @classmethod
    def log(cls, user, action, entite_type, entite_id, 
            entite_reference=None, ancien_statut=None, nouveau_statut=None,
            details=None, ip_address=None, user_agent=None):
        """
        Crée une entrée dans le journal d'audit.
        
        Usage :
            JournalAuditC2N.log(
                user=current_user,
                action='soumission',
                entite_type='planification',
                entite_id=planif.id,
                entite_reference=planif.reference,
                ancien_statut='en_cours',
                nouveau_statut='soumis',
                details={'commentaire': 'Soumission rapide'}
            )
        """
        # Récupérer le contexte Flask si possible
        if ip_address is None or user_agent is None:
            try:
                from flask import request, has_request_context
                if has_request_context():
                    ip_address = ip_address or request.remote_addr
                    user_agent = user_agent or (
                        request.user_agent.string[:500] if request.user_agent else None
                    )
            except Exception:
                pass
        
        entry = cls(
            utilisateur_id=user.id,
            utilisateur_nom=user.username,
            action=action,
            entite_type=entite_type,
            entite_id=entite_id,
            entite_reference=entite_reference,
            ancien_statut=ancien_statut,
            nouveau_statut=nouveau_statut,
            details=details or {},
            client_id=user.client_id,
            ip_address=ip_address,
            user_agent=user_agent
        )
        db.session.add(entry)
        return entry
    
    @classmethod
    def get_pour_entite(cls, entite_type, entite_id, limit=50):
        """Retourne l'historique d'une entité spécifique"""
        return cls.query.filter_by(
            entite_type=entite_type,
            entite_id=entite_id
        ).order_by(cls.created_at.desc()).limit(limit).all()
    
    @classmethod
    def get_pour_client(cls, client_id, page=1, per_page=50, 
                       utilisateur_id=None, action=None, entite_type=None):
        """Retourne l'historique paginé pour un client avec filtres"""
        query = cls.query.filter_by(client_id=client_id)
        
        if utilisateur_id:
            query = query.filter_by(utilisateur_id=utilisateur_id)
        if action:
            query = query.filter_by(action=action)
        if entite_type:
            query = query.filter_by(entite_type=entite_type)
        
        return query.order_by(cls.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
    
    def get_action_label(self):
        """Retourne le libellé lisible de l'action"""
        labels = {
            'creation': '🆕 Création',
            'modification': '✏️ Modification',
            'demarrage': '▶️ Démarrage',
            'soumission': '📤 Soumission',
            'validation': '✅ Validation',
            'rejet': '❌ Rejet',
            'reouverture': '🔄 Réouverture',
            'annulation': '🚫 Annulation',
            'execution': '📋 Exécution',
            'anomalie_creation': '⚠️ Anomalie créée',
            'anomalie_modification': '✏️ Anomalie modifiée',
            'anomalie_ecartement': '🚫 Anomalie écartée',
            'anomalie_conversion': '🔗 Anomalie → NC',
            'nc_creation': '📋 NC créée',
            'recommandation_creation': '💡 Recommandation créée',
            'recommandation_validation': '✅ Recommandation acceptée',
            'recommandation_rejet': '❌ Recommandation rejetée',
        }
        return labels.get(self.action, self.action)
    
    def get_action_color(self):
        """Retourne la couleur Bootstrap pour l'action"""
        colors = {
            'creation': 'success',
            'modification': 'primary',
            'demarrage': 'info',
            'soumission': 'warning',
            'validation': 'success',
            'rejet': 'danger',
            'reouverture': 'warning',
            'annulation': 'secondary',
            'execution': 'info',
            'anomalie_creation': 'warning',
            'anomalie_modification': 'primary',
            'anomalie_ecartement': 'secondary',
            'anomalie_conversion': 'success',
            'nc_creation': 'danger',
            'recommandation_creation': 'info',
            'recommandation_validation': 'success',
            'recommandation_rejet': 'danger',
        }
        return colors.get(self.action, 'secondary')
    
    def get_entite_url(self):
        """Retourne l'URL vers l'entité concernée"""
        from flask import url_for
        urls = {
            'planification': lambda: url_for('c2n_detail_planification', id=self.entite_id),
            'execution': lambda: url_for('c2n_detail_planification', id=self.entite_id),
            'anomalie': lambda: '#',
            'non_conformite': lambda: url_for('c2n_detail_non_conformite', id=self.entite_id),
            'recommandation': lambda: '#',
            'plan_action': lambda: '#',
        }
        try:
            handler = urls.get(self.entite_type)
            return handler() if handler else '#'
        except Exception:
            return '#'
    
    def __repr__(self):
        return f'<JournalAuditC2N {self.action} {self.entite_type}#{self.entite_id}>'
    
class ExecutionControle(db.Model):
    """Exécution du contrôle - Entité 3"""
    __tablename__ = 'execution_controle'
    
    id = db.Column(db.Integer, primary_key=True)
    
    volume_previsionnel = db.Column(db.Integer, default=0)
    volume_controle = db.Column(db.Integer, default=0)
    resultats = db.Column(db.Text)
    commentaires = db.Column(db.Text)
    conclusion = db.Column(db.Text)
    taux_conformite = db.Column(db.Float, default=0)
    gravite_deficience = db.Column(db.String(20))          # aucune | mineure | significative | majeure
    impact_cartographie = db.Column(db.JSON)                # effets appliqués aux dispositifs à la validation
    tirage_echantillon = db.Column(db.JSON)                 # tirage aléatoire : population, taille, graine, date, auteur
    pieces_justificatives = db.Column(db.Text)
    version = db.Column(db.Integer, default=1, nullable=False)

    # ============================================
    # 🔥 CHAMPS MANQUANTS (AJOUTER)
    # ============================================
    nb_conformes = db.Column(db.Integer, default=0)      # Nombre d'éléments conformes
    nb_anomalies = db.Column(db.Integer, default=0)     # Nombre d'anomalies détectées
    
    date_execution = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Clés étrangères
    execute_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ============================================
    # RELATIONS
    # ============================================
    
    execute_par = db.relationship('User', foreign_keys=[execute_par_id])
    validations = db.relationship('ValidationControle', backref='execution', lazy='dynamic')
    
    # Relation vers NonConformiteC2N
    non_conformites_c2n = db.relationship('NonConformiteC2N', 
                                          back_populates='execution',
                                          lazy='dynamic',
                                          cascade='all, delete-orphan')
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def calculer_taux(self):
        """Calcule le taux de conformité"""
        if self.volume_controle and self.volume_controle > 0:
            # Utiliser nb_conformes si disponible, sinon calculer à partir du volume
            if self.nb_conformes > 0:
                self.taux_conformite = round((self.nb_conformes / self.volume_controle) * 100, 1)
            else:
                self.taux_conformite = round((self.volume_controle / self.volume_previsionnel) * 100, 1) if self.volume_previsionnel else 0
        else:
            self.taux_conformite = 0
        return self.taux_conformite
    
    def calculer_anomalies(self):
        """Calcule le nombre d'anomalies à partir de nb_conformes"""
        if self.volume_controle and self.nb_conformes is not None:
            self.nb_anomalies = self.volume_controle - self.nb_conformes
        return self.nb_anomalies
    
    def mettre_a_jour(self, volume_controle=None, nb_conformes=None):
        """Met à jour les valeurs et recalcule les indicateurs"""
        if volume_controle is not None:
            self.volume_controle = volume_controle
        if nb_conformes is not None:
            self.nb_conformes = nb_conformes
            self.calculer_anomalies()
        
        self.calculer_taux()
        self.updated_at = datetime.utcnow()
        return True
    
    def to_dict(self):
        """Convertit en dictionnaire pour l'API"""
        return {
            'id': self.id,
            'volume_previsionnel': self.volume_previsionnel,
            'volume_controle': self.volume_controle,
            'nb_conformes': self.nb_conformes,
            'nb_anomalies': self.nb_anomalies,
            'resultats': self.resultats,
            'commentaires': self.commentaires,
            'conclusion': self.conclusion,
            'taux_conformite': self.taux_conformite,
            'pieces_justificatives': self.pieces_justificatives,
            'date_execution': self.date_execution.isoformat() if self.date_execution else None,
            'execute_par': self.execute_par.username if self.execute_par else None,
            'execute_par_id': self.execute_par_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<ExecutionControle {self.id}>'


class ElementEchantillonN2(db.Model):
    """Élément de l'échantillon d'un contrôle N2 (egalyx/c2n_echantillon.py) : ce qui a été testé, le résultat, la preuve."""
    __tablename__ = 'c2n_elements_echantillon'
    id = db.Column(db.Integer, primary_key=True)
    execution_id = db.Column(db.Integer, db.ForeignKey('execution_controle.id'), nullable=False, index=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), index=True)
    numero = db.Column(db.Integer)
    reference = db.Column(db.String(200), nullable=False)       # n° de dossier, de facture, d'opération…
    resultat = db.Column(db.String(20), default='a_tester')     # a_tester | conforme | anomalie
    motif = db.Column(db.String(300))
    criticite = db.Column(db.String(20))                        # mineur | majeur | critique (si anomalie)
    commentaire = db.Column(db.Text)
    preuve_fichier = db.Column(db.String(300))
    preuve_nom = db.Column(db.String(200))
    anomalie_id = db.Column(db.Integer)                         # anomalie détectée correspondante
    teste_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    teste_le = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ValidationControle(db.Model):
    """Workflow de validation"""
    __tablename__ = 'validation_controles'
    
    id = db.Column(db.Integer, primary_key=True)
    execution_id = db.Column(db.Integer, db.ForeignKey('execution_controle.id'), nullable=False)
    validateur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    action = db.Column(db.String(20))
    commentaire = db.Column(db.Text)
    date_action = db.Column(db.DateTime, default=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Relation SIMPLE
    validateur = db.relationship('User', foreign_keys=[validateur_id])


# ============================================
# RELATIONS CORRIGÉES - VERSION FINALE
# ============================================
class RecommandationC2N(db.Model):
    """Recommandations (niveau stratégique) pouvant être transformées en plans d'action"""
    __tablename__ = 'recommandations_c2n'
    
    id = db.Column(db.Integer, primary_key=True)
    demande_cloture_le = db.Column(db.DateTime, nullable=True)   # registre des recommandations : clôture demandée
    demande_cloture_par_id = db.Column(db.Integer, nullable=True)
    cloture_validee_le = db.Column(db.DateTime, nullable=True)
    cloture_validee_par_id = db.Column(db.Integer, nullable=True)
    motif_refus_cloture = db.Column(db.Text, nullable=True)
    # Appréciation (niveau + commentaire), comme les recommandations d'audit : egalyx/appreciation_reco.py
    appreciation = db.Column(db.String(30), nullable=True)
    appreciation_commentaire = db.Column(db.Text, nullable=True)
    appreciation_le = db.Column(db.DateTime, nullable=True)
    appreciation_par_id = db.Column(db.Integer, nullable=True)
    planification_id = db.Column(db.Integer, db.ForeignKey('planification_controles.id'), nullable=False)
    
    # Contenu
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Classification
    priorite = db.Column(db.String(20), default='moyenne')
    source = db.Column(db.String(20), default='manuel')
    categorie = db.Column(db.String(50))
    
    # Statut
    statut = db.Column(db.String(20), default='proposee')
    date_acceptation = db.Column(db.DateTime)
    date_rejet = db.Column(db.DateTime)
    
    # Transformation en plan d'action
    plan_action_id = db.Column(db.Integer, db.ForeignKey('plans_action_c2n.id'), nullable=True)
    
    # ============================================
    # 🔥 NOUVEAUX CHAMPS POUR LE SUIVI
    # ============================================
    date_echeance = db.Column(db.Date, nullable=True)      # Date d'échéance
    date_debut = db.Column(db.Date, nullable=True)         # Date de début
    date_fin_reelle = db.Column(db.Date, nullable=True)    # Date de réalisation
    progression = db.Column(db.Integer, default=0)         # Progression (0-100)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)  # Responsable
    commentaire_suivi = db.Column(db.Text)                  # Commentaire de suivi
    
    # Métadonnées
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    metadonnees = db.Column(db.JSON, default={})
    
    # Relations
    planification = db.relationship('PlanificationControle', backref='recommandations_c2n', foreign_keys=[planification_id])
    createur = db.relationship('User', foreign_keys=[created_by], backref='recommandations_c2n_crees')
    responsable = db.relationship('User', foreign_keys=[responsable_id], backref='recommandations_responsable')
    
    # Dans RecommandationC2N — REMPLACER la relation plan_action existante
    plans_action = db.relationship(
        'PlanActionC2N',
        foreign_keys='PlanActionC2N.recommandation_id',
        backref='recommandation',
        cascade='all, delete-orphan',
        passive_deletes=True,   # ✅ Laisse PostgreSQL gérer le ON DELETE CASCADE
    )
    
    # ============================================
    # MÉTHODES DE SUIVI
    # ============================================
    
    def to_dict(self):
        """Convertit la recommandation en dictionnaire pour l'API"""
        return {
            'id': self.id,
            'titre': self.titre,
            'description': self.description,
            'priorite': self.priorite,
            'source': self.source,
            'categorie': self.categorie,
            'statut': self.statut,
            'plan_action_id': self.plan_action_id,
            'date_echeance': self.date_echeance.isoformat() if self.date_echeance else None,
            'date_debut': self.date_debut.isoformat() if self.date_debut else None,
            'date_fin_reelle': self.date_fin_reelle.isoformat() if self.date_fin_reelle else None,
            'progression': self.progression,
            'responsable_id': self.responsable_id,
            'responsable_nom': self.responsable.username if self.responsable else None,
            'commentaire_suivi': self.commentaire_suivi,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'created_by': self.createur.username if self.createur else None,
            'planification_reference': self.planification.reference if self.planification else None,
            'controle_nom': self.planification.referentiel.nom if self.planification and self.planification.referentiel else None,
            'appreciation': self.appreciation,
            'appreciation_commentaire': self.appreciation_commentaire
        }
    
    def transformer_en_plan_action(self, user_id, date_echeance=None):
        """Transforme une recommandation en plan d'action"""
        from models import PlanActionC2N
        from datetime import timedelta
        
        plan = PlanActionC2N(
            recommandation_id=self.id,
            action_corrective=self.titre,
            description=self.description,
            date_echeance=date_echeance or (_aujourdhui() + timedelta(days=30)),
            statut='a_faire',
            taux_avancement=self.progression,
            priorite=self.priorite,
            client_id=self.client_id,
            createur_id=user_id,
            responsable_id=self.responsable_id
        )
        plan.reference = plan.generer_reference()
        
        self.plan_action_id = plan.id
        self.statut = 'acceptee'
        self.date_acceptation = datetime.utcnow()
        
        return plan
    
    def mettre_a_jour_progression(self, nouvelle_progression, commentaire=None):
        """Met à jour la progression de la recommandation"""
        self.progression = min(100, max(0, nouvelle_progression))
        if commentaire:
            self.commentaire_suivi = commentaire
        self.updated_at = datetime.utcnow()
        
        # Si progression à 100%, marquer comme réalisée
        if self.progression == 100 and self.statut not in ['realisee', 'rejetee']:
            self.statut = 'realisee'
            self.date_fin_reelle = _aujourdhui()
        
        return True
    
    def assigner_responsable(self, responsable_id):
        """Assigne un responsable à la recommandation"""
        self.responsable_id = responsable_id
        self.updated_at = datetime.utcnow()
        return True
    
    def definir_echeance(self, date_echeance):
        """Définit la date d'échéance"""
        self.date_echeance = date_echeance
        self.updated_at = datetime.utcnow()
        return True
    
    @property
    def est_en_retard(self):
        """Vérifie si la recommandation est en retard"""
        if self.date_echeance and self.statut not in ['realisee', 'rejetee']:
            return _aujourdhui() > self.date_echeance
        return False
    
    @property
    def jours_restants(self):
        """Retourne le nombre de jours restants avant échéance"""
        if self.date_echeance and self.statut not in ['realisee', 'rejetee']:
            delta = self.date_echeance - _aujourdhui()
            return max(0, delta.days)
        return None
    
    @property
    def couleur_echeance(self):
        """Retourne la couleur pour l'affichage de l'échéance"""
        if self.est_en_retard:
            return 'danger'
        elif self.jours_restants and self.jours_restants <= 7:
            return 'warning'
        elif self.jours_restants and self.jours_restants <= 30:
            return 'info'
        return 'success'
    
    def accepter(self, user_id, date_echeance=None, responsable_id=None):
        """Accepte la recommandation et crée un plan d'action"""
        if self.statut != 'proposee':
            return False
        
        plan = self.transformer_en_plan_action(user_id, date_echeance)
        if responsable_id:
            plan.responsable_id = responsable_id
            self.responsable_id = responsable_id
        
        return plan
    
    
    def rouvrir(self):
        """Rouvrir une recommandation (acceptée ou rejetée)"""
        if self.statut in ['acceptee', 'rejetee']:
            ancien_statut = self.statut
            self.statut = 'proposee'
            
            # 🔥 Si c'était une acceptée, il faut gérer le plan d'action associé
            if ancien_statut == 'acceptee' and self.plan_action_id:
                # Option 1: Archiver le plan d'action (soft delete)
                plan_action = PlanActionC2N.query.get(self.plan_action_id)
                if plan_action:
                    plan_action.is_archived = True
                    plan_action.archived_at = datetime.utcnow()
                    plan_action.archived_by = current_user.id
                    plan_action.archive_reason = "Recommandation rouverte"
                
                # Option 2: OU supprimer le lien (on garde le plan mais on le dissocie)
                # self.plan_action_id = None
            
            # Gestion des métadonnées
            if not self.metadonnees:
                self.metadonnees = {}
            
            if 'historique_rouvertures' not in self.metadonnees:
                self.metadonnees['historique_rouvertures'] = []
                marquer_json_modifie(self, 'metadonnees')
            
            self.metadonnees['historique_rouvertures'].append({
                'date': datetime.utcnow().isoformat(),
                'ancien_statut': ancien_statut,
                'plan_action_concerne': self.plan_action_id
            })
            marquer_json_modifie(self, 'metadonnees')
            
            self.date_rejet = None
            self.date_acceptation = None
            self.updated_at = datetime.utcnow()
            return True
        return False
    
    def rejeter(self, raison=None, user_id=None):
        """Rejeter une recommandation (motif optionnel)"""
        if self.statut != 'proposee':
            return False
        
        self.statut = 'rejetee'
        self.date_rejet = datetime.utcnow()
        
        # 🔥 Gestion de l'historique des motifs
        if not self.metadonnees:
            self.metadonnees = {}
        
        # Sauvegarder le motif actuel
        if raison:
            self.metadonnees['dernier_motif_rejet'] = raison
            marquer_json_modifie(self, 'metadonnees')
            
            # Ajouter à l'historique
            if 'historique_rejets' not in self.metadonnees:
                self.metadonnees['historique_rejets'] = []
                marquer_json_modifie(self, 'metadonnees')
            
            self.metadonnees['historique_rejets'].append({
                'date': datetime.utcnow().isoformat(),
                'motif': raison,
                'rejete_par': User.query.get(user_id).username if user_id else current_user.username
            })
            marquer_json_modifie(self, 'metadonnees')
        
        self.updated_at = datetime.utcnow()
        return True
    
    def get_dernier_motif_rejet(self):
        """Retourne le dernier motif de rejet"""
        if self.metadonnees:
            return self.metadonnees.get('dernier_motif_rejet')
        return None
    
    def get_historique_rejets(self):
        """Retourne l'historique complet des rejets"""
        if self.metadonnees:
            return self.metadonnees.get('historique_rejets', [])
        return []
    
    def get_raison_rejet(self):
        """Retourne la raison du rejet"""
        if self.metadonnees and 'raison_rejet' in self.metadonnees:
            return self.metadonnees['raison_rejet']
        return None
    def get_historique_rouvertures(self):
        """Retourne l'historique des réouvertures"""
        if self.metadonnees:
            return self.metadonnees.get('historique_rouvertures', [])
        return []
    
    def a_deja_ete_rejetee(self):
        """Vérifie si la recommandation a déjà été rejetée au moins une fois"""
        historique = self.get_historique_rejets()
        return len(historique) > 0
    
    def nb_rejets(self):
        """Retourne le nombre de rejets"""
        return len(self.get_historique_rejets())
    
    def __repr__(self):
        return f'<RecommandationC2N {self.titre[:50]}>'


# models.py - Version corrigée

class PlanActionC2N(db.Model):
    """Plans d'action (niveau opérationnel)"""
    __tablename__ = 'plans_action_c2n'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_plans_action_c2n_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    
    # Liens
    non_conformite_id = db.Column(db.Integer, db.ForeignKey('non_conformites_c2n.id'), nullable=True)
    recommandation_id = db.Column(db.Integer, db.ForeignKey('recommandations_c2n.id'), nullable=True)
    
    # Contenu
    action_corrective = db.Column(db.Text, nullable=False)
    description = db.Column(db.Text)
    
    # Planification
    date_echeance = db.Column(db.Date, nullable=False)
    date_debut = db.Column(db.Date)
    date_fin_reelle = db.Column(db.Date)
    
    # Suivi
    statut = db.Column(db.String(20), default='a_faire')
    taux_avancement = db.Column(db.Integer, default=0)
    priorite = db.Column(db.String(20), default='moyenne')
    
    # Commentaires et preuves
    commentaire_realisation = db.Column(db.Text)
    justificatif = db.Column(db.Text)
    pieces_jointes = db.Column(db.Text)
    url_preuve = db.Column(db.String(500))
    
    # Responsables
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    createur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    
    # Archivage
    is_archived = db.Column(db.Boolean, default=False)
    archived_at = db.Column(db.DateTime, nullable=True)
    archived_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    archive_reason = db.Column(db.Text, nullable=True)
    
    # Relations - ✅ CORRIGÉ : PAS de relation directe pour sous_actions et commentaires
    non_conformite = db.relationship('NonConformiteC2N', back_populates='plans_action', foreign_keys=[non_conformite_id])
    responsable = db.relationship('User', foreign_keys=[responsable_id], backref='plans_action_c2n_responsable')
    createur = db.relationship('User', foreign_keys=[createur_id], backref='plans_action_c2n_crees')
    archiveur = db.relationship('User', foreign_keys=[archived_by], backref='plans_action_c2n_archives')
    
    # ⚠️ NE PAS METTRE de relationship pour sous_actions et commentaires ici !
    # Elles seront créées automatiquement par les backref dans les classes enfants
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def generer_reference(self):
        count = PlanActionC2N.query.filter_by(client_id=self.client_id).count()
        return f"PA-{count + 1:05d}"
    
    def get_statut_label(self):
        labels = {
            'a_faire': '📋 À faire',
            'en_cours': '▶️ En cours',
            'terminee': '✅ Terminée',
            'bloquee': '⚠️ Bloquée',
            'annulee': '❌ Annulée'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        css = {
            'a_faire': 'secondary',
            'en_cours': 'warning',
            'terminee': 'success',
            'bloquee': 'danger',
            'annulee': 'dark'
        }
        return css.get(self.statut, 'secondary')
    
    def get_priorite_label(self):
        labels = {
            'haute': '🔴 Haute',
            'moyenne': '🟡 Moyenne',
            'basse': '🟢 Basse'
        }
        return labels.get(self.priorite, self.priorite)
    
    def get_priorite_css(self):
        css = {
            'haute': 'danger',
            'moyenne': 'warning',
            'basse': 'success'
        }
        return css.get(self.priorite, 'secondary')
    
    @property
    def est_en_retard(self):
        if self.date_echeance and self.statut != 'terminee' and not self.is_archived:
            return _aujourdhui() > self.date_echeance
        return False
    
    @property
    def jours_restants(self):
        if self.date_echeance and self.statut != 'terminee' and not self.is_archived:
            delta = self.date_echeance - _aujourdhui()
            return max(0, delta.days)
        return 0
    
    def get_pieces_jointes_list(self):
        if not self.pieces_jointes:
            return []
        try:
            import json
            return json.loads(self.pieces_jointes)
        except:
            return [p.strip() for p in self.pieces_jointes.split(',') if p.strip()]
    
    def ajouter_piece_jointe(self, filename, metadata=None):
        pieces = self.get_pieces_jointes_list()
        if filename not in pieces:
            pieces.append(filename)
            import json
            self.pieces_jointes = json.dumps(pieces)
        self.updated_at = datetime.utcnow()
    
    def supprimer_piece_jointe(self, filename):
        pieces = self.get_pieces_jointes_list()
        if filename in pieces:
            pieces.remove(filename)
            import json
            self.pieces_jointes = json.dumps(pieces) if pieces else None
        self.updated_at = datetime.utcnow()
    
    def avancer(self, nouveau_taux, commentaire=None):
        if self.is_archived:
            return False
        
        self.taux_avancement = min(100, max(0, nouveau_taux))
        if commentaire:
            self.commentaire_realisation = commentaire
        
        if self.taux_avancement == 100 and self.statut != 'terminee':
            self.statut = 'terminee'
            self.date_fin_reelle = _aujourdhui()
        elif self.taux_avancement > 0 and self.statut == 'a_faire':
            self.statut = 'en_cours'
        elif self.taux_avancement == 0 and self.statut == 'en_cours':
            self.statut = 'a_faire'
        
        self.updated_at = datetime.utcnow()
        return True
    
    def terminer(self, commentaire=None):
        if self.is_archived:
            return False
        
        self.statut = 'terminee'
        self.taux_avancement = 100
        self.date_fin_reelle = _aujourdhui()
        if commentaire:
            self.commentaire_realisation = commentaire
        self.updated_at = datetime.utcnow()
        return True
    
    def bloquer(self, raison):
        if self.is_archived:
            return False
        
        self.statut = 'bloquee'
        self.commentaire_realisation = raison
        self.updated_at = datetime.utcnow()
        return True
    
    def annuler(self, raison):
        if self.is_archived:
            return False
        
        self.statut = 'annulee'
        self.commentaire_realisation = raison
        self.updated_at = datetime.utcnow()
        return True
    
    def archiver(self, user_id, raison=None):
        self.is_archived = True
        self.archived_at = datetime.utcnow()
        self.archived_by = user_id
        self.archive_reason = raison
        self.updated_at = datetime.utcnow()
        return True
    
    def restaurer(self):
        if not self.is_archived:
            return False
        
        self.is_archived = False
        self.archived_at = None
        self.archived_by = None
        self.archive_reason = None
        self.updated_at = datetime.utcnow()
        return True
    
    def supprimer_definitivement(self):
        if not self.is_archived:
            return False
        
        if self.recommandation_id:
            from models import RecommandationC2N
            reco = RecommandationC2N.query.get(self.recommandation_id)
            if reco and reco.plan_action_id == self.id:
                reco.plan_action_id = None
                reco.statut = 'proposee'
                reco.updated_at = datetime.utcnow()
        
        db.session.delete(self)
        return True
    
    def recalculer_avancement(self):
        """Recalcule l'avancement global basé sur les sous-actions"""
        # ✅ CORRECTION : self.sous_actions_c2n est déjà une liste (InstrumentedList)
        sous_actions = self.sous_actions_c2n if hasattr(self, 'sous_actions_c2n') else []
        
        if not sous_actions:
            return
        
        total_avancement = sum(sa.taux_avancement for sa in sous_actions)
        self.taux_avancement = total_avancement // len(sous_actions)
        
        if self.taux_avancement == 100 and self.statut != 'terminee':
            self.statut = 'terminee'
            self.date_fin_reelle = _aujourdhui()
        elif self.taux_avancement > 0 and self.statut == 'a_faire':
            self.statut = 'en_cours'
        elif self.taux_avancement == 0 and self.statut == 'en_cours':
            self.statut = 'a_faire'
        
        self.updated_at = datetime.utcnow()
        db.session.commit()

    def generer_reference_unique_plan_action(client_id, max_attempts=10):
        """Génère une référence unique pour un plan d'action"""
        from models import PlanActionC2N
        
        # Compter les plans existants pour ce client
        count = PlanActionC2N.query.filter_by(client_id=client_id).count()
        
        for attempt in range(max_attempts):
            # Format: PA-XXXXX (avec padding à 5 chiffres)
            tentative_num = count + attempt + 1
            reference = f"PA-{tentative_num:05d}"
            
            # Vérifier si la référence existe déjà
            existing = PlanActionC2N.query.filter_by(reference=reference).first()
            if not existing:
                return reference
            
            # Si elle existe, on continue avec le prochain numéro
            continue
        
        # Si on arrive ici, quelque chose ne va pas
        raise Exception("Impossible de générer une référence unique après plusieurs tentatives")

    def generer_reference_plan_action(client_id):
        """Génère une référence unique basée sur un compteur client"""
        from models import PlanActionC2N, ClientReferenceCounter
        
        # Récupérer ou créer le compteur pour ce client
        counter = ClientReferenceCounter.query.filter_by(
            client_id=client_id,
            type_reference='plan_action'
        ).first()
        
        if not counter:
            counter = ClientReferenceCounter(
                client_id=client_id,
                type_reference='plan_action',
                derniere_valeur=0
            )
            db.session.add(counter)
        
        # Incrémenter et sauvegarder
        counter.derniere_valeur += 1
        db.session.commit()
        
        # Générer la référence
        return f"PA-{counter.derniere_valeur:05d}"
    
    @property
    def recommandation_source(self):
        if self.recommandation_id:
            from models import RecommandationC2N
            return RecommandationC2N.query.get(self.recommandation_id)
        return None
    def recalculer_avancement(self):
        """Recalcule l'avancement global basé sur les sous-actions.
 
        🔧 AVANT : cette méthode faisait `db.session.commit()` elle-même,
        ce qui empêchait l'appelant de grouper les opérations dans une
        seule transaction et pouvait valider partiellement une transaction
        en cours en cas d'erreur ultérieure.
 
        ✅ APRÈS : le commit est laissé à la charge de l'appelant.
        Pensez à ajouter `db.session.commit()` juste après chaque appel
        à `recalculer_avancement()` dans vos routes (voir
        routes_c2n_corrections.py pour les routes concernées).
        """
        sous_actions = self.sous_actions_c2n if hasattr(self, 'sous_actions_c2n') else []
 
        if not sous_actions:
            return
 
        total_avancement = sum(sa.taux_avancement for sa in sous_actions)
        self.taux_avancement = total_avancement // len(sous_actions)
 
        if self.taux_avancement == 100 and self.statut != 'terminee':
            self.statut = 'terminee'
            self.date_fin_reelle = _aujourdhui()
        elif self.taux_avancement > 0 and self.statut == 'a_faire':
            self.statut = 'en_cours'
        elif self.taux_avancement == 0 and self.statut == 'en_cours':
            self.statut = 'a_faire'
 
        self.updated_at = datetime.utcnow()
        # ❌ SUPPRIMÉ : db.session.commit()
 
    @staticmethod  # ✅ AJOUT du décorateur (absent avant : risque de bug si appelée sur une instance)
    def generer_reference_unique_plan_action(client_id, max_attempts=10):
        """Génère une référence unique pour un plan d'action"""
        from models import PlanActionC2N
 
        count = PlanActionC2N.query.filter_by(client_id=client_id).count()
 
        for attempt in range(max_attempts):
            tentative_num = count + attempt + 1
            reference = f"PA-{tentative_num:05d}"
 
            existing = PlanActionC2N.query.filter_by(reference=reference).first()
            if not existing:
                return reference
 
            continue
 
        raise Exception("Impossible de générer une référence unique après plusieurs tentatives")
 
    @staticmethod  # ✅ AJOUT du décorateur
    def generer_reference_plan_action(client_id):
        """Génère une référence unique basée sur un compteur atomique par client.
 
        ⚠️ RECOMMANDATION : c'est la méthode la plus robuste des trois
        générateurs de référence présents dans la classe (elle seule évite
        vraiment la race condition grâce au compteur en DB). Envisagez de
        migrer tous les appels `count() + 1` disséminés dans vos routes
        vers cette méthode, et de supprimer les deux autres générateurs
        pour éviter toute confusion.
        """
        from models import PlanActionC2N, ClientReferenceCounter
 
        counter = ClientReferenceCounter.query.filter_by(
            client_id=client_id,
            type_reference='plan_action'
        ).with_for_update().first()  # ✅ AJOUT with_for_update() pour verrouiller la ligne
                                      # et éviter la race condition en concurrence
 
        if not counter:
            counter = ClientReferenceCounter(
                client_id=client_id,
                type_reference='plan_action',
                derniere_valeur=0
            )
            db.session.add(counter)
            db.session.flush()
 
        counter.derniere_valeur += 1
        db.session.commit()
 
        return f"PA-{counter.derniere_valeur:05d}"
    def to_dict(self):
        reco_source = self.recommandation_source
        return {
            'id': self.id,
            'reference': self.reference,
            'action_corrective': self.action_corrective,
            'description': self.description,
            'date_echeance': self.date_echeance.isoformat() if self.date_echeance else None,
            'date_debut': self.date_debut.isoformat() if self.date_debut else None,
            'date_fin_reelle': self.date_fin_reelle.isoformat() if self.date_fin_reelle else None,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'statut_css': self.get_statut_css(),
            'taux_avancement': self.taux_avancement,
            'priorite': self.priorite,
            'priorite_label': self.get_priorite_label(),
            'priorite_css': self.get_priorite_css(),
            'commentaire_realisation': self.commentaire_realisation,
            'justificatif': self.justificatif,
            'pieces_jointes': self.get_pieces_jointes_list(),
            'url_preuve': self.url_preuve,
            'est_en_retard': self.est_en_retard,
            'jours_restants': self.jours_restants,
            'responsable': self.responsable.username if self.responsable else None,
            'responsable_id': self.responsable_id,
            'createur': self.createur.username if self.createur else None,
            'non_conformite_id': self.non_conformite_id,
            'recommandation_id': self.recommandation_id,
            'recommandation_source': reco_source.to_dict() if reco_source else None,
            'is_archived': self.is_archived,
            'archived_at': self.archived_at.isoformat() if self.archived_at else None,
            'archived_by': self.archived_by,
            'archive_reason': self.archive_reason,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        return f'<PlanActionC2N {self.reference}>'


# ================================================================
# 1. SousActionPlanC2N : ajouter client_id
# ================================================================
class SousActionPlanC2N(db.Model):
    """Sous-actions / tâches d'un plan d'action C2N"""
    __tablename__ = 'sous_actions_plan_c2n'
 
    id = db.Column(db.Integer, primary_key=True)
    plan_action_id = db.Column(db.Integer, db.ForeignKey('plans_action_c2n.id'), nullable=False)
 
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
 
    taux_avancement = db.Column(db.Integer, default=0)
    statut = db.Column(db.String(20), default='a_faire')
 
    date_echeance = db.Column(db.Date)
    date_debut = db.Column(db.Date)
    date_fin_reelle = db.Column(db.Date)
 
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
 
    # ✅ AJOUT : indispensable pour get_client_filter / get_client_object_or_404
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
 
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
 
    # Dans SousActionPlanC2N — REMPLACER
    plan_action = db.relationship(
        'PlanActionC2N',
        foreign_keys=[plan_action_id],
        backref=db.backref(
            'sous_actions_c2n',
            cascade='all, delete-orphan',
            passive_deletes=True,   # ✅ AJOUT
        ),
    )
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    client = db.relationship('Client', foreign_keys=[client_id])  # ✅ AJOUT (optionnel mais pratique)
 
    def get_statut_label(self):
        labels = {
            'a_faire': '📋 À faire',
            'en_cours': '▶️ En cours',
            'terminee': '✅ Terminée',
            'bloquee': '⚠️ Bloquée'
        }
        return labels.get(self.statut, self.statut)
 
    def mettre_a_jour(self, nouveau_taux=None, nouveau_statut=None):
        if nouveau_taux is not None:
            self.taux_avancement = min(100, max(0, nouveau_taux))
 
        if nouveau_statut:
            self.statut = nouveau_statut
 
        if self.taux_avancement == 100 and self.statut != 'terminee':
            self.statut = 'terminee'
            self.date_fin_reelle = _aujourdhui()
        elif self.taux_avancement > 0 and self.statut == 'a_faire':
            self.statut = 'en_cours'
        elif self.taux_avancement == 0 and self.statut == 'en_cours':
            self.statut = 'a_faire'
 
        self.updated_at = datetime.utcnow()
 
        if self.plan_action:
            self.plan_action.recalculer_avancement()
            # ✅ Le commit est maintenant à la charge de l'appelant
            # (voir routes_c2n_corrections.py) car recalculer_avancement()
            # ne commit plus lui-même.
 
        return True
 
 
# ================================================================
# 2. CommentairePlanActionC2N : ajouter client_id
# ================================================================
class CommentairePlanActionC2N(db.Model):
    """Commentaires généraux sur le plan d'action C2N"""
    __tablename__ = 'commentaires_plan_action_c2n'
 
    id = db.Column(db.Integer, primary_key=True)
    plan_action_id = db.Column(db.Integer, db.ForeignKey('plans_action_c2n.id'), nullable=False)
 
    contenu = db.Column(db.Text, nullable=False)
    auteur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
 
    # ✅ AJOUT
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
 
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
 
    # Dans CommentairePlanActionC2N — REMPLACER
    plan_action = db.relationship(
        'PlanActionC2N',
        foreign_keys=[plan_action_id],
        backref=db.backref(
            'commentaires_c2n',
            cascade='all, delete-orphan',
            passive_deletes=True,   # ✅ AJOUT
        ),
    )
    auteur = db.relationship('User')
    client = db.relationship('Client', foreign_keys=[client_id])  # ✅ AJOUT
 
    def to_dict(self):
        return {
            'id': self.id,
            'contenu': self.contenu,
            'auteur': self.auteur.username if self.auteur else 'Anonyme',
            'created_at': self.created_at.strftime('%d/%m/%Y %H:%M')
        }
 
 
# ================================================================
# 3. CommentaireSousActionC2N : ajouter client_id
# ================================================================
class CommentaireSousActionC2N(db.Model):
    """Commentaires sur les sous-actions C2N"""
    __tablename__ = 'commentaires_sous_action_c2n'
 
    id = db.Column(db.Integer, primary_key=True)
    sous_action_id = db.Column(db.Integer, db.ForeignKey('sous_actions_plan_c2n.id'), nullable=False)
 
    contenu = db.Column(db.Text, nullable=False)
    auteur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
 
    # ✅ AJOUT
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
 
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
 
    auteur = db.relationship('User')
    # Dans CommentaireSousActionC2N — REMPLACER
    sous_action = db.relationship(
        'SousActionPlanC2N',
        foreign_keys=[sous_action_id],
        backref=db.backref(
            'commentaires_sous_action_c2n',
            cascade='all, delete-orphan',
            passive_deletes=True,   # ✅ AJOUT
        ),
    )
    client = db.relationship('Client', foreign_keys=[client_id])  # ✅ AJOUT
 
    def to_dict(self):
        return {
            'id': self.id,
            'contenu': self.contenu,
            'auteur': self.auteur.username if self.auteur else 'Anonyme',
            'created_at': self.created_at.strftime('%d/%m/%Y %H:%M')
        }
# ============================================
# CLASSE NONCONFORMITEC2N - VERSION UNIQUE ET CORRECTE
# ============================================

class NonConformiteC2N(db.Model):
    """Gestion des non-conformités"""
    __tablename__ = 'non_conformites_c2n'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_non_conformites_c2n_client_reference'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    execution_id = db.Column(db.Integer, db.ForeignKey('execution_controle.id'), nullable=False)
    
    description = db.Column(db.Text, nullable=False)
    nombre_ecarts = db.Column(db.Integer, default=0)
    niveau_criticite = db.Column(db.String(20))
    impact = db.Column(db.Text)
    cause_racine = db.Column(db.Text)
    
    statut = db.Column(db.String(20), default='ouvert')
    
    # Clés étrangères
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # ============================================
    # RELATIONS CORRIGÉES (UNE SEULE FOIS)
    # ============================================
    
    # ✅ CORRECTION: Relation one-to-one vers ExecutionControle
    execution = db.relationship('ExecutionControle', 
                                foreign_keys=[execution_id], 
                                back_populates='non_conformites_c2n',
                                uselist=False)  # ← TRÈS IMPORTANT
    
    # Relation vers l'utilisateur créateur
    createur = db.relationship('User', foreign_keys=[created_by], backref='non_conformites_c2n_crees')
    
    # Relation vers les plans d'action
    plans_action = db.relationship('PlanActionC2N', 
                                   back_populates='non_conformite',
                                   lazy='dynamic',
                                   cascade='all, delete-orphan')
    
    # ============================================
    # MÉTHODES
    # ============================================
    
    def generer_reference(self):
        """Génère une référence unique"""
        return f"NC-{self.id:05d}"
    
    def get_criticite_label(self):
        """Retourne le libellé de la criticité"""
        labels = {
            'mineur': '🟡 Mineur',
            'majeur': '🟠 Majeur',
            'critique': '🔴 Critique'
        }
        return labels.get(self.niveau_criticite, self.niveau_criticite)
    
    def get_criticite_css(self):
        """Retourne la classe CSS pour la criticité"""
        css = {
            'mineur': 'warning',
            'majeur': 'orange',
            'critique': 'danger'
        }
        return css.get(self.niveau_criticite, 'secondary')
    
    def get_statut_label(self):
        """Retourne le libellé du statut"""
        labels = {
            'ouvert': 'Ouvert',
            'en_cours': 'En cours',
            'ferme': 'Fermé'
        }
        return labels.get(self.statut, self.statut)
    
    def get_statut_css(self):
        """Retourne la classe CSS pour le statut"""
        css = {
            'ouvert': 'danger',
            'en_cours': 'warning',
            'ferme': 'success'
        }
        return css.get(self.statut, 'secondary')
    
    def fermer(self):
        """Ferme la non-conformité"""
        self.statut = 'ferme'
        self.updated_at = datetime.utcnow()
    
    
    # ✅ CORRECTION : Supprimer la duplication de la propriété controle_nom
    @property
    def controle_nom(self):
        """Retourne le nom du contrôle associé"""
        try:
            if self.execution and self.execution.planification:
                if self.execution.planification.referentiel:
                    return self.execution.planification.referentiel.nom
            return "-"
        except Exception as e:
            _journal(f"⚠️ Erreur accès controle_nom: {e}")
            return "-"
    
    @property
    def controle_reference(self):
        """Retourne la référence du contrôle associé"""
        try:
            if self.execution and self.execution.planification:
                return self.execution.planification.reference
            return "-"
        except Exception as e:
            _journal(f"⚠️ Erreur accès controle_reference: {e}")
            return "-"
    
    @property
    def taux_conformite(self):
        """Retourne le taux de conformité du contrôle associé"""
        try:
            if self.execution and hasattr(self.execution, 'taux_conformite'):
                return self.execution.taux_conformite or 0
            return 0
        except Exception:
            return 0
    
    @property
    def jours_ouverts(self):
        """Retourne le nombre de jours depuis l'ouverture"""
        if self.created_at:
            delta = datetime.utcnow() - self.created_at
            return delta.days
        return 0
    
    def rouvrir(self):
        """Rouvre une non-conformité fermée.
 
        🔧 AVANT : cette méthode était définie DEUX FOIS dans la classe.
        La première définition (sans condition) était silencieusement
        écrasée par la seconde. Ne gardez que celle-ci et supprimez
        l'autre `def rouvrir(self): self.statut = 'ouvert'; ...` qui
        apparaissait plus haut dans la classe.
        """
        if self.statut == 'ferme':
            self.statut = 'ouvert'
            self.updated_at = datetime.utcnow()
            return True
        return False
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'description': self.description,
            'nombre_ecarts': self.nombre_ecarts,
            'niveau_criticite': self.niveau_criticite,
            'niveau_criticite_label': self.get_criticite_label(),
            'impact': self.impact,
            'cause_racine': self.cause_racine,
            'statut': self.statut,
            'statut_label': self.get_statut_label(),
            'execution_id': self.execution_id,
            'controle_nom': self.controle_nom,
            'controle_reference': self.controle_reference,
            'taux_conformite': self.taux_conformite,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'jours_ouverts': self.jours_ouverts,
            'nb_plans_action': self.plans_action.count() if self.plans_action else 0
        }
    
    def __repr__(self):
        return f'<NonConformiteC2N {self.reference}>'

# models.py - Correction de la classe ProcessusMetier

class ProcessusMetier(db.Model):
    __tablename__ = 'processus_metier'
    # Unicité PAR CLIENT (et non globale) : deux clients peuvent avoir la même référence
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_processus_metier_client_reference'), db.UniqueConstraint('client_id', 'code', name='uq_processus_metier_client_code'),)
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    code = db.Column(db.String(50))
    
    parent_id = db.Column(db.Integer, db.ForeignKey('processus_metier.id'))
    parent = db.relationship('ProcessusMetier', remote_side=[id], backref='sous_processus')
    
    type_processus = db.Column(db.String(50), nullable=False, default='metier')
    
    logigramme_id = db.Column(db.Integer, db.ForeignKey('processus_activite.id'))
    logigramme = db.relationship('ProcessusActivite', backref='processus_metier_associe', foreign_keys=[logigramme_id])
    
    proprietaire_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    proprietaire = db.relationship('User', foreign_keys=[proprietaire_id])
    
    est_actif = db.Column(db.Boolean, default=True)
    is_archived = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    createur = db.relationship('User', foreign_keys=[created_by], backref='processus_crees')
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    client = db.relationship('Client', foreign_keys=[client_id], backref='processus_metier')
    
    # ❌ SUPPRIMEZ CES LIGNES (la table est définie avec la classe ProcessusMetierDirection) :
    # processus_metier_directions = db.Table(...)
    # directions = db.relationship(...)
    
    # ✅ REMPLACEZ PAR :
    directions = db.relationship(
        'Direction',
        secondary='processus_metier_directions',  # Référence à la table de la classe
        backref=db.backref('processus_metier_associes', lazy='dynamic')
    )
    
    # ============================================
    # PROPRIÉTÉS
    # ============================================
    
    @property
    def chemin_complet(self):
        if self.parent_id is None:
            return self.nom
        parent = ProcessusMetier.query.get(self.parent_id)
        if parent:
            return f"{parent.chemin_complet} → {self.nom}"
        return self.nom
    
    @property
    def risques_du_processus(self):
        """Risques de la cartographie rattachés à ce processus : par le lien direct (processus_metier_associe_id) ou,
        à défaut, désignés par le nom du processus (champ « processus concerné »). Renvoie une requête (filter_by, all, count)."""
        conditions = [Risque.processus_metier_associe_id == self.id]
        if self.nom:
            conditions.append(db.and_(Risque.processus_metier_associe_id.is_(None),
                                      db.func.lower(db.func.trim(Risque.processus_concerne)) == self.nom.strip().lower()))
        return Risque.query.filter(Risque.client_id == self.client_id, db.or_(*conditions))

    @property
    def nb_risques(self):
        return self.risques_du_processus.filter_by(is_archived=False).count()
    
    @property
    def nb_elements_logigramme(self):
        if self.logigramme_id:
            from models import ElementLogigramme
            return ElementLogigramme.query.filter_by(activite_id=self.logigramme_id).count()
        return 0
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'nom': self.nom,
            'code': self.code,
            'description': self.description,
            'type_processus': self.type_processus,
            'parent_id': self.parent_id,
            'chemin_complet': self.chemin_complet,
            'logigramme_id': self.logigramme_id,
            'logigramme_nom': self.logigramme.nom if self.logigramme else None,
            'proprietaire': self.proprietaire.username if self.proprietaire else None,
            'nb_risques': self.nb_risques,
            'nb_elements_logigramme': self.nb_elements_logigramme,
            'est_actif': self.est_actif,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
class RisqueElementLogigramme(db.Model):
    """Association entre un risque et un élément du logigramme"""
    __tablename__ = 'risque_element_logigramme'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # ============================================
    # CLAÉS ÉTRANGÈRES AVEC ForeignKey EXPLICITES
    # ============================================
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id'), nullable=False)
    element_logigramme_id = db.Column(db.Integer, db.ForeignKey('element_logigramme.id'), nullable=False)
    
    # Métadonnées de l'association
    impact_specifique = db.Column(db.Integer)  # Impact spécifique à cette étape
    probabilite_specifique = db.Column(db.Integer)  # Probabilité spécifique
    commentaire = db.Column(db.Text)
    
    date_association = db.Column(db.DateTime, default=datetime.utcnow)
    associe_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # ============================================
    # RELATIONS AVEC primaryjoin EXPLICITE
    # ============================================
    risque = db.relationship(
        'Risque',
        foreign_keys=[risque_id],
        primaryjoin='RisqueElementLogigramme.risque_id == Risque.id',
        backref=db.backref('elements_logigramme_associes', lazy='dynamic')
    )
    
    element = db.relationship(
        'ElementLogigramme',
        foreign_keys=[element_logigramme_id],
        primaryjoin='RisqueElementLogigramme.element_logigramme_id == ElementLogigramme.id',
        backref=db.backref('risques_associes', lazy='dynamic')
    )
    
    # Association avec l'utilisateur
    associateur = db.relationship(
        'User',
        foreign_keys=[associe_par],
        primaryjoin='RisqueElementLogigramme.associe_par == User.id'
    )
    
    # ============================================
    # PROPRIÉTÉS UTILITAIRES
    # ============================================
    
    @property
    def niveau_risque(self):
        """Récupère le niveau de risque associé"""
        if self.risque and self.risque.evaluations:
            derniere_eval = max(self.risque.evaluations, key=lambda x: x.created_at)
            return derniere_eval.niveau_risque
        return None
    
    @property
    def score_risque(self):
        """Récupère le score du risque associé"""
        if self.risque and self.risque.evaluations:
            derniere_eval = max(self.risque.evaluations, key=lambda x: x.created_at)
            return derniere_eval.score_risque
        return None
    
    def to_dict(self):
        return {
            'id': self.id,
            'risque_id': self.risque_id,
            'risque_reference': self.risque.reference if self.risque else None,
            'risque_intitule': self.risque.intitule if self.risque else None,
            'element_logigramme_id': self.element_logigramme_id,
            'element_libelle': self.element.libelle if self.element else None,
            'impact_specifique': self.impact_specifique,
            'probabilite_specifique': self.probabilite_specifique,
            'commentaire': self.commentaire,
            'date_association': self.date_association.isoformat() if self.date_association else None,
            'associe_par': self.associateur.username if self.associateur else None,
            'niveau_risque': self.niveau_risque,
            'score_risque': self.score_risque
        }
class ControleElementLogigramme(db.Model):
    """Association entre un contrôle et un élément du logigramme"""
    __tablename__ = 'controle_element_logigramme'
    
    id = db.Column(db.Integer, primary_key=True)
    controle_id = db.Column(db.Integer, db.ForeignKey('controle_processus.id'), nullable=False)
    element_logigramme_id = db.Column(db.Integer, db.ForeignKey('element_logigramme.id'), nullable=False)
    
    date_association = db.Column(db.DateTime, default=datetime.utcnow)
    associe_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Relations
    controle = db.relationship('ControleProcessus', backref=db.backref('elements_logigramme_associes', lazy='dynamic'))
    element = db.relationship('ElementLogigramme', backref=db.backref('controles_associes', lazy='dynamic'))

class ProcessusMetierDirection(db.Model):
    """Table de liaison Processus ↔ Directions avec métadonnées"""
    __tablename__ = 'processus_metier_directions'
    
    processus_metier_id = db.Column(db.Integer, db.ForeignKey('processus_metier.id'), primary_key=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), primary_key=True)
    role = db.Column(db.String(50))
    date_association = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    processus = db.relationship('ProcessusMetier', backref=db.backref('directions_associations', lazy='dynamic'))
    direction = db.relationship('Direction', backref=db.backref('processus_associations', lazy='dynamic'))
    
    def __repr__(self):
        return f"<ProcessusMetierDirection processus={self.processus_metier_id} direction={self.direction_id}>"


# Table de liaison sous son nom historique : app.py (modification d'un processus métier) l'importe sous ce nom.
processus_metier_directions = ProcessusMetierDirection.__table__

class PermissionOperateur(db.Model):
    """Permissions spécifiques pour les opérateurs"""
    __tablename__ = 'permissions_operateur'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    # ÉVALUATION DES RISQUES
    peut_evaluer_risques = db.Column(db.Boolean, default=False)
    peut_voir_evaluations = db.Column(db.Boolean, default=False)
    peut_modifier_evaluations = db.Column(db.Boolean, default=False)
    
    # CAMPAGNES DE CONTRÔLE
    peut_executer_campagnes = db.Column(db.Boolean, default=False)
    peut_voir_campagnes = db.Column(db.Boolean, default=False)
    peut_valider_campagnes = db.Column(db.Boolean, default=False)
    
    # PLANS D'ACTION
    peut_creer_plans_action = db.Column(db.Boolean, default=False)
    peut_executer_plans_action = db.Column(db.Boolean, default=False)
    peut_voir_plans_action = db.Column(db.Boolean, default=False)
    
    # DISPOSITIFS DE MAÎTRISE
    peut_voir_dispositifs = db.Column(db.Boolean, default=False)
    peut_evaluer_dispositifs = db.Column(db.Boolean, default=False)
    
    # RESTRICTIONS
    directions_autorisees = db.Column(db.JSON, default=list)
    services_autorises = db.Column(db.JSON, default=list)
    types_risques_autorises = db.Column(db.JSON, default=list)
    
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Relations
    user = db.relationship('User', foreign_keys=[user_id], backref='permissions_operateur')
    client = db.relationship('Client', foreign_keys=[client_id])
    createur = db.relationship('User', foreign_keys=[created_by])
    
    @property
    def a_acces_complet(self):
        return all([
            self.peut_evaluer_risques,
            self.peut_executer_campagnes,
            self.peut_creer_plans_action
        ])
    
    def to_dict(self):
        return {
            'peut_evaluer_risques': self.peut_evaluer_risques,
            'peut_executer_campagnes': self.peut_executer_campagnes,
            'peut_creer_plans_action': self.peut_creer_plans_action,
            'directions_autorisees': self.directions_autorisees,
            'services_autorises': self.services_autorises
        }


# ============================================================
# ASSISTANT EGALYX (chatbot) — historique des conversations
# ============================================================
# Une ligne par message (question de l'utilisateur ou réponse de l'assistant).
# La table est créée automatiquement au démarrage par db.create_all().

class ConversationAssistant(db.Model):
    """Historique du chatbot intégré (assistant Egalyx)"""
    __tablename__ = 'conversations_assistant'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True, index=True)
    role = db.Column(db.String(20), nullable=False)        # 'user' ou 'assistant'
    contenu = db.Column(db.Text, nullable=False)
    outils_utilises = db.Column(db.JSON, default=list)     # outils appelés pour cette réponse (traçabilité)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    utilisateur = db.relationship('User', foreign_keys=[user_id])

    __table_args__ = (
        db.Index('ix_conv_assistant_user_date', 'user_id', 'created_at'),
    )

    def to_dict(self):
        return {
            'role': self.role,
            'content': self.contenu,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }

    def __repr__(self):
        return f'<ConversationAssistant {self.id} {self.role} user={self.user_id}>'


# ============================================================================
# MODULES AJOUTÉS (v4) : paramètres de risque, alerte interne, tiers & LCB-FT,
# signature interne, paiement en ligne.
# ============================================================================

# -------------------- PARAMÈTRES DES RISQUES (par client) --------------------
class ParametresRisque(db.Model):
    """Seuils de cotation, taux de maîtrise, appétence au risque et listes LCB-FT propres à un client."""
    __tablename__ = 'parametres_risque'

    id = db.Column(db.Integer, primary_key=True)
    valideur_evaluations_operateurs_id = db.Column(db.Integer, nullable=True)   # valideur désigné des évaluations faites par les opérateurs
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, unique=True)
    seuil_faible = db.Column(db.Float, default=4)
    seuil_moyen = db.Column(db.Float, default=10)
    seuil_eleve = db.Column(db.Float, default=16)
    taux_maitrise = db.Column(db.JSON)                 # {"1": 0.0, ..., "5": 0.6}
    appetence_score_net = db.Column(db.Float)          # score net maximal accepté (None = non défini)
    appetence_par_categorie = db.Column(db.JSON)       # {"Financier": 6, ...}
    appetence_declaration = db.Column(db.Text)         # déclaration d'appétence validée par la direction
    pays_liste_noire = db.Column(db.JSON)              # LCB-FT (modifiable)
    pays_liste_grise = db.Column(db.JSON)
    secteurs_sensibles = db.Column(db.JSON)
    seuil_montant_lcb = db.Column(db.Float)            # montant de relation jugé élevé
    listes_gafi_maj_le = db.Column(db.Date)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by = db.Column(db.Integer, db.ForeignKey('user.id'))

    def seuils(self):
        return (self.seuil_faible or 4, self.seuil_moyen or 10, self.seuil_eleve or 16)

    def taux(self):
        base = {1: 0.0, 2: 0.10, 3: 0.25, 4: 0.40, 5: 0.60}
        for k, v in (self.taux_maitrise or {}).items():
            try:
                base[int(k)] = float(v)
            except (TypeError, ValueError):
                pass
        return base


# -------------------- ALERTE INTERNE (Sapin II / directive UE 2019/1937) --------------------
class Signalement(db.Model):
    """Signalement d'un lanceur d'alerte. Contenu et identité chiffrés (EGALYX_CLE_CHIFFREMENT)."""
    __tablename__ = 'signalements'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    code_suivi = db.Column(db.String(20), unique=True, nullable=False)     # communiqué au lanceur d'alerte
    mot_de_passe_hash = db.Column(db.String(255), nullable=False)
    categorie = db.Column(db.String(50), nullable=False)
    _description = db.Column('description', db.Text, nullable=False)
    date_faits = db.Column(db.String(100))
    lieu = db.Column(db.String(200))
    _personnes = db.Column('personnes_impliquees', db.Text)
    anonyme = db.Column(db.Boolean, default=True)
    _identite = db.Column('identite', db.Text)                             # JSON chiffré {nom, contact}
    statut = db.Column(db.String(30), default='recu')
    recevable = db.Column(db.Boolean)
    referent_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date_accuse_reception = db.Column(db.DateTime)
    date_retour_information = db.Column(db.DateTime)
    motif_cloture = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    referent = db.relationship('User', foreign_keys=[referent_id])
    messages = db.relationship('MessageSignalement', backref='signalement', lazy=True,
                               order_by='MessageSignalement.created_at', cascade='all, delete-orphan')

    STATUTS = {'recu': 'Reçu', 'recevable': 'Recevable', 'en_instruction': 'En instruction',
               'cloture_fonde': 'Clôturé — fondé', 'cloture_non_fonde': 'Clôturé — non fondé',
               'irrecevable': 'Irrecevable'}
    CATEGORIES = {'fraude': 'Fraude, détournement', 'corruption': "Corruption, trafic d'influence",
                  'conflit_interets': "Conflit d'intérêts", 'harcelement': 'Harcèlement, discrimination',
                  'sante_securite': 'Santé, sécurité', 'environnement': 'Environnement',
                  'donnees': 'Données personnelles', 'concurrence': 'Concurrence, sanctions', 'autre': 'Autre'}

    @property
    def description(self):
        return dechiffrer_secret(self._description)

    @description.setter
    def description(self, v):
        self._description = chiffrer_secret(v)

    @property
    def personnes_impliquees(self):
        return dechiffrer_secret(self._personnes)

    @personnes_impliquees.setter
    def personnes_impliquees(self, v):
        self._personnes = chiffrer_secret(v)

    @property
    def identite(self):
        import json as _json
        v = dechiffrer_secret(self._identite)
        try:
            return _json.loads(v) if v else {}
        except ValueError:
            return {}

    @identite.setter
    def identite(self, v):
        import json as _json
        self._identite = chiffrer_secret(_json.dumps(v or {}, ensure_ascii=False)) if v else None

    @property
    def statut_libelle(self):
        return self.STATUTS.get(self.statut, self.statut)

    @property
    def categorie_libelle(self):
        return self.CATEGORIES.get(self.categorie, self.categorie)

    @property
    def est_cloture(self):
        return self.statut in ('cloture_fonde', 'cloture_non_fonde', 'irrecevable')

    @property
    def echeance_accuse(self):
        return self.created_at + timedelta(days=7) if self.created_at else None

    @property
    def echeance_retour(self):
        """Retour d'information au lanceur d'alerte : 3 mois après l'accusé de réception."""
        base = self.date_accuse_reception or self.created_at
        return base + timedelta(days=90) if base else None


class MessageSignalement(db.Model):
    __tablename__ = 'messages_signalement'

    id = db.Column(db.Integer, primary_key=True)
    signalement_id = db.Column(db.Integer, db.ForeignKey('signalements.id'), nullable=False, index=True)
    auteur = db.Column(db.String(20), nullable=False)      # lanceur | referent | systeme
    referent_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    _contenu = db.Column('contenu', db.Text, nullable=False)
    interne = db.Column(db.Boolean, default=False)           # note interne, invisible du lanceur
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    referent = db.relationship('User', foreign_keys=[referent_id])

    @property
    def contenu(self):
        return dechiffrer_secret(self._contenu)

    @contenu.setter
    def contenu(self, v):
        self._contenu = chiffrer_secret(v)


# -------------------- TIERS, KYC & LCB-FT, FOURNISSEURS --------------------
class Tiers(db.Model):
    """Client, fournisseur, partenaire ou intermédiaire : connaissance (KYC), risque LCB-FT, criticité fournisseur."""
    __tablename__ = 'tiers'
    __table_args__ = (db.UniqueConstraint('client_id', 'reference', name='uq_tiers_client_reference'),)

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    reference = db.Column(db.String(30), nullable=False)
    type_tiers = db.Column(db.String(20), default='client')       # client | fournisseur | partenaire | intermediaire
    nature = db.Column(db.String(20), default='personne_morale')  # personne_morale | personne_physique
    nom = db.Column(db.String(200), nullable=False)               # raison sociale ou nom complet
    sigle = db.Column(db.String(100))
    numero_identification = db.Column(db.String(100))              # RCCM, SIREN, NIF, pièce d'identité…
    pays = db.Column(db.String(100))                               # pays d'immatriculation / nationalité
    pays_residence = db.Column(db.String(100))
    secteur = db.Column(db.String(150))
    date_naissance = db.Column(db.Date)
    est_ppe = db.Column(db.Boolean, default=False)
    beneficiaires_effectifs = db.Column(db.JSON)                   # [{"nom":..., "part":..., "pays":..., "ppe":bool}]
    structure_complexe = db.Column(db.Boolean, default=False)
    canal = db.Column(db.String(20), default='presentiel')         # presentiel | distance
    montant_relation = db.Column(db.Float)
    # Fournisseurs
    impact_arret = db.Column(db.Integer)                           # 1 faible … 4 bloquant
    dependance_pct = db.Column(db.Float)
    substituable = db.Column(db.Boolean, default=True)
    note_evaluation = db.Column(db.Float)                          # dernière note /5
    # Résultats
    score_lcb = db.Column(db.Integer)
    niveau_vigilance = db.Column(db.String(20))                    # simplifiee | standard | renforcee | refus
    facteurs_lcb = db.Column(db.JSON)
    criticite_score = db.Column(db.Integer)
    criticite = db.Column(db.String(20))
    sanction_confirmee = db.Column(db.Boolean, default=False)
    statut = db.Column(db.String(20), default='en_cours')          # en_cours | valide | refuse | suspendu
    date_derniere_revue = db.Column(db.Date)
    date_prochaine_revue = db.Column(db.Date)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    commentaire = db.Column(db.Text)
    is_archived = db.Column(db.Boolean, default=False)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    responsable = db.relationship('User', foreign_keys=[responsable_id])
    criblages = db.relationship('CriblageTiers', backref='tiers', lazy=True, order_by='CriblageTiers.created_at.desc()')
    revues = db.relationship('RevueTiers', backref='tiers', lazy=True, order_by='RevueTiers.created_at.desc()')

    TYPES = {'client': 'Client', 'fournisseur': 'Fournisseur', 'partenaire': 'Partenaire', 'intermediaire': 'Intermédiaire'}
    VIGILANCES = {'simplifiee': 'Simplifiée', 'standard': 'Standard', 'renforcee': 'Renforcée', 'refus': 'Refus / gel'}

    @property
    def revue_en_retard(self):
        return bool(self.date_prochaine_revue and self.date_prochaine_revue < _aujourdhui())


class EntreeSanction(db.Model):
    """Entrée d'une liste de sanctions (ONU, UE, OFAC, liste nationale…), importée par le super admin."""
    __tablename__ = 'entrees_sanctions'

    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(50), nullable=False, index=True)
    nom = db.Column(db.String(300), nullable=False)
    alias = db.Column(db.Text)                       # séparés par « ; »
    pays = db.Column(db.String(150))
    programme = db.Column(db.String(200))
    type_entite = db.Column(db.String(30))           # personne | entite
    date_import = db.Column(db.DateTime, default=datetime.utcnow)


class CriblageTiers(db.Model):
    __tablename__ = 'criblages_tiers'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    tiers_id = db.Column(db.Integer, db.ForeignKey('tiers.id'), nullable=False, index=True)
    correspondances = db.Column(db.JSON)             # [{nom_liste, score, source, ...}]
    nb_entrees_controlees = db.Column(db.Integer)
    statut = db.Column(db.String(30), default='aucune_correspondance')   # aucune_correspondance | a_verifier | confirme | faux_positif
    commentaire = db.Column(db.Text)
    realise_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    verifie_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    verifie_le = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    auteur = db.relationship('User', foreign_keys=[realise_par])
    verificateur = db.relationship('User', foreign_keys=[verifie_par])


class RevueTiers(db.Model):
    """Historique : revues KYC périodiques et évaluations des fournisseurs."""
    __tablename__ = 'revues_tiers'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    tiers_id = db.Column(db.Integer, db.ForeignKey('tiers.id'), nullable=False, index=True)
    type_revue = db.Column(db.String(30), default='kyc')      # kyc | evaluation_fournisseur
    note = db.Column(db.Float)
    niveau_vigilance = db.Column(db.String(20))
    score_lcb = db.Column(db.Integer)
    commentaire = db.Column(db.Text)
    auteur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    auteur = db.relationship('User', foreign_keys=[auteur_id])


# -------------------- SIGNATURE INTERNE --------------------
class SignatureDocument(db.Model):
    """Signature électronique interne : qui a validé quelle version (empreinte SHA-256) d'un document, et quand."""
    __tablename__ = 'signatures_documents'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), index=True)
    type_document = db.Column(db.String(40), nullable=False)    # audit | plan_action | plan_action_c2n | feuille_travail
    document_id = db.Column(db.Integer, nullable=False)
    reference_document = db.Column(db.String(100))
    empreinte = db.Column(db.String(64), nullable=False)
    signataire_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    role_signataire = db.Column(db.String(30))                   # auteur | valideur | approbateur
    commentaire = db.Column(db.Text)
    methode = db.Column(db.String(30), default='code_email')
    adresse_ip = db.Column(db.String(45))
    navigateur = db.Column(db.String(300))
    revoquee = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    signataire = db.relationship('User', foreign_keys=[signataire_id])
    __table_args__ = (db.Index('ix_signature_document', 'type_document', 'document_id'),)


# -------------------- PAIEMENT EN LIGNE --------------------
class PaiementEnLigne(db.Model):
    __tablename__ = 'paiements_en_ligne'

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    formule_id = db.Column(db.Integer, db.ForeignKey('formules_abonnement.id'), nullable=False)
    periode = db.Column(db.String(20), default='mensuel')
    montant = db.Column(db.Float, nullable=False)
    devise = db.Column(db.String(3), nullable=False)
    prestataire = db.Column(db.String(20), nullable=False)          # cinetpay | stripe
    reference = db.Column(db.String(40), unique=True, nullable=False)
    reference_prestataire = db.Column(db.String(200))
    statut = db.Column(db.String(20), default='initie')              # initie | reussi | echoue | annule
    reponse = db.Column(db.JSON)
    abonnement_id = db.Column(db.Integer, db.ForeignKey('abonnements_client.id'))
    initie_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    paye_le = db.Column(db.DateTime)

    formule = db.relationship('FormuleAbonnement')


# =============================================================================
# AMÉLIORATIONS NOV. 2026 : recommandations, KRI, audit
# =============================================================================
plans_action_audits = db.Table(
    'plans_action_audits',
    db.Column('plan_action_id', db.Integer, db.ForeignKey('plans_action.id', ondelete='CASCADE'), primary_key=True),
    db.Column('audit_id', db.Integer, db.ForeignKey('audits.id', ondelete='CASCADE'), primary_key=True),
)


class RecommandationExterne(db.Model):
    """Recommandation émise hors de l'outil : commissaire aux comptes, régulateur, inspection, auditeur externe."""
    __tablename__ = 'recommandations_externes'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    source = db.Column(db.String(30), nullable=False, default='cac')   # cac, regulateur, inspection, externe
    emetteur = db.Column(db.String(200))                              # ex. « Commission bancaire — mission 2026 »
    reference = db.Column(db.String(60), nullable=False)
    titre = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text)
    priorite = db.Column(db.String(20), default='moyenne')             # faible, moyenne, haute, critique
    date_emission = db.Column(db.Date)
    date_echeance = db.Column(db.Date)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    statut = db.Column(db.String(20), default='ouverte')               # ouverte, en_cours, cloturee, rejetee
    progression = db.Column(db.Integer, default=0)
    demande_cloture_le = db.Column(db.DateTime)
    demande_cloture_par_id = db.Column(db.Integer)
    cloture_validee_le = db.Column(db.DateTime)
    cloture_validee_par_id = db.Column(db.Integer)
    motif_refus_cloture = db.Column(db.Text)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    # Entité saisie à la main quand elle n'est pas dans la structure (agence, filiale, comité…) — 25/11/2026
    entite_type = db.Column(db.String(30), nullable=True)
    entite_nom = db.Column(db.String(200), nullable=True)
    # Appréciation (niveau + commentaire), comme les recommandations d'audit : egalyx/appreciation_reco.py
    appreciation = db.Column(db.String(30), nullable=True)
    appreciation_commentaire = db.Column(db.Text, nullable=True)
    appreciation_le = db.Column(db.DateTime, nullable=True)
    appreciation_par_id = db.Column(db.Integer, nullable=True)
    responsable = db.relationship('User', foreign_keys=[responsable_id])
    direction = db.relationship('Direction', foreign_keys=[direction_id])


class SuiviRecommandation(db.Model):
    """Journal commun des recommandations (toutes sources) : avancement, preuve, demande et décision de clôture."""
    __tablename__ = 'suivi_recommandations'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    source = db.Column(db.String(20), nullable=False)        # audit, c2n, externe
    recommandation_id = db.Column(db.Integer, nullable=False, index=True)
    action = db.Column(db.String(30), nullable=False)        # avancement, demande_cloture, cloture_validee, cloture_refusee
    progression = db.Column(db.Integer)
    commentaire = db.Column(db.Text)
    fichier = db.Column(db.String(300))                      # chemin relatif de la preuve (dossier instance)
    nom_fichier = db.Column(db.String(200))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user = db.relationship('User', foreign_keys=[user_id])


class HistoriqueSeuilKRI(db.Model):
    """Seuils d'un KRI en vigueur sur une période : une mesure ancienne est jugée avec les seuils de son époque."""
    __tablename__ = 'historique_seuils_kri'
    id = db.Column(db.Integer, primary_key=True)
    kri_id = db.Column(db.Integer, db.ForeignKey('kri.id', ondelete='CASCADE'), nullable=False, index=True)
    seuil_alerte = db.Column(db.Float)
    seuil_critique = db.Column(db.Float)
    sens = db.Column(db.String(20))
    valable_jusqu_au = db.Column(db.DateTime, nullable=False)   # seuils remplacés à cette date
    modifie_par_id = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class TempsAudit(db.Model):
    """Temps passé par un auditeur sur une mission."""
    __tablename__ = 'temps_audit'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id', ondelete='CASCADE'), nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    heures = db.Column(db.Float, nullable=False)
    activite = db.Column(db.String(30), default='terrain')    # preparation, terrain, rapport, revue, suivi
    commentaire = db.Column(db.String(300))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user = db.relationship('User', foreign_keys=[user_id])


class DeclarationIndependance(db.Model):
    """Déclaration d'indépendance et d'absence de conflit d'intérêts d'un membre de l'équipe (norme IIA)."""
    __tablename__ = 'declarations_independance'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id', ondelete='CASCADE'), nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    conflit = db.Column(db.Boolean, default=False)
    details = db.Column(db.Text)
    signe_le = db.Column(db.DateTime, default=datetime.utcnow)
    user = db.relationship('User', foreign_keys=[user_id])
    __table_args__ = (db.UniqueConstraint('audit_id', 'user_id', name='uq_independance_audit_user'),)


class EntiteAuditable(db.Model):
    """Univers d'audit : ce que la fonction d'audit interne peut auditer (egalyx/fonction_audit.py)."""
    __tablename__ = 'entites_auditables'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    nom = db.Column(db.String(200), nullable=False)
    type_entite = db.Column(db.String(30), default='processus')   # processus, direction, filiale, systeme, projet, autre
    processus_id = db.Column(db.Integer, nullable=True)           # ProcessusActivite
    direction_id = db.Column(db.Integer, nullable=True)
    responsable = db.Column(db.String(150))
    niveau_risque = db.Column(db.String(10), default='moyen')     # eleve, moyen, faible
    cycle_annees = db.Column(db.Integer)                          # vide : selon le niveau de risque (1, 2 ou 3 ans)
    dernier_audit_manuel = db.Column(db.Date)                     # audit antérieur à l'outil
    commentaire = db.Column(db.Text)
    actif = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class EvaluationQualiteAudit(db.Model):
    """Évaluation de la conformité de la fonction d'audit interne aux normes de l'IIA (2024) :
    interne (au moins annuelle) ou externe (au moins tous les 5 ans)."""
    __tablename__ = 'evaluations_qualite_audit'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    type_evaluation = db.Column(db.String(10), nullable=False)    # interne, externe
    annee = db.Column(db.Integer, nullable=False)
    date_evaluation = db.Column(db.Date)
    evaluateur = db.Column(db.String(200))                        # nom ou cabinet
    reponses = db.Column(db.JSON)                                  # {numéro du principe: {'niveau': ..., 'commentaire': ..., 'action': ...}}
    conclusion = db.Column(db.String(20))                         # conforme, partiel, non_conforme
    synthese = db.Column(db.Text)
    statut = db.Column(db.String(10), default='brouillon')        # brouillon, valide
    valide_le = db.Column(db.DateTime)
    valide_par_id = db.Column(db.Integer)
    created_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class CharteAudit(db.Model):
    """Charte d'audit interne, par version ; une seule version approuvée en vigueur."""
    __tablename__ = 'chartes_audit'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    version = db.Column(db.Integer, nullable=False)
    texte = db.Column(db.Text)
    statut = db.Column(db.String(12), default='brouillon')        # brouillon, approuvee, remplacee
    approuvee_le = db.Column(db.Date)
    approuvee_par = db.Column(db.String(200))                     # instance : conseil d'administration, comité d'audit…
    revue_prevue = db.Column(db.Date)
    created_by = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    __table_args__ = (db.UniqueConstraint('client_id', 'version', name='uq_charte_audit_version'),)


class SatisfactionAudit(db.Model):
    """Réponse d'un audité au questionnaire de satisfaction de fin de mission (egalyx/satisfaction_audit.py).
    user_id sert seulement à éviter les doublons : les résultats sont présentés sans nom."""
    __tablename__ = 'satisfaction_audit'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id', ondelete='CASCADE'), nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    notes = db.Column(db.JSON)              # {code de la question: 1..5}, question absente = « sans avis »
    commentaire = db.Column(db.Text)
    repondu_le = db.Column(db.DateTime, default=datetime.utcnow)
    __table_args__ = (db.UniqueConstraint('audit_id', 'user_id', name='uq_satisfaction_audit_user'),)


class VersionLogigramme(db.Model):
    """Version validée d'un logigramme (copie figée), ou trace d'une revue annuelle sans modification."""
    __tablename__ = 'versions_logigramme'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    activite_id = db.Column(db.Integer, db.ForeignKey('processus_activite.id', ondelete='CASCADE'), nullable=False, index=True)
    version = db.Column(db.Integer, nullable=False)
    nature = db.Column(db.String(20), default='validation')   # validation, auto_validation, revue
    contenu = db.Column(db.JSON)                              # éléments, liens, acteurs, risques et contrôles rattachés
    commentaire = db.Column(db.Text)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user = db.relationship('User', foreign_keys=[user_id])


class AnalyseDonnees(db.Model):
    """Analyse des données d'audit rattachée à une mission (egalyx/analyse_donnees.py) : jeux importés,
    tests choisis et réglages, résultats figés au moment de l'exécution (piste d'audit)."""
    __tablename__ = 'analyses_donnees'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'), nullable=False, index=True)
    reference = db.Column(db.String(40))
    titre = db.Column(db.String(200), nullable=False)
    devise = db.Column(db.String(10), default='FCFA')
    tests_choisis = db.Column(db.JSON)            # liste de codes
    parametres = db.Column(db.JSON)               # {code_test: {param: valeur}}
    resultats = db.Column(db.JSON)                # {code_test: résultat}, figés à l'exécution
    execution = db.Column(db.JSON)                # date, auteur, empreintes des fichiers utilisés, durée
    synthese = db.Column(db.JSON)                 # {texte, origine, le, par}
    liens = db.Column(db.JSON)                    # {code_test: {feuille, constat}} : ce qui a été créé depuis l'analyse
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class JeuDonneesAnalyse(db.Model):
    """Fichier importé pour une analyse : empreinte SHA-256 du fichier d'origine, correspondance des colonnes,
    contrôle de qualité. Le contenu est chiffré sur le disque et supprimé à l'échéance de conservation."""
    __tablename__ = 'analyses_donnees_jeux'
    id = db.Column(db.Integer, primary_key=True)
    analyse_id = db.Column(db.Integer, db.ForeignKey('analyses_donnees.id'), nullable=False, index=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    type_jeu = db.Column(db.String(30), nullable=False)   # fournisseurs, factures, paiements, commandes, salaries
    nom_fichier = db.Column(db.String(255))
    empreinte = db.Column(db.String(64))
    taille = db.Column(db.Integer)
    format = db.Column(db.String(20))
    feuille = db.Column(db.String(100))
    entetes = db.Column(db.JSON)
    correspondance = db.Column(db.JSON)
    qualite = db.Column(db.JSON)
    nb_lignes = db.Column(db.Integer)
    statut = db.Column(db.String(20), default='a_valider')  # a_valider, pret, supprime
    chemin_brut = db.Column(db.String(400))
    chemin_normalise = db.Column(db.String(400))
    chiffre = db.Column(db.Boolean, default=False)
    importe_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    importe_le = db.Column(db.DateTime, default=datetime.utcnow)
    expire_le = db.Column(db.DateTime)
    supprime_le = db.Column(db.DateTime)


class SourceAnalyse(db.Model):
    """Connexion d'une organisation à l'un de ses systèmes (base de données, SFTP, Microsoft 365, Odoo…) pour
    l'analyse de données (egalyx/analyse_sources.py). Les secrets sont chiffrés (EGALYX_CLE_CHIFFREMENT)."""
    __tablename__ = 'analyses_sources'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    nom = db.Column(db.String(150), nullable=False)
    connecteur = db.Column(db.String(40), nullable=False)
    parametres = db.Column(db.JSON)                # réglages non secrets + extractions par type de données
    secrets = db.Column(db.JSON)                   # {cle: valeur chiffrée}
    actif = db.Column(db.Boolean, default=True)
    dernier_test_le = db.Column(db.DateTime)
    dernier_test_ok = db.Column(db.Boolean)
    dernier_message = db.Column(db.String(500))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AnalyseProgrammee(db.Model):
    """Analyse de données relancée automatiquement (audit continu) : source, tests, période glissante, fréquence ;
    alimente le contrôle de 2e niveau (éléments en anomalie d'une planification) et des KRI."""
    __tablename__ = 'analyses_programmees'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    nom = db.Column(db.String(200), nullable=False)
    source_id = db.Column(db.Integer, db.ForeignKey('analyses_sources.id'), nullable=False)
    jeux = db.Column(db.JSON)
    tests = db.Column(db.JSON)
    parametres = db.Column(db.JSON)
    periode = db.Column(db.String(30), default='mois_precedent')
    frequence = db.Column(db.String(20), default='mensuelle')      # quotidienne, hebdomadaire, mensuelle
    referentiel_id = db.Column(db.Integer, db.ForeignKey('referentiel_controles.id'), nullable=True)
    controleur_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    kri_liens = db.Column(db.JSON)                                 # [{kri_id, test, mesure}]
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    actif = db.Column(db.Boolean, default=True)
    etat = db.Column(db.JSON)                                      # planification N2 en cours, etc.
    prochaine_execution = db.Column(db.DateTime, index=True)
    derniere_execution = db.Column(db.DateTime)
    dernier_statut = db.Column(db.String(20))
    dernier_message = db.Column(db.String(500))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ExecutionAnalyseProgrammee(db.Model):
    """Historique des exécutions d'une analyse programmée : données lues (empreintes), résultats, suites données."""
    __tablename__ = 'analyses_programmees_executions'
    id = db.Column(db.Integer, primary_key=True)
    programme_id = db.Column(db.Integer, db.ForeignKey('analyses_programmees.id'), nullable=False, index=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    debut = db.Column(db.DateTime, default=datetime.utcnow)
    fin = db.Column(db.DateTime)
    declenchement = db.Column(db.String(20))                       # automatique, manuel
    statut = db.Column(db.String(20))                              # ok, erreur
    message = db.Column(db.Text)
    periode_debut = db.Column(db.Date)
    periode_fin = db.Column(db.Date)
    jeux = db.Column(db.JSON)
    resultats = db.Column(db.JSON)
    nouvelles = db.Column(db.Integer, default=0)
    suites = db.Column(db.JSON)                                    # planification N2, mesures KRI, notifications
    par_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)


# ============================================================================ formation à la conformité (e-learning)
class ModuleFormationConformite(db.Model):
    """Module de formation (egalyx/formation_conformite.py) : contenu à lire ou à regarder, puis quiz noté.
    questions = [{'texte', 'choix': [..], 'bonnes': [indices], 'explication'}]."""
    __tablename__ = 'formation_modules'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    titre = db.Column(db.String(200), nullable=False)
    resume = db.Column(db.Text)
    contenu = db.Column(db.Text)                       # texte simple : paragraphes, listes « - », titres « ## »
    video_url = db.Column(db.String(500))
    categorie = db.Column(db.String(50))
    duree_minutes = db.Column(db.Integer, default=15)
    score_min = db.Column(db.Integer, default=80)      # % de bonnes réponses pour valider
    questions = db.Column(db.JSON, default=list)
    statut = db.Column(db.String(20), default='brouillon')   # brouillon | publie | archive
    version = db.Column(db.Integer, default=1)
    origine = db.Column(db.String(60))                 # code du modèle de la bibliothèque, s'il vient de là
    origine_version = db.Column(db.Integer)            # version de la bibliothèque importée
    publics = db.Column(db.String(100), default='tous')   # public visé : tous, ou encadrement,agents,controle (formation_bibliotheque.PUBLICS)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class CampagneFormationConformite(db.Model):
    """Campagne : un module, des personnes concernées, une date limite."""
    __tablename__ = 'formation_campagnes'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    module_id = db.Column(db.Integer, db.ForeignKey('formation_modules.id'), nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text)
    date_limite = db.Column(db.Date)
    cible = db.Column(db.JSON)                         # {'type': 'tous'|'directions'|'roles'|'utilisateurs', 'valeurs': [...]}
    statut = db.Column(db.String(20), default='active')      # active | close
    derniere_relance = db.Column(db.DateTime)
    relances_auto = db.Column(db.Boolean, default=True)          # rappels J-7, J-1, J+1, J+7 (notification + e-mail)
    derniere_relance_auto = db.Column(db.String(40))             # « etape:date » : réservation (un seul envoi, même à plusieurs serveurs)
    kri_id = db.Column(db.Integer, db.ForeignKey('kri.id'), nullable=True)   # KRI alimenté : % de personnes n'ayant pas validé
    derniere_mesure_kri = db.Column(db.Date)
    inscription_auto = db.Column(db.Boolean)        # True : nouvelles personnes de la cible ajoutées chaque heure (vide = non, campagnes anciennes)
    origine_type = db.Column(db.String(30))                       # non_conformite | incident | constatation : formation lancée « suite à »
    origine_id = db.Column(db.Integer)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class AffectationFormationConformite(db.Model):
    """Une personne dans une campagne : statut, tentatives, scores."""
    __tablename__ = 'formation_affectations'
    __table_args__ = (db.UniqueConstraint('campagne_id', 'user_id', name='uq_formation_affectation'),)
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    campagne_id = db.Column(db.Integer, db.ForeignKey('formation_campagnes.id'), nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    statut = db.Column(db.String(20), default='a_faire')     # a_faire | en_cours | reussi
    tentatives = db.Column(db.Integer, default=0)
    meilleur_score = db.Column(db.Integer)
    dernier_score = db.Column(db.Integer)
    debut_le = db.Column(db.DateTime)
    reussi_le = db.Column(db.DateTime)
    version_module = db.Column(db.Integer)
    historique = db.Column(db.JSON, default=list)     # [{'le', 'score', 'reussi'}]
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ModuleBibliothequeFormation(db.Model):
    """Bibliothèque Egalyx de formation : modules gérés par le super admin, importés (copiés) par les clients."""
    __tablename__ = 'formation_bibliotheque'
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(60), unique=True, nullable=False)
    titre = db.Column(db.String(200), nullable=False)
    resume = db.Column(db.Text)
    contenu = db.Column(db.Text)
    video_url = db.Column(db.String(500))
    categorie = db.Column(db.String(50))
    duree_minutes = db.Column(db.Integer, default=15)
    score_min = db.Column(db.Integer, default=80)
    questions = db.Column(db.JSON, default=list)
    parcours = db.Column(db.String(40))
    ordre = db.Column(db.Integer, default=1)
    profil = db.Column(db.String(20), default='tous')            # tous | uemoa | france
    secteurs = db.Column(db.String(200), default='tous')         # tous, ou codes de SECTEURS séparés par des virgules
    publics = db.Column(db.String(100), default='tous')          # tous, ou encadrement,agents,controle
    version = db.Column(db.Integer, default=1)
    statut = db.Column(db.String(20), default='publie')          # brouillon | publie
    updated_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# ============================================================================ contrôle budgétaire (finances publiques)
class ProgrammeBudgetaire(db.Model):
    """Programme budgétaire d'une organisation (module « Contrôle budgétaire », egalyx/budget.py, activé par le super admin)."""
    __tablename__ = 'budget_programmes'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    code = db.Column(db.String(30), nullable=False)               # tel qu'il figure dans l'export d'exécution (ex. P01)
    libelle = db.Column(db.String(200), nullable=False)
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    direction_id = db.Column(db.Integer, db.ForeignKey('direction.id'), nullable=True)
    exercice = db.Column(db.Integer)
    credits = db.Column(db.Float)                                  # crédits ouverts de l'exercice
    indicateurs = db.Column(db.JSON, default=dict)                 # {code indicateur: id du KRI créé}
    actif = db.Column(db.Boolean, default=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ImportExecutionBudgetaire(db.Model):
    """Un export de l'exécution budgétaire importé et contrôlé (tests, synthèse par programme et par direction)."""
    __tablename__ = 'budget_imports'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    exercice = db.Column(db.Integer)
    nom_fichier = db.Column(db.String(255))
    empreinte = db.Column(db.String(64))                           # SHA-256 du fichier d'origine
    date_extraction = db.Column(db.Date)
    statut = db.Column(db.String(20), default='a_associer')        # a_associer (colonnes à choisir) | analyse
    entetes = db.Column(db.JSON)
    correspondance = db.Column(db.JSON)
    qualite = db.Column(db.JSON)
    parametres = db.Column(db.JSON, default=dict)
    brut = db.Column(db.LargeBinary)                               # fichier d'origine, le temps d'associer les colonnes (chiffré si clé)
    donnees = db.Column(db.LargeBinary)                            # tableau normalisé compressé (chiffré si clé)
    resultats = db.Column(db.JSON)
    synthese = db.Column(db.JSON)
    nb_lignes = db.Column(db.Integer)
    nb_anomalies = db.Column(db.Integer)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class CorbeilleElement(db.Model):
    """Corbeille : éléments supprimés (avec leurs éléments liés), restaurables pendant la durée de conservation.
    client_id sans clé étrangère : l'entrée survit à la suppression de l'organisation (restauration par le super admin)."""
    __tablename__ = 'corbeille'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, index=True)
    client_nom = db.Column(db.String(200))
    origine = db.Column(db.String(30), default='suppression')     # suppression | reinitialisation | suppression_client
    titre = db.Column(db.String(300))
    famille = db.Column(db.String(40))
    principal_table = db.Column(db.String(100))
    principal_id = db.Column(db.Integer)
    resume = db.Column(db.JSON, default=dict)                     # {famille: nombre}
    nb_lignes = db.Column(db.Integer, default=0)
    lignes = db.Column(db.JSON)                                   # [{"t": table, "v": {colonne: valeur}}]
    liens = db.Column(db.JSON)                                    # liens vidés à remettre : [[table, col_pk, pk, col, valeur]]
    fichiers = db.Column(db.JSON)                                 # [[chemin d'origine, chemin dans la corbeille]]
    supprime_par = db.Column(db.Integer)
    supprime_par_nom = db.Column(db.String(150))
    supprime_le = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    expire_le = db.Column(db.DateTime, index=True)
    statut = db.Column(db.String(20), default='corbeille', index=True)   # corbeille | restaure | efface
    traite_par_nom = db.Column(db.String(150))
    traite_le = db.Column(db.DateTime)


class CorbeilleReglage(db.Model):
    """Réglages de la corbeille : client_id vide = réglages par défaut de la plateforme (super admin)."""
    __tablename__ = 'corbeille_reglages'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, unique=True)
    actif = db.Column(db.Boolean, default=True)
    duree_jours = db.Column(db.Integer, default=30)
    admin_peut_restaurer = db.Column(db.Boolean, default=True)
    admin_peut_supprimer = db.Column(db.Boolean, default=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)



class PhotoProfil(db.Model):
    """Photo de profil d'un utilisateur (PNG 256 × 256 déjà réencodé), gardée en base : elle survit aux déploiements
    et aux redémarrages, avec ou sans disque persistant."""
    __tablename__ = 'photos_profil'
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE'), primary_key=True)
    donnees = db.deferred(db.Column(db.LargeBinary, nullable=False))   # chargée seulement pour servir l'image
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)


class ConfigurationFichier(db.Model):
    """Catégories de fichiers propres à une organisation (Paramétrage > Fichiers). Recette du 04/12/2026 : le modèle
    était utilisé par app.py mais n'existait pas (ajout et suppression de catégorie en erreur)."""
    __tablename__ = 'configurations_fichier'
    __table_args__ = (db.UniqueConstraint('client_id', 'categorie', name='uq_configuration_fichier_client_categorie'),)
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    categorie = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# ============================================================================ modules « excellence » (sur activation)
class QuantificationRisque(db.Model):
    """Chiffrage d'un risque (module « Chiffrage des risques ») : fréquence annuelle et montants d'un événement.
    Table séparée : la fiche risque, ses cotations et la matrice ne changent pas."""
    __tablename__ = 'quantifications_risque'
    __table_args__ = (db.UniqueConstraint('client_id', 'risque_id', name='uq_quantification_client_risque'),)
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    risque_id = db.Column(db.Integer, db.ForeignKey('risques.id', ondelete='CASCADE'), nullable=False, index=True)
    frequence_an = db.Column(db.Float)            # nombre moyen d'événements par an
    montant_median = db.Column(db.Float)          # coût habituel d'un événement
    montant_extreme = db.Column(db.Float)         # coût d'un événement grave (1 fois sur 20)
    commentaire = db.Column(db.Text)
    updated_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ObjectifStrategique(db.Model):
    """Objectif du plan stratégique, relié aux risques qui le menacent (module « Objectifs stratégiques »)."""
    __tablename__ = 'objectifs_strategiques'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    intitule = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text)
    axe = db.Column(db.String(150))
    echeance = db.Column(db.Date)
    avancement = db.Column(db.Integer, default=0)
    indicateur = db.Column(db.String(300))
    responsable_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    risques_ids = db.Column(db.JSON, default=list)
    statut = db.Column(db.String(20), default='actif')          # actif, atteint, abandonne
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class RapportReglementaire(db.Model):
    """Rapport réglementaire pré-rempli (UMOA, CIMA, COBAC…) : textes des sections, modifiables avant validation."""
    __tablename__ = 'rapports_reglementaires'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    modele = db.Column(db.String(40), nullable=False)
    exercice = db.Column(db.Integer, nullable=False)
    sections = db.Column(db.JSON, default=dict)                   # {code: texte saisi ou validé}
    statut = db.Column(db.String(20), default='brouillon')        # brouillon, valide
    valide_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    valide_le = db.Column(db.DateTime)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class InvitationTiers(db.Model):
    """Lien personnel envoyé à un tiers pour qu'il remplisse lui-même son questionnaire (module « Portail tiers »)."""
    __tablename__ = 'invitations_tiers'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    tiers_id = db.Column(db.Integer, db.ForeignKey('tiers.id', ondelete='CASCADE'), nullable=False, index=True)
    jeton = db.Column(db.String(64), nullable=False, unique=True, index=True)
    modele = db.Column(db.String(30), default='fournisseur')
    statut = db.Column(db.String(20), default='envoyee')          # envoyee, en_cours, soumise, annulee
    reponses = db.Column(db.JSON, default=dict)
    score = db.Column(db.Float)
    niveau = db.Column(db.String(20))
    envoye_a = db.Column(db.String(200))
    expire_le = db.Column(db.DateTime)
    soumis_le = db.Column(db.DateTime)
    revu_par_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    revu_le = db.Column(db.DateTime)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class PieceInvitationTiers(db.Model):
    """Document déposé par un tiers sur le portail."""
    __tablename__ = 'pieces_invitation_tiers'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    invitation_id = db.Column(db.Integer, db.ForeignKey('invitations_tiers.id', ondelete='CASCADE'), nullable=False, index=True)
    question = db.Column(db.String(40))
    nom_fichier = db.Column(db.String(255))
    type_mime = db.Column(db.String(100))
    taille = db.Column(db.Integer)
    donnees = db.deferred(db.Column(db.LargeBinary, nullable=False))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ReleveTerrain(db.Model):
    """Relevé saisi sur le terrain, au besoin sans réseau, puis envoyé (module « Relevés terrain hors ligne »)."""
    __tablename__ = 'releves_terrain'
    __table_args__ = (db.UniqueConstraint('client_id', 'uuid_local', name='uq_releve_client_uuid'),)
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    uuid_local = db.Column(db.String(64), nullable=False)          # identifiant créé sur l'appareil : pas de doublon
    type_releve = db.Column(db.String(30), default='constat')       # inventaire_caisse, constat, visite
    titre = db.Column(db.String(300))
    lieu = db.Column(db.String(200))
    audit_id = db.Column(db.Integer, db.ForeignKey('audits.id'))
    donnees = db.Column(db.JSON, default=dict)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    saisi_le = db.Column(db.DateTime)
    recu_le = db.Column(db.DateTime, default=datetime.utcnow)
    auteur_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    statut = db.Column(db.String(20), default='recu')               # recu, traite
    incident_id = db.Column(db.Integer, db.ForeignKey('incidents.id'))


class PhotoReleveTerrain(db.Model):
    """Photo jointe à un relevé terrain (réduite sur l'appareil avant envoi)."""
    __tablename__ = 'photos_releve_terrain'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    releve_id = db.Column(db.Integer, db.ForeignKey('releves_terrain.id', ondelete='CASCADE'), nullable=False, index=True)
    type_mime = db.Column(db.String(50))
    donnees = db.deferred(db.Column(db.LargeBinary, nullable=False))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# ============================================================================ suivi des connexions (super admin)
class ConnexionUtilisateur(db.Model):
    """Une connexion (réussie ou refusée) à Egalyx : date, organisation, adresse IP, appareil, méthode.
    Écrite dans une transaction séparée (n'interfère pas avec la page de connexion) ; conservée 13 mois."""
    __tablename__ = 'connexions_utilisateurs'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='SET NULL'), index=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id', ondelete='SET NULL'), index=True)
    date = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    succes = db.Column(db.Boolean, default=True)
    methode = db.Column(db.String(30))            # mot_de_passe, sso:<fournisseur>
    motif = db.Column(db.String(30))              # échec : mot_de_passe, compte_desactive, inconnu
    ip = db.Column(db.String(45))
    appareil = db.Column(db.String(120))          # « Chrome · Windows », « Safari · iPhone (mobile) »


class PresenceUtilisateur(db.Model):
    """Dernière activité d'un utilisateur (mise à jour au plus toutes les 10 minutes) : un utilisateur resté connecté
    plusieurs semaines (« se souvenir de moi ») apparaît actif même sans nouvelle connexion."""
    __tablename__ = 'presences_utilisateurs'
    user_id = db.Column(db.Integer, db.ForeignKey('user.id', ondelete='CASCADE'), primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id', ondelete='SET NULL'), index=True)
    derniere_activite = db.Column(db.DateTime, index=True)
    derniere_ip = db.Column(db.String(45))


# ============================================================================ réglages du site (super admin)
class ParametreSite(db.Model):
    """Réglage global du site, piloté par le super admin (ex. « diagnostic_gratuit » : activé, destinataire des alertes)."""
    __tablename__ = 'parametres_site'
    cle = db.Column(db.String(80), primary_key=True)
    valeur = db.Column(db.JSON)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# ============================================================================ journal d'activité (compatibilité)
def log_activity(user_id, action, description=None, entite_type=None, entite_id=None):
    """Plusieurs écrans importent log_activity depuis models (création, duplication et changement de statut d'un
    indicateur, création rapide d'un KRI). La fonction est dans utils : sans ce relais, l'import échouait APRÈS
    l'enregistrement et l'utilisateur voyait « Erreur lors de la création » alors que l'indicateur était créé.
    La journalisation ne doit jamais faire échouer l'action elle-même."""
    try:
        from utils import log_activity as _log
        return _log(user_id, action, description, entite_type, entite_id)
    except Exception:  # noqa: BLE001
        return False


# ============================================================================ performance des programmes (budget)
class ObjectifPerformance(db.Model):
    """Objectif d'un programme budgétaire (documents de programmation / rapport annuel de performance).
    Option du super admin « budget_performance » (egalyx/budget_performance.py)."""
    __tablename__ = 'budget_perf_objectifs'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    programme_id = db.Column(db.Integer, db.ForeignKey('budget_programmes.id'), nullable=False, index=True)
    exercice = db.Column(db.Integer, index=True)
    numero = db.Column(db.String(20))                 # ex. « OS 1 »
    libelle = db.Column(db.String(400), nullable=False)
    ordre = db.Column(db.Integer, default=0)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class IndicateurPerformance(db.Model):
    """Indicateur de performance d'un objectif : référence, cible de l'exercice, réalisé, source et commentaire."""
    __tablename__ = 'budget_perf_indicateurs'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False, index=True)
    objectif_id = db.Column(db.Integer, db.ForeignKey('budget_perf_objectifs.id'), nullable=False, index=True)
    programme_id = db.Column(db.Integer, db.ForeignKey('budget_programmes.id'), nullable=False, index=True)
    code = db.Column(db.String(20))                   # ex. « 1.1 »
    libelle = db.Column(db.String(400), nullable=False)
    unite = db.Column(db.String(40))
    sens = db.Column(db.String(10), default='hausse')  # hausse : plus c'est haut, mieux c'est ; baisse : l'inverse
    annee_reference = db.Column(db.Integer)
    valeur_reference = db.Column(db.Float)
    cible = db.Column(db.Float)
    realise = db.Column(db.Float)
    realise_le = db.Column(db.Date)
    source = db.Column(db.String(400))               # source de la donnée / mode de calcul
    commentaire = db.Column(db.Text)                  # explication des écarts (rapport annuel de performance)
    ordre = db.Column(db.Integer, default=0)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# ============================================================================
# SUPERVISION CONSOLIDÉE (module sur activation du super admin) — 21/12/2026
# Une organisation « superviseur » (ex. direction de la réforme budgétaire) suit, en lecture seule, des synthèses
# calculées sur des organisations « membres » (ex. ministères). Aucune donnée n'est copiée : tout est recalculé.
# ============================================================================
class GroupeSupervision(db.Model):
    __tablename__ = 'supervision_groupes'
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    client_superviseur_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    actif = db.Column(db.Boolean, default=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class MembreSupervision(db.Model):
    __tablename__ = 'supervision_membres'
    id = db.Column(db.Integer, primary_key=True)
    groupe_id = db.Column(db.Integer, db.ForeignKey('supervision_groupes.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    libelle = db.Column(db.String(200))                 # nom court affiché (ex. « Ministère B · Santé »)
    niveau = db.Column(db.String(20), default='synthese')   # 'synthese' (chiffres) ou 'detail' (+ programmes, plans, risques)
    actif = db.Column(db.Boolean, default=True)
    ajoute_le = db.Column(db.DateTime, default=datetime.utcnow)
    ajoute_par = db.Column(db.Integer, db.ForeignKey('user.id'))


class EtatRAP(db.Model):
    """Circuit du rapport annuel de performance : en_cours → soumis → valide ou renvoye (→ soumis…)."""
    __tablename__ = 'budget_rap_etats'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    exercice = db.Column(db.Integer, nullable=False)
    statut = db.Column(db.String(20), default='en_cours')
    soumis_le = db.Column(db.DateTime)
    soumis_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    decision_le = db.Column(db.DateTime)
    decision_par = db.Column(db.Integer, db.ForeignKey('user.id'))
    commentaire = db.Column(db.Text)
    historique = db.Column(db.JSON, default=list)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
