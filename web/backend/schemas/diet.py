"""Diet plan schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime


class DietPlanCreate(BaseModel):
    plan_name: str = Field(..., max_length=200)
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    ai_generated: bool = True


class DietPlanResponse(BaseModel):
    id: UUID
    user_id: UUID
    plan_name: str
    generated_date: datetime
    start_date: Optional[datetime]
    end_date: Optional[datetime]
    total_calories: float
    is_active: bool
    is_public: bool
    ai_generated: bool

    class Config:
        from_attributes = True


class DietPlanUpdate(BaseModel):
    plan_name: Optional[str] = Field(None, max_length=200)
    is_active: Optional[bool] = None
    is_public: Optional[bool] = None


class DietPlanGenerate(BaseModel):
    nutrition_goal: dict
    preferred_cuisines: Optional[List[str]] = None
    meal_frequency: str = Field(default="three_times_daily")
    allergies: Optional[List[str]] = None
    dietary_restrictions: Optional[List[str]] = None
    budget_range: Optional[List[float]] = None