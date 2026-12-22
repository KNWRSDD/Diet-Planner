"""Food routes for the Web Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional, List
from uuid import UUID

from ..database import get_db
from ..services.food import FoodService

router = APIRouter()


@router.get("/", response_model=dict)
def search_foods(search: Optional[str] = Query(None),
                cuisine: Optional[str] = Query(None),
                page: int = Query(1, ge=1),
                per_page: int = Query(20, ge=1, le=100)):
    """Search food items."""
    foods, total = FoodService.search_foods(search=search, cuisine=cuisine, page=page, per_page=per_page)
    return {
        "success": True,
        "data": {
            "items": [
                {
                    "id": str(f.id),
                    "name": f.name,
                    "serving_size": f.serving_size,
                    "calories": f.calories,
                    "protein": f.protein,
                    "carbs": f.carbs,
                    "fat": f.fat,
                    "fiber": f.fiber,
                    "sugar": f.sugar,
                    "sodium": f.sodium,
                    "calcium": f.calcium,
                    "iron": f.iron,
                    "vitamin_c": f.vitamin_c,
                    "cuisine_type": f.cuisine_type,
                    "is_indian_food": f.is_indian_food,
                } for f in foods
            ],
            "total": total,
            "page": page,
            "per_page": per_page,
            "has_next": page * per_page < total,
            "has_prev": page > 1,
        }
    }


@router.get("/{food_id}", response_model=dict)
def get_food(food_id: UUID):
    """Get specific food item."""
    food = FoodService.get_food(food_id)
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    return {
        "success": True,
        "data": {
            "id": str(food.id),
            "name": food.name,
            "serving_size": food.serving_size,
            "calories": food.calories,
            "protein": food.protein,
            "carbs": food.carbs,
            "fat": food.fat,
            "fiber": food.fiber,
            "sugar": food.sugar,
            "sodium": food.sodium,
            "calcium": food.calcium,
            "iron": food.iron,
            "vitamin_c": food.vitamin_c,
            "cuisine_type": food.cuisine_type,
            "is_indian_food": food.is_indian_food,
        }
    }