"""Nutrition schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional


class NutritionGoalCreate(BaseModel):
    age: int = Field(gt=0, le=120)
    gender: str = Field(pattern="^(male|female|other)$")
    height: float = Field(gt=0)
    weight: float = Field(gt=0)
    activity_level: str
    goal_type: str


class NutritionGoalResponse(BaseModel):
    id: str
    user_id: str
    age: int
    gender: str
    height: float
    weight: float
    activity_level: str
    goal_type: str
    bmr: Optional[float]
    tdee: Optional[float]

    class Config:
        from_attributes = True


class DailyNutritionPlanResponse(BaseModel):
    id: str
    user_id: str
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


# Aliases for backward compatibility with API imports
NutritionGoal = NutritionGoalCreate
DailyNutritionPlan = DailyNutritionPlanResponse