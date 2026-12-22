"""Diet plan service for the Web Backend."""

from typing import List, Optional, Dict, Any
from uuid import UUID
from ..database import SessionLocal
from ..models.diet import DietPlan, MealItem
from ..services.nutrition import NutritionService


class DietPlanService:
    """Handles diet plan generation and management."""

    @staticmethod
    def create_diet_plan(user_id: str, plan_name: str,
                        start_date=None, end_date=None,
                        ai_generated: bool = True) -> DietPlan:
        db = SessionLocal()
        try:
            diet_plan = DietPlan(
                user_id=user_id,
                plan_name=plan_name,
                start_date=start_date,
                end_date=end_date,
                ai_generated=ai_generated,
            )
            db.add(diet_plan)
            db.commit()
            db.refresh(diet_plan)
            return diet_plan
        finally:
            db.close()

    @staticmethod
    def get_diet_plan(plan_id: UUID) -> Optional[DietPlan]:
        db = SessionLocal()
        try:
            return db.query(DietPlan).filter(DietPlan.id == plan_id).first()
        finally:
            db.close()

    @staticmethod
    def get_user_diet_plans(user_id: str, page: int = 1, per_page: int = 20):
        db = SessionLocal()
        try:
            query = db.query(DietPlan).filter(DietPlan.user_id == user_id)
            total = query.count()
            offset = (page - 1) * per_page
            plans = query.offset(offset).limit(per_page).all()
            return plans, total
        finally:
            db.close()

    @staticmethod
    def generate_auto_diet_plan(user_id: str, nutrition_goal: Dict[str, Any],
                               preferred_cuisines: Optional[List[str]] = None,
                               meal_frequency: str = "three_times_daily",
                               allergies: Optional[List[str]] = None,
                               dietary_restrictions: Optional[List[str]] = None,
                               budget_range: Optional[List[float]] = None) -> DietPlan:
        """Generate an automatic diet plan based on nutrition calculations."""
        calculation = NutritionService.calculate_nutrition(nutrition_goal)

        db = SessionLocal()
        try:
            # Create diet plan
            diet_plan = DietPlan(
                user_id=user_id,
                plan_name=f"Auto-generated Diet Plan",
                total_calories=calculation["calories"],
                ai_generated=True,
            )
            db.add(diet_plan)
            db.flush()

            # Create meal items based on frequency
            meals_per_day = DietPlanService._get_meals_per_day(meal_frequency)
            meal_types = ["breakfast", "lunch", "dinner", "snack", "dessert"][:meals_per_day]

            calories_per_meal = calculation["calories"] / meals_per_day

            for i, meal_type in enumerate(meal_types):
                meal_item = MealItem(
                    diet_plan_id=diet_plan.id,
                    meal_type=meal_type,
                    meal_sequence=i + 1,
                    title=f"{meal_type.title()} Meal",
                    total_calories=calories_per_meal,
                    total_protein=calculation["protein"] / meals_per_day,
                    total_carbs=calculation["carbs"] / meals_per_day,
                    total_fat=calculation["fat"] / meals_per_day,
                    total_fiber=calculation["fiber"] / meals_per_day,
                )
                db.add(meal_item)

            db.commit()
            db.refresh(diet_plan)
            return diet_plan
        finally:
            db.close()

    @staticmethod
    def _get_meals_per_day(frequency: str) -> int:
        mapping = {
            "twice_daily": 2,
            "three_times_daily": 3,
            "four_times_daily": 4,
            "five_times_daily": 5,
        }
        return mapping.get(frequency, 3)

    @staticmethod
    def delete_diet_plan(plan_id: UUID) -> bool:
        db = SessionLocal()
        try:
            plan = db.query(DietPlan).filter(DietPlan.id == plan_id).first()
            if not plan:
                return False
            db.delete(plan)
            db.commit()
            return True
        finally:
            db.close()