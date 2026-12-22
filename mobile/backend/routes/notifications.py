"""Notification routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID

from ...services.notification import NotificationService
from ...routes.auth import get_current_user
from ...models.user import User

router = APIRouter()


class MarkReadRequest(BaseModel):
    notification_ids: List[str]


@router.get("")
def list_notifications(
    read: Optional[bool] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current: User = Depends(get_current_user),
):
    notifications, total = NotificationService.get_notifications(
        user_id=str(current.id),
        read=read,
        page=page,
        per_page=per_page,
    )
    return {
        "items": [
            {
                "id": str(n.id),
                "title": n.title,
                "message": n.message,
                "notification_type": n.notification_type,
                "read": n.read,
                "created_at": n.created_at.isoformat(),
            }
            for n in notifications
        ],
        "total": total,
        "page": page,
        "per_page": per_page,
    }


@router.post("/mark-read")
def mark_read(mark_data: MarkReadRequest, current: User = Depends(get_current_user)):
    ids = [UUID(x) for x in mark_data.notification_ids]
    count = NotificationService.mark_read(ids, str(current.id))
    return {"marked_read": count}