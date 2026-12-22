"""Initial database schema for Diet Planner.

This migration defines the core data models for:
- Users (authentication and profile)
- Trainers (trainer profiles)
- Clients (client profiles)

Both web and mobile backends share identical schemas.
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# Revision identifiers, used by Alembic.
revision = '20240101000000'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Apply migration to upgrade database."""

    # Create users table
    op.create_table(
        'users',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('password_hash', sa.String(255), nullable=False),
        sa.Column('first_name', sa.String(100), nullable=False),
        sa.Column('last_name', sa.String(100), nullable=False),
        sa.Column('phone', sa.String(20), nullable=True),
        sa.Column('date_of_birth', sa.String(10), nullable=True),
        sa.Column('gender', sa.String(20), nullable=True),
        sa.Column('height_cm', sa.Float, nullable=True),
        sa.Column('weight_kg', sa.Float, nullable=True),
        sa.Column('role', sa.String(20), nullable=False, server_default='user'),
        sa.Column('is_verified', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('is_active', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("role IN ('user', 'trainer', 'admin')", name='chk_user_role'),
        sa.CheckConstraint("is_active IN (TRUE, FALSE)", name='chk_user_is_active'),
    )

    # Create indexes for users table
    op.create_index('ix_users_email', 'users', ['email'])
    op.create_index('ix_users_role', 'users', ['role'])
    op.create_index('ix_users_active', 'users', ['is_active'])

    # Create trainers table
    op.create_table(
        'trainers',
        sa.Column('user_id', sa.String(36), primary_key=True),
        sa.Column('specialization', sa.String(255), nullable=False),
        sa.Column('experience_years', sa.Integer, nullable=False, server_default='0'),
        sa.Column('certifications', sa.Text, nullable=True),
        sa.Column('bio', sa.Text, nullable=True),
        sa.Column('hourly_rate', sa.Float, nullable=True),
        sa.Column('is_active', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.CheckConstraint('experience_years >= 0', name='chk_trainer_experience'),
        sa.CheckConstraint("is_active IN (TRUE, FALSE)", name='chk_trainer_is_active'),
    )

    op.create_index('ix_trainers_user_id', 'trainers', ['user_id'])

    # Create refresh_tokens table
    op.create_table(
        'refresh_tokens',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('token_hash', sa.String(255), nullable=False),
        sa.Column('expires_at', sa.DateTime(timezone=True), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('ip_address', sa.String(45), nullable=True),
        sa.Column('user_agent', sa.Text, nullable=True),
        sa.Column('is_revoked', sa.Boolean, nullable=False, server_default='false'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
    )

    op.create_index('ix_refresh_tokens_user_id', 'refresh_tokens', ['user_id'])
    op.create_index('ix_refresh_tokens_token', 'refresh_tokens', ['token_hash'])

    # Create clients table
    op.create_table(
        'clients',
        sa.Column('user_id', sa.String(36), primary_key=True),
        sa.Column('assigned_trainer_id', sa.String(36), nullable=True),
        sa.Column('goals', sa.Text, nullable=False),
        sa.Column('medical_conditions', sa.Text, nullable=True),
        sa.Column('current_weight', sa.Float, nullable=True),
        sa.Column('target_weight', sa.Float, nullable=True),
        sa.Column('is_active', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.CheckConstraint("is_active IN (TRUE, FALSE)", name='chk_client_is_active'),
    )

    op.create_index('ix_clients_trainer_id', 'clients', ['assigned_trainer_id'])
    op.create_index('ix_clients_user_id', 'clients', ['user_id'])

    # Create audit_logs table
    op.create_table(
        'audit_logs',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('action', sa.String(100), nullable=False),
        sa.Column('resource_type', sa.String(50), nullable=False),
        sa.Column('resource_id', sa.String(50), nullable=True),
        sa.Column('ip_address', sa.String(45), nullable=True),
        sa.Column('user_agent', sa.Text, nullable=True),
        sa.Column('details', sa.Text, nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Index('ix_audit_logs_user', 'user_id'),
        sa.Index('ix_audit_logs_action', 'action'),
        sa.Index('ix_audit_logs_created', 'created_at'),
    )


def downgrade() -> None:
    """Revert migration changes."""
    op.drop_table('audit_logs')
    op.drop_table('clients')
    op.drop_table('refresh_tokens')
    op.drop_table('trainers')
    op.drop_table('users')

    op.drop_index('ix_users_email', table_name='users')
    op.drop_index('ix_users_role', table_name='users')
    op.drop_index('ix_users_active', table_name='users')