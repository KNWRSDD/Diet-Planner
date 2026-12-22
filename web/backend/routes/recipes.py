"""Recipe routes for the Web Backend."""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List, Optional
from uuid import UUID

from ..database import get_db
from ..services.recipe import RecipeService

router = APIRouter()


@router.post("/", response_model=dict)
def create_recipe(recipe_data: Dict[str, Any]):
    """Create a recipe."""
    recipe = RecipeService.create_recipe(
        user_id=recipe_data.get("user_id", "placeholder"),
        recipe_data=recipe_data,
    )
    return {
        "success": True,
        "message": "Recipe created",
        "data": {
            "id": str(recipe.id),
            "name": recipe.name,
        }
    }


@router.get("/", response_model=dict)
def get_recipes(user_id: str = None,
               page: int = 1,
               per_page: int = 20,
               search: Optional[str] = None,
               cuisine: Optional[str] = None):
    """Get recipes."""
    recipes, total = RecipeService.get_recipes(user_id=user_id, page=page, per_page=per_page,
                                               search=search, cuisine=cuisine)
    return {
        "success": True,
        "data": {
            "items": [
                {
                    "id": str(r.id),
                    "name": r.name,
                    "description": r.description,
                    "servings": r.servings,
                    "cuisine_type": r.cuisine_type,
                } for r in recipes
            ],
            "total": total,
            "page": page,
            "per_page": per_page,
            "has_next": page * per_page < total,
            "has_prev": page > 1,
        }
    }


@router.get("/{recipe_id}", response_model=dict)
def get_recipe(recipe_id: UUID):
    """Get specific recipe."""
    recipe = RecipeService.get_recipe(recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return {
        "success": True,
        "data": {
            "id": str(recipe.id),
            "name": recipe.name,
            "description": recipe.description,
            "ingredients": [],
        }
    }


@router.delete("/{recipe_id}", response_model=dict)
def delete_recipe(recipe_id: UUID):
    """Delete recipe."""
    success = RecipeService.delete_recipe(recipe_id)
    if not success:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return {
        "success": True,
        "message": "Recipe deleted successfully",
    }