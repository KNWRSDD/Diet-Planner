"""add recipes and grocery lists

Revision ID: e5b9d1c7f2a8
Revises: c2f8a6e9d3b7
Create Date: 2026-12-21

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'e5b9d1c7f2a8'
down_revision = 'c2f8a6e9d3b7'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'recipes',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('owner_id', postgresql.UUID(as_uuid=True),
                  sa.ForeignKey('users.id', ondelete='CASCADE'), nullable=False),
        sa.Column('name', sa.String(200), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('instructions', sa.Text(), nullable=True),
        sa.Column('prep_time_min', sa.Integer(), nullable=True),
        sa.Column('cook_time_min', sa.Integer(), nullable=True),
        sa.Column('servings', sa.Integer(), nullable=False),
        sa.Column('difficulty', sa.Enum('EASY', 'MEDIUM', 'HARD', name='difficulty'),
                  nullable=False),
        sa.Column('image_url', sa.String(500), nullable=True),
        sa.Column('is_public', sa.Boolean(), nullable=False),
        sa.Column('calories_per_serving', sa.Float(), nullable=False),
        sa.Column('protein_g_per_serving', sa.Float(), nullable=False),
        sa.Column('carbs_g_per_serving', sa.Float(), nullable=False),
        sa.Column('fat_g_per_serving', sa.Float(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_recipes_id', 'recipes', ['id'])
    op.create_index('ix_recipes_owner_id', 'recipes', ['owner_id'])
    op.create_index('ix_recipes_name', 'recipes', ['name'])

    op.create_table(
        'recipe_items',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('recipe_id', postgresql.UUID(as_uuid=True),
                  sa.ForeignKey('recipes.id', ondelete='CASCADE'), nullable=False),
        sa.Column('food_id', postgresql.UUID(as_uuid=True),
                  sa.ForeignKey('foods.id', ondelete='CASCADE'), nullable=False),
        sa.Column('quantity_g', sa.Float(), nullable=False),
        sa.Column('position', sa.Integer(), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
    )
    op.create_index('ix_recipe_items_id', 'recipe_items', ['id'])
    op.create_index('ix_recipe_items_recipe_id', 'recipe_items', ['recipe_id'])

    op.create_table(
        'grocery_lists',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('owner_id', postgresql.UUID(as_uuid=True),
                  sa.ForeignKey('users.id', ondelete='CASCADE'), nullable=False),
        sa.Column('name', sa.String(200), nullable=False),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('source_recipe_id', postgresql.UUID(as_uuid=True),
                  sa.ForeignKey('recipes.id', ondelete='SET NULL'), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )
    op.create_index('ix_grocery_lists_id', 'grocery_lists', ['id'])
    op.create_index('ix_grocery_lists_owner_id', 'grocery_lists', ['owner_id'])

    op.create_table(
        'grocery_items',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('grocery_list_id', postgresql.UUID(as_uuid=True),
                  sa.ForeignKey('grocery_lists.id', ondelete='CASCADE'), nullable=False),
        sa.Column('food_id', postgresql.UUID(as_uuid=True),
                  sa.ForeignKey('foods.id', ondelete='CASCADE'), nullable=False),
        sa.Column('quantity_g', sa.Float(), nullable=False),
        sa.Column('checked', sa.Boolean(), nullable=False),
    )
    op.create_index('ix_grocery_items_id', 'grocery_items', ['id'])
    op.create_index('ix_grocery_items_grocery_list_id', 'grocery_items', ['grocery_list_id'])


def downgrade():
    op.drop_table('grocery_items')
    op.drop_table('grocery_lists')
    op.drop_table('recipe_items')
    op.drop_table('recipes')
    op.execute("DROP TYPE IF EXISTS difficulty")
