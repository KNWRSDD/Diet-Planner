"""Weight log schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime


class WeightLogCreate(BaseModel):
    weight: float = Field(..., gt=0, description="Weight in kg")
    notes: Optional[str] = None


class WeightLogResponse(BaseModel):
    id: UUID
    user_id: UUID
    date: datetime
    weight: float
    notes: Optional[str]

    class Config:
        from_attributes = True


class WeightLogSummary(BaseModel):
    date: str
    weight: float
    notes: Optional[str]