"""Food models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Boolean, Integer, Float, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from enum import Enum

from ..database import Base


class IndianCuisine(str, Enum):
    NORTH_INDIAN = "north_indian"
    SOUTH_INDIAN = "south_indian"
    EAST_INDIAN = "east_indian"
    WEST_INDIAN = "west_indian"
    GUJARATI = "gujarati"
    PUNJABI = "punjabi"
    MAHARASHTRIAN = "maharashtrian"
    BENGALI = "bengali"
    KERALA = "kerala"
    ORISSA = "orissa"
    DELHI = "delhi"
    MUMBAI = "mumbai"


class FoodItem(Base):
    """Base food item model."""
    __tablename__ = "food_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False)
    serving_size = Column(Integer, default=100)  # in grams
    calories = Column(Float, default=0.0)
    protein = Column(Float, default=0.0)  # in grams
    carbs = Column(Float, default=0.0)  # in grams
    fat = Column(Float, default=0.0)  # in grams
    fiber = Column(Float, default=0.0)  # in grams
    sugar = Column(Float, default=0.0)  # in grams
    sodium = Column(Integer, default=0)  # in mg
    calcium = Column(Integer, default=0)  # in mg
    iron = Column(Integer, default=0)  # in mg
    vitamin_c = Column(Integer, default=0)  # in mg
    cuisine_type = Column(String(50), nullable=True)
    is_indian_food = Column(Boolean, default=False)
    is_vegetarian = Column(Boolean, default=True)
    is_vegan = Column(Boolean, default=False)

    # Search optimization fields
    searchable_tags = Column(String(500), nullable=True)  # comma-separated tags

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self) -> str:
        return f"<FoodItem(id={self.id}, name={self.name})>"

    @property
    def nutrition(self):
        """Return nutrition information as a dictionary."""
        return {
            "calories": self.calories,
            "protein": self.protein,
            "carbs": self.carbs,
            "fat": self.fat,
            "fiber": self.fiber,
            "sugar": self.sugar,
            "sodium": self.sodium,
            "calcium": self.calcium,
            "iron": self.iron,
            "vitamin_c": self.vitamin_c,
        }


class IndianFood(Base):
    """Indian food specific model with regional variations."""
    __tablename__ = "indian_foods"

    id = Column(UUID(as_uuid=True), ForeignKey("food_items.id"), primary_key=True)
    region = Column(String(50), nullable=False)  # matches IndianCuisine enum
    dish_type = Column(String(50), nullable=True)  # main_course, snack, dessert, etc.
    cooking_method = Column(String(100), nullable=True)  # curry, fry, bake, steam, etc.
    spice_level = Column(String(20), default="medium")  # mild, medium, hot, very_hot
    is_main_dish = Column(Boolean, default=True)
    is_dessert = Column(Boolean, default=False)
    is_snack = Column(Boolean, default=False)
    ingredients_json = Column(String, nullable=True)  # JSON string of ingredients

    food_item = relationship("FoodItem", backref="indian_food_detail")

    def __repr__(self) -> str:
        return f"<IndianFood(id={self.id}, region={self.region})>"