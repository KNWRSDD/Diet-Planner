"""Notification schemas for the Mobile Backend."""

from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID


class NotificationCreate(BaseModel):
    user_id: str
    title: str
    message: str
    notification_type: str = "general"
    action_url: Optional[str] = None
    action_type: Optional[str] = None


class NotificationResponse(BaseModel):
    id: UUID
    user_id: str
    title: str
    message: str
    notification_type: str
    read: bool

    class Config:
        from_attributes = True


class MarkReadRequest(BaseModel):
    notification_ids: List[str]