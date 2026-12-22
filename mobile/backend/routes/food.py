"""Food routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, Query, HTTPException
from typing import Optional
from uuid import UUID

from ...services.food import FoodService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


@router.get("")
def search_foods(
    search: Optional[str] = Query(None),
    cuisine: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current: User = Depends(get_current_user),
):
    foods, total = FoodService.search_foods(search=search, cuisine=cuisine, page=page, per_page=per_page)
    return {
        "items": [
            {
                "id": str(f.id),
                "name": f.name,
                "cuisine_type": f.cuisine_type,
                "calories": f.calories,
                "protein": f.protein,
                "carbs": f.carbs,
                "fat": f.fat,
                "fiber": f.fiber,
                "serving_size": f.serving_size,
            }
            for f in foods
        ],
        "total": total,
        "page": page,
        "per_page": per_page,
    }


@router.get("/{food_id}")
def get_food(food_id: UUID, current: User = Depends(get_current_user)):
    food = FoodService.get_food(food_id)
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    return {
        "id": str(food.id),
        "name": food.name,
        "cuisine_type": food.cuisine_type,
        "calories": food.calories,
        "protein": food.protein,
        "carbs": food.carbs,
        "fat": food.fat,
        "fiber": food.fiber,
        "serving_size": food.serving_size,
    }