"""Weight tracking routes for the Web Backend."""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from datetime import datetime

from ..database import get_db
from ..services.weight_log import WeightLogService

router = APIRouter()


@router.post("/", response_model=dict)
def add_weight(weight_data: Dict[str, Any]):
    """Add weight entry."""
    weight_log = WeightLogService.add_weight(
        user_id=weight_data.get("user_id", "placeholder"),
        weight=weight_data.get("weight", 0),
        notes=weight_data.get("notes"),
    )
    return {
        "success": True,
        "data": {
            "id": str(weight_log.id),
            "date": str(weight_log.date),
            "weight": weight_log.weight,
        }
    }


@router.get("/history", response_model=dict)
def get_weight_history(user_id: str,
                      page: int = 1,
                      per_page: int = 30):
    """Get weight history."""
    logs, total = WeightLogService.get_weight_history(user_id, page=page, per_page=per_page)
    return {
        "success": True,
        "data": {
            "items": [
                {
                    "id": str(log.id),
                    "date": str(log.date),
                    "weight": log.weight,
                    "notes": log.notes,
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
def get_today_weight(user_id: str):
    """Get today's weight."""
    weight_log = WeightLogService.get_today_weight(user_id)
    if not weight_log:
        return {
            "success": True,
            "data": None
        }
    return {
        "success": True,
        "data": {
            "id": str(weight_log.id),
            "date": str(weight_log.date),
            "weight": weight_log.weight,
            "notes": weight_log.notes,
        }
    }