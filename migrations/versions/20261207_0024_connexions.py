"""Suivi des connexions des clients (super admin) : connexions_utilisateurs, presences_utilisateurs.
Tables nouvelles uniquement. Idempotente.

Revision ID: egalyx_0024_connexions
Revises: egalyx_0023_modules_excellence
Create Date: 2026-12-07 18:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0024_connexions'
down_revision = 'egalyx_0023_modules_excellence'
branch_labels = None
depends_on = None


def upgrade():
    existantes = set(sa.inspect(op.get_bind()).get_table_names())
    if 'connexions_utilisateurs' not in existantes:
        op.create_table(
            'connexions_utilisateurs',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('user_id', sa.Integer, sa.ForeignKey('user.id', ondelete='SET NULL'), index=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id', ondelete='SET NULL'), index=True),
            sa.Column('date', sa.DateTime, index=True), sa.Column('succes', sa.Boolean),
            sa.Column('methode', sa.String(30)), sa.Column('motif', sa.String(30)),
            sa.Column('ip', sa.String(45)), sa.Column('appareil', sa.String(120)))
    if 'presences_utilisateurs' not in existantes:
        op.create_table(
            'presences_utilisateurs',
            sa.Column('user_id', sa.Integer, sa.ForeignKey('user.id', ondelete='CASCADE'), primary_key=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id', ondelete='SET NULL'), index=True),
            sa.Column('derniere_activite', sa.DateTime, index=True), sa.Column('derniere_ip', sa.String(45)))


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
