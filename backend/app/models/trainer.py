"""Trainer-client relationship models."""

import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, ForeignKey, DateTime, Enum as SQLEnum, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import enum

from app.core.database import Base


def _utc_now():
    return datetime.now(timezone.utc)


class ConnectionStatus(str, enum.Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class InvitedBy(str, enum.Enum):
    TRAINER = "trainer"
    CLIENT = "client"


class TrainerClient(Base):
    """Connection between a trainer and a client (trainee)."""
    __tablename__ = "trainer_clients"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    trainer_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    client_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(SQLEnum(ConnectionStatus), default=ConnectionStatus.PENDING, nullable=False)
    invited_by = Column(SQLEnum(InvitedBy), nullable=False)
    message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=_utc_now, nullable=False)
    responded_at = Column(DateTime, nullable=True)

    # Relationships
    trainer = relationship("User", foreign_keys=[trainer_id], back_populates="trainer_connections")
    client = relationship("User", foreign_keys=[client_id], back_populates="client_connections")