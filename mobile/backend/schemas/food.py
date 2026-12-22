"""Food schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List, Generic, TypeVar
from uuid import UUID
import enum

T = TypeVar("T")
from uuid import UUID


class FoodItemBase(BaseModel):
    name: str
    serving_size: str = "100g"
    calories: float = 0
    protein: float = 0
    carbs: float = 0
    fat: float = 0
    fiber: float = 0
    sugar: float = 0
    sodium: float = 0
    calcium: float = 0
    iron: float = 0
    vitamin_c: float = 0
    cuisine_type: Optional[str] = None
    is_indian_food: bool = False
    is_vegetarian: bool = True
    is_vegan: bool = False


class FoodItemCreate(FoodItemBase):
    pass


class FoodItemResponse(FoodItemBase):
    id: UUID

    class Config:
        from_attributes = True


class FoodItemUpdate(BaseModel):
    name: Optional[str] = None
    calories: Optional[float] = None
    protein: Optional[float] = None
    carbs: Optional[float] = None
    fat: Optional[float] = None


class IndianCuisine(str, enum.Enum):
    NORTH_INDIAN = "north_indian"
    SOUTH_INDIAN = "south_indian"
    EAST_INDIAN = "east_indian"
    WEST_INDIAN = "west_indian"


# Alias for backward compatibility with API imports
FoodItem = FoodItemResponse


class FoodSearchResponse(BaseModel):
    items: List[FoodItemResponse]
    total: int
    page: int
    per_page: int
    has_next: bool
    has_prev: bool


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response wrapper."""
    items: List[T]
    total: int
    page: int
    per_page: int
    has_next: bool
    has_prev: bool