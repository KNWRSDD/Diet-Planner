"""Weight log routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

from ...services.weight_log import WeightLogService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


class WeightLogCreate(BaseModel):
    weight: float
    date: Optional[datetime] = None
    notes: Optional[str] = None


@router.post("")
def add_weight(weight_data: WeightLogCreate, current: User = Depends(get_current_user)):
    weight_log = WeightLogService.add_weight(
        user_id=str(current.id),
        weight=weight_data.weight,
        date=weight_data.date,
        notes=weight_data.notes,
    )
    return {
        "id": str(weight_log.id),
        "user_id": weight_log.user_id,
        "date": weight_log.date.isoformat(),
        "weight": weight_log.weight,
        "notes": weight_log.notes,
    }


@router.get("/history")
def get_weight_history(
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(30, ge=1, le=100),
    current: User = Depends(get_current_user),
):
    logs, total = WeightLogService.get_weight_history(
        user_id=str(current.id),
        start_date=start_date,
        end_date=end_date,
        page=page,
        per_page=per_page,
    )
    return {
        "items": [
            {
                "id": str(l.id),
                "date": l.date.isoformat(),
                "weight": l.weight,
                "notes": l.notes,
            }
            for l in logs
        ],
        "total": total,
        "page": page,
        "per_page": per_page,
    }


@router.get("/today")
def get_today_weight(date: Optional[str] = Query(None), current: User = Depends(get_current_user)):
    target_date = datetime.fromisoformat(date) if date else datetime.utcnow()
    weight_log = WeightLogService.get_today_weight(str(current.id), target_date)
    if not weight_log:
        return {"date": target_date.isoformat(), "weight": None}
    return {
        "date": weight_log.date.isoformat(),
        "weight": weight_log.weight,
    }