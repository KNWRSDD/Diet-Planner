"""Weight log schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID


class WeightLogCreate(BaseModel):
    weight: float = Field(gt=0)
    notes: Optional[str] = None


class WeightLogResponse(BaseModel):
    id: str
    user_id: str
    date: str
    weight_kg: float
    notes: Optional[str] = None

    class Config:
        from_attributes = True


class WeightLogSummary(BaseModel):
    latest_weight_kg: float
    entries_count: int