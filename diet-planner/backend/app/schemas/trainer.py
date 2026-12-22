"""Trainer-client connection schemas."""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class ConnectionInvite(BaseModel):
    """Invite a client (trainer) or a trainer (client)."""
    email: str = Field(..., max_length=255)
    message: Optional[str] = Field(None, max_length=1000)


class ConnectionRespond(BaseModel):
    """Accept or reject a pending connection."""
    action: str = Field(..., pattern="^(accept|reject)$")


class ConnectionRead(BaseModel):
    id: UUID
    trainer_id: UUID
    client_id: UUID
    status: str
    invited_by: str
    message: Optional[str] = None
    created_at: datetime
    responded_at: Optional[datetime] = None

    # Populated names for display
    trainer_name: Optional[str] = None
    client_name: Optional[str] = None
    trainer_email: Optional[str] = None
    client_email: Optional[str] = None

    class Config:
        from_attributes = True


class ClientSummary(BaseModel):
    """Summary of an accepted client for the trainer dashboard."""
    connection_id: UUID
    client_id: UUID
    client_name: str
    client_email: str
    connected_since: datetime


class TrainerSummary(BaseModel):
    """Summary of an accepted trainer for the client view."""
    connection_id: UUID
    trainer_id: UUID
    trainer_name: str
    trainer_email: str
    connected_since: datetime
