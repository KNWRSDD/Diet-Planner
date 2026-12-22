"""Recipe routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from uuid import UUID

from ...services.recipe import RecipeService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


class RecipeIngredientCreate(BaseModel):
    food_id: Optional[str] = None
    food_name: str
    quantity: float
    unit: str
    calories: float
    protein: float
    carbs: float
    fat: float
    fiber: float
    notes: Optional[str] = None
    order: int = 1


class RecipeCreate(BaseModel):
    name: str
    description: Optional[str] = None
    prep_time_minutes: int = 0
    cook_time_minutes: int = 0
    total_time_minutes: int = 0
    servings: int = 1
    cuisine_type: Optional[str] = None
    meal_type: Optional[str] = None
    difficulty: str = "medium"
    is_vegetarian: bool = True
    is_vegan: bool = False
    is_gluten_free: bool = False
    is_dairy_free: bool = False
    instructions: str
    image_url: Optional[str] = None
    ingredients: List[RecipeIngredientCreate] = []


@router.post("")
def create_recipe(recipe_data: RecipeCreate, current: User = Depends(get_current_user)):
    recipe = RecipeService.create_recipe(
        user_id=str(current.id),
        recipe_data=recipe_data.model_dump(),
    )
    return {
        "id": str(recipe.id),
        "name": recipe.name,
        "description": recipe.description,
        "servings": recipe.servings,
        "cuisine_type": recipe.cuisine_type,
        "meal_type": recipe.meal_type,
    }


@router.get("")
def list_recipes(
    user_id: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    search: Optional[str] = Query(None),
    cuisine: Optional[str] = Query(None),
    current: User = Depends(get_current_user),
):
    recipes, total = RecipeService.get_recipes(
        user_id=user_id or str(current.id),
        page=page,
        per_page=per_page,
        search=search,
        cuisine=cuisine,
    )
    return {
        "items": [
            {
                "id": str(r.id),
                "name": r.name,
                "description": r.description,
                "cuisine_type": r.cuisine_type,
                "meal_type": r.meal_type,
                "servings": r.servings,
                "difficulty": r.difficulty,
            }
            for r in recipes
        ],
        "total": total,
        "page": page,
        "per_page": per_page,
    }


@router.get("/{recipe_id}")
def get_recipe(recipe_id: UUID, current: User = Depends(get_current_user)):
    recipe = RecipeService.get_recipe(recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return {
        "id": str(recipe.id),
        "name": recipe.name,
        "description": recipe.description,
        "servings": recipe.servings,
        "cuisine_type": recipe.cuisine_type,
        "meal_type": recipe.meal_type,
        "difficulty": recipe.difficulty,
        "instructions": recipe.instructions,
        "ingredients": [
            {
                "food_name": ing.food_name,
                "quantity": ing.quantity,
                "unit": ing.unit,
                "calories": ing.calories,
                "protein": ing.protein,
                "carbs": ing.carbs,
                "fat": ing.fat,
                "fiber": ing.fiber,
            }
            for ing in recipe.ingredients
        ],
    }


@router.delete("/{recipe_id}")
def delete_recipe(recipe_id: UUID, current: User = Depends(get_current_user)):
    success = RecipeService.delete_recipe(recipe_id)
    if not success:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return {"message": "Recipe deleted"}