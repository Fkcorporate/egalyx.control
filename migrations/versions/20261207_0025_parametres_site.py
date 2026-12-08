"""Réglages globaux du site pilotés par le super admin (diagnostic gratuit) : parametres_site.
Table nouvelle uniquement. Idempotente.

Revision ID: egalyx_0025_parametres_site
Revises: egalyx_0024_connexions
Create Date: 2026-12-07 21:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0025_parametres_site'
down_revision = 'egalyx_0024_connexions'
branch_labels = None
depends_on = None


def upgrade():
    if 'parametres_site' not in set(sa.inspect(op.get_bind()).get_table_names()):
        op.create_table('parametres_site', sa.Column('cle', sa.String(80), primary_key=True),
                        sa.Column('valeur', sa.JSON), sa.Column('updated_at', sa.DateTime))


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
