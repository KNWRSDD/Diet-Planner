from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from datetime import date, datetime

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user, get_current_admin_user
from app.models.user import User
from app.models.diet_plan import DietPlan, diet_plan_foods
from app.models.food import Food
from app.schemas.diet_plan import (
    DietPlanBase, DietPlanCreate, DietPlanUpdate, DietPlanRead,
    DietPlanWithFoods, DietPlanFoodItem
)

router = APIRouter()


# ==================== Diet Plan Endpoints ====================

@router.post("/", response_model=DietPlanRead, status_code=status.HTTP_201_CREATED, tags=["diet-plans"])
def create_diet_plan(
    plan_in: DietPlanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Create a new diet plan for the current user."""
    plan = DietPlan(
        id=uuid.uuid4(),
        user_id=current_user.id,
        **plan_in.dict(exclude_unset=True),
    )
    db.add(plan)
    db.commit()
    db.refresh(plan)
    return plan


@router.get("/", response_model=List[DietPlanRead], tags=["diet-plans"])
def list_diet_plans(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    is_active: Optional[bool] = Query(None),
):
    """List diet plans for the current user."""
    query = db.query(DietPlan).filter(DietPlan.user_id == current_user.id)
    if is_active is not None:
        query = query.filter(DietPlan.is_active == is_active)
    plans = query.offset(skip).limit(limit).all()
    return plans


@router.get("/{plan_id}", response_model=DietPlanRead, tags=["diet-plans"])
def get_diet_plan(
    plan_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a diet plan by ID."""
    plan = db.query(DietPlan).filter(DietPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    if plan.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this diet plan")
    return plan


@router.put("/{plan_id}", response_model=DietPlanRead, tags=["diet-plans"])
def update_diet_plan(
    plan_id: uuid.UUID,
    plan_in: DietPlanUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a diet plan."""
    plan = db.query(DietPlan).filter(DietPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    if plan.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this diet plan")

    update_data = plan_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(plan, field, value)

    db.commit()
    db.refresh(plan)
    return plan


@router.delete("/{plan_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["diet-plans"])
def delete_diet_plan(
    plan_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Delete a diet plan."""
    plan = db.query(DietPlan).filter(DietPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    if plan.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this diet plan")

    db.delete(plan)
    db.commit()
    return None


# ==================== Diet Plan Food Items ====================

@router.post("/{plan_id}/foods", status_code=status.HTTP_201_CREATED, tags=["diet-plans"])
def add_food_to_diet_plan(
    plan_id: uuid.UUID,
    item_in: DietPlanFoodItem,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Add a food item to a diet plan."""
    plan = db.query(DietPlan).filter(DietPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    if plan.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this diet plan")

    food = db.query(Food).filter(Food.id == item_in.food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")

    stmt = diet_plan_foods.insert().values(
        diet_plan_id=plan_id,
        food_id=item_in.food_id,
        meal_type=item_in.meal_type,
        quantity_g=item_in.quantity_g,
        notes=item_in.notes,
    )
    db.execute(stmt)
    db.commit()
    return {"message": "Food added to diet plan"}


@router.delete("/{plan_id}/foods/{food_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["diet-plans"])
def remove_food_from_diet_plan(
    plan_id: uuid.UUID,
    food_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Remove a food item from a diet plan."""
    plan = db.query(DietPlan).filter(DietPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    if plan.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this diet plan")

    stmt = diet_plan_foods.delete().where(
        diet_plan_foods.c.diet_plan_id == plan_id,
        diet_plan_foods.c.food_id == food_id,
    )
    db.execute(stmt)
    db.commit()
    return None


@router.get("/{plan_id}/with-foods", response_model=DietPlanWithFoods, tags=["diet-plans"])
def get_diet_plan_with_foods(
    plan_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a diet plan with its associated food items."""
    plan = db.query(DietPlan).filter(DietPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    if plan.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this diet plan")

    # Get associated foods with quantities
    food_items = db.execute(
        diet_plan_foods.select().where(diet_plan_foods.c.diet_plan_id == plan_id)
    ).fetchall()

    foods_list = []
    for item in food_items:
        foods_list.append(DietPlanFoodItem(
            food_id=item.food_id,
            meal_type=item.meal_type,
            quantity_g=item.quantity_g,
            notes=item.notes,
        ))

    return DietPlanWithFoods(
        id=plan.id,
        user_id=plan.user_id,
        name=plan.name,
        is_active=plan.is_active,
        start_date=plan.start_date,
        end_date=plan.end_date,
        target_calories=plan.target_calories,
        target_protein_g=plan.target_protein_g,
        target_carbs_g=plan.target_carbs_g,
        target_fat_g=plan.target_fat_g,
        target_fiber_g=plan.target_fiber_g,
        target_sodium_mg=plan.target_sodium_mg,
        notes=plan.notes,
        created_at=plan.created_at,
        updated_at=plan.updated_at,
        foods=foods_list,
    )
