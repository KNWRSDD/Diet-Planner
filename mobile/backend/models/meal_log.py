"""Meal log models for the Mobile Backend."""

from sqlalchemy import Column, String, Float, ForeignKey, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime

from ..database import Base


class MealLog(Base):
    __tablename__ = "meal_logs"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String(36), nullable=False, index=True)
    date = Column(DateTime, nullable=False)
    meal_type = Column(String(50), nullable=False)
    total_calories = Column(Float, default=0)
    total_protein = Column(Float, default=0)
    total_carbs = Column(Float, default=0)
    total_fat = Column(Float, default=0)
    total_fiber = Column(Float, default=0)
    notes = Column(Text, nullable=True)
    is_compliant = Column(__import__('sqlalchemy', fromlist=['Boolean']).Boolean, default=True)

    entries = relationship("MealEntry", back_populates="meal_log", cascade="all, delete-orphan")


class MealEntry(Base):
    __tablename__ = "meal_entries"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    meal_log_id = Column(PG_UUID(as_uuid=True), ForeignKey("meal_logs.id", ondelete="CASCADE"), nullable=False)
    food_id = Column(String(36), nullable=True)
    food_name = Column(String(255), nullable=False)
    quantity = Column(Float, default=0)
    unit = Column(String(50), default="g")
    serving_size = Column(Float, default=100)
    calories = Column(Float, default=0)
    protein = Column(Float, default=0)
    carbs = Column(Float, default=0)
    fat = Column(Float, default=0)
    fiber = Column(Float, default=0)
    sugar = Column(Float, default=0)
    sodium = Column(Float, default=0)

    meal_log = relationship("MealLog", back_populates="entries")