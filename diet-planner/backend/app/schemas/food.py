from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID


class FoodCategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)


class FoodCategoryCreate(FoodCategoryBase):
    pass


class FoodCategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)


class FoodCategoryRead(FoodCategoryBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class FoodBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    category_id: Optional[UUID] = None

    # Nutrition per 100g
    calories_per_100g: float = Field(..., ge=0)
    protein_g_per_100g: float = Field(..., ge=0)
    carbs_g_per_100g: float = Field(..., ge=0)
    fat_g_per_100g: float = Field(..., ge=0)
    fiber_g_per_100g: float = Field(..., ge=0)
    sugar_g_per_100g: float = Field(..., ge=0)
    sodium_mg_per_100g: float = Field(..., ge=0)

    # Metadata
    brand: Optional[str] = Field(None, max_length=200)
    barcode: Optional[str] = Field(None, max_length=50)
    serving_size_g: Optional[float] = Field(None, gt=0)
    is_verified: Optional[bool] = False


class FoodCreate(FoodBase):
    pass


class FoodUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    category_id: Optional[UUID] = None
    calories_per_100g: Optional[float] = Field(None, ge=0)
    protein_g_per_100g: Optional[float] = Field(None, ge=0)
    carbs_g_per_100g: Optional[float] = Field(None, ge=0)
    fat_g_per_100g: Optional[float] = Field(None, ge=0)
    fiber_g_per_100g: Optional[float] = Field(None, ge=0)
    sugar_g_per_100g: Optional[float] = Field(None, ge=0)
    sodium_mg_per_100g: Optional[float] = Field(None, ge=0)
    brand: Optional[str] = Field(None, max_length=200)
    barcode: Optional[str] = Field(None, max_length=50)
    serving_size_g: Optional[float] = Field(None, gt=0)
    is_verified: Optional[bool] = None


class FoodRead(FoodBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class FoodWithCategory(FoodRead):
    category_name: Optional[str] = None
