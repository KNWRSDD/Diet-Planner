"""Water log routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

from ...services.water_log import WaterLogService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


class WaterLogCreate(BaseModel):
    amount_ml: float
    date: Optional[datetime] = None


@router.post("")
def log_water(water_data: WaterLogCreate, current: User = Depends(get_current_user)):
    water_log = WaterLogService.log_water(
        user_id=str(current.id),
        amount_ml=water_data.amount_ml,
        date=water_data.date,
    )
    return {
        "id": str(water_log.id),
        "user_id": water_log.user_id,
        "date": water_log.date.isoformat(),
        "total_ml": water_log.total_ml,
        "goal_ml": water_log.goal_ml,
        "progress_percentage": water_log.progress_percentage,
    }


@router.get("/today")
def get_water_summary(date: Optional[str] = Query(None), current: User = Depends(get_current_user)):
    target_date = datetime.fromisoformat(date) if date else datetime.utcnow()
    water_log = WaterLogService.get_water_summary(str(current.id), target_date)
    if not water_log:
        return {"date": target_date.isoformat(), "total_ml": 0, "goal_ml": 3000, "progress_percentage": 0}
    return {
        "date": water_log.date.isoformat(),
        "total_ml": water_log.total_ml,
        "goal_ml": water_log.goal_ml,
        "progress_percentage": water_log.progress_percentage,
    }


@router.get("/history")
def get_water_history(
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    current: User = Depends(get_current_user),
):
    logs = WaterLogService.get_water_history(
        user_id=str(current.id),
        start_date=start_date,
        end_date=end_date,
    )
    return {
        "items": [
            {
                "id": str(l.id),
                "date": l.date.isoformat(),
                "total_ml": l.total_ml,
                "goal_ml": l.goal_ml,
                "progress_percentage": l.progress_percentage,
            }
            for l in logs
        ]
    }