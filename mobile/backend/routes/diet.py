"""Diet plan routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
from uuid import UUID

from ...services.diet import DietPlanService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


class DietPlanCreate(BaseModel):
    plan_name: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    ai_generated: bool = True


class DietPlanGenerate(BaseModel):
    nutrition_goal: Dict[str, Any]
    preferred_cuisines: Optional[List[str]] = None
    meal_frequency: str = "three_times_daily"
    allergies: Optional[List[str]] = None
    dietary_restrictions: Optional[List[str]] = None
    budget_range: Optional[List[float]] = None


@router.post("")
def create_diet_plan(plan: DietPlanCreate, current: User = Depends(get_current_user)):
    diet_plan = DietPlanService.create_diet_plan(
        user_id=str(current.id),
        plan_name=plan.plan_name,
        ai_generated=plan.ai_generated,
    )
    return {
        "id": str(diet_plan.id),
        "user_id": diet_plan.user_id,
        "plan_name": diet_plan.plan_name,
        "ai_generated": diet_plan.ai_generated,
    }


@router.post("/generate")
def generate_auto_diet_plan(generate: DietPlanGenerate, current: User = Depends(get_current_user)):
    diet_plan = DietPlanService.generate_auto_diet_plan(
        user_id=str(current.id),
        nutrition_goal=generate.nutrition_goal,
        preferred_cuisines=generate.preferred_cuisines,
        meal_frequency=generate.meal_frequency,
        allergies=generate.allergies,
        dietary_restrictions=generate.dietary_restrictions,
        budget_range=generate.budget_range,
    )
    return {
        "id": str(diet_plan.id),
        "user_id": diet_plan.user_id,
        "plan_name": diet_plan.plan_name,
        "total_calories": diet_plan.total_calories,
        "ai_generated": diet_plan.ai_generated,
    }


@router.get("")
def list_diet_plans(page: int = 1, per_page: int = 20, current: User = Depends(get_current_user)):
    plans, total = DietPlanService.get_user_diet_plans(str(current.id), page=page, per_page=per_page)
    return {
        "items": [
            {
                "id": str(p.id),
                "plan_name": p.plan_name,
                "total_calories": p.total_calories,
                "ai_generated": p.ai_generated,
            }
            for p in plans
        ],
        "total": total,
        "page": page,
        "per_page": per_page,
    }


@router.get("/{plan_id}")
def get_diet_plan(plan_id: UUID, current: User = Depends(get_current_user)):
    plan = DietPlanService.get_diet_plan(plan_id)
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    return {
        "id": str(plan.id),
        "user_id": plan.user_id,
        "plan_name": plan.plan_name,
        "total_calories": plan.total_calories,
        "ai_generated": plan.ai_generated,
    }


@router.delete("/{plan_id}")
def delete_diet_plan(plan_id: UUID, current: User = Depends(get_current_user)):
    success = DietPlanService.delete_diet_plan(plan_id)
    if not success:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    return {"message": "Diet plan deleted"}