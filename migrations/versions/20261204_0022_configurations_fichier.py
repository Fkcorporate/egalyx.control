"""Catégories de fichiers par organisation (table configurations_fichier), utilisées par Paramétrage > Fichiers. Idempotente.

Revision ID: egalyx_0022_configurations_fichier
Revises: egalyx_0021_photos_profil
Create Date: 2026-12-04 14:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0022_configurations_fichier'
down_revision = 'egalyx_0021_photos_profil'
branch_labels = None
depends_on = None


def upgrade():
    if 'configurations_fichier' not in set(sa.inspect(op.get_bind()).get_table_names()):
        op.create_table(
            'configurations_fichier',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True),
            sa.Column('categorie', sa.String(100), nullable=False),
            sa.Column('created_at', sa.DateTime),
            sa.Column('updated_at', sa.DateTime),
            sa.UniqueConstraint('client_id', 'categorie', name='uq_configuration_fichier_client_categorie'),
        )


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
