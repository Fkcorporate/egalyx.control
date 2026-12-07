"""Modules « excellence » (sur activation du super admin) : chiffrage des risques, objectifs stratégiques, rapports
réglementaires, portail tiers, relevés terrain. Tables nouvelles uniquement ; aucune table existante modifiée. Idempotente.

Revision ID: egalyx_0023_modules_excellence
Revises: egalyx_0022_configurations_fichier
Create Date: 2026-12-07 14:00:00
"""
import sqlalchemy as sa
from alembic import op

revision = 'egalyx_0023_modules_excellence'
down_revision = 'egalyx_0022_configurations_fichier'
branch_labels = None
depends_on = None


def _cid():
    return sa.Column('client_id', sa.Integer, sa.ForeignKey('clients.id'), nullable=False, index=True)


def _dates():
    return [sa.Column('created_at', sa.DateTime), sa.Column('updated_at', sa.DateTime)]


def upgrade():
    existantes = set(sa.inspect(op.get_bind()).get_table_names())

    if 'quantifications_risque' not in existantes:
        op.create_table(
            'quantifications_risque',
            sa.Column('id', sa.Integer, primary_key=True), _cid(),
            sa.Column('risque_id', sa.Integer, sa.ForeignKey('risques.id', ondelete='CASCADE'), nullable=False, index=True),
            sa.Column('frequence_an', sa.Float), sa.Column('montant_median', sa.Float), sa.Column('montant_extreme', sa.Float),
            sa.Column('commentaire', sa.Text), sa.Column('updated_by', sa.Integer, sa.ForeignKey('user.id')), *_dates(),
            sa.UniqueConstraint('client_id', 'risque_id', name='uq_quantification_client_risque'))

    if 'objectifs_strategiques' not in existantes:
        op.create_table(
            'objectifs_strategiques',
            sa.Column('id', sa.Integer, primary_key=True), _cid(),
            sa.Column('intitule', sa.String(300), nullable=False), sa.Column('description', sa.Text),
            sa.Column('axe', sa.String(150)), sa.Column('echeance', sa.Date), sa.Column('avancement', sa.Integer),
            sa.Column('indicateur', sa.String(300)), sa.Column('responsable_id', sa.Integer, sa.ForeignKey('user.id')),
            sa.Column('risques_ids', sa.JSON), sa.Column('statut', sa.String(20)),
            sa.Column('created_by', sa.Integer, sa.ForeignKey('user.id')), *_dates())

    if 'rapports_reglementaires' not in existantes:
        op.create_table(
            'rapports_reglementaires',
            sa.Column('id', sa.Integer, primary_key=True), _cid(),
            sa.Column('modele', sa.String(40), nullable=False), sa.Column('exercice', sa.Integer, nullable=False),
            sa.Column('sections', sa.JSON), sa.Column('statut', sa.String(20)),
            sa.Column('valide_par_id', sa.Integer, sa.ForeignKey('user.id')), sa.Column('valide_le', sa.DateTime),
            sa.Column('created_by', sa.Integer, sa.ForeignKey('user.id')), *_dates())

    if 'invitations_tiers' not in existantes:
        op.create_table(
            'invitations_tiers',
            sa.Column('id', sa.Integer, primary_key=True), _cid(),
            sa.Column('tiers_id', sa.Integer, sa.ForeignKey('tiers.id', ondelete='CASCADE'), nullable=False, index=True),
            sa.Column('jeton', sa.String(64), nullable=False, unique=True, index=True),
            sa.Column('modele', sa.String(30)), sa.Column('statut', sa.String(20)), sa.Column('reponses', sa.JSON),
            sa.Column('score', sa.Float), sa.Column('niveau', sa.String(20)), sa.Column('envoye_a', sa.String(200)),
            sa.Column('expire_le', sa.DateTime), sa.Column('soumis_le', sa.DateTime),
            sa.Column('revu_par_id', sa.Integer, sa.ForeignKey('user.id')), sa.Column('revu_le', sa.DateTime),
            sa.Column('created_by', sa.Integer, sa.ForeignKey('user.id')), *_dates())

    if 'pieces_invitation_tiers' not in existantes:
        op.create_table(
            'pieces_invitation_tiers',
            sa.Column('id', sa.Integer, primary_key=True), _cid(),
            sa.Column('invitation_id', sa.Integer, sa.ForeignKey('invitations_tiers.id', ondelete='CASCADE'),
                      nullable=False, index=True),
            sa.Column('question', sa.String(40)), sa.Column('nom_fichier', sa.String(255)),
            sa.Column('type_mime', sa.String(100)), sa.Column('taille', sa.Integer),
            sa.Column('donnees', sa.LargeBinary, nullable=False), sa.Column('created_at', sa.DateTime))

    if 'releves_terrain' not in existantes:
        op.create_table(
            'releves_terrain',
            sa.Column('id', sa.Integer, primary_key=True), _cid(),
            sa.Column('uuid_local', sa.String(64), nullable=False), sa.Column('type_releve', sa.String(30)),
            sa.Column('titre', sa.String(300)), sa.Column('lieu', sa.String(200)),
            sa.Column('audit_id', sa.Integer, sa.ForeignKey('audits.id')), sa.Column('donnees', sa.JSON),
            sa.Column('latitude', sa.Float), sa.Column('longitude', sa.Float),
            sa.Column('saisi_le', sa.DateTime), sa.Column('recu_le', sa.DateTime),
            sa.Column('auteur_id', sa.Integer, sa.ForeignKey('user.id')), sa.Column('statut', sa.String(20)),
            sa.Column('incident_id', sa.Integer, sa.ForeignKey('incidents.id')),
            sa.UniqueConstraint('client_id', 'uuid_local', name='uq_releve_client_uuid'))

    if 'photos_releve_terrain' not in existantes:
        op.create_table(
            'photos_releve_terrain',
            sa.Column('id', sa.Integer, primary_key=True), _cid(),
            sa.Column('releve_id', sa.Integer, sa.ForeignKey('releves_terrain.id', ondelete='CASCADE'),
                      nullable=False, index=True),
            sa.Column('type_mime', sa.String(50)), sa.Column('donnees', sa.LargeBinary, nullable=False),
            sa.Column('created_at', sa.DateTime))


def downgrade():
    raise RuntimeError('Retour arrière non pris en charge : restaurez la sauvegarde faite avant la mise à jour.')
