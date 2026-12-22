"""Nutrition models for the Mobile Backend."""

from sqlalchemy import Column, String, Float, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from ..database import Base


class NutritionGoal(Base):
    __tablename__ = "nutrition_goals"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String(36), nullable=False, index=True)
    age = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)
    height = Column(Float, nullable=False)
    weight = Column(Float, nullable=False)
    activity_level = Column(String(50), nullable=False)
    goal_type = Column(String(50), nullable=False)
    desired_weight = Column(Float, nullable=True)
    duration_weeks = Column(Integer, nullable=True)
    bmr = Column(Float, nullable=True)
    tdee = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    daily_plan = relationship("DailyNutritionPlan", back_populates="nutrition_goal", uselist=False, cascade="all, delete-orphan")


class DailyNutritionPlan(Base):
    __tablename__ = "daily_nutrition_plans"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String(36), nullable=False, index=True)
    nutrition_goal_id = Column(String(36), ForeignKey("nutrition_goals.id", ondelete="CASCADE"), nullable=False)
    calories = Column(Float, nullable=False)
    protein = Column(Float, nullable=False)
    carbs = Column(Float, nullable=False)
    fat = Column(Float, nullable=False)
    fiber = Column(Float, nullable=False)
    protein_ratio = Column(Float, nullable=True)
    carb_ratio = Column(Float, nullable=True)
    fat_ratio = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    nutrition_goal = relationship("NutritionGoal", back_populates="daily_plan")