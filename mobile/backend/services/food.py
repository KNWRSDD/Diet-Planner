"""Food service for the Mobile Backend."""

from typing import Optional, List, Tuple
from uuid import UUID
from ..database import SessionLocal
from ..models.food import FoodItem


class FoodService:
    """Handles food database operations."""

    @staticmethod
    def create_food(food_data: dict) -> FoodItem:
        db = SessionLocal()
        try:
            food = FoodItem(**food_data)
            db.add(food)
            db.commit()
            db.refresh(food)
            return food
        finally:
            db.close()

    @staticmethod
    def get_food(food_id: UUID) -> Optional[FoodItem]:
        db = SessionLocal()
        try:
            return db.query(FoodItem).filter(FoodItem.id == food_id).first()
        finally:
            db.close()

    @staticmethod
    def search_foods(search: Optional[str] = None, cuisine: Optional[str] = None,
                     page: int = 1, per_page: int = 20) -> Tuple[List[FoodItem], int]:
        db = SessionLocal()
        try:
            query = db.query(FoodItem)
            if search:
                query = query.filter(FoodItem.name.ilike(f"%{search}%"))
            if cuisine:
                query = query.filter(FoodItem.cuisine_type == cuisine)
            total = query.count()
            offset = (page - 1) * per_page
            foods = query.offset(offset).limit(per_page).all()
            return foods, total
        finally:
            db.close()