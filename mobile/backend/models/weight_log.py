"""Weight log models for the Mobile Backend."""

from sqlalchemy import Column, String, Float, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
import uuid
from datetime import datetime

from ..database import Base


class WeightLog(Base):
    __tablename__ = "weight_logs"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(String(36), nullable=False, index=True)
    date = Column(DateTime, nullable=False)
    weight = Column(Float, nullable=False)
    notes = Column(Text, nullable=True)
    is_milestone = Column(__import__('sqlalchemy', fromlist=['Boolean']).Boolean, default=False)
    milestone_type = Column(String(50), nullable=True)