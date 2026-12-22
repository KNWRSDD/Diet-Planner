"""Grocery routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from uuid import UUID

from ...services.grocery import GroceryService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


class GroceryItemCreate(BaseModel):
    name: str
    quantity: float
    unit: str = ""
    estimated_price: Optional[float] = None
    store: Optional[str] = None
    category: Optional[str] = None
    notes: Optional[str] = None


class GroceryItemUpdate(BaseModel):
    name: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    estimated_price: Optional[float] = None
    store: Optional[str] = None
    category: Optional[str] = None
    notes: Optional[str] = None


@router.post("")
def create_grocery_item(item: GroceryItemCreate, current: User = Depends(get_current_user)):
    created = GroceryService.create_grocery_item(
        diet_plan_id="",
        user_id=str(current.id),
        name=item.name,
        quantity=item.quantity,
        unit=item.unit,
        estimated_price=item.estimated_price,
        store=item.store,
        category=item.category,
        notes=item.notes,
    )
    return {
        "id": str(created.id),
        "name": created.name,
        "quantity": created.quantity,
        "unit": created.unit,
        "category": created.category,
    }


@router.get("/plan/{diet_plan_id}")
def get_grocery_items(diet_plan_id: str, current: User = Depends(get_current_user)):
    items = GroceryService.get_grocery_items(diet_plan_id=diet_plan_id, user_id=str(current.id))
    return {
        "items": [
            {
                "id": str(i.id),
                "name": i.name,
                "quantity": i.quantity,
                "unit": i.unit,
                "estimated_price": i.estimated_price,
                "store": i.store,
                "category": i.category,
                "notes": i.notes,
            }
            for i in items
        ]
    }


@router.put("/update")
def update_grocery_item(item_id: str, updates: GroceryItemUpdate, current: User = Depends(get_current_user)):
    item = GroceryService.update_grocery_item(
        UUID(item_id),
        updates.model_dump(exclude_unset=True),
    )
    if not item:
        raise HTTPException(status_code=404, detail="Grocery item not found")
    return {
        "id": str(item.id),
        "name": item.name,
        "quantity": item.quantity,
        "unit": item.unit,
    }