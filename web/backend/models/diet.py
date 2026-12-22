"""Diet plan models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Float, Boolean, JSON, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class DietPlan(Base):
    """Main diet plan model."""
    __tablename__ = "diet_plans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    plan_name = Column(String(200), nullable=False)
    generated_date = Column(DateTime(timezone=True), server_default=func.now())
    start_date = Column(DateTime(timezone=True), nullable=True)
    end_date = Column(DateTime(timezone=True), nullable=True)

    # Nutrition summary
    total_calories = Column(Float, default=0.0)

    # Plan metadata
    is_active = Column(Boolean, default=True)
    is_public = Column(Boolean, default=False)
    ai_generated = Column(Boolean, default=True)

    # JSON storage for flexible data
    nutrition_summary_json = Column(String, nullable=True)
    meals_json = Column(String, nullable=True)
    shopping_list_json = Column(String, nullable=True)
    grocery_list_json = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", back_populates="diet_plans")
    meals = relationship("MealItem", back_populates="diet_plan")
    grocery_items = relationship("GroceryItem", back_populates="diet_plan")

    def __repr__(self) -> str:
        return f"<DietPlan(id={self.id}, user_id={self.user_id})>"


class MealItem(Base):
    """Individual meal item within a diet plan."""
    __tablename__ = "meal_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    diet_plan_id = Column(UUID(as_uuid=True), ForeignKey("diet_plans.id"), nullable=False)

    meal_type = Column(String(50), nullable=False)  # breakfast, lunch, dinner, snack
    meal_sequence = Column(Integer, default=1)  # order of meals in day

    # Meal details stored as JSON
    title = Column(String(200), nullable=True)
    description = Column(String, nullable=True)
    foods_json = Column(String, nullable=True)  # JSON array of food items

    # Nutrition totals
    total_calories = Column(Float, default=0.0)
    total_protein = Column(Float, default=0.0)
    total_carbs = Column(Float, default=0.0)
    total_fat = Column(Float, default=0.0)
    total_fiber = Column(Float, default=0.0)

    diet_plan = relationship("DietPlan", back_populates="meals")

    def __repr__(self) -> str:
        return f"<MealItem(diet_plan_id={self.diet_plan_id}, meal_type={self.meal_type})>"