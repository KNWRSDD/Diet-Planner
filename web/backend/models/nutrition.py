"""Nutrition models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Float, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class NutritionGoal(Base):
    """User's nutrition goal settings."""
    __tablename__ = "nutrition_goals"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)
    height = Column(Float, nullable=False)  # in cm
    weight = Column(Float, nullable=False)  # in kg
    activity_level = Column(String(20), nullable=False)  # sedentary, light, moderate, active, very_active
    goal_type = Column(String(50), nullable=False)  # weight_loss, muscle_gain, maintenance, health_focus
    desired_weight = Column(Float, nullable=True)
    duration_weeks = Column(Integer, nullable=True)
    bmr = Column(Float, nullable=True)  # Basal Metabolic Rate
    tdee = Column(Float, nullable=True)  # Total Daily Energy Expenditure

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self) -> str:
        return f"<NutritionGoal(user_id={self.user_id}, goal_type={self.goal_type})>"


class DailyNutritionPlan(Base):
    """Calculated daily nutrition plan."""
    __tablename__ = "daily_nutrition_plans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    nutrition_goal_id = Column(UUID(as_uuid=True), ForeignKey("nutrition_goals.id"), nullable=False)
    calories = Column(Float, nullable=False)
    protein = Column(Float, nullable=False)  # in grams
    carbs = Column(Float, nullable=False)  # in grams
    fat = Column(Float, nullable=False)  # in grams
    fiber = Column(Float, nullable=False)  # in grams

    # Macro ratios
    protein_ratio = Column(Float, nullable=True)
    carb_ratio = Column(Float, nullable=True)
    fat_ratio = Column(Float, nullable=True)

    calculated_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self) -> str:
        return f"<DailyNutritionPlan(user_id={self.user_id}, calories={self.calories})>"