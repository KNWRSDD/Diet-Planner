"""Notification models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Boolean, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class Notification(Base):
    """User notification system."""
    __tablename__ = "notifications"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    title = Column(String(200), nullable=False)
    message = Column(String, nullable=False)

    notification_type = Column(String(50), default="general")  # water_reminder, meal_reminder, weight_reminder, etc.

    read = Column(Boolean, default=False)
    read_at = Column(DateTime(timezone=True), nullable=True)

    # Deep link / action info
    action_url = Column(String(500), nullable=True)
    action_type = Column(String(50), nullable=True)

    # For scheduling
    scheduled_for = Column(DateTime(timezone=True), nullable=True)
    sent_at = Column(DateTime(timezone=True), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="notifications")

    __table_args__ = (
        func.index("idx_notification_user_read"),
    )

    def __repr__(self) -> str:
        return f"<Notification(id={self.id}, title={self.title})>"