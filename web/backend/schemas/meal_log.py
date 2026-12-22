"""Meal log schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime


class MealEntryCreate(BaseModel):
    food_id: Optional[UUID] = None
    food_name: str = Field(..., max_length=200)
    quantity: float = Field(..., gt=0)
    unit: Optional[str] = Field(None, max_length=50)
    serving_size: int = Field(default=100)
    calories: float = Field(default=0.0, ge=0)
    protein: float = Field(default=0.0, ge=0)
    carbs: float = Field(default=0.0, ge=0)
    fat: float = Field(default=0.0, ge=0)
    fiber: float = Field(default=0.0, ge=0)
    sugar: float = Field(default=0.0, ge=0)
    sodium: int = Field(default=0, ge=0)


class MealLogCreate(BaseModel):
    date: datetime
    meal_type: str = Field(..., pattern="^(breakfast|lunch|dinner|snack|dessert)$")
    foods: List[MealEntryCreate]
    notes: Optional[str] = None


class MealEntryResponse(BaseModel):
    id: UUID
    meal_log_id: UUID
    food_id: Optional[UUID]
    food_name: str
    quantity: float
    unit: Optional[str]
    serving_size: int
    calories: float
    protein: float
    carbs: float
    fat: float
    fiber: float
    sugar: float
    sodium: int

    class Config:
        from_attributes = True


class MealLogResponse(BaseModel):
    id: UUID
    user_id: UUID
    date: datetime
    meal_type: str
    total_calories: float
    total_protein: float
    total_carbs: float
    total_fat: float
    total_fiber: float
    notes: Optional[str]
    is_compliant: str
    entries: List[MealEntryResponse] = []

    class Config:
        from_attributes = True