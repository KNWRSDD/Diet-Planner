"""Nutrition calculator API endpoints for Mobile backend."""

from fastapi import APIRouter, Depends, HTTPException, status, Body

from .auth import get_current_user, get_current_active_user
from ...db.session import get_db
from ...models.user import User
from schemas import APIResponse, NutritionGoal, DailyNutritionPlan


router = APIRouter()


# BMR Calculation using Mifflin-St Jeor Equation
def calculate_bmr(weight: float, height: float, age: int, gender: str) -> float:
    """Calculate Basal Metabolic Rate using Mifflin-St Jeor equation."""
    if gender.lower() == "female":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    return bmr


# Activity Level Multipliers
ACTIVITY_MULTIPLIERS = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9
}


# Goal Multipliers
GOAL_MULTIPLIERS = {
    "weight_loss": 0.85,  # 15% deficit
    "muscle_gain": 1.10,  # 10% surplus
    "maintenance": 1.0,
    "health_focus": 1.0
}


@router.post("/nutrition/calculate", response_model=APIResponse[DailyNutritionPlan])
async def calculate_nutrition(
    goal: NutritionGoal,
    current_user: User = Depends(get_current_active_user),
    db: object = Depends(get_db)
):
    """Calculate daily nutrition requirements."""
    # Calculate BMR
    bmr = calculate_bmr(goal.weight, goal.height, goal.age, goal.gender)

    # Calculate TDEE
    activity_multiplier = ACTIVITY_MULTIPLIERS.get(goal.activity_level, 1.0)
    tdee = bmr * activity_multiplier

    # Adjust for goal
    goal_multiplier = GOAL_MULTIPLIERS.get(goal.goal_type, 1.0)
    target_calories = tdee * goal_multiplier

    # Calculate macronutrients (using standard ratios)
    protein = (target_calories * 0.25) / 4  # 25% protein
    carbs = (target_calories * 0.45) / 4    # 45% carbs
    fat = (target_calories * 0.30) / 9       # 30% fat
    fiber = protein * 1.5  # 1.5g per kg of protein

    return APIResponse[DailyNutritionPlan](
        success=True,
        data=DailyNutritionPlan(
            calories=round(target_calories, 0),
            protein=round(protein, 1),
            carbs=round(carbs, 1),
            fat=round(fat, 1),
            fiber=round(fiber, 1)
        )
    )