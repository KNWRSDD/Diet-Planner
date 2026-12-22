"""Meal Tracking models for tracking what users eat."""

import uuid
from datetime import datetime, date, timezone
from sqlalchemy import Column, String, Float, Integer, Text, Boolean, DateTime, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base


def _utc_now():
    return datetime.now(timezone.utc)


class MealEntry(Base):
    """User's meal tracking entry - what they ate at a specific time."""
    __tablename__ = "meal_entries"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    food_id = Column(UUID(as_uuid=True), ForeignKey("foods.id", ondelete="SET NULL"), nullable=True)
    food_name = Column(String(200), nullable=False)  # snapshot in case food is deleted
    meal_type = Column(String(50), nullable=False)  # breakfast, lunch, dinner, snack
    date = Column(Date, nullable=False)
    time = Column(DateTime, default=_utc_now, nullable=False)
    quantity_g = Column(Float, nullable=False)  # quantity consumed in grams
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=_utc_now, nullable=False)

    # Calculated nutrition for this entry (per quantity_g consumed)
    calories = Column(Float, nullable=False, default=0)
    protein_g = Column(Float, nullable=False, default=0)
    carbs_g = Column(Float, nullable=False, default=0)
    fat_g = Column(Float, nullable=False, default=0)
    fiber_g = Column(Float, nullable=False, default=0)
    sugar_g = Column(Float, nullable=False, default=0)
    sodium_mg = Column(Float, nullable=False, default=0)

    # Relationships
    user = relationship("User")
    food = relationship("Food")