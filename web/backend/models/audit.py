"""Audit logging models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Text, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class AuditLog(Base):
    """Audit log for tracking system actions."""
    __tablename__ = "audit_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)

    # Action details
    action = Column(String(100), nullable=False)  # create, update, delete, login, logout
    resource_type = Column(String(100), nullable=False)  # user, diet_plan, meal_log, etc.
    resource_id = Column(String(100), nullable=True)

    # Before/after states (JSON strings)
    old_values = Column(Text, nullable=True)
    new_values = Column(Text, nullable=True)

    # Request metadata
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(String(500), nullable=True)

    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="audit_logs")

    __table_args__ = (
        func.index("idx_audit_log_user_timestamp"),
        func.index("idx_audit_log_resource"),
    )

    def __repr__(self) -> str:
        return f"<AuditLog(id={self.id}, action={self.action}, resource_type={self.resource_type})>"