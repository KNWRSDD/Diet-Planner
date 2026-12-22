"""Weight log service for the Mobile Backend."""

from typing import List, Optional
from uuid import UUID
from datetime import datetime
from ..database import SessionLocal
from ..models.weight_log import WeightLog


class WeightLogService:
    """Handles weight tracking operations."""

    @staticmethod
    def add_weight(user_id: str, weight: float, date: datetime = None,
                  notes: Optional[str] = None) -> WeightLog:
        if date is None:
            date = datetime.utcnow()
        db = SessionLocal()
        try:
            weight_log = WeightLog(
                user_id=user_id,
                date=date,
                weight=weight,
                notes=notes,
            )
            db.add(weight_log)
            db.commit()
            db.refresh(weight_log)
            return weight_log
        finally:
            db.close()

    @staticmethod
    def get_weight_history(user_id: str, start_date=None, end_date=None,
                          page: int = 1, per_page: int = 30):
        db = SessionLocal()
        try:
            query = db.query(WeightLog).filter(WeightLog.user_id == user_id)
            if start_date:
                query = query.filter(WeightLog.date >= start_date)
            if end_date:
                query = query.filter(WeightLog.date <= end_date)

            total = query.count()
            offset = (page - 1) * per_page
            logs = query.order_by(WeightLog.date.desc()).offset(offset).limit(per_page).all()
            return logs, total
        finally:
            db.close()

    @staticmethod
    def get_today_weight(user_id: str, date: datetime = None) -> Optional[WeightLog]:
        if date is None:
            date = datetime.utcnow()
        db = SessionLocal()
        try:
            return db.query(WeightLog).filter(
                WeightLog.user_id == user_id,
                WeightLog.date == date
            ).first()
        finally:
            db.close()