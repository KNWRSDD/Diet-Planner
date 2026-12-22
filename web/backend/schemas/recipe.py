"""Recipe schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID


class RecipeIngredientCreate(BaseModel):
    food_id: Optional[UUID] = None
    food_name: str = Field(..., max_length=200)
    quantity: float = Field(..., gt=0)
    unit: Optional[str] = Field(None, max_length=50)
    calories: float = Field(default=0.0, ge=0)
    protein: float = Field(default=0.0, ge=0)
    carbs: float = Field(default=0.0, ge=0)
    fat: float = Field(default=0.0, ge=0)
    fiber: float = Field(default=0.0, ge=0)
    notes: Optional[str] = None
    order: int = Field(default=1)


class RecipeCreate(BaseModel):
    name: str = Field(..., max_length=200)
    description: Optional[str] = None
    prep_time_minutes: int = Field(default=0, ge=0)
    cook_time_minutes: int = Field(default=0, ge=0)
    total_time_minutes: int = Field(default=0, ge=0)
    servings: int = Field(default=1, ge=1)
    cuisine_type: Optional[str] = Field(None, max_length=50)
    meal_type: Optional[str] = Field(None, max_length=50)
    difficulty: str = Field(default="medium")
    is_vegetarian: bool = True
    is_vegan: bool = False
    is_gluten_free: bool = False
    is_dairy_free: bool = False
    instructions: Optional[str] = None
    image_url: Optional[str] = None
    ingredients: List[RecipeIngredientCreate] = []


class RecipeResponse(BaseModel):
    id: UUID
    user_id: UUID
    name: str
    description: Optional[str]
    prep_time_minutes: int
    cook_time_minutes: int
    total_time_minutes: int
    servings: int
    cuisine_type: Optional[str]
    meal_type: Optional[str]
    difficulty: str
    is_vegetarian: bool
    is_vegan: bool
    is_gluten_free: bool
    is_dairy_free: bool
    instructions: Optional[str]
    image_url: Optional[str]
    ingredients: List[RecipeIngredientCreate] = []

    class Config:
        from_attributes = True


class RecipeUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = None
    instructions: Optional[str] = None
    image_url: Optional[str] = None