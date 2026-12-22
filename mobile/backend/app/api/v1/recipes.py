"""Recipe management API endpoints for Mobile backend."""

from typing import Optional, List
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import desc

from .auth import get_current_user, get_current_active_user
from ...db.session import get_db
from ...models.user import User
from schemas import RecipeCreate, RecipeResponse, RecipeUpdate, RecipeIngredientCreate, APIResponse


router = APIRouter()


# Sample recipes data
SAMPLE_RECIPES = [
    {
        "id": "1",
        "name": "Chicken Curry",
        "description": "Traditional Indian chicken curry with spices",
        "cuisine_type": "north_indian",
        "prep_time_minutes": 30,
        "cook_time_minutes": 45,
        "servings": 4,
        "ingredients": [
            {"name": "Chicken", "quantity": "1 kg", "unit": "g", "is_optional": False},
            {"name": "Onions", "quantity": "2", "unit": "pcs", "is_optional": False},
            {"name": "Tomatoes", "quantity": "3", "unit": "pcs", "is_optional": False},
            {"name": "Ginger", "quantity": "2", "unit": "inches", "is_optional": False},
            {"name": "Garlic", "quantity": "5", "unit": "cloves", "is_optional": False},
        ],
        "instructions": [
            "Marinate chicken with spices for 30 minutes",
            "Heat oil and fry onions until golden",
            "Add ginger, garlic and cook for 2 minutes",
            "Add tomatoes and cook until soft",
            "Add chicken and simmer for 30 minutes"
        ],
        "is_favorite": False,
        "created_by": "admin"
    }
]


@router.post("/recipes", response_model=APIResponse[RecipeResponse])
async def create_recipe(
    recipe_data: RecipeCreate,
    current_user: User = Depends(get_current_active_user)
):
    """Create a new recipe."""
    recipe = {
        "id": str(uuid.uuid4()),
        "name": recipe_data.name,
        "description": recipe_data.description,
        "cuisine_type": recipe_data.cuisine_type,
        "prep_time_minutes": recipe_data.prep_time_minutes,
        "cook_time_minutes": recipe_data.cook_time_minutes,
        "servings": recipe_data.servings,
        "ingredients": [
            {
                "name": ing.name,
                "quantity": ing.quantity,
                "unit": ing.unit,
                "is_optional": ing.is_optional
            }
            for ing in recipe_data.ingredients
        ],
        "instructions": recipe_data.instructions,
        "is_favorite": False,
        "created_by": str(current_user.id)
    }
    SAMPLE_RECIPES.append(recipe)

    return APIResponse[RecipeResponse](
        success=True,
        message="Recipe created successfully",
        data=RecipeResponse(**recipe)
    )


@router.get("/recipes", response_model=APIResponse[List[RecipeResponse]])
async def list_recipes(
    search: Optional[str] = Query(None),
    cuisine_type: Optional[str] = Query(None),
    is_favorite: Optional[bool] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_active_user)
):
    """List recipes with optional filtering."""
    filtered_recipes = SAMPLE_RECIPES.copy()

    if search:
        search_lower = search.lower()
        filtered_recipes = [
            r for r in filtered_recipes
            if search_lower in r["name"].lower() or search_lower in r.get("description", "").lower()
        ]

    if cuisine_type:
        filtered_recipes = [r for r in filtered_recipes if r.get("cuisine_type") == cuisine_type]

    if is_favorite is not None:
        filtered_recipes = [r for r in filtered_recipes if r.get("is_favorite") == is_favorite]

    # Pagination
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    paginated = filtered_recipes[start_idx:end_idx]

    recipes = [RecipeResponse(**r) for r in paginated]

    return APIResponse[List[RecipeResponse]](
        success=True,
        data=recipes
    )


@router.get("/recipes/{recipe_id}", response_model=APIResponse[RecipeResponse])
async def get_recipe(
    recipe_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific recipe by ID."""
    recipe = next((r for r in SAMPLE_RECIPES if r["id"] == recipe_id), None)

    if not recipe:
        return APIResponse[RecipeResponse](
            success=False,
            message="Recipe not found"
        )

    return APIResponse[RecipeResponse](
        success=True,
        data=RecipeResponse(**recipe)
    )


@router.put("/recipes/{recipe_id}", response_model=APIResponse[RecipeResponse])
async def update_recipe(
    recipe_id: str,
    recipe_update: RecipeUpdate,
    current_user: User = Depends(get_current_active_user)
):
    """Update a recipe."""
    recipe = next((r for r in SAMPLE_RECIPES if r["id"] == recipe_id), None)

    if not recipe:
        return APIResponse[RecipeResponse](
            success=False,
            message="Recipe not found"
        )

    # Update fields if provided
    if recipe_update.name is not None:
        recipe["name"] = recipe_update.name
    if recipe_update.description is not None:
        recipe["description"] = recipe_update.description
    if recipe_update.is_favorite is not None:
        recipe["is_favorite"] = recipe_update.is_favorite

    return APIResponse[RecipeResponse](
        success=True,
        message="Recipe updated successfully",
        data=RecipeResponse(**recipe)
    )


@router.delete("/recipes/{recipe_id}", response_model=APIResponse[bool])
async def delete_recipe(
    recipe_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """Delete a recipe."""
    global SAMPLE_RECIPES

    recipe = next((r for r in SAMPLE_RECIPES if r["id"] == recipe_id), None)

    if not recipe:
        return APIResponse[bool](
            success=False,
            message="Recipe not found"
        )

    SAMPLE_RECIPES = [r for r in SAMPLE_RECIPES if r["id"] != recipe_id]

    return APIResponse[bool](
        success=True,
        message="Recipe deleted successfully",
        data=True
    )


@router.post("/recipes/{recipe_id}/favorite", response_model=APIResponse[RecipeResponse])
async def favorite_recipe(
    recipe_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """Mark a recipe as favorite."""
    recipe = next((r for r in SAMPLE_RECIPES if r["id"] == recipe_id), None)

    if not recipe:
        return APIResponse[RecipeResponse](
            success=False,
            message="Recipe not found"
        )

    recipe["is_favorite"] = True

    return APIResponse[RecipeResponse](
        success=True,
        message="Recipe marked as favorite",
        data=RecipeResponse(**recipe)
    )