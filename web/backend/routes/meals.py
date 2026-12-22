"""Meal tracking routes for the Web Backend."""

from fastapi import APIRouter, Depends, HTTPException
from typing import List, Dict, Any
from datetime import datetime

from ..database import get_db
from ..services.meal_log import MealLogService

router = APIRouter()


@router.post("/log", response_model=dict)
def log_meal(meal_data: Dict[str, Any]):
    """Log a meal."""
    meal_log = MealLogService.log_meal(
        user_id=meal_data.get("user_id", "placeholder"),
        meal_type=meal_data.get("meal_type", "breakfast"),
        date=datetime.utcnow(),
        foods=meal_data.get("foods", []),
        notes=meal_data.get("notes"),
    )
    return {
        "success": True,
        "message": "Meal logged successfully",
        "data": {
            "id": str(meal_log.id),
            "meal_type": meal_log.meal_type,
            "total_calories": meal_log.total_calories,
        }
    }


@router.get("/", response_model=dict)
def get_meal_logs(user_id: str,
                 start_date: str = None,
                 end_date: str = None,
                 meal_type: str = None,
                 page: int = 1,
                 per_page: int = 20):
    """Get meal logs."""
    logs, total = MealLogService.get_meal_logs(user_id, page=page, per_page=per_page)
    return {
        "success": True,
        "data": {
            "items": [
                {
                    "id": str(log.id),
                    "date": str(log.date),
                    "meal_type": log.meal_type,
                    "total_calories": log.total_calories,
                } for log in logs
            ],
            "total": total,
            "page": page,
            "per_page": per_page,
            "has_next": page * per_page < total,
            "has_prev": page > 1,
        }
    }


@router.get("/today", response_model=dict)
def get_today_meals(user_id: str):
    """Get today's meal summary."""
    summary = MealLogService.get_today_summary(user_id, datetime.utcnow())
    return {
        "success": True,
        "data": summary
    }