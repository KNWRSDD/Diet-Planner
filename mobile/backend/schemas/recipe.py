"""Recipe schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID


class RecipeIngredientCreate(BaseModel):
    food_id: Optional[str] = None
    food_name: str
    quantity: float = 0
    unit: str = "g"
    calories: float = 0
    protein: float = 0
    carbs: float = 0
    fat: float = 0
    fiber: float = 0
    notes: Optional[str] = None
    order: int = 1


class RecipeCreate(BaseModel):
    user_id: str
    name: str
    description: Optional[str] = None
    prep_time_minutes: int = 0
    cook_time_minutes: int = 0
    total_time_minutes: int = 0
    servings: int = 1
    cuisine_type: Optional[str] = None
    meal_type: Optional[str] = None
    difficulty: str = "medium"
    is_vegetarian: bool = True
    is_vegan: bool = False
    is_gluten_free: bool = False
    is_dairy_free: bool = False
    instructions: Optional[str] = None
    image_url: Optional[str] = None
    ingredients: List[RecipeIngredientCreate] = []


class RecipeResponse(BaseModel):
    id: UUID
    user_id: str
    name: str
    description: Optional[str]
    servings: int
    cuisine_type: Optional[str]

    class Config:
        from_attributes = True


class RecipeUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    difficulty: Optional[str] = None
    is_vegetarian: Optional[bool] = None
    is_vegan: Optional[bool] = None