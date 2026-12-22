"""Indian food database API endpoints for Mobile backend."""

from typing import Optional, List
import uuid

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import desc

from .auth import get_current_user, get_current_active_user
from ...db.session import get_db
from ...models.user import User
from schemas import Token, APIResponse, PaginatedResponse, FoodItem, IndianCuisine


router = APIRouter()


# Sample Indian food database
SAMPLE_FOODS = [
    {
        "id": "1", "name": "Chicken Curry", "serving_size": 150,
        "calories": 250, "protein": 25, "carbs": 8, "fat": 15,
        "fiber": 2, "sugar": 3, "sodium": 500, "calcium": 30,
        "iron": 2, "vitamin_c": 10, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "2", "name": "Dal (Lentils)", "serving_size": 100,
        "calories": 120, "protein": 9, "carbs": 20, "fat": 2,
        "fiber": 8, "sugar": 2, "sodium": 10, "calcium": 40,
        "iron": 3, "vitamin_c": 15, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "3", "name": "Basmati Rice", "serving_size": 100,
        "calories": 130, "protein": 3, "carbs": 28, "fat": 1,
        "fiber": 1, "sugar": 1, "sodium": 5, "calcium": 10,
        "iron": 0.5, "vitamin_c": 0, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "4", "name": "Roti (Whole Wheat)", "serving_size": 50,
        "calories": 150, "protein": 5, "carbs": 27, "fat": 4,
        "fiber": 3, "sugar": 1, "sodium": 30, "calcium": 20,
        "iron": 1, "vitamin_c": 0, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "5", "name": "Vegetable Biryani", "serving_size": 200,
        "calories": 350, "protein": 8, "carbs": 50, "fat": 10,
        "fiber": 4, "sugar": 3, "sodium": 500, "calcium": 30,
        "iron": 2, "vitamin_c": 20, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "6", "name": "Masoor Dal", "serving_size": 100,
        "calories": 110, "protein": 9, "carbs": 19, "fat": 1,
        "fiber": 8, "sugar": 1, "sodium": 15, "calcium": 35,
        "iron": 2.5, "vitamin_c": 12, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "7", "name": "Chicken Tikka", "serving_size": 100,
        "calories": 180, "protein": 20, "carbs": 5, "fat": 10,
        "fiber": 1, "sugar": 2, "sodium": 400, "calcium": 20,
        "iron": 1, "vitamin_c": 25, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "8", "name": "Palak Paneer", "serving_size": 150,
        "calories": 280, "protein": 15, "carbs": 10, "fat": 18,
        "fiber": 3, "sugar": 4, "sodium": 500, "calcium": 50,
        "iron": 3, "vitamin_c": 30, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "9", "name": "Roti (Plain)", "serving_size": 50,
        "calories": 150, "protein": 5, "carbs": 27, "fat": 4,
        "fiber": 3, "sugar": 1, "sodium": 30, "calcium": 20,
        "iron": 1, "vitamin_c": 0, "cuisine_type": "north_indian",
        "is_indian_food": True
    },
    {
        "id": "10", "name": "Dal Makhani", "serving_size": 100,
        "calories": 180, "protein": 8, "carbs": 15, "fat": 10,
        "fiber": 2, "sugar": 2, "sodium": 300, "calcium": 50,
        "iron": 2, "vitamin_c": 15, "cuisine_type": "north_indian",
        "is_indian_food": True
    }
]


@router.get("/foods", response_model=APIResponse[PaginatedResponse[FoodItem]])
async def list_foods(
    search: Optional[str] = Query(None),
    cuisine_type: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_active_user)
):
    """Search Indian food database."""
    # Filter foods based on search query
    filtered_foods = SAMPLE_FOODS.copy()

    if search:
        search_lower = search.lower()
        filtered_foods = [f for f in filtered_foods if search_lower in f["name"].lower()]

    if cuisine_type:
        filtered_foods = [f for f in filtered_foods if f.get("cuisine_type") == cuisine_type]

    # Pagination
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    paginated = filtered_foods[start_idx:end_idx]

    return APIResponse[PaginatedResponse[FoodItem]](
        success=True,
        data=PaginatedResponse[FoodItem](
            items=[FoodItem(**f) for f in paginated],
            total=len(filtered_foods),
            page=page,
            per_page=per_page,
            has_next=end_idx < len(filtered_foods),
            has_prev=page > 1
        )
    )


@router.get("/foods/{food_id}", response_model=APIResponse[FoodItem])
async def get_food(
    food_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """Get specific food item by ID."""
    food = next((f for f in SAMPLE_FOODS if f["id"] == food_id), None)

    if not food:
        return APIResponse[FoodItem](
            success=False,
            message="Food not found"
        )

    return APIResponse[FoodItem](
        success=True,
        data=FoodItem(**food)
    )