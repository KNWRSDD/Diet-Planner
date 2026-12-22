"""Recipe service for the Web Backend."""

from typing import List, Optional
from uuid import UUID
from ..database import SessionLocal
from ..models.recipe import Recipe, RecipeIngredient


class RecipeService:
    """Handles recipe management operations."""

    @staticmethod
    def create_recipe(user_id: str, recipe_data: dict) -> Recipe:
        db = SessionLocal()
        try:
            recipe = Recipe(
                user_id=user_id,
                name=recipe_data.get("name"),
                description=recipe_data.get("description"),
                prep_time_minutes=recipe_data.get("prep_time_minutes", 0),
                cook_time_minutes=recipe_data.get("cook_time_minutes", 0),
                total_time_minutes=recipe_data.get("total_time_minutes", 0),
                servings=recipe_data.get("servings", 1),
                cuisine_type=recipe_data.get("cuisine_type"),
                meal_type=recipe_data.get("meal_type"),
                difficulty=recipe_data.get("difficulty", "medium"),
                is_vegetarian=recipe_data.get("is_vegetarian", True),
                is_vegan=recipe_data.get("is_vegan", False),
                is_gluten_free=recipe_data.get("is_gluten_free", False),
                is_dairy_free=recipe_data.get("is_dairy_free", False),
                instructions=recipe_data.get("instructions"),
                image_url=recipe_data.get("image_url"),
            )
            db.add(recipe)
            db.flush()

            # Create ingredients
            for ing in recipe_data.get("ingredients", []):
                ingredient = RecipeIngredient(
                    recipe_id=recipe.id,
                    food_id=ing.get("food_id"),
                    food_name=ing.get("food_name", ""),
                    quantity=ing.get("quantity", 0),
                    unit=ing.get("unit", ""),
                    calories=ing.get("calories", 0),
                    protein=ing.get("protein", 0),
                    carbs=ing.get("carbs", 0),
                    fat=ing.get("fat", 0),
                    fiber=ing.get("fiber", 0),
                    notes=ing.get("notes"),
                    order=ing.get("order", 1),
                )
                db.add(ingredient)

            db.commit()
            db.refresh(recipe)
            return recipe
        finally:
            db.close()

    @staticmethod
    def get_recipe(recipe_id: UUID) -> Optional[Recipe]:
        db = SessionLocal()
        try:
            return db.query(Recipe).filter(Recipe.id == recipe_id).first()
        finally:
            db.close()

    @staticmethod
    def get_recipes(user_id: str = None, page: int = 1, per_page: int = 20,
                   search: Optional[str] = None, cuisine: Optional[str] = None):
        db = SessionLocal()
        try:
            query = db.query(Recipe)
            if user_id:
                query = query.filter(Recipe.user_id == user_id)
            if search:
                query = query.filter(Recipe.name.ilike(f"%{search}%"))
            if cuisine:
                query = query.filter(Recipe.cuisine_type == cuisine)

            total = query.count()
            offset = (page - 1) * per_page
            recipes = query.offset(offset).limit(per_page).all()
            return recipes, total
        finally:
            db.close()

    @staticmethod
    def delete_recipe(recipe_id: UUID) -> bool:
        db = SessionLocal()
        try:
            recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
            if not recipe:
                return False
            db.delete(recipe)
            db.commit()
            return True
        finally:
            db.close()