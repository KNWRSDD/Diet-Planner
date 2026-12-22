"""Notification routes for the Web Backend."""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from uuid import UUID

from ..database import get_db
from ..services.notification import NotificationService

router = APIRouter()


@router.get("/", response_model=dict)
def get_notifications(user_id: str,
                     read: bool = None,
                     page: int = 1,
                     per_page: int = 20):
    """Get user notifications."""
    notifications, total = NotificationService.get_notifications(user_id, read=read, page=page, per_page=per_page)
    return {
        "success": True,
        "data": {
            "items": [
                {
                    "id": str(n.id),
                    "title": n.title,
                    "message": n.message,
                    "notification_type": n.notification_type,
                    "read": n.read,
                } for n in notifications
            ],
            "total": total,
            "page": page,
            "per_page": per_page,
            "has_next": page * per_page < total,
            "has_prev": page > 1,
        }
    }


@router.post("/mark-read", response_model=dict)
def mark_notifications_read(notification_ids: List[str], user_id: str):
    """Mark notifications as read."""
    ids = [UUID(nid) for nid in notification_ids]
    count = NotificationService.mark_read(ids, user_id)
    return {
        "success": True,
        "message": f"{count} notifications marked as read",
    }