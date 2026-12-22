"""Grocery list routes for the Web Backend."""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List

from ..database import get_db
from ..services.grocery import GroceryService

router = APIRouter()


@router.post("/", response_model=dict)
def create_grocery_item(grocery_data: Dict[str, Any]):
    """Create a grocery item."""
    item = GroceryService.create_grocery_item(
        diet_plan_id=grocery_data.get("diet_plan_id", ""),
        user_id=grocery_data.get("user_id", "placeholder"),
        name=grocery_data.get("name", ""),
        quantity=grocery_data.get("quantity", 0),
        unit=grocery_data.get("unit", ""),
        estimated_price=grocery_data.get("estimated_price"),
        store=grocery_data.get("store"),
        category=grocery_data.get("category"),
        notes=grocery_data.get("notes"),
    )
    return {
        "success": True,
        "data": {
            "id": str(item.id),
            "name": item.name,
        }
    }


@router.get("/plan/{diet_plan_id}", response_model=dict)
def get_grocery_list(diet_plan_id: str, user_id: str):
    """Get grocery list for a diet plan."""
    items = GroceryService.get_grocery_items(diet_plan_id, user_id)
    return {
        "success": True,
        "data": {
            "items": [
                {
                    "id": str(item.id),
                    "name": item.name,
                    "quantity": item.quantity,
                    "unit": item.unit,
                    "estimated_price": item.estimated_price,
                    "store": item.store,
                    "purchased": item.purchased,
                } for item in items
            ]
        }
    }


@router.put("/update", response_model=dict)
def update_grocery_items(updates: Dict[str, Any]):
    """Update grocery items."""
    item_ids = updates.get("item_ids", [])
    updates_data = updates.get("updates", {})
    # Simplified - would iterate over items
    return {
        "success": True,
        "message": "Grocery list updated",
    }