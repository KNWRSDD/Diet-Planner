import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Integer, ForeignKey, DateTime, Enum as SQLEnum, Text, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import enum

from app.core.database import Base

class FoodCategory(Base):
    __tablename__ = "food_categories"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    foods = relationship("Food", back_populates="category")

class Food(Base):
    __tablename__ = "foods"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String(200), nullable=False, index=True)
    category_id = Column(UUID(as_uuid=True), ForeignKey("food_categories.id", ondelete="SET NULL"), nullable=True)

    # Nutrition per 100g
    calories_per_100g = Column(Float, nullable=False, default=0)
    protein_g_per_100g = Column(Float, nullable=False, default=0)
    carbs_g_per_100g = Column(Float, nullable=False, default=0)
    fat_g_per_100g = Column(Float, nullable=False, default=0)
    fiber_g_per_100g = Column(Float, nullable=False, default=0)
    sugar_g_per_100g = Column(Float, nullable=False, default=0)
    sodium_mg_per_100g = Column(Float, nullable=False, default=0)

    # Metadata
    brand = Column(String(200), nullable=True)
    barcode = Column(String(50), nullable=True, unique=True)
    serving_size_g = Column(Float, nullable=True)  # typical serving size in grams
    is_verified = Column(Boolean, default=False, nullable=False)  # verified by admin/nutritionist
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    category = relationship("FoodCategory", back_populates="foods")
    used_in_plans = relationship("DietPlan", secondary="diet_plan_foods", back_populates="foods")

class Ingredient(Base):
    __tablename__ = "ingredients"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    food_id = Column(UUID(as_uuid=True), ForeignKey("foods.id", ondelete="CASCADE"), nullable=False)
    quantity_g = Column(Float, nullable=False)  # quantity in grams
    notes = Column(Text, nullable=True)

    food = relationship("Food")
