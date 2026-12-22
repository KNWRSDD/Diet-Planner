"""Recipe models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Float, Boolean, JSON, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class Recipe(Base):
    """User-created recipe model."""
    __tablename__ = "recipes"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    name = Column(String(200), nullable=False)
    description = Column(String, nullable=True)

    # Timing info
    prep_time_minutes = Column(Integer, default=0)
    cook_time_minutes = Column(Integer, default=0)
    total_time_minutes = Column(Integer, default=0)

    # Serving info
    servings = Column(Integer, default=1)

    # Categorization
    cuisine_type = Column(String(50), nullable=True)
    meal_type = Column(String(50), nullable=True)  # breakfast, lunch, dinner, snack, dessert
    difficulty = Column(String(20), default="medium")  # easy, medium, hard

    # Dietary attributes
    is_vegetarian = Column(Boolean, default=True)
    is_vegan = Column(Boolean, default=False)
    is_gluten_free = Column(Boolean, default=False)
    is_dairy_free = Column(Boolean, default=False)

    # Instructions and metadata
    instructions = Column(String, nullable=True)
    image_url = Column(String, nullable=True)

    # Nutrition summary (calculated from ingredients)
    nutrition_json = Column(String, nullable=True)  # JSON object with totals

    # For search indexing
    searchable_tags = Column(String(500), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", backref="recipes")
    ingredients = relationship("RecipeIngredient", back_populates="recipe", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Recipe(id={self.id}, name={self.name})>"


class RecipeIngredient(Base):
    """Individual ingredient within a recipe."""
    __tablename__ = "recipe_ingredients"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    recipe_id = Column(UUID(as_uuid=True), ForeignKey("recipes.id"), nullable=False)

    # Ingredient reference (optional - for known foods)
    food_id = Column(UUID(as_uuid=True), nullable=True)
    food_name = Column(String(200), nullable=False)

    # Quantity
    quantity = Column(Float, nullable=False)
    unit = Column(String(50), nullable=True)

    # Nutrition per unit
    calories = Column(Float, default=0.0)
    protein = Column(Float, default=0.0)
    carbs = Column(Float, default=0.0)
    fat = Column(Float, default=0.0)
    fiber = Column(Float, default=0.0)

    # Notes
    notes = Column(String, nullable=True)
    order = Column(Integer, default=1)

    recipe = relationship("Recipe", back_populates="ingredients")

    def __repr__(self) -> str:
        return f"<RecipeIngredient(recipe_id={self.recipe_id}, food_name={self.food_name})>"