"""Nutrition routes for the Web Backend."""

from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any

from ..database import get_db
from ..services.nutrition import NutritionService

router = APIRouter()


@router.post("/calculate", response_model=dict)
def calculate_nutrition(goal_data: Dict[str, Any]):
    """Calculate daily nutrition goals."""
    try:
        calculation = NutritionService.calculate_nutrition(goal_data)
        return {
            "success": True,
            "data": calculation
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/goal/save", response_model=dict)
def save_nutrition_goal(user_id: str, goal_data: Dict[str, Any]):
    """Save nutrition goal for user."""
    calculation = NutritionService.calculate_nutrition(goal_data)
    nutrition_goal = NutritionService.save_nutrition_goal(user_id, goal_data, calculation)
    daily_plan = NutritionService.save_daily_plan(user_id, str(nutrition_goal.id), calculation)
    return {
        "success": True,
        "message": "Nutrition goal saved",
        "data": {
            "goal_id": str(nutrition_goal.id),
            "daily_plan": {
                "calories": daily_plan.calories,
                "protein": daily_plan.protein,
                "carbs": daily_plan.carbs,
                "fat": daily_plan.fat,
                "fiber": daily_plan.fiber,
            }
        }
    }