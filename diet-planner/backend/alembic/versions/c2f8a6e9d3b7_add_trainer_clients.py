"""Add trainer_clients table

Revision ID: c2f8a6e9d3b7
Revises: a9c3e5f7b1d4
Create Date: 2026-12-21 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c2f8a6e9d3b7'
down_revision: Union[str, Sequence[str], None] = 'a9c3e5f7b1d4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'trainer_clients',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('trainer_id', sa.UUID(), nullable=False),
        sa.Column('client_id', sa.UUID(), nullable=False),
        sa.Column('status', sa.Enum('PENDING', 'ACCEPTED', 'REJECTED', name='connectionstatus'), nullable=False),
        sa.Column('invited_by', sa.Enum('TRAINER', 'CLIENT', name='invitedby'), nullable=False),
        sa.Column('message', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('responded_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['trainer_id'], ['users.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['client_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_trainer_clients_id'), 'trainer_clients', ['id'], unique=False)
    op.create_index(op.f('ix_trainer_clients_trainer_id'), 'trainer_clients', ['trainer_id'], unique=False)
    op.create_index(op.f('ix_trainer_clients_client_id'), 'trainer_clients', ['client_id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f('ix_trainer_clients_client_id'), table_name='trainer_clients')
    op.drop_index(op.f('ix_trainer_clients_trainer_id'), table_name='trainer_clients')
    op.drop_index(op.f('ix_trainer_clients_id'), table_name='trainer_clients')
    op.drop_table('trainer_clients')
