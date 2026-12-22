"""Notification schemas for the Web Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID


class NotificationCreate(BaseModel):
    title: str = Field(..., max_length=200)
    message: str
    notification_type: str = Field(default="general", max_length=50)
    action_url: Optional[str] = Field(None, max_length=500)
    action_type: Optional[str] = Field(None, max_length=50)
    scheduled_for: Optional[str] = None


class NotificationResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    message: str
    notification_type: str
    read: bool
    read_at: Optional[str] = None
    action_url: Optional[str]
    action_type: Optional[str]
    scheduled_for: Optional[str]
    created_at: str

    class Config:
        from_attributes = True


class MarkReadRequest(BaseModel):
    notification_ids: List[UUID]