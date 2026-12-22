"""Water tracking models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, Integer, Float, String, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..database import Base


class WaterLog(Base):
    """Water intake logging for daily tracking."""
    __tablename__ = "water_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    date = Column(datetime, nullable=False, index=True)

    # Total water intake for the day (in ml)
    total_ml = Column(Float, default=0.0)

    # Water goal (in ml)
    goal_ml = Column(Integer, default=3000)

    # Individual water entries throughout the day
    entries_json = Column(String, nullable=True)  # JSON array of {time, amount_ml}

    user = relationship("User", backref="water_logs")

    def __repr__(self) -> str:
        return f"<WaterLog(id={self.id}, user_id={self.user_id}, date={self.date})>"

    @property
    def progress_percentage(self) -> float:
        """Calculate water intake progress percentage."""
        if self.goal_ml == 0:
            return 0.0
        return min(100.0, (self.total_ml / self.goal_ml) * 100)