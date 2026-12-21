"""Meal Tracking schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date
from uuid import UUID


class MealEntryBase(BaseModel):
    food_id: Optional[UUID] = None
    food_name: str = Field(..., min_length=1, max_length=200)
    meal_type: str = Field(..., max_length=50)
    date: date
    quantity_g: float = Field(..., gt=0)
    notes: Optional[str] = Field(None, max_length=1000)


class MealEntryCreate(MealEntryBase):
    pass


class MealEntryUpdate(BaseModel):
    food_id: Optional[UUID] = None
    food_name: Optional[str] = Field(None, min_length=1, max_length=200)
    meal_type: Optional[str] = Field(None, max_length=50)
    date: Optional[date] = None
    quantity_g: Optional[float] = Field(None, gt=0)
    notes: Optional[str] = Field(None, max_length=1000)


class MealEntryRead(MealEntryBase):
    id: UUID
    user_id: UUID
    time: datetime
    calories: float
    protein_g: float
    carbs_g: float
    fat_g: float
    fiber_g: float
    sugar_g: float
    sodium_mg: float
    created_at: datetime

    class Config:
        from_attributes = True


class DailyNutritionSummary(BaseModel):
    """Summary of nutrition intake for a specific date."""
    date: date
    total_calories: float
    total_protein_g: float
    total_carbs_g: float
    total_fat_g: float
    total_fiber_g: float
    total_sugar_g: float
    total_sodium_mg: float
    by_meal_type: dict
