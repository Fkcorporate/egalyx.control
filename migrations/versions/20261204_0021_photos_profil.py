"""Photos de profil gardées en base (table photos_profil) : elles ne disparaissent plus à chaque déploiement. Idempotente.

Revision ID: egalyx_0021_photos_profil
Revises: egalyx_0020_controle_budgetaire
Create Date: 2026-12-04 12:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0021_photos_profil'
down_revision = 'egalyx_0020_controle_budgetaire'
branch_labels = None
depends_on = None


def upgrade():
    if 'photos_profil' not in set(sa.inspect(op.get_bind()).get_table_names()):
        op.create_table(
            'photos_profil',
            sa.Column('user_id', sa.Integer, sa.ForeignKey('user.id', ondelete='CASCADE'), primary_key=True),
            sa.Column('donnees', sa.LargeBinary, nullable=False),
            sa.Column('updated_at', sa.DateTime),
        )


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
