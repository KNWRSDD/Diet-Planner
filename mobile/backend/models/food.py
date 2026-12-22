"""Food models for the Mobile Backend."""

from sqlalchemy import Column, String, Boolean, Text, Float, ForeignKey
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, ARRAY
from sqlalchemy.orm import relationship
import uuid

from ..database import Base


class FoodItem(Base):
    __tablename__ = "food_items"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False, index=True)
    serving_size = Column(String(100), default="100g")
    calories = Column(Float, default=0)
    protein = Column(Float, default=0)
    carbs = Column(Float, default=0)
    fat = Column(Float, default=0)
    fiber = Column(Float, default=0)
    sugar = Column(Float, default=0)
    sodium = Column(Float, default=0)
    calcium = Column(Float, default=0)
    iron = Column(Float, default=0)
    vitamin_c = Column(Float, default=0)
    cuisine_type = Column(String(100), nullable=True)
    is_indian_food = Column(Boolean, default=False)
    is_vegetarian = Column(Boolean, default=True)
    is_vegan = Column(Boolean, default=False)
    searchable_tags = Column(ARRAY(String), nullable=True)
    created_at = Column(__import__('sqlalchemy', fromlist=['DateTime']).DateTime, default=__import__('datetime').datetime.utcnow)


class IndianFood(Base):
    __tablename__ = "indian_foods"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    dish_name = Column(String(255), nullable=False)
    region = Column(String(100), nullable=True)
    cuisine_type = Column(String(100), nullable=True)
    calories = Column(Float, default=0)
    protein = Column(Float, default=0)
    carbs = Column(Float, default=0)
    fat = Column(Float, default=0)
    fiber = Column(Float, default=0)
    serving_size = Column(String(100), default="100g")
    is_vegetarian = Column(Boolean, default=True)
    is_vegan = Column(Boolean, default=False)