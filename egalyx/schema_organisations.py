"""
egalyx/schema_organisations.py — contraintes de la base rendues propres à chaque organisation.

Paramètres d'évaluation (niveaux d'impact, de probabilité, de maîtrise, couleurs de la matrice) : l'ancienne base
imposait qu'un couple (catégorie, niveau) n'existe qu'UNE fois pour toute la base (contrainte « u_categorie_niveau »).
Le code, lui, gère ces paramètres organisation par organisation : sur PostgreSQL, la 2e organisation qui initialisait
ou enregistrait ses paramètres était refusée (« duplicate key value violates unique constraint u_categorie_niveau »).

Au démarrage, sur PostgreSQL : l'ancienne contrainte est retirée et remplacée par (organisation, catégorie, niveau).
Rien n'est supprimé ni modifié dans les données. Sans effet si c'est déjà fait. Les nouvelles bases reçoivent
directement la bonne contrainte (models.py).
"""
import logging

journal = logging.getLogger('egalyx.schema_organisations')

TABLE = 'parametre_evaluation'
ANCIENNE = 'u_categorie_niveau'
NOUVELLE = 'u_client_categorie_niveau'


def parametres_par_organisation(app):
    """Remplace la contrainte globale par une contrainte par organisation. Rend True si la base a été modifiée."""
    from sqlalchemy import inspect as sa_inspect, text
    from models import db
    with app.app_context():
        try:
            if db.engine.dialect.name != 'postgresql':
                return False                      # SQLite (postes de développement) : sans objet en production
            insp = sa_inspect(db.engine)
            if TABLE not in insp.get_table_names():
                return False                      # base neuve : la table sera créée avec la bonne contrainte
            noms = {c.get('name') for c in insp.get_unique_constraints(TABLE)}
            modifie = False
            if ANCIENNE in noms:
                with db.engine.begin() as cx:
                    cx.execute(text(f'ALTER TABLE {TABLE} DROP CONSTRAINT IF EXISTS {ANCIENNE}'))
                modifie = True
            if NOUVELLE not in noms:
                try:
                    with db.engine.begin() as cx:
                        cx.execute(text(f'ALTER TABLE {TABLE} ADD CONSTRAINT {NOUVELLE} UNIQUE (client_id, categorie, niveau)'))
                    modifie = True
                except Exception as e:  # noqa: BLE001 — doublons déjà présents dans une organisation : on n'ajoute pas
                    journal.warning('Paramètres d’évaluation : contrainte par organisation non ajoutée (%s).', e)
            if modifie:
                journal.info('Paramètres d’évaluation : contrainte désormais propre à chaque organisation.')
            return modifie
        except Exception as e:  # noqa: BLE001 — ne bloque jamais le démarrage
            journal.warning('Paramètres d’évaluation : contrainte non adaptée (%s).', e)
            return False


def enregistrer(app):
    parametres_par_organisation(app)
