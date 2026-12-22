"""Diet Plan schemas for automatic and manual diet planning."""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date, datetime
from uuid import UUID
from app.models.diet_plan import DietPlan


class DietPlanBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    is_active: Optional[bool] = True
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    target_calories: int = Field(..., ge=0)
    target_protein_g: int = Field(..., ge=0)
    target_carbs_g: int = Field(..., ge=0)
    target_fat_g: int = Field(..., ge=0)
    target_fiber_g: Optional[int] = Field(None, ge=0)
    target_sodium_mg: Optional[int] = Field(None, ge=0)
    notes: Optional[str] = Field(None, max_length=1000)


class DietPlanCreate(DietPlanBase):
    pass


class DietPlanUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    is_active: Optional[bool] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    target_calories: Optional[int] = Field(None, ge=0)
    target_protein_g: Optional[int] = Field(None, ge=0)
    target_carbs_g: Optional[int] = Field(None, ge=0)
    target_fat_g: Optional[int] = Field(None, ge=0)
    target_fiber_g: Optional[int] = Field(None, ge=0)
    target_sodium_mg: Optional[int] = Field(None, ge=0)
    notes: Optional[str] = Field(None, max_length=1000)


class DietPlanRead(DietPlanBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DietPlanFoodItem(BaseModel):
    food_id: UUID
    meal_type: str = Field(..., max_length=50)  # breakfast, lunch, dinner, snack
    quantity_g: float = Field(..., gt=0)
    notes: Optional[str] = None


class DietPlanWithFoods(DietPlanRead):
    foods: List[DietPlanFoodItem] = []
