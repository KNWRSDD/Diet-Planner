"""Water log models for the Mobile Backend."""

from sqlalchemy import Column, String, Float, DateTime
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
import uuid
from datetime import datetime

from ..database import Base


class WaterLog(Base):
    __tablename__ = "water_logs"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String(36), nullable=False, index=True)
    date = Column(DateTime, nullable=False)
    total_ml = Column(Float, default=0)
    goal_ml = Column(Float, default=3000)
    entries_json = Column(__import__('sqlalchemy', fromlist=['Text']).Text, nullable=True)

    @property
    def progress_percentage(self):
        if self.goal_ml > 0:
            return min(100, (self.total_ml / self.goal_ml) * 100)
        return 0