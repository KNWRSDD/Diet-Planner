"""Diet planning API endpoints for Mobile backend."""

from typing import Optional, List
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import desc

from .auth import get_current_user, get_current_active_user
from ...db.session import get_db
from ...models.user import User
from schemas import DietPlanCreate, DietPlanResponse, APIResponse, DietPlanRequest, NutritionGoal, DailyNutritionPlan, MealType, IndianCuisine, GoalType


router = APIRouter()


# Sample diet plans database
SAMPLE_DIET_PLANS = [
    {
        "id": "1",
        "user_id": "user-1",
        "generated_date": "2024-01-15T00:00:00Z",
        "calories": 2000,
        "meals": [
            {
                "meal_type": "breakfast",
                "foods": [
                    {"name": "Oatmeal", "calories": 300, "protein": 10, "carbs": 50, "fat": 5},
                    {"name": "Fruit", "calories": 100, "protein": 2, "carbs": 25, "fat": 0}
                ],
                "total_calories": 400,
                "total_protein": 12,
                "total_carbs": 75,
                "total_fat": 5
            }
        ],
        "nutrition_summary": {
            "calories": 2000,
            "protein": 150,
            "carbs": 250,
            "fat": 70,
            "fiber": 30
        },
        "shopping_list": [
            {"name": "Oats", "quantity": "500g", "category": "grains"},
            {"name": "Apples", "quantity": "3", "category": "fruits"}
        ]
    }
]


@router.post("/diet/plans", response_model=APIResponse[DietPlanResponse])
async def create_diet_plan(
    request: DietPlanRequest,
    current_user: User = Depends(get_current_active_user)
):
    """Generate a new diet plan for the user."""
    # Generate plan ID
    plan_id = str(uuid.uuid4())

    # Create diet plan response
    diet_plan = DietPlanResponse(
        plan_id=plan_id,
        user_id=str(current_user.id),
        generated_date=datetime.now(timezone.utc),
        calories=request.nutrition_goal.age * 20 + 1000,  # Basic calorie calculation
        meals=[],
        nutrition_summary=DailyNutritionPlan(
            calories=request.nutrition_goal.age * 20 + 1000,
            protein=request.nutrition_goal.weight * 1.6,
            carbs=request.nutrition_goal.weight * 3,
            fat=request.nutrition_goal.weight * 0.8,
            fiber=25
        ),
        shopping_list=[]
    )

    return APIResponse[DietPlanResponse](
        success=True,
        message="Diet plan generated successfully",
        data=diet_plan
    )


@router.get("/diet/plans", response_model=APIResponse[List[DietPlanResponse]])
async def list_diet_plans(
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_active_user)
):
    """List diet plans for the current user."""
    # Filter plans for current user
    user_plans = [p for p in SAMPLE_DIET_PLANS if p["user_id"] == str(current_user.id)]

    # Pagination
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    paginated = user_plans[start_idx:end_idx]

    plans = [DietPlanResponse(**p) for p in paginated]

    return APIResponse[List[DietPlanResponse]](
        success=True,
        data=plans
    )


@router.get("/diet/plans/{plan_id}", response_model=APIResponse[DietPlanResponse])
async def get_diet_plan(
    plan_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific diet plan by ID."""
    plan = next((p for p in SAMPLE_DIET_PLANS if p["id"] == plan_id), None)

    if not plan or str(plan["user_id"]) != str(current_user.id):
        return APIResponse[DietPlanResponse](
            success=False,
            message="Diet plan not found"
        )

    return APIResponse[DietPlanResponse](
        success=True,
        data=DietPlanResponse(**plan)
    )