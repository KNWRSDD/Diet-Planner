"""Water log schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime


class WaterLogCreate(BaseModel):
    amount_ml: float = Field(..., gt=0)


class WaterLogResponse(BaseModel):
    id: UUID
    user_id: UUID
    date: datetime
    total_ml: float
    goal_ml: int
    entries_json: Optional[str] = None

    class Config:
        from_attributes = True


class WaterLogSummary(BaseModel):
    date: str
    total_ml: float
    goal_ml: int