"""Recipe models for the Mobile Backend."""

from sqlalchemy import Column, String, Integer, ForeignKey, Text, Boolean
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import relationship
import uuid

from ..database import Base


class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String(36), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    prep_time_minutes = Column(Integer, default=0)
    cook_time_minutes = Column(Integer, default=0)
    total_time_minutes = Column(Integer, default=0)
    servings = Column(Integer, default=1)
    cuisine_type = Column(String(100), nullable=True)
    meal_type = Column(String(50), nullable=True)
    difficulty = Column(String(50), default="medium")
    is_vegetarian = Column(Boolean, default=True)
    is_vegan = Column(Boolean, default=False)
    is_gluten_free = Column(Boolean, default=False)
    is_dairy_free = Column(Boolean, default=False)
    instructions = Column(Text, nullable=True)
    image_url = Column(String(500), nullable=True)
    nutrition_json = Column(Text, nullable=True)

    ingredients = relationship("RecipeIngredient", back_populates="recipe", cascade="all, delete-orphan")


class RecipeIngredient(Base):
    __tablename__ = "recipe_ingredients"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    recipe_id = Column(PG_UUID(as_uuid=True), ForeignKey("recipes.id", ondelete="CASCADE"), nullable=False)
    food_id = Column(String(36), nullable=True)
    food_name = Column(String(255), nullable=False)
    quantity = Column(__import__('sqlalchemy', fromlist=['Float']).Float, default=0)
    unit = Column(String(50), default="g")
    calories = Column(__import__('sqlalchemy', fromlist=['Float']).Float, default=0)
    protein = Column(__import__('sqlalchemy', fromlist=['Float']).Float, default=0)
    carbs = Column(__import__('sqlalchemy', fromlist=['Float']).Float, default=0)
    fat = Column(__import__('sqlalchemy', fromlist=['Float']).Float, default=0)
    fiber = Column(__import__('sqlalchemy', fromlist=['Float']).Float, default=0)
    notes = Column(Text, nullable=True)
    order = Column(__import__('sqlalchemy', fromlist=['Integer']).Integer, default=1)

    recipe = relationship("Recipe", back_populates="ingredients")