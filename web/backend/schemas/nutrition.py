"""Nutrition schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID


class NutritionGoalCreate(BaseModel):
    age: int = Field(..., ge=1, le=120)
    gender: str = Field(..., pattern="^(male|female|other|not_specified)$")
    height: float = Field(..., gt=0, description="Height in cm")
    weight: float = Field(..., gt=0, description="Weight in kg")
    activity_level: str = Field(..., pattern="^(sedentary|light|moderate|active|very_active)$")
    goal_type: str = Field(..., pattern="^(weight_loss|muscle_gain|maintenance|health_focus)$")
    desired_weight: Optional[float] = Field(None, gt=0)
    duration_weeks: Optional[int] = Field(None, ge=1, le=52)


class NutritionGoalResponse(BaseModel):
    id: UUID
    user_id: UUID
    age: int
    gender: str
    height: float
    weight: float
    activity_level: str
    goal_type: str
    desired_weight: Optional[float]
    duration_weeks: Optional[int]
    bmr: Optional[float]
    tdee: Optional[float]

    class Config:
        from_attributes = True


class DailyNutritionPlanResponse(BaseModel):
    id: UUID
    user_id: UUID
    calories: float
    protein: float
    carbs: float
    fat: float
    fiber: float
    protein_ratio: Optional[float]
    carb_ratio: Optional[float]
    fat_ratio: Optional[float]

    class Config:
        from_attributes = True