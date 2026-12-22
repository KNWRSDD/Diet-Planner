"""Diet Plan models for automatic and manual diet planning."""

import uuid
from datetime import datetime, date, timezone
from sqlalchemy import Column, String, Float, Integer, Text, Boolean, DateTime, Date, ForeignKey, Table
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base

# Association table for many-to-many relationship between DietPlan and Food
diet_plan_foods = Table(
    "diet_plan_foods",
    Base.metadata,
    Column("diet_plan_id", UUID(as_uuid=True), ForeignKey("diet_plans.id", ondelete="CASCADE"), primary_key=True),
    Column("food_id", UUID(as_uuid=True), ForeignKey("foods.id", ondelete="CASCADE"), primary_key=True),
    Column("meal_type", String(50), nullable=False),  # breakfast, lunch, dinner, snack
    Column("quantity_g", Float, nullable=False),
    Column("notes", Text, nullable=True),
)


class DietPlan(Base):
    """User's diet plan with target calories and macronutrients."""
    __tablename__ = "diet_plans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(200), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    target_calories = Column(Integer, nullable=False)
    target_protein_g = Column(Integer, nullable=False)
    target_carbs_g = Column(Integer, nullable=False)
    target_fat_g = Column(Integer, nullable=False)
    target_fiber_g = Column(Integer, nullable=True)
    target_sodium_mg = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)

    # Relationships
    user = relationship("User", back_populates="diet_plans")
    foods = relationship("Food", secondary=diet_plan_foods, back_populates="used_in_plans")


# Add relationship to User model
# User will have: diet_plans = relationship("DietPlan", back_populates="user")