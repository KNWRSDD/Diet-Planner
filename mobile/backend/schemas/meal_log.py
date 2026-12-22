"""Meal log schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
import enum


class MealType(str, enum.Enum):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"
    DESSERT = "dessert"


class GoalType(str, enum.Enum):
    WEIGHT_LOSS = "weight_loss"
    MUSCLE_GAIN = "muscle_gain"
    MAINTENANCE = "maintenance"
    HEALTH_FOCUS = "health_focus"


class MealEntryCreate(BaseModel):
    food_id: Optional[str] = None
    food_name: str
    quantity: float = 0
    unit: str = "g"
    serving_size: float = 100
    calories: float = 0
    protein: float = 0
    carbs: float = 0
    fat: float = 0
    fiber: float = 0
    sugar: float = 0
    sodium: float = 0


class MealLogCreate(BaseModel):
    user_id: str
    meal_type: str = Field(pattern="^(breakfast|lunch|dinner|snack|dessert)$")
    foods: List[MealEntryCreate] = []
    notes: Optional[str] = None


class MealEntryResponse(BaseModel):
    id: UUID
    food_name: str
    quantity: float
    unit: str
    calories: float
    protein: float
    carbs: float
    fat: float

    class Config:
        from_attributes = True


class MealLogResponse(BaseModel):
    id: UUID
    date: str
    meal_type: str
    total_calories: float
    total_protein: float
    total_carbs: float
    total_fat: float

    class Config:
        from_attributes = True