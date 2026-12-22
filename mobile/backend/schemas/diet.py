"""Diet plan schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from uuid import UUID


class DietPlanCreate(BaseModel):
    user_id: str
    plan_name: str


class DietPlanResponse(BaseModel):
    id: UUID
    user_id: str
    plan_name: str
    total_calories: float
    is_active: bool

    class Config:
        from_attributes = True


class DietPlanUpdate(BaseModel):
    plan_name: Optional[str] = None
    is_active: Optional[bool] = None


class DietPlanGenerate(BaseModel):
    user_id: str
    nutrition_goal: Dict[str, Any]
    preferred_cuisines: Optional[List[str]] = None
    meal_frequency: str = "three_times_daily"
    allergies: Optional[List[str]] = None
    dietary_restrictions: Optional[List[str]] = None
    budget_range: Optional[List[float]] = None


# Aliases for backward compatibility with API imports
DietPlanRequest = DietPlanGenerate