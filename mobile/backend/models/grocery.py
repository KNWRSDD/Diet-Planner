"""Grocery models for the Mobile Backend."""

from sqlalchemy import Column, String, Float, ForeignKey, DateTime, Text, Boolean
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
import uuid
from datetime import datetime

from ..database import Base


class GroceryItem(Base):
    __tablename__ = "grocery_items"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    diet_plan_id = Column(String(36), nullable=False, index=True)
    user_id = Column(String(36), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    quantity = Column(Float, default=0)
    unit = Column(String(50), default="g")
    estimated_price = Column(Float, nullable=True)
    currency = Column(String(10), default="INR")
    store = Column(String(100), nullable=True)
    aisle = Column(String(100), nullable=True)
    category = Column(String(100), nullable=True)
    purchased = Column(Boolean, default=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)