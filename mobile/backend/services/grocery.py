"""Grocery service for the Mobile Backend."""

from typing import List, Optional
from uuid import UUID
from ..database import SessionLocal
from ..models.grocery import GroceryItem


class GroceryService:
    """Handles grocery list operations."""

    @staticmethod
    def create_grocery_item(diet_plan_id: str, user_id: str,
                           name: str, quantity: float, unit: str = "",
                           estimated_price: Optional[float] = None,
                           store: Optional[str] = None,
                           category: Optional[str] = None,
                           notes: Optional[str] = None) -> GroceryItem:
        db = SessionLocal()
        try:
            item = GroceryItem(
                diet_plan_id=diet_plan_id,
                user_id=user_id,
                name=name,
                quantity=quantity,
                unit=unit,
                estimated_price=estimated_price,
                store=store,
                category=category,
                notes=notes,
            )
            db.add(item)
            db.commit()
            db.refresh(item)
            return item
        finally:
            db.close()

    @staticmethod
    def get_grocery_items(diet_plan_id: str, user_id: str) -> List[GroceryItem]:
        db = SessionLocal()
        try:
            return db.query(GroceryItem).filter(
                GroceryItem.diet_plan_id == diet_plan_id,
                GroceryItem.user_id == user_id
            ).all()
        finally:
            db.close()

    @staticmethod
    def update_grocery_item(item_id: UUID, updates: dict) -> Optional[GroceryItem]:
        db = SessionLocal()
        try:
            item = db.query(GroceryItem).filter(GroceryItem.id == item_id).first()
            if not item:
                return None
            for key, value in updates.items():
                if hasattr(item, key):
                    setattr(item, key, value)
            db.commit()
            db.refresh(item)
            return item
        finally:
            db.close()