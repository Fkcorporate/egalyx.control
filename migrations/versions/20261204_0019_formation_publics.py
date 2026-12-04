"""Formation : public visé des modules, inscription automatique et origine des campagnes.

Colonnes formation_bibliotheque.publics et formation_modules.publics ('tous' ou codes séparés par des virgules) ;
formation_campagnes.inscription_auto, origine_type, origine_id. Idempotente.
Les campagnes existantes gardent inscription_auto vide : elles ne changent pas de comportement.

Revision ID: egalyx_0019_formation_publics
Revises: egalyx_0018_corbeille
Create Date: 2026-12-04 09:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0019_formation_publics'
down_revision = 'egalyx_0018_corbeille'
branch_labels = None
depends_on = None


def upgrade():
    insp = sa.inspect(op.get_bind())
    tables = set(insp.get_table_names())
    ajouts = {
        'formation_bibliotheque': [('publics', sa.String(100), 'tous')],
        'formation_modules': [('publics', sa.String(100), 'tous')],
        'formation_campagnes': [('inscription_auto', sa.Boolean, None), ('origine_type', sa.String(30), None),
                                ('origine_id', sa.Integer, None)],
    }
    for table, cols in ajouts.items():
        if table not in tables:
            continue
        existantes = {c['name'] for c in insp.get_columns(table)}
        for nom, genre, defaut in cols:
            if nom not in existantes:
                op.add_column(table, sa.Column(nom, genre, nullable=True, server_default=defaut))


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
