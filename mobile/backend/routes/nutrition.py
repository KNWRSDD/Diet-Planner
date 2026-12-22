"""Nutrition routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional

from ...services.nutrition import NutritionService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


class NutritionGoalRequest(BaseModel):
    age: int
    gender: str
    height: float
    weight: float
    activity_level: str
    goal_type: str
    desired_weight: Optional[float] = None
    duration_weeks: Optional[int] = None


@router.post("/calculate")
def calculate_nutrition(goal_data: Dict[str, Any], current: User = Depends(get_current_user)):
    return NutritionService.calculate_nutrition(goal_data)


@router.post("/goal/save")
def save_nutrition_goal(goal_data: Dict[str, Any], current: User = Depends(get_current_user)):
    try:
        calculation = NutritionService.calculate_nutrition(goal_data)
        nutrition_goal = NutritionService.save_nutrition_goal(str(current.id), goal_data, calculation)
        daily_plan = NutritionService.save_daily_plan(str(current.id), str(nutrition_goal.id), calculation)
        return {
            "nutrition_goal_id": str(nutrition_goal.id),
            "daily_plan_id": str(daily_plan.id),
            "calculation": calculation,
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))