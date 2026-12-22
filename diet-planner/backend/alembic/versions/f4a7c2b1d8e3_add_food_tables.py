"""Add food categories and foods tables

Revision ID: f4a7c2b1d8e3
Revises: b6e304439149
Create Date: 2026-12-21 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f4a7c2b1d8e3'
down_revision: Union[str, Sequence[str], None] = 'b6e304439149'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'food_categories',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_food_categories_id'), 'food_categories', ['id'], unique=False)
    op.create_index(op.f('ix_food_categories_name'), 'food_categories', ['name'], unique=True)

    op.create_table(
        'foods',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('name', sa.String(length=200), nullable=False),
        sa.Column('category_id', sa.UUID(), nullable=True),
        sa.Column('calories_per_100g', sa.Float(), nullable=False),
        sa.Column('protein_g_per_100g', sa.Float(), nullable=False),
        sa.Column('carbs_g_per_100g', sa.Float(), nullable=False),
        sa.Column('fat_g_per_100g', sa.Float(), nullable=False),
        sa.Column('fiber_g_per_100g', sa.Float(), nullable=False),
        sa.Column('sugar_g_per_100g', sa.Float(), nullable=False),
        sa.Column('sodium_mg_per_100g', sa.Float(), nullable=False),
        sa.Column('brand', sa.String(length=200), nullable=True),
        sa.Column('barcode', sa.String(length=50), nullable=True),
        sa.Column('serving_size_g', sa.Float(), nullable=True),
        sa.Column('is_verified', sa.Boolean(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['category_id'], ['food_categories.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_foods_id'), 'foods', ['id'], unique=False)
    op.create_index(op.f('ix_foods_name'), 'foods', ['name'], unique=False)
    op.create_index(op.f('ix_foods_barcode'), 'foods', ['barcode'], unique=True)

    op.create_table(
        'ingredients',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('food_id', sa.UUID(), nullable=False),
        sa.Column('quantity_g', sa.Float(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.ForeignKeyConstraint(['food_id'], ['foods.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_ingredients_id'), 'ingredients', ['id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f('ix_ingredients_id'), table_name='ingredients')
    op.drop_table('ingredients')
    op.drop_index(op.f('ix_foods_barcode'), table_name='foods')
    op.drop_index(op.f('ix_foods_name'), table_name='foods')
    op.drop_index(op.f('ix_foods_id'), table_name='foods')
    op.drop_table('foods')
    op.drop_index(op.f('ix_food_categories_name'), table_name='food_categories')
    op.drop_index(op.f('ix_food_categories_id'), table_name='food_categories')
    op.drop_table('food_categories')
