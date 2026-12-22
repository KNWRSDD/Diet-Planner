"""Meal logging models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Float, JSON, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class MealLog(Base):
    """Main meal log entry."""
    __tablename__ = "meal_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    date = Column(DateTime(timezone=True), nullable=False, index=True)

    # Meal type this log corresponds to
    meal_type = Column(String(50), nullable=False)  # breakfast, lunch, dinner, snack, dessert

    # Total nutrition from this meal
    total_calories = Column(Float, default=0.0)
    total_protein = Column(Float, default=0.0)
    total_carbs = Column(Float, default=0.0)
    total_fat = Column(Float, default=0.0)
    total_fiber = Column(Float, default=0.0)

    # Notes
    notes = Column(String, nullable=True)
    is_compliant = Column(String(10), default="yes")  # yes, no, partial

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", back_populates="meal_logs")
    entries = relationship("MealEntry", back_populates="meal_log", cascade="all, delete-orphan")

    __table_args__ = (
        func.index("idx_meal_log_user_date_meal_type"),
    )

    def __repr__(self) -> str:
        return f"<MealLog(id={self.id}, user_id={self.user_id}, date={self.date})>"


class MealEntry(Base):
    """Individual food item entry within a meal log."""
    __tablename__ = "meal_entries"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    meal_log_id = Column(UUID(as_uuid=True), ForeignKey("meal_logs.id"), nullable=False)

    # Food item info (denormalized for historical tracking)
    food_id = Column(UUID(as_uuid=True), nullable=True)
    food_name = Column(String(200), nullable=False)

    # Quantity consumed
    quantity = Column(Float, nullable=False)
    unit = Column(String(50), nullable=True)

    # Original serving size
    serving_size = Column(Integer, default=100)

    # Nutrition per serving
    calories = Column(Float, default=0.0)
    protein = Column(Float, default=0.0)
    carbs = Column(Float, default=0.0)
    fat = Column(Float, default=0.0)
    fiber = Column(Float, default=0.0)
    sugar = Column(Float, default=0.0)
    sodium = Column(Integer, default=0)

    meal_log = relationship("MealLog", back_populates="entries")

    def __repr__(self) -> str:
        return f"<MealEntry(meal_log_id={self.meal_log_id}, food_name={self.food_name})>"