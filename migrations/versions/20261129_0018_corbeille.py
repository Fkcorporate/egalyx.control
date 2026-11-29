"""Corbeille : éléments supprimés restaurables (table corbeille) et réglages (table corbeille_reglages). Idempotente.

Revision ID: egalyx_0018_corbeille
Revises: egalyx_0017_formation_secteurs
Create Date: 2026-11-29 23:30:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0018_corbeille'
down_revision = 'egalyx_0017_formation_secteurs'
branch_labels = None
depends_on = None


def upgrade():
    tables = set(sa.inspect(op.get_bind()).get_table_names())
    if 'corbeille' not in tables:
        op.create_table(
            'corbeille',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('client_id', sa.Integer, index=True),
            sa.Column('client_nom', sa.String(200)),
            sa.Column('origine', sa.String(30)),
            sa.Column('titre', sa.String(300)),
            sa.Column('famille', sa.String(40)),
            sa.Column('principal_table', sa.String(100)),
            sa.Column('principal_id', sa.Integer),
            sa.Column('resume', sa.JSON),
            sa.Column('nb_lignes', sa.Integer),
            sa.Column('lignes', sa.JSON),
            sa.Column('liens', sa.JSON),
            sa.Column('fichiers', sa.JSON),
            sa.Column('supprime_par', sa.Integer),
            sa.Column('supprime_par_nom', sa.String(150)),
            sa.Column('supprime_le', sa.DateTime, index=True),
            sa.Column('expire_le', sa.DateTime, index=True),
            sa.Column('statut', sa.String(20), index=True),
            sa.Column('traite_par_nom', sa.String(150)),
            sa.Column('traite_le', sa.DateTime),
        )
    if 'corbeille_reglages' not in tables:
        op.create_table(
            'corbeille_reglages',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('client_id', sa.Integer, unique=True),
            sa.Column('actif', sa.Boolean),
            sa.Column('duree_jours', sa.Integer),
            sa.Column('admin_peut_restaurer', sa.Boolean),
            sa.Column('admin_peut_supprimer', sa.Boolean),
            sa.Column('updated_at', sa.DateTime),
        )


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
