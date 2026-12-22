"""Meal log routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from uuid import UUID

from ...services.meal_log import MealLogService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


class MealEntryCreate(BaseModel):
    food_id: Optional[str] = None
    food_name: str
    quantity: float
    unit: str = ""
    serving_size: float = 100.0
    calories: float
    protein: float
    carbs: float
    fat: float
    fiber: float
    sugar: float = 0
    sodium: float = 0


class MealLogCreate(BaseModel):
    meal_type: str
    date: datetime
    foods: List[MealEntryCreate]
    notes: Optional[str] = None


@router.post("/log")
def log_meal(meal_data: MealLogCreate, current: User = Depends(get_current_user)):
    foods = [f.dict() for f in meal_data.foods]
    meal_log = MealLogService.log_meal(
        user_id=str(current.id),
        meal_type=meal_data.meal_type,
        date=meal_data.date,
        foods=foods,
        notes=meal_data.notes,
    )
    return {
        "id": str(meal_log.id),
        "user_id": meal_log.user_id,
        "date": meal_log.date.isoformat(),
        "meal_type": meal_log.meal_type,
        "total_calories": meal_log.total_calories,
        "total_protein": meal_log.total_protein,
        "total_carbs": meal_log.total_carbs,
        "total_fat": meal_log.total_fat,
        "total_fiber": meal_log.total_fiber,
        "notes": meal_log.notes,
    }


@router.get("")
def list_meal_logs(
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    meal_type: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current: User = Depends(get_current_user),
):
    logs, total = MealLogService.get_meal_logs(
        user_id=str(current.id),
        start_date=start_date,
        end_date=end_date,
        meal_type=meal_type,
        page=page,
        per_page=per_page,
    )
    return {
        "items": [
            {
                "id": str(l.id),
                "date": l.date.isoformat(),
                "meal_type": l.meal_type,
                "total_calories": l.total_calories,
                "total_protein": l.total_protein,
                "total_carbs": l.total_carbs,
                "total_fat": l.total_fat,
                "total_fiber": l.total_fiber,
                "notes": l.notes,
            }
            for l in logs
        ],
        "total": total,
        "page": page,
        "per_page": per_page,
    }


@router.get("/today")
def get_today_summary(date: Optional[str] = Query(None), current: User = Depends(get_current_user)):
    target_date = datetime.fromisoformat(date) if date else datetime.utcnow()
    summary = MealLogService.get_today_summary(str(current.id), target_date)
    return summary