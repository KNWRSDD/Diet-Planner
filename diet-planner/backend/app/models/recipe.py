"""Recipe and grocery list models."""

import enum
import uuid
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum as SQLEnum,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class Difficulty(str, enum.Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"),
                      nullable=False, index=True)

    name = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    instructions = Column(Text, nullable=True)  # newline/numbered steps
    prep_time_min = Column(Integer, nullable=True)
    cook_time_min = Column(Integer, nullable=True)
    servings = Column(Integer, nullable=False, default=1)
    difficulty = Column(SQLEnum(Difficulty), nullable=False, default=Difficulty.EASY)
    image_url = Column(String(500), nullable=True)
    is_public = Column(Boolean, default=False, nullable=False)

    # Aggregated nutrition (per serving), kept in sync on ingredient changes.
    calories_per_serving = Column(Float, nullable=False, default=0)
    protein_g_per_serving = Column(Float, nullable=False, default=0)
    carbs_g_per_serving = Column(Float, nullable=False, default=0)
    fat_g_per_serving = Column(Float, nullable=False, default=0)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc),
                        nullable=False)

    items = relationship("RecipeItem", back_populates="recipe",
                         cascade="all, delete-orphan", order_by="RecipeItem.position")
    owner = relationship("User", foreign_keys=[owner_id])


class RecipeItem(Base):
    __tablename__ = "recipe_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    recipe_id = Column(UUID(as_uuid=True), ForeignKey("recipes.id", ondelete="CASCADE"),
                       nullable=False, index=True)
    food_id = Column(UUID(as_uuid=True), ForeignKey("foods.id", ondelete="CASCADE"),
                     nullable=False)

    quantity_g = Column(Float, nullable=False)
    position = Column(Integer, nullable=False, default=0)
    notes = Column(Text, nullable=True)

    recipe = relationship("Recipe", back_populates="items")
    food = relationship("Food")


class GroceryList(Base):
    __tablename__ = "grocery_lists"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"),
                      nullable=False, index=True)

    name = Column(String(200), nullable=False)
    notes = Column(Text, nullable=True)
    source_recipe_id = Column(UUID(as_uuid=True), ForeignKey("recipes.id",
                                                             ondelete="SET NULL"),
                              nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    items = relationship("GroceryItem", back_populates="grocery_list",
                         cascade="all, delete-orphan")


class GroceryItem(Base):
    __tablename__ = "grocery_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    grocery_list_id = Column(UUID(as_uuid=True),
                             ForeignKey("grocery_lists.id", ondelete="CASCADE"),
                             nullable=False, index=True)
    food_id = Column(UUID(as_uuid=True), ForeignKey("foods.id", ondelete="CASCADE"),
                     nullable=False)

    quantity_g = Column(Float, nullable=False)
    checked = Column(Boolean, default=False, nullable=False)

    grocery_list = relationship("GroceryList", back_populates="items")
    food = relationship("Food")
