"""Weight Tracking schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date
from uuid import UUID


class WeightEntryBase(BaseModel):
    weight_kg: float = Field(..., gt=0, le=500)
    date: date
    notes: Optional[str] = Field(None, max_length=1000)


class WeightEntryCreate(WeightEntryBase):
    pass


class WeightEntryUpdate(BaseModel):
    weight_kg: Optional[float] = Field(None, gt=0, le=500)
    date: Optional[date] = None
    notes: Optional[str] = Field(None, max_length=1000)


class WeightEntryRead(WeightEntryBase):
    id: UUID
    user_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class WeightProgress(BaseModel):
    """Weight progress summary."""
    start_weight_kg: Optional[float] = None
    current_weight_kg: Optional[float] = None
    target_weight_kg: Optional[float] = None
    change_kg: Optional[float] = None
    change_percent: Optional[float] = None
    entries_count: int
