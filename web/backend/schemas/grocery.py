"""Grocery item schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID


class GroceryItemCreate(BaseModel):
    name: str = Field(..., max_length=200)
    quantity: float = Field(..., gt=0)
    unit: Optional[str] = Field(None, max_length=50)
    estimated_price: Optional[float] = Field(None, ge=0)
    currency: str = Field(default="INR")
    store: Optional[str] = Field(None, max_length=100)
    aisle: Optional[str] = Field(None, max_length=50)
    category: Optional[str] = Field(None, max_length=50)
    notes: Optional[str] = None


class GroceryItemResponse(BaseModel):
    id: UUID
    diet_plan_id: UUID
    user_id: UUID
    name: str
    quantity: float
    unit: Optional[str]
    estimated_price: Optional[float]
    currency: str
    store: Optional[str]
    aisle: Optional[str]
    category: Optional[str]
    purchased: bool
    notes: Optional[str]

    class Config:
        from_attributes = True


class GroceryItemUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    quantity: Optional[float] = Field(None, gt=0)
    unit: Optional[str] = Field(None, max_length=50)
    estimated_price: Optional[float] = Field(None, ge=0)
    store: Optional[str] = Field(None, max_length=100)
    category: Optional[str] = Field(None, max_length=50)
    purchased: Optional[bool] = None
    notes: Optional[str] = None