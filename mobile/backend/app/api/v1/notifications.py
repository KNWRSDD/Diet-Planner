"""Notification API endpoints for Mobile backend."""

from typing import Optional, List
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import desc

from .auth import get_current_user, get_current_active_user
from ...db.session import get_db
from ...models.user import User
from schemas import NotificationCreate, NotificationResponse, MarkReadRequest, APIResponse


router = APIRouter()


# Sample notifications data
SAMPLE_NOTIFICATIONS = [
    {
        "id": "1",
        "user_id": "user-1",
        "title": "Diet Plan Reminder",
        "message": "Time for your lunch! Your diet plan suggests Chicken Curry.",
        "type": "diet_reminder",
        "is_read": False,
        "created_at": "2024-01-15T12:00:00Z",
        "data": {"meal_type": "lunch", "suggested_food": "Chicken Curry"}
    }
]


@router.post("/notifications", response_model=APIResponse[NotificationResponse])
async def create_notification(
    notification_data: NotificationCreate,
    current_user: User = Depends(get_current_active_user)
):
    """Create a new notification for the current user."""
    notification = {
        "id": str(uuid.uuid4()),
        "user_id": str(current_user.id),
        "title": notification_data.title,
        "message": notification_data.message,
        "type": notification_data.type,
        "is_read": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "data": notification_data.data
    }
    SAMPLE_NOTIFICATIONS.append(notification)

    return APIResponse[NotificationResponse](
        success=True,
        message="Notification created successfully",
        data=NotificationResponse(**notification)
    )


@router.get("/notifications", response_model=APIResponse[List[NotificationResponse]])
async def list_notifications(
    is_read: Optional[bool] = Query(None),
    type_filter: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_active_user)
):
    """List notifications for the current user."""
    user_notifications = [
        n for n in SAMPLE_NOTIFICATIONS
        if n["user_id"] == str(current_user.id)
    ]

    if is_read is not None:
        user_notifications = [n for n in user_notifications if n["is_read"] == is_read]

    if type_filter:
        user_notifications = [n for n in user_notifications if n["type"] == type_filter]

    # Sort by created_at descending
    user_notifications.sort(key=lambda x: x["created_at"], reverse=True)

    # Pagination
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    paginated = user_notifications[start_idx:end_idx]

    notifications = [NotificationResponse(**n) for n in paginated]

    return APIResponse[List[NotificationResponse]](
        success=True,
        data=notifications
    )


@router.get("/notifications/unread-count", response_model=APIResponse[int])
async def get_unread_count(
    current_user: User = Depends(get_current_active_user)
):
    """Get count of unread notifications."""
    unread_count = sum(
        1 for n in SAMPLE_NOTIFICATIONS
        if n["user_id"] == str(current_user.id) and not n["is_read"]
    )

    return APIResponse[int](
        success=True,
        data=unread_count
    )


@router.put("/notifications/{notification_id}/mark-read", response_model=APIResponse[NotificationResponse])
async def mark_notification_read(
    notification_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """Mark a notification as read."""
    notification = next(
        (n for n in SAMPLE_NOTIFICATIONS
         if n["id"] == notification_id and n["user_id"] == str(current_user.id)),
        None
    )

    if not notification:
        return APIResponse[NotificationResponse](
            success=False,
            message="Notification not found"
        )

    notification["is_read"] = True

    return APIResponse[NotificationResponse](
        success=True,
        message="Notification marked as read",
        data=NotificationResponse(**notification)
    )


@router.put("/notifications/mark-all-read", response_model=APIResponse[bool])
async def mark_all_read(
    current_user: User = Depends(get_current_active_user)
):
    """Mark all notifications as read."""
    for notification in SAMPLE_NOTIFICATIONS:
        if notification["user_id"] == str(current_user.id):
            notification["is_read"] = True

    return APIResponse[bool](
        success=True,
        message="All notifications marked as read",
        data=True
    )


@router.delete("/notifications/{notification_id}", response_model=APIResponse[bool])
async def delete_notification(
    notification_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """Delete a notification."""
    global SAMPLE_NOTIFICATIONS

    notification = next(
        (n for n in SAMPLE_NOTIFICATIONS
         if n["id"] == notification_id and n["user_id"] == str(current_user.id)),
        None
    )

    if not notification:
        return APIResponse[bool](
            success=False,
            message="Notification not found"
        )

    SAMPLE_NOTIFICATIONS = [
        n for n in SAMPLE_NOTIFICATIONS
        if not (n["id"] == notification_id and n["user_id"] == str(current_user.id))
    ]

    return APIResponse[bool](
        success=True,
        message="Notification deleted successfully",
        data=True
    )