"""Initial database schema for Diet Planner Mobile.

This migration defines the core data models for:
- Users (authentication and profile)
- User profiles
- Trainer profiles
- Client profiles
- Foods
- Indian foods
- Nutrition goals
- Daily nutrition plans
- Diet plans
- Meal items
- Meal logs
- Meal entries
- Water logs
- Weight logs
- Recipes
- Recipe ingredients
- Grocery items
- Notifications
- Audit logs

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
        sa.Column('email', sa.String(255), nullable=False, unique=True, index=True),
        sa.Column('username', sa.String(100), nullable=False, unique=True, index=True),
        sa.Column('hashed_password', sa.String(255), nullable=False),
        sa.Column('first_name', sa.String(100), nullable=True),
        sa.Column('last_name', sa.String(100), nullable=True),
        sa.Column('role', sa.String(20), nullable=False, server_default='user'),
        sa.Column('is_active', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('is_verified', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
        sa.CheckConstraint("role IN ('user', 'trainer', 'admin')", name='chk_user_role'),
        sa.CheckConstraint("is_active IN (TRUE, FALSE)", name='chk_user_is_active'),
    )

    # Create user_profiles table
    op.create_table(
        'user_profiles',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False),
        sa.Column('gender', sa.String(20), nullable=True),
        sa.Column('height', sa.Integer, nullable=True),
        sa.Column('weight', sa.Integer, nullable=True),
        sa.Column('birth_date', sa.DateTime(timezone=True), nullable=True),
        sa.Column('phone', sa.String(20), nullable=True),
        sa.Column('address', sa.Text, nullable=True),
        sa.Column('dietary_preferences', sa.String(200), nullable=True),
    )

    # Create trainer_profiles table
    op.create_table(
        'trainer_profiles',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False),
        sa.Column('experience_years', sa.Integer, nullable=False, server_default='0'),
        sa.Column('hourly_rate', sa.Integer, nullable=True),
        sa.Column('bio', sa.Text, nullable=True),
        sa.Column('certifications', sa.String(500), nullable=True),
    )

    # Create client_profiles table
    op.create_table(
        'client_profiles',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False),
        sa.Column('plan', sa.String(200), nullable=True),
        sa.Column('goals', sa.String(500), nullable=True),
        sa.Column('medical_conditions', sa.String(500), nullable=True),
    )

    # Create trainer_clients association table
    op.create_table(
        'trainer_clients',
        sa.Column('trainer_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True),
        sa.Column('client_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True),
        sa.Column('assigned_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('plan', sa.String(200), nullable=True),
    )

    # Create foods table
    op.create_table(
        'food_items',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('name', sa.String(200), nullable=False),
        sa.Column('serving_size', sa.Integer, nullable=False, server_default='100'),
        sa.Column('calories', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('protein', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('carbs', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('fat', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('fiber', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('sugar', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('sodium', sa.Integer, nullable=False, server_default='0'),
        sa.Column('calcium', sa.Integer, nullable=False, server_default='0'),
        sa.Column('iron', sa.Integer, nullable=False, server_default='0'),
        sa.Column('vitamin_c', sa.Integer, nullable=False, server_default='0'),
        sa.Column('cuisine_type', sa.String(50), nullable=True),
        sa.Column('is_indian_food', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('is_vegetarian', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('is_vegan', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('searchable_tags', sa.String(500), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.text('NOW()')),
    )

    # Create indian_foods table
    op.create_table(
        'indian_foods',
        sa.Column('id', postgresql.UUID(as_uuid=True), ForeignKey("food_items.id"), primary_key=True),
        sa.Column('region', sa.String(50), nullable=False),
        sa.Column('dish_type', sa.String(50), nullable=True),
        sa.Column('cooking_method', sa.String(100), nullable=True),
        sa.Column('spice_level', sa.String(20), nullable=False, server_default='medium'),
        sa.Column('is_main_dish', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('is_dessert', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('is_snack', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('ingredients_json', sa.Text, nullable=True),
    )

    # Create nutrition_goals table
    op.create_table(
        'nutrition_goals',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('age', sa.Integer, nullable=False),
        sa.Column('gender', sa.String(20), nullable=False),
        sa.Column('height', sa.Float, nullable=False),
        sa.Column('weight', sa.Float, nullable=False),
        sa.Column('activity_level', sa.String(20), nullable=False),
        sa.Column('goal_type', sa.String(50), nullable=False),
        sa.Column('desired_weight', sa.Float, nullable=True),
        sa.Column('duration_weeks', sa.Integer, nullable=True),
        sa.Column('bmr', sa.Float, nullable=True),
        sa.Column('tdee', sa.Float, nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.text('NOW()')),
    )

    # Create daily_nutrition_plans table
    op.create_table(
        'daily_nutrition_plans',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('nutrition_goal_id', postgresql.UUID(as_uuid=True), ForeignKey("nutrition_goals.id"), nullable=False),
        sa.Column('calories', sa.Float, nullable=False),
        sa.Column('protein', sa.Float, nullable=False),
        sa.Column('carbs', sa.Float, nullable=False),
        sa.Column('fat', sa.Float, nullable=False),
        sa.Column('fiber', sa.Float, nullable=False),
        sa.Column('protein_ratio', sa.Float, nullable=True),
        sa.Column('carb_ratio', sa.Float, nullable=True),
        sa.Column('fat_ratio', sa.Float, nullable=True),
        sa.Column('calculated_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
    )

    # Create diet_plans table
    op.create_table(
        'diet_plans',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('plan_name', sa.String(200), nullable=False),
        sa.Column('generated_date', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('start_date', sa.DateTime(timezone=True), nullable=True),
        sa.Column('end_date', sa.DateTime(timezone=True), nullable=True),
        sa.Column('total_calories', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('is_active', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('is_public', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('ai_generated', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('nutrition_summary_json', sa.Text, nullable=True),
        sa.Column('meals_json', sa.Text, nullable=True),
        sa.Column('shopping_list_json', sa.Text, nullable=True),
        sa.Column('grocery_list_json', sa.Text, nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.text('NOW()')),
    )

    # Create meal_items table
    op.create_table(
        'meal_items',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('diet_plan_id', postgresql.UUID(as_uuid=True), ForeignKey("diet_plans.id"), nullable=False),
        sa.Column('meal_type', sa.String(50), nullable=False),
        sa.Column('meal_sequence', sa.Integer, nullable=False, server_default='1'),
        sa.Column('title', sa.String(200), nullable=True),
        sa.Column('description', sa.Text, nullable=True),
        sa.Column('foods_json', sa.Text, nullable=True),
        sa.Column('total_calories', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('total_protein', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('total_carbs', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('total_fat', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('total_fiber', sa.Float, nullable=False, server_default='0.0'),
    )

    # Create meal_logs table
    op.create_table(
        'meal_logs',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('date', sa.DateTime(timezone=True), nullable=False),
        sa.Column('meal_type', sa.String(50), nullable=False),
        sa.Column('total_calories', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('total_protein', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('total_carbs', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('total_fat', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('total_fiber', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('notes', sa.Text, nullable=True),
        sa.Column('is_compliant', sa.String(10), nullable=False, server_default='yes'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.text('NOW()')),
    )

    # Create meal_entries table
    op.create_table(
        'meal_entries',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('meal_log_id', postgresql.UUID(as_uuid=True), ForeignKey("meal_logs.id"), nullable=False),
        sa.Column('food_id', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('food_name', sa.String(200), nullable=False),
        sa.Column('quantity', sa.Float, nullable=False),
        sa.Column('unit', sa.String(50), nullable=True),
        sa.Column('serving_size', sa.Integer, nullable=False, server_default='100'),
        sa.Column('calories', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('protein', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('carbs', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('fat', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('fiber', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('sugar', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('sodium', sa.Integer, nullable=False, server_default='0'),
    )

    # Create water_logs table
    op.create_table(
        'water_logs',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('date', sa.DateTime(timezone=True), nullable=False),
        sa.Column('total_ml', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('goal_ml', sa.Integer, nullable=False, server_default='3000'),
        sa.Column('entries_json', sa.Text, nullable=True),
    )

    # Create weight_logs table
    op.create_table(
        'weight_logs',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('date', sa.DateTime(timezone=True), nullable=False),
        sa.Column('weight', sa.Float, nullable=False),
        sa.Column('notes', sa.Text, nullable=True),
        sa.Column('is_milestone', sa.String(10), nullable=False, server_default='no'),
        sa.Column('milestone_type', sa.String(50), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.text('NOW()')),
    )

    # Create recipes table
    op.create_table(
        'recipes',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('name', sa.String(200), nullable=False),
        sa.Column('description', sa.Text, nullable=True),
        sa.Column('prep_time_minutes', sa.Integer, nullable=False, server_default='0'),
        sa.Column('cook_time_minutes', sa.Integer, nullable=False, server_default='0'),
        sa.Column('total_time_minutes', sa.Integer, nullable=False, server_default='0'),
        sa.Column('servings', sa.Integer, nullable=False, server_default='1'),
        sa.Column('cuisine_type', sa.String(50), nullable=True),
        sa.Column('meal_type', sa.String(50), nullable=True),
        sa.Column('difficulty', sa.String(20), nullable=False, server_default='medium'),
        sa.Column('is_vegetarian', sa.Boolean, nullable=False, server_default='true'),
        sa.Column('is_vegan', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('is_gluten_free', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('is_dairy_free', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('instructions', sa.Text, nullable=True),
        sa.Column('image_url', sa.String(500), nullable=True),
        sa.Column('nutrition_json', sa.Text, nullable=True),
        sa.Column('searchable_tags', sa.String(500), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.text('NOW()')),
    )

    # Create recipe_ingredients table
    op.create_table(
        'recipe_ingredients',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('recipe_id', postgresql.UUID(as_uuid=True), ForeignKey("recipes.id"), nullable=False),
        sa.Column('food_id', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('food_name', sa.String(200), nullable=False),
        sa.Column('quantity', sa.Float, nullable=False),
        sa.Column('unit', sa.String(50), nullable=True),
        sa.Column('calories', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('protein', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('carbs', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('fat', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('fiber', sa.Float, nullable=False, server_default='0.0'),
        sa.Column('notes', sa.Text, nullable=True),
        sa.Column('order', sa.Integer, nullable=False, server_default='1'),
    )

    # Create grocery_items table
    op.create_table(
        'grocery_items',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('diet_plan_id', postgresql.UUID(as_uuid=True), ForeignKey("diet_plans.id"), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('name', sa.String(200), nullable=False),
        sa.Column('quantity', sa.Float, nullable=False),
        sa.Column('unit', sa.String(50), nullable=True),
        sa.Column('estimated_price', sa.Float, nullable=True),
        sa.Column('currency', sa.String(10), nullable=False, server_default='INR'),
        sa.Column('store', sa.String(100), nullable=True),
        sa.Column('aisle', sa.String(50), nullable=True),
        sa.Column('purchased', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('purchased_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('category', sa.String(50), nullable=True),
        sa.Column('notes', sa.Text, nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.text('NOW()')),
    )

    # Create notifications table
    op.create_table(
        'notifications',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
        sa.Column('title', sa.String(200), nullable=False),
        sa.Column('message', sa.Text, nullable=False),
        sa.Column('notification_type', sa.String(50), nullable=False, server_default='general'),
        sa.Column('read', sa.Boolean, nullable=False, server_default='false'),
        sa.Column('read_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('action_url', sa.String(500), nullable=True),
        sa.Column('action_type', sa.String(50), nullable=True),
        sa.Column('scheduled_for', sa.DateTime(timezone=True), nullable=True),
        sa.Column('sent_at', sa.DateTime(timezone=True), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('NOW()')),
    )

    # Create audit_logs table
    op.create_table(
        'audit_logs',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), ForeignKey("users.id"), nullable=True),
        sa.Column('action', sa.String(100), nullable=False),
        sa.Column('resource_type', sa.String(50), nullable=False),
        sa.Column('resource_id', sa.String(50), nullable=True),
        sa.Column('old_values', sa.Text, nullable=True),
        sa.Column('new_values', sa.Text, nullable=True),
        sa.Column('ip_address', sa.String(45), nullable=True),
        sa.Column('user_agent', sa.String(500), nullable=True),
        sa.Column('timestamp', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('NOW()')),
    )

    # Create indexes
    op.create_index('ix_users_email', 'users', ['email'])
    op.create_index('ix_users_role', 'users', ['role'])
    op.create_index('ix_users_active', 'users', ['is_active'])

    op.create_index('ix_nutrition_goals_user_id', 'nutrition_goals', ['user_id'])
    op.create_index('ix_diet_plans_user_id', 'diet_plans', ['user_id'])
    op.create_index('ix_meal_items_diet_plan_id', 'meal_items', ['diet_plan_id'])
    op.create_index('ix_meal_logs_user_id', 'meal_logs', ['user_id'])
    op.create_index('ix_meal_logs_user_date', 'meal_logs', ['user_id', 'date'])
    op.create_index('ix_meal_entries_meal_log_id', 'meal_entries', ['meal_log_id'])
    op.create_index('ix_water_logs_user_id', 'water_logs', ['user_id'])
    op.create_index('ix_water_logs_date', 'water_logs', ['date'])
    op.create_index('ix_weight_logs_user_id', 'weight_logs', ['user_id'])
    op.create_index('ix_weight_logs_date', 'weight_logs', ['date'])
    op.create_index('ix_recipes_user_id', 'recipes', ['user_id'])
    op.create_index('ix_recipe_ingredients_recipe_id', 'recipe_ingredients', ['recipe_id'])
    op.create_index('ix_grocery_items_diet_plan_id', 'grocery_items', ['diet_plan_id'])
    op.create_index('ix_grocery_items_user_id', 'grocery_items', ['user_id'])
    op.create_index('ix_notifications_user_id', 'notifications', ['user_id'])
    op.create_index('ix_audit_logs_user', 'audit_logs', ['user_id'])
    op.create_index('ix_audit_logs_action', 'audit_logs', ['action'])
    op.create_index('ix_audit_logs_timestamp', 'audit_logs', ['timestamp'])


def downgrade() -> None:
    """Revert migration changes."""
    op.drop_table('audit_logs')
    op.drop_table('notifications')
    op.drop_table('grocery_items')
    op.drop_table('recipe_ingredients')
    op.drop_table('recipes')
    op.drop_table('weight_logs')
    op.drop_table('water_logs')
    op.drop_table('meal_entries')
    op.drop_table('meal_logs')
    op.drop_table('meal_items')
    op.drop_table('diet_plans')
    op.drop_table('daily_nutrition_plans')
    op.drop_table('nutrition_goals')
    op.drop_table('indian_foods')
    op.drop_table('food_items')
    op.drop_table('trainer_clients')
    op.drop_table('client_profiles')
    op.drop_table('trainer_profiles')
    op.drop_table('user_profiles')
    op.drop_table('users')