"""Water Tracking models for tracking daily water intake."""

import uuid
from datetime import datetime, date, timezone
from sqlalchemy import Column, String, Float, Integer, Text, Boolean, DateTime, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base


def _utc_now():
    return datetime.now(timezone.utc)


class WaterEntry(Base):
    """User's water intake tracking entry."""
    __tablename__ = "water_entries"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    amount_ml = Column(Float, nullable=False)  # amount in milliliters
    date = Column(Date, nullable=False)
    time = Column(DateTime, default=_utc_now, nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=_utc_now, nullable=False)

    # Relationships
    user = relationship("User")