"""Grocery list models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Float, Boolean, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class GroceryItem(Base):
    """Grocery item for shopping lists associated with diet plans."""
    __tablename__ = "grocery_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    diet_plan_id = Column(UUID(as_uuid=True), ForeignKey("diet_plans.id"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    name = Column(String(200), nullable=False)
    quantity = Column(Float, nullable=False)
    unit = Column(String(50), nullable=True)

    # Price info
    estimated_price = Column(Float, nullable=True)
    currency = Column(String(10), default="INR")

    # Store info
    store = Column(String(100), nullable=True)
    aisle = Column(String(50), nullable=True)

    # Tracking
    purchased = Column(Boolean, default=False)
    purchased_at = Column(DateTime(timezone=True), nullable=True)

    # Category for organization
    category = Column(String(50), nullable=True)  # produce, dairy, meat, pantry, etc.

    notes = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    diet_plan = relationship("DietPlan", back_populates="grocery_items")

    def __repr__(self) -> str:
        return f"<GroceryItem(id={self.id}, name={self.name})>"