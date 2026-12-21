"""Recipe and grocery list schemas."""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field


# ---------- Recipes ----------

class RecipeItemIn(BaseModel):
    food_id: UUID
    quantity_g: float = Field(..., gt=0)
    notes: Optional[str] = Field(None, max_length=500)


class RecipeCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    instructions: Optional[str] = Field(None, max_length=10000)
    prep_time_min: Optional[int] = Field(None, ge=0, le=100000)
    cook_time_min: Optional[int] = Field(None, ge=0, le=100000)
    servings: int = Field(1, ge=1, le=100)
    difficulty: str = Field("easy", pattern="^(easy|medium|hard)$")
    image_url: Optional[str] = Field(None, max_length=500)
    is_public: bool = False
    items: list[RecipeItemIn] = Field(default_factory=list)


class RecipeUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    instructions: Optional[str] = Field(None, max_length=10000)
    prep_time_min: Optional[int] = Field(None, ge=0, le=100000)
    cook_time_min: Optional[int] = Field(None, ge=0, le=100000)
    servings: Optional[int] = Field(None, ge=1, le=100)
    difficulty: Optional[str] = Field(None, pattern="^(easy|medium|hard)$")
    image_url: Optional[str] = Field(None, max_length=500)
    is_public: Optional[bool] = None


class RecipeItemRead(BaseModel):
    id: UUID
    food_id: UUID
    quantity_g: float
    position: int
    notes: Optional[str] = None
    food_name: str = ""
    calories_per_100g: float = 0
    protein_g_per_100g: float = 0
    carbs_g_per_100g: float = 0
    fat_g_per_100g: float = 0

    class Config:
        from_attributes = True


class RecipeRead(BaseModel):
    id: UUID
    owner_id: UUID
    name: str
    description: Optional[str] = None
    instructions: Optional[str] = None
    prep_time_min: Optional[int] = None
    cook_time_min: Optional[int] = None
    servings: int
    difficulty: str
    image_url: Optional[str] = None
    is_public: bool
    calories_per_serving: float
    protein_g_per_serving: float
    carbs_g_per_serving: float
    fat_g_per_serving: float
    created_at: datetime
    updated_at: datetime
    owner_name: str = ""
    items: list[RecipeItemRead] = Field(default_factory=list)

    class Config:
        from_attributes = True


# ---------- Grocery lists ----------

class GroceryItemIn(BaseModel):
    food_id: UUID
    quantity_g: float = Field(..., gt=0)


class GroceryListCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    notes: Optional[str] = Field(None, max_length=2000)
    source_recipe_id: Optional[UUID] = None
    items: list[GroceryItemIn] = Field(default_factory=list)


class GroceryListUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    notes: Optional[str] = Field(None, max_length=2000)


class GroceryItemRead(BaseModel):
    id: UUID
    food_id: UUID
    quantity_g: float
    checked: bool
    food_name: str = ""

    class Config:
        from_attributes = True


class GroceryListRead(BaseModel):
    id: UUID
    owner_id: UUID
    name: str
    notes: Optional[str] = None
    source_recipe_id: Optional[UUID] = None
    created_at: datetime
    items: list[GroceryItemRead] = Field(default_factory=list)

    class Config:
        from_attributes = True
