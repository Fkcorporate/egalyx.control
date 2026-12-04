"""Contrôle budgétaire (finances publiques) : tables budget_programmes et budget_imports. Idempotente.

Revision ID: egalyx_0020_controle_budgetaire
Revises: egalyx_0019_formation_publics
Create Date: 2026-12-04 10:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0020_controle_budgetaire'
down_revision = 'egalyx_0019_formation_publics'
branch_labels = None
depends_on = None


def upgrade():
    tables = set(sa.inspect(op.get_bind()).get_table_names())
    if 'budget_programmes' not in tables:
        op.create_table(
            'budget_programmes',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True),
            sa.Column('code', sa.String(30), nullable=False),
            sa.Column('libelle', sa.String(200), nullable=False),
            sa.Column('responsable_id', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('direction_id', sa.Integer, sa.ForeignKey('direction.id')),
            sa.Column('exercice', sa.Integer),
            sa.Column('credits', sa.Float),
            sa.Column('indicateurs', sa.JSON),
            sa.Column('actif', sa.Boolean),
            sa.Column('created_by', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('created_at', sa.DateTime),
        )
    if 'budget_imports' not in tables:
        op.create_table(
            'budget_imports',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True),
            sa.Column('exercice', sa.Integer),
            sa.Column('nom_fichier', sa.String(255)),
            sa.Column('empreinte', sa.String(64)),
            sa.Column('date_extraction', sa.Date),
            sa.Column('statut', sa.String(20)),
            sa.Column('entetes', sa.JSON),
            sa.Column('correspondance', sa.JSON),
            sa.Column('qualite', sa.JSON),
            sa.Column('parametres', sa.JSON),
            sa.Column('brut', sa.LargeBinary),
            sa.Column('donnees', sa.LargeBinary),
            sa.Column('resultats', sa.JSON),
            sa.Column('synthese', sa.JSON),
            sa.Column('nb_lignes', sa.Integer),
            sa.Column('nb_anomalies', sa.Integer),
            sa.Column('created_by', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('created_at', sa.DateTime),
        )


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
