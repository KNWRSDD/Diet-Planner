"""Grocery schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID


class GroceryItemCreate(BaseModel):
    diet_plan_id: str
    user_id: str
    name: str
    quantity: float = 0
    unit: str = "g"
    estimated_price: Optional[float] = None
    currency: str = "INR"
    store: Optional[str] = None
    aisle: Optional[str] = None
    category: Optional[str] = None
    notes: Optional[str] = None


class GroceryItemResponse(BaseModel):
    id: UUID
    diet_plan_id: str
    user_id: str
    name: str
    quantity: float
    unit: str
    estimated_price: Optional[float]
    store: Optional[str]
    purchased: bool

    class Config:
        from_attributes = True


class GroceryItemUpdate(BaseModel):
    name: Optional[str] = None
    quantity: Optional[float] = None
    purchased: Optional[bool] = None