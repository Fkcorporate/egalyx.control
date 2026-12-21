"""Supervision consolidée : groupes, membres, circuit du rapport annuel de performance.
Tables nouvelles uniquement. Idempotente.

Revision ID: egalyx_0027_supervision_consolidee
Revises: egalyx_0026_performance_programmes
Create Date: 2026-12-21 19:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0027_supervision_consolidee'
down_revision = 'egalyx_0026_performance_programmes'
branch_labels = None
depends_on = None


def upgrade():
    tables = set(sa.inspect(op.get_bind()).get_table_names())
    if 'supervision_groupes' not in tables:
        op.create_table(
            'supervision_groupes',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('nom', sa.String(200), nullable=False),
            sa.Column('description', sa.Text),
            sa.Column('client_superviseur_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True),
            sa.Column('actif', sa.Boolean, default=True),
            sa.Column('created_by', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('created_at', sa.DateTime))
    if 'supervision_membres' not in tables:
        op.create_table(
            'supervision_membres',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('groupe_id', sa.Integer, sa.ForeignKey('supervision_groupes.id'), nullable=False, index=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True),
            sa.Column('libelle', sa.String(200)),
            sa.Column('niveau', sa.String(20)),
            sa.Column('actif', sa.Boolean, default=True),
            sa.Column('ajoute_le', sa.DateTime),
            sa.Column('ajoute_par', sa.Integer, sa.ForeignKey('user.id')))
    if 'budget_rap_etats' not in tables:
        op.create_table(
            'budget_rap_etats',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True),
            sa.Column('exercice', sa.Integer, nullable=False),
            sa.Column('statut', sa.String(20)),
            sa.Column('soumis_le', sa.DateTime),
            sa.Column('soumis_par', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('decision_le', sa.DateTime),
            sa.Column('decision_par', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('commentaire', sa.Text),
            sa.Column('historique', sa.JSON),
            sa.Column('updated_at', sa.DateTime))


def downgrade():
    for t in ('budget_rap_etats', 'supervision_membres', 'supervision_groupes'):
        op.drop_table(t)
