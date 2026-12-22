"""Diet plan routes for the Web Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Dict, Any, List, Optional
from uuid import UUID

from ..database import get_db
from ..services.diet import DietPlanService

router = APIRouter()


@router.post("/", response_model=dict)
def create_diet_plan(plan_data: Dict[str, Any]):
    """Create a diet plan."""
    plan = DietPlanService.create_diet_plan(
        user_id=plan_data.get("user_id", "placeholder"),
        plan_name=plan_data.get("plan_name", "My Diet Plan"),
    )
    return {
        "success": True,
        "message": "Diet plan created",
        "data": {
            "plan_id": str(plan.id),
            "user_id": str(plan.user_id),
            "plan_name": plan.plan_name,
        }
    }


@router.post("/generate", response_model=dict)
def generate_auto_diet_plan(request_data: Dict[str, Any]):
    """Generate automatic diet plan."""
    nutrition_goal = request_data.get("nutrition_goal", {})
    plan = DietPlanService.generate_auto_diet_plan(
        user_id=request_data.get("user_id", "placeholder"),
        nutrition_goal=nutrition_goal,
        preferred_cuisines=request_data.get("preferred_cuisines"),
        meal_frequency=request_data.get("meal_frequency", "three_times_daily"),
        allergies=request_data.get("allergies"),
        dietary_restrictions=request_data.get("dietary_restrictions"),
        budget_range=request_data.get("budget_range"),
    )
    return {
        "success": True,
        "message": "Diet plan generated",
        "data": {
            "plan_id": str(plan.id),
            "user_id": str(plan.user_id),
            "total_calories": plan.total_calories,
        }
    }


@router.get("/", response_model=dict)
def get_diet_plans(user_id: str = Query(...),
                  page: int = Query(1, ge=1),
                  per_page: int = Query(20, ge=1, le=100)):
    """Get user's diet plans."""
    plans, total = DietPlanService.get_user_diet_plans(user_id, page=page, per_page=per_page)
    return {
        "success": True,
        "data": {
            "items": [
                {
                    "id": str(p.id),
                    "plan_name": p.plan_name,
                    "total_calories": p.total_calories,
                    "is_active": p.is_active,
                    "generated_date": str(p.generated_date),
                } for p in plans
            ],
            "total": total,
            "page": page,
            "per_page": per_page,
            "has_next": page * per_page < total,
            "has_prev": page > 1,
        }
    }


@router.get("/{plan_id}", response_model=dict)
def get_diet_plan(plan_id: UUID):
    """Get specific diet plan."""
    plan = DietPlanService.get_diet_plan(plan_id)
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    return {
        "success": True,
        "data": {
            "id": str(plan.id),
            "plan_name": plan.plan_name,
            "total_calories": plan.total_calories,
            "is_active": plan.is_active,
        }
    }


@router.delete("/{plan_id}", response_model=dict)
def delete_diet_plan(plan_id: UUID):
    """Delete diet plan."""
    success = DietPlanService.delete_diet_plan(plan_id)
    if not success:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    return {
        "success": True,
        "message": "Diet plan deleted successfully",
    }