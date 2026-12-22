"""Progress tracking API endpoints for Mobile backend - Meal, Water, and Weight logs."""

from typing import Optional, List
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import desc

from .auth import get_current_user, get_current_active_user
from ...db.session import get_db
from ...models.user import User
from schemas import MealLogCreate, MealEntryCreate, WaterLogCreate, WaterLogResponse, WaterLogSummary, WeightLogCreate, WeightLogResponse, WeightLogSummary, APIResponse, MealType


router = APIRouter()


# Sample tracking data
MEAL_LOGS = []
WATER_LOGS = []
WEIGHT_LOGS = []


@router.post("/meals", response_model=APIResponse[MealLogCreate])
async def log_meal(
    meal_data: MealLogCreate,
    current_user: User = Depends(get_current_active_user)
):
    """Log a meal for the current user."""
    meal_entry = {
        "id": str(uuid.uuid4()),
        "user_id": str(current_user.id),
        "date": datetime.now(timezone.utc).isoformat(),
        "meal_type": meal_data.meal_type,
        "food_items": meal_data.food_items,
        "total_calories": meal_data.total_calories,
        "total_protein": meal_data.total_protein,
        "total_carbs": meal_data.total_carbs,
        "total_fat": meal_data.total_fat
    }
    MEAL_LOGS.append(meal_entry)

    return APIResponse[MealLogCreate](
        success=True,
        message="Meal logged successfully",
        data=meal_data
    )


@router.get("/meals", response_model=APIResponse[List[MealLogCreate]])
async def list_meals(
    date: Optional[str] = Query(None),
    meal_type: Optional[str] = Query(None),
    current_user: User = Depends(get_current_active_user)
):
    """List meals for the current user."""
    user_meals = [m for m in MEAL_LOGS if m["user_id"] == str(current_user.id)]

    if date:
        user_meals = [m for m in user_meals if date in m["date"]]

    if meal_type:
        user_meals = [m for m in user_meals if m["meal_type"] == meal_type]

    meals = [MealLogCreate(**m) for m in user_meals]

    return APIResponse[List[MealLogCreate]](
        success=True,
        data=meals
    )


@router.post("/water", response_model=APIResponse[WaterLogResponse])
async def log_water(
    water_data: WaterLogCreate,
    current_user: User = Depends(get_current_active_user)
):
    """Log water intake for the current user."""
    water_entry = {
        "id": str(uuid.uuid4()),
        "user_id": str(current_user.id),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "amount_ml": water_data.amount_ml,
        "notes": water_data.notes
    }
    WATER_LOGS.append(water_entry)

    return APIResponse[WaterLogResponse](
        success=True,
        message="Water intake logged successfully",
        data=WaterLogResponse(**water_entry)
    )


@router.get("/water", response_model=APIResponse[WaterLogSummary])
async def get_water_summary(
    date: Optional[str] = Query(None),
    current_user: User = Depends(get_current_active_user)
):
    """Get water intake summary for the current user."""
    user_water = [w for w in WATER_LOGS if w["user_id"] == str(current_user.id)]

    if date:
        user_water = [w for w in user_water if date in w["timestamp"]]

    total_water = sum(w["amount_ml"] for w in user_water)

    summary = WaterLogSummary(
        total_water_ml=total_water,
        glasses_count=len(user_water),
        daily_goal_ml=3000,
        progress_percentage=(total_water / 3000) * 100 if total_water > 0 else 0
    )

    return APIResponse[WaterLogSummary](
        success=True,
        data=summary
    )


@router.post("/weight", response_model=APIResponse[WeightLogResponse])
async def log_weight(
    weight_data: WeightLogCreate,
    current_user: User = Depends(get_current_active_user)
):
    """Log weight for the current user."""
    weight_entry = {
        "id": str(uuid.uuid4()),
        "user_id": str(current_user.id),
        "date": datetime.now(timezone.utc).isoformat(),
        "weight_kg": weight_data.weight_kg,
        "notes": weight_data.notes
    }
    WEIGHT_LOGS.append(weight_entry)

    return APIResponse[WeightLogResponse](
        success=True,
        message="Weight logged successfully",
        data=WeightLogResponse(**weight_entry)
    )


@router.get("/weight", response_model=APIResponse[List[WeightLogResponse]])
async def list_weights(
    date: Optional[str] = Query(None),
    current_user: User = Depends(get_current_active_user)
):
    """List weight entries for the current user."""
    user_weights = [w for w in WEIGHT_LOGS if w["user_id"] == str(current_user.id)]

    if date:
        user_weights = [w for w in user_weights if date in w["date"]]

    # Sort by date descending
    user_weights.sort(key=lambda x: x["date"], reverse=True)

    weights = [WeightLogResponse(**w) for w in user_weights]

    return APIResponse[List[WeightLogResponse]](
        success=True,
        data=weights
    )


@router.get("/weight/latest", response_model=APIResponse[WeightLogResponse])
async def get_latest_weight(
    current_user: User = Depends(get_current_active_user)
):
    """Get the most recent weight entry for the current user."""
    user_weights = [w for w in WEIGHT_LOGS if w["user_id"] == str(current_user.id)]

    if not user_weights:
        return APIResponse[WeightLogResponse](
            success=False,
            message="No weight entries found"
        )

    # Sort by date descending and get the latest
    user_weights.sort(key=lambda x: x["date"], reverse=True)
    latest = WeightLogResponse(**user_weights[0])

    return APIResponse[WeightLogResponse](
        success=True,
        data=latest
    )