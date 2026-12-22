"""Food schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID


class FoodItemBase(BaseModel):
    name: str = Field(..., max_length=200)
    serving_size: int = Field(default=100, ge=1)
    calories: float = Field(default=0.0, ge=0)
    protein: float = Field(default=0.0, ge=0)
    carbs: float = Field(default=0.0, ge=0)
    fat: float = Field(default=0.0, ge=0)
    fiber: float = Field(default=0.0, ge=0)
    sugar: float = Field(default=0.0, ge=0)
    sodium: int = Field(default=0, ge=0)
    calcium: int = Field(default=0, ge=0)
    iron: int = Field(default=0, ge=0)
    vitamin_c: int = Field(default=0, ge=0)
    cuisine_type: Optional[str] = Field(None, max_length=50)
    is_indian_food: bool = False
    is_vegetarian: bool = True
    is_vegan: bool = False


class FoodItemCreate(FoodItemBase):
    pass


class FoodItemResponse(FoodItemBase):
    id: UUID
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True


class FoodItemUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    serving_size: Optional[int] = Field(None, ge=1)
    calories: Optional[float] = Field(None, ge=0)
    protein: Optional[float] = Field(None, ge=0)
    carbs: Optional[float] = Field(None, ge=0)
    fat: Optional[float] = Field(None, ge=0)
    fiber: Optional[float] = Field(None, ge=0)
    sugar: Optional[float] = Field(None, ge=0)
    sodium: Optional[int] = Field(None, ge=0)
    calcium: Optional[int] = Field(None, ge=0)
    iron: Optional[int] = Field(None, ge=0)
    vitamin_c: Optional[int] = Field(None, ge=0)
    cuisine_type: Optional[str] = Field(None, max_length=50)
    is_indian_food: Optional[bool] = None
    is_vegetarian: Optional[bool] = None
    is_vegan: Optional[bool] = None


class FoodSearchResponse(BaseModel):
    items: List[FoodItemResponse]
    total: int
    page: int
    per_page: int
    has_next: bool
    has_prev: bool