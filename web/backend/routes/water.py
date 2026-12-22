"""Water tracking routes for the Web Backend."""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from datetime import datetime

from ..database import get_db
from ..services.water_log import WaterLogService

router = APIRouter()


@router.post("/", response_model=dict)
def log_water(water_data: Dict[str, Any]):
    """Log water intake."""
    water_log = WaterLogService.log_water(
        user_id=water_data.get("user_id", "placeholder"),
        amount_ml=water_data.get("amount_ml", 0),
    )
    return {
        "success": True,
        "message": "Water logged",
        "data": {
            "total_ml": water_log.total_ml,
            "goal_ml": water_log.goal_ml,
        }
    }


@router.get("/today", response_model=dict)
def get_today_water(user_id: str):
    """Get today's water intake."""
    water_log = WaterLogService.get_water_summary(user_id)
    if not water_log:
        return {
            "success": True,
            "data": {
                "date": datetime.utcnow().isoformat(),
                "total_ml": 0,
                "goal_ml": 3000,
            }
        }
    return {
        "success": True,
        "data": {
            "date": str(water_log.date),
            "total_ml": water_log.total_ml,
            "goal_ml": water_log.goal_ml,
        }
    }


@router.get("/history", response_model=dict)
def get_water_history(user_id: str):
    """Get water intake history."""
    logs = WaterLogService.get_water_history(user_id)
    return {
        "success": True,
        "data": [
            {
                "date": str(log.date),
                "total_ml": log.total_ml,
            } for log in logs
        ]
    }