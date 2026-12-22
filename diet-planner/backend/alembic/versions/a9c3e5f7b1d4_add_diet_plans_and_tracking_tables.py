"""Add diet plans and tracking tables

Revision ID: a9c3e5f7b1d4
Revises: f4a7c2b1d8e3
Create Date: 2026-12-21 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a9c3e5f7b1d4'
down_revision: Union[str, Sequence[str], None] = 'f4a7c2b1d8e3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'diet_plans',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('user_id', sa.UUID(), nullable=False),
        sa.Column('name', sa.String(length=200), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False),
        sa.Column('start_date', sa.Date(), nullable=True),
        sa.Column('end_date', sa.Date(), nullable=True),
        sa.Column('target_calories', sa.Integer(), nullable=False),
        sa.Column('target_protein_g', sa.Integer(), nullable=False),
        sa.Column('target_carbs_g', sa.Integer(), nullable=False),
        sa.Column('target_fat_g', sa.Integer(), nullable=False),
        sa.Column('target_fiber_g', sa.Integer(), nullable=True),
        sa.Column('target_sodium_mg', sa.Integer(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_diet_plans_id'), 'diet_plans', ['id'], unique=False)
    op.create_index(op.f('ix_diet_plans_user_id'), 'diet_plans', ['user_id'], unique=False)

    op.create_table(
        'diet_plan_foods',
        sa.Column('diet_plan_id', sa.UUID(), nullable=False),
        sa.Column('food_id', sa.UUID(), nullable=False),
        sa.Column('meal_type', sa.String(length=50), nullable=False),
        sa.Column('quantity_g', sa.Float(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.ForeignKeyConstraint(['diet_plan_id'], ['diet_plans.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['food_id'], ['foods.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('diet_plan_id', 'food_id')
    )

    op.create_table(
        'meal_entries',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('user_id', sa.UUID(), nullable=False),
        sa.Column('food_id', sa.UUID(), nullable=True),
        sa.Column('food_name', sa.String(length=200), nullable=False),
        sa.Column('meal_type', sa.String(length=50), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('time', sa.DateTime(), nullable=False),
        sa.Column('quantity_g', sa.Float(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('calories', sa.Float(), nullable=False),
        sa.Column('protein_g', sa.Float(), nullable=False),
        sa.Column('carbs_g', sa.Float(), nullable=False),
        sa.Column('fat_g', sa.Float(), nullable=False),
        sa.Column('fiber_g', sa.Float(), nullable=False),
        sa.Column('sugar_g', sa.Float(), nullable=False),
        sa.Column('sodium_mg', sa.Float(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['food_id'], ['foods.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_meal_entries_id'), 'meal_entries', ['id'], unique=False)
    op.create_index(op.f('ix_meal_entries_user_id'), 'meal_entries', ['user_id'], unique=False)
    op.create_index(op.f('ix_meal_entries_date'), 'meal_entries', ['date'], unique=False)

    op.create_table(
        'weight_entries',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('user_id', sa.UUID(), nullable=False),
        sa.Column('weight_kg', sa.Float(), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_weight_entries_id'), 'weight_entries', ['id'], unique=False)
    op.create_index(op.f('ix_weight_entries_user_id'), 'weight_entries', ['user_id'], unique=False)
    op.create_index(op.f('ix_weight_entries_date'), 'weight_entries', ['date'], unique=False)

    op.create_table(
        'water_entries',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('user_id', sa.UUID(), nullable=False),
        sa.Column('amount_ml', sa.Float(), nullable=False),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('time', sa.DateTime(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_water_entries_id'), 'water_entries', ['id'], unique=False)
    op.create_index(op.f('ix_water_entries_user_id'), 'water_entries', ['user_id'], unique=False)
    op.create_index(op.f('ix_water_entries_date'), 'water_entries', ['date'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f('ix_water_entries_date'), table_name='water_entries')
    op.drop_index(op.f('ix_water_entries_user_id'), table_name='water_entries')
    op.drop_index(op.f('ix_water_entries_id'), table_name='water_entries')
    op.drop_table('water_entries')

    op.drop_index(op.f('ix_weight_entries_date'), table_name='weight_entries')
    op.drop_index(op.f('ix_weight_entries_user_id'), table_name='weight_entries')
    op.drop_index(op.f('ix_weight_entries_id'), table_name='weight_entries')
    op.drop_table('weight_entries')

    op.drop_index(op.f('ix_meal_entries_date'), table_name='meal_entries')
    op.drop_index(op.f('ix_meal_entries_user_id'), table_name='meal_entries')
    op.drop_index(op.f('ix_meal_entries_id'), table_name='meal_entries')
    op.drop_table('meal_entries')

    op.drop_table('diet_plan_foods')
    op.drop_index(op.f('ix_diet_plans_user_id'), table_name='diet_plans')
    op.drop_index(op.f('ix_diet_plans_id'), table_name='diet_plans')
    op.drop_table('diet_plans')
