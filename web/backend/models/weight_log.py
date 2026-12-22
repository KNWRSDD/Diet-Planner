"""Weight tracking models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Float, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class WeightLog(Base):
    """Weight tracking log entries."""
    __tablename__ = "weight_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    date = Column(DateTime(timezone=True), nullable=False, index=True)
    weight = Column(Float, nullable=False)  # in kg
    notes = Column(String, nullable=True)

    # For tracking weight trend direction
    is_milestone = Column(String(10), default="no")  # yes, no
    milestone_type = Column(String(50), nullable=True)  # start, goal, significant_loss, significant_gain

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", back_populates="weight_logs")

    __table_args__ = (
        func.index("idx_weight_log_user_date"),
    )

    def __repr__(self) -> str:
        return f"<WeightLog(id={self.id}, user_id={self.user_id}, weight={self.weight})>"