"""Notification service for the Mobile Backend."""

from typing import List, Optional
from uuid import UUID
from datetime import datetime
from ..database import SessionLocal
from ..models.notification import Notification


class NotificationService:
    """Handles notification operations."""

    @staticmethod
    def create_notification(user_id: str, title: str, message: str,
                           notification_type: str = "general",
                           action_url: Optional[str] = None,
                           action_type: Optional[str] = None,
                           scheduled_for=None) -> Notification:
        db = SessionLocal()
        try:
            notification = Notification(
                user_id=user_id,
                title=title,
                message=message,
                notification_type=notification_type,
                action_url=action_url,
                action_type=action_type,
                scheduled_for=scheduled_for,
            )
            db.add(notification)
            db.commit()
            db.refresh(notification)
            return notification
        finally:
            db.close()

    @staticmethod
    def get_notifications(user_id: str, read: Optional[bool] = None,
                         page: int = 1, per_page: int = 20):
        db = SessionLocal()
        try:
            query = db.query(Notification).filter(Notification.user_id == user_id)
            if read is not None:
                query = query.filter(Notification.read == read)

            total = query.count()
            offset = (page - 1) * per_page
            notifications = query.order_by(Notification.created_at.desc()).offset(offset).limit(per_page).all()
            return notifications, total
        finally:
            db.close()

    @staticmethod
    def mark_read(notification_ids: List[UUID], user_id: str) -> int:
        db = SessionLocal()
        try:
            count = db.query(Notification).filter(
                Notification.id.in_(notification_ids),
                Notification.user_id == user_id
            ).update({"read": True, "read_at": datetime.utcnow()}, synchronize_session=False)
            db.commit()
            return count
        finally:
            db.close()