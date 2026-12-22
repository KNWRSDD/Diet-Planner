"""Water Tracking schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date
from uuid import UUID


class WaterEntryBase(BaseModel):
    amount_ml: float = Field(..., gt=0, le=10000)
    date: date
    notes: Optional[str] = Field(None, max_length=1000)


class WaterEntryCreate(WaterEntryBase):
    pass


class WaterEntryUpdate(BaseModel):
    amount_ml: Optional[float] = Field(None, gt=0, le=10000)
    date: Optional[date] = None
    notes: Optional[str] = Field(None, max_length=1000)


class WaterEntryRead(WaterEntryBase):
    id: UUID
    user_id: UUID
    time: datetime
    created_at: datetime

    class Config:
        from_attributes = True


class DailyWaterSummary(BaseModel):
    """Water intake summary for a date."""
    date: date
    total_ml: float
    goal_ml: Optional[float] = None
    entries_count: int
