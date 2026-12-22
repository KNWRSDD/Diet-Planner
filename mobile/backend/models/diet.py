"""Diet plan models for the Mobile Backend."""

from sqlalchemy import Column, String, Float, Boolean, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from ..database import Base


class DietPlan(Base):
    __tablename__ = "diet_plans"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String(36), nullable=False, index=True)
    plan_name = Column(String(255), nullable=False)
    total_calories = Column(Float, default=0)
    ai_generated = Column(Boolean, default=True)
    is_active = Column(Boolean, default=True)
    start_date = Column(DateTime, nullable=True)
    end_date = Column(DateTime, nullable=True)
    generated_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    nutrition_summary = Column(__import__('sqlalchemy', fromlist=['Text']).Text, nullable=True)
    meals = Column(__import__('sqlalchemy', fromlist=['Text']).Text, nullable=True)
    shopping_list = Column(__import__('sqlalchemy', fromlist=['Text']).Text, nullable=True)
    grocery_list = Column(__import__('sqlalchemy', fromlist=['Text']).Text, nullable=True)

    meal_items = relationship("MealItem", back_populates="diet_plan", cascade="all, delete-orphan")


class MealItem(Base):
    __tablename__ = "meal_items"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    diet_plan_id = Column(PG_UUID(as_uuid=True), ForeignKey("diet_plans.id", ondelete="CASCADE"), nullable=False)
    meal_type = Column(String(50), nullable=False)
    meal_sequence = Column(Integer, default=1)
    title = Column(String(255), nullable=False)
    total_calories = Column(Float, default=0)
    total_protein = Column(Float, default=0)
    total_carbs = Column(Float, default=0)
    total_fat = Column(Float, default=0)
    total_fiber = Column(Float, default=0)

    diet_plan = relationship("DietPlan", back_populates="meal_items")