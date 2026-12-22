"""Audit log schemas for the Mobile Backend."""

from pydantic import BaseModel
from typing import Optional
from uuid import UUID


class AuditLogResponse(BaseModel):
    id: UUID
    user_id: Optional[str]
    action: str
    resource_type: str
    resource_id: Optional[str]
    timestamp: str

    class Config:
        from_attributes = True