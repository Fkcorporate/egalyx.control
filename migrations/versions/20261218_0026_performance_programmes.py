"""Performance des programmes budgétaires : objectifs et indicateurs (option « budget_performance »).
Tables nouvelles uniquement. Idempotente.

Revision ID: egalyx_0026_performance_programmes
Revises: egalyx_0025_parametres_site
Create Date: 2026-12-18 21:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0026_performance_programmes'
down_revision = 'egalyx_0025_parametres_site'
branch_labels = None
depends_on = None


def upgrade():
    tables = set(sa.inspect(op.get_bind()).get_table_names())
    if 'budget_perf_objectifs' not in tables:
        op.create_table(
            'budget_perf_objectifs',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True),
            sa.Column('programme_id', sa.Integer, sa.ForeignKey('budget_programmes.id'), nullable=False, index=True),
            sa.Column('exercice', sa.Integer, index=True),
            sa.Column('numero', sa.String(20)),
            sa.Column('libelle', sa.String(400), nullable=False),
            sa.Column('ordre', sa.Integer),
            sa.Column('created_by', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('created_at', sa.DateTime))
    if 'budget_perf_indicateurs' not in tables:
        op.create_table(
            'budget_perf_indicateurs',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True),
            sa.Column('objectif_id', sa.Integer, sa.ForeignKey('budget_perf_objectifs.id'), nullable=False, index=True),
            sa.Column('programme_id', sa.Integer, sa.ForeignKey('budget_programmes.id'), nullable=False, index=True),
            sa.Column('code', sa.String(20)),
            sa.Column('libelle', sa.String(400), nullable=False),
            sa.Column('unite', sa.String(40)),
            sa.Column('sens', sa.String(10)),
            sa.Column('annee_reference', sa.Integer),
            sa.Column('valeur_reference', sa.Float),
            sa.Column('cible', sa.Float),
            sa.Column('realise', sa.Float),
            sa.Column('realise_le', sa.Date),
            sa.Column('source', sa.String(400)),
            sa.Column('commentaire', sa.Text),
            sa.Column('ordre', sa.Integer),
            sa.Column('created_by', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('created_at', sa.DateTime),
            sa.Column('updated_at', sa.DateTime))


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
