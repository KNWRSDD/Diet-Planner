"""Water log service for the Web Backend."""

from typing import Optional, List
from uuid import UUID
from datetime import datetime
from ..database import SessionLocal
from ..models.water_log import WaterLog


class WaterLogService:
    """Handles water intake logging operations."""

    @staticmethod
    def log_water(user_id: str, amount_ml: float, date: datetime = None) -> WaterLog:
        if date is None:
            date = datetime.utcnow()
        db = SessionLocal()
        try:
            # Try to get existing log for today
            existing = db.query(WaterLog).filter(
                WaterLog.user_id == user_id,
                WaterLog.date == date
            ).first()

            if existing:
                existing.total_ml += amount_ml
                db.commit()
                db.refresh(existing)
                return existing

            water_log = WaterLog(
                user_id=user_id,
                date=date,
                total_ml=amount_ml,
                goal_ml=3000,
            )
            db.add(water_log)
            db.commit()
            db.refresh(water_log)
            return water_log
        finally:
            db.close()

    @staticmethod
    def get_water_summary(user_id: str, date: datetime = None) -> Optional[WaterLog]:
        if date is None:
            date = datetime.utcnow()
        db = SessionLocal()
        try:
            return db.query(WaterLog).filter(
                WaterLog.user_id == user_id,
                WaterLog.date == date
            ).first()
        finally:
            db.close()

    @staticmethod
    def get_water_history(user_id: str, start_date=None, end_date=None) -> List[WaterLog]:
        db = SessionLocal()
        try:
            query = db.query(WaterLog).filter(WaterLog.user_id == user_id)
            if start_date:
                query = query.filter(WaterLog.date >= start_date)
            if end_date:
                query = query.filter(WaterLog.date <= end_date)
            return query.order_by(WaterLog.date.desc()).all()
        finally:
            db.close()