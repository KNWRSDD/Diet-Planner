"""Food service for the Web Backend."""

from typing import List, Optional, Tuple
from uuid import UUID
from ..database import SessionLocal
from ..models.food import FoodItem


class FoodService:
    """Handles food database operations."""

    @staticmethod
    def create_food(name: str, serving_size: int = 100, calories: float = 0.0,
                    protein: float = 0.0, carbs: float = 0.0, fat: float = 0.0,
                    fiber: float = 0.0, sugar: float = 0.0, sodium: int = 0,
                    calcium: int = 0, iron: int = 0, vitamin_c: int = 0,
                    cuisine_type: Optional[str] = None, is_indian_food: bool = False,
                    is_vegetarian: bool = True, is_vegan: bool = False) -> FoodItem:
        db = SessionLocal()
        try:
            food = FoodItem(
                name=name,
                serving_size=serving_size,
                calories=calories,
                protein=protein,
                carbs=carbs,
                fat=fat,
                fiber=fiber,
                sugar=sugar,
                sodium=sodium,
                calcium=calcium,
                iron=iron,
                vitamin_c=vitamin_c,
                cuisine_type=cuisine_type,
                is_indian_food=is_indian_food,
                is_vegetarian=is_vegetarian,
                is_vegan=is_vegan,
            )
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