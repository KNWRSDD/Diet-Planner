"""Water log schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional


class WaterLogCreate(BaseModel):
    amount_ml: float = Field(gt=0)


class WaterLogResponse(BaseModel):
    id: str
    user_id: str
    timestamp: str
    amount_ml: float
    notes: Optional[str] = None

    class Config:
        from_attributes = True


class WaterLogSummary(BaseModel):
    total_water_ml: float
    glasses_count: int
    daily_goal_ml: float
    progress_percentage: float