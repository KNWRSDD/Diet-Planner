"""Audit log schemas for the Web Backend."""

from pydantic import BaseModel
from typing import Optional
from uuid import UUID


class AuditLogResponse(BaseModel):
    id: UUID
    user_id: Optional[UUID]
    action: str
    resource_type: str
    resource_id: Optional[str]
    old_values: Optional[str]
    new_values: Optional[str]
    ip_address: Optional[str]
    timestamp: str

    class Config:
        from_attributes = True