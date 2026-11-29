"""Formation : secteur d'activité des modules de la bibliothèque Egalyx.

Colonne formation_bibliotheque.secteurs ('tous' ou codes séparés par des virgules). Idempotente.
Le secteur de chaque organisation est rangé dans ClientConfiguration.preferences (pas de nouvelle table).

Revision ID: egalyx_0017_formation_secteurs
Revises: egalyx_0016_formation_bibliotheque
Create Date: 2026-11-29 22:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0017_formation_secteurs'
down_revision = 'egalyx_0016_formation_bibliotheque'
branch_labels = None
depends_on = None


def upgrade():
    insp = sa.inspect(op.get_bind())
    if 'formation_bibliotheque' not in set(insp.get_table_names()):
        return
    colonnes = {c['name'] for c in insp.get_columns('formation_bibliotheque')}
    if 'secteurs' not in colonnes:
        op.add_column('formation_bibliotheque', sa.Column('secteurs', sa.String(200), nullable=True, server_default='tous'))


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
