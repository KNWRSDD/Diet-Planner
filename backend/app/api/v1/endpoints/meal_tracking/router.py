from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
import uuid
from datetime import date, datetime, timezone

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user
from app.models.user import User
from app.models.meal_tracking import MealEntry
from app.models.food import Food
from app.nutrition.engine import calculate_nutrition_for_food
from app.schemas.meal_tracking import (
    MealEntryCreate, MealEntryUpdate, MealEntryRead, DailyNutritionSummary
)

router = APIRouter()


@router.post("/", response_model=MealEntryRead, status_code=status.HTTP_201_CREATED, tags=["meal-tracking"])
def create_meal_entry(
    entry_in: MealEntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Create a meal entry with nutrition calculated from the food database."""
    # Get food nutrition if food_id is provided
    if entry_in.food_id:
        food = db.query(Food).filter(Food.id == entry_in.food_id).first()
        if not food:
            raise HTTPException(status_code=404, detail="Food not found")

        nutrition = calculate_nutrition_for_food(
            food_calories_per_100g=food.calories_per_100g,
            food_protein_g_per_100g=food.protein_g_per_100g,
            food_carbs_g_per_100g=food.carbs_g_per_100g,
            food_fat_g_per_100g=food.fat_g_per_100g,
            food_fiber_g_per_100g=food.fiber_g_per_100g,
            food_sugar_g_per_100g=food.sugar_g_per_100g,
            food_sodium_mg_per_100g=food.sodium_mg_per_100g,
            quantity_g=entry_in.quantity_g,
        )
    else:
        nutrition = {
            "calories": 0, "protein_g": 0, "carbs_g": 0, "fat_g": 0,
            "fiber_g": 0, "sugar_g": 0, "sodium_mg": 0,
        }

    entry = MealEntry(
        id=uuid.uuid4(),
        user_id=current_user.id,
        food_id=entry_in.food_id,
        food_name=entry_in.food_name,
        meal_type=entry_in.meal_type,
        date=entry_in.date,
        time=datetime.now(timezone.utc),
        quantity_g=entry_in.quantity_g,
        notes=entry_in.notes,
        **nutrition,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


@router.get("/", response_model=List[MealEntryRead], tags=["meal-tracking"])
def list_meal_entries(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    entry_date: Optional[date] = Query(None),
    meal_type: Optional[str] = Query(None),
    date_from: Optional[date] = Query(None),
    date_to: Optional[date] = Query(None),
):
    """List meal entries for the current user."""
    query = db.query(MealEntry).filter(MealEntry.user_id == current_user.id)
    if entry_date:
        query = query.filter(MealEntry.date == entry_date)
    if meal_type:
        query = query.filter(MealEntry.meal_type == meal_type)
    if date_from:
        query = query.filter(MealEntry.date >= date_from)
    if date_to:
        query = query.filter(MealEntry.date <= date_to)

    entries = query.order_by(MealEntry.date.desc(), MealEntry.time.desc()).offset(skip).limit(limit).all()
    return entries


@router.get("/summary", response_model=DailyNutritionSummary, tags=["meal-tracking"])
def get_daily_nutrition_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    summary_date: date = Query(...),
):
    """Get nutrition summary for a specific date."""
    entries = db.query(MealEntry).filter(
        MealEntry.user_id == current_user.id,
        MealEntry.date == summary_date,
    ).all()

    if not entries:
        return DailyNutritionSummary(
            date=summary_date,
            total_calories=0,
            total_protein_g=0,
            total_carbs_g=0,
            total_fat_g=0,
            total_fiber_g=0,
            total_sugar_g=0,
            total_sodium_mg=0,
            by_meal_type={},
        )

    totals = {
        "calories": 0, "protein_g": 0, "carbs_g": 0, "fat_g": 0,
        "fiber_g": 0, "sugar_g": 0, "sodium_mg": 0,
    }
    by_meal_type = {}

    for entry in entries:
        totals["calories"] += entry.calories
        totals["protein_g"] += entry.protein_g
        totals["carbs_g"] += entry.carbs_g
        totals["fat_g"] += entry.fat_g
        totals["fiber_g"] += entry.fiber_g
        totals["sugar_g"] += entry.sugar_g
        totals["sodium_mg"] += entry.sodium_mg

        if entry.meal_type not in by_meal_type:
            by_meal_type[entry.meal_type] = {"calories": 0, "protein_g": 0, "carbs_g": 0, "fat_g": 0}
        by_meal_type[entry.meal_type]["calories"] += entry.calories
        by_meal_type[entry.meal_type]["protein_g"] += entry.protein_g
        by_meal_type[entry.meal_type]["carbs_g"] += entry.carbs_g
        by_meal_type[entry.meal_type]["fat_g"] += entry.fat_g

    return DailyNutritionSummary(
        date=summary_date,
        total_calories=round(totals["calories"], 2),
        total_protein_g=round(totals["protein_g"], 2),
        total_carbs_g=round(totals["carbs_g"], 2),
        total_fat_g=round(totals["fat_g"], 2),
        total_fiber_g=round(totals["fiber_g"], 2),
        total_sugar_g=round(totals["sugar_g"], 2),
        total_sodium_mg=round(totals["sodium_mg"], 2),
        by_meal_type=by_meal_type,
    )


@router.get("/{entry_id}", response_model=MealEntryRead, tags=["meal-tracking"])
def get_meal_entry(
    entry_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a meal entry by ID."""
    entry = db.query(MealEntry).filter(MealEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Meal entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this meal entry")
    return entry


@router.put("/{entry_id}", response_model=MealEntryRead, tags=["meal-tracking"])
def update_meal_entry(
    entry_id: uuid.UUID,
    entry_in: MealEntryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a meal entry."""
    entry = db.query(MealEntry).filter(MealEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Meal entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this meal entry")

    update_data = entry_in.model_dump(exclude_unset=True)

    # Recalculate nutrition if quantity or food changed
    if "quantity_g" in update_data or "food_id" in update_data:
        food_id = update_data.get("food_id", entry.food_id)
        quantity_g = update_data.get("quantity_g", entry.quantity_g)

        if food_id:
            food = db.query(Food).filter(Food.id == food_id).first()
            if not food:
                raise HTTPException(status_code=404, detail="Food not found")
            nutrition = calculate_nutrition_for_food(
                food_calories_per_100g=food.calories_per_100g,
                food_protein_g_per_100g=food.protein_g_per_100g,
                food_carbs_g_per_100g=food.carbs_g_per_100g,
                food_fat_g_per_100g=food.fat_g_per_100g,
                food_fiber_g_per_100g=food.fiber_g_per_100g,
                food_sugar_g_per_100g=food.sugar_g_per_100g,
                food_sodium_mg_per_100g=food.sodium_mg_per_100g,
                quantity_g=quantity_g,
            )
            update_data.update(nutrition)

    for field, value in update_data.items():
        setattr(entry, field, value)

    db.commit()
    db.refresh(entry)
    return entry


@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["meal-tracking"])
def delete_meal_entry(
    entry_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Delete a meal entry."""
    entry = db.query(MealEntry).filter(MealEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Meal entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this meal entry")

    db.delete(entry)
    db.commit()
    return None