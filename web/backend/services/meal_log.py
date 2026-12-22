"""Meal log service for the Web Backend."""

from typing import List, Optional, Tuple
from uuid import UUID
from datetime import datetime
from ..database import SessionLocal
from ..models.meal_log import MealLog, MealEntry


class MealLogService:
    """Handles meal logging operations."""

    @staticmethod
    def log_meal(user_id: str, meal_type: str, date: datetime,
                foods: List[dict], notes: Optional[str] = None) -> MealLog:
        db = SessionLocal()
        try:
            # Calculate totals
            total_calories = sum(f.get("calories", 0) * f.get("quantity", 0) / f.get("serving_size", 100) for f in foods)
            total_protein = sum(f.get("protein", 0) * f.get("quantity", 0) / f.get("serving_size", 100) for f in foods)
            total_carbs = sum(f.get("carbs", 0) * f.get("quantity", 0) / f.get("serving_size", 100) for f in foods)
            total_fat = sum(f.get("fat", 0) * f.get("quantity", 0) / f.get("serving_size", 100) for f in foods)
            total_fiber = sum(f.get("fiber", 0) * f.get("quantity", 0) / f.get("serving_size", 100) for f in foods)

            meal_log = MealLog(
                user_id=user_id,
                date=date,
                meal_type=meal_type,
                total_calories=total_calories,
                total_protein=total_protein,
                total_carbs=total_carbs,
                total_fat=total_fat,
                total_fiber=total_fiber,
                notes=notes,
            )
            db.add(meal_log)
            db.flush()

            # Create meal entries
            for food in foods:
                entry = MealEntry(
                    meal_log_id=meal_log.id,
                    food_id=food.get("food_id"),
                    food_name=food.get("food_name", ""),
                    quantity=food.get("quantity", 0),
                    unit=food.get("unit", ""),
                    serving_size=food.get("serving_size", 100),
                    calories=food.get("calories", 0),
                    protein=food.get("protein", 0),
                    carbs=food.get("carbs", 0),
                    fat=food.get("fat", 0),
                    fiber=food.get("fiber", 0),
                    sugar=food.get("sugar", 0),
                    sodium=food.get("sodium", 0),
                )
                db.add(entry)

            db.commit()
            db.refresh(meal_log)
            return meal_log
        finally:
            db.close()

    @staticmethod
    def get_meal_logs(user_id: str, start_date=None, end_date=None,
                     meal_type=None, page: int = 1, per_page: int = 20):
        db = SessionLocal()
        try:
            query = db.query(MealLog).filter(MealLog.user_id == user_id)
            if start_date:
                query = query.filter(MealLog.date >= start_date)
            if end_date:
                query = query.filter(MealLog.date <= end_date)
            if meal_type:
                query = query.filter(MealLog.meal_type == meal_type)

            total = query.count()
            offset = (page - 1) * per_page
            logs = query.offset(offset).limit(per_page).all()
            return logs, total
        finally:
            db.close()

    @staticmethod
    def get_today_summary(user_id: str, date: datetime):
        db = SessionLocal()
        try:
            logs = db.query(MealLog).filter(
                MealLog.user_id == user_id,
                MealLog.date == date
            ).all()

            total_calories = sum(log.total_calories for log in logs)
            total_protein = sum(log.total_protein for log in logs)
            total_carbs = sum(log.total_carbs for log in logs)
            total_fat = sum(log.total_fat for log in logs)

            return {
                "date": date.isoformat(),
                "total_calories": total_calories,
                "total_protein": total_protein,
                "total_carbs": total_carbs,
                "total_fat": total_fat,
                "meals": logs,
            }
        finally:
            db.close()