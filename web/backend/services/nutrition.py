"""Nutrition calculation service for the Web Backend."""

from typing import Dict, Any, Tuple
from ..database import SessionLocal
from ..models.nutrition import NutritionGoal, DailyNutritionPlan


class NutritionService:
    """Handles nutrition calculations using Mifflin-St Jeor equation."""

    ACTIVITY_MULTIPLIERS = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "very_active": 1.9,
    }

    GOAL_ADJUSTMENTS = {
        "weight_loss": -500,  # calories
        "muscle_gain": +300,  # calories
        "maintenance": 0,
        "health_focus": 0,
    }

    @classmethod
    def calculate_bmr(cls, age: int, gender: str, height_cm: float, weight_kg: float) -> float:
        """Calculate Basal Metabolic Rate using Mifflin-St Jeor equation."""
        if gender == "male":
            bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
        else:
            bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
        return max(bmr, 1000)  # Minimum BMR

    @classmethod
    def calculate_tdee(cls, bmr: float, activity_level: str) -> float:
        """Calculate Total Daily Energy Expenditure."""
        multiplier = cls.ACTIVITY_MULTIPLIERS.get(activity_level, 1.2)
        return bmr * multiplier

    @classmethod
    def calculate_nutrition(cls, goal_data: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate daily nutrition plan based on user data."""
        age = goal_data["age"]
        gender = goal_data["gender"]
        height = goal_data["height"]
        weight = goal_data["weight"]
        activity_level = goal_data["activity_level"]
        goal_type = goal_data["goal_type"]

        bmr = cls.calculate_bmr(age, gender, height, weight)
        tdee = cls.calculate_tdee(bmr, activity_level)

        # Apply goal adjustment
        adjustment = cls.GOAL_ADJUSTMENTS.get(goal_type, 0)
        target_calories = tdee + adjustment

        # Calculate macros based on goal
        if goal_type == "weight_loss":
            protein_ratio = 0.35
            fat_ratio = 0.30
            carb_ratio = 0.35
        elif goal_type == "muscle_gain":
            protein_ratio = 0.30
            fat_ratio = 0.25
            carb_ratio = 0.45
        else:
            protein_ratio = 0.25
            fat_ratio = 0.30
            carb_ratio = 0.45

        protein_g = (target_calories * protein_ratio) / 4
        fat_g = (target_calories * fat_ratio) / 9
        carbs_g = (target_calories * carb_ratio) / 4
        fiber_g = max(25, target_calories / 1000 * 14)  # 14g per 1000 calories

        return {
            "calories": round(target_calories, 1),
            "protein": round(protein_g, 1),
            "carbs": round(carbs_g, 1),
            "fat": round(fat_g, 1),
            "fiber": round(fiber_g, 1),
            "bmr": round(bmr, 1),
            "tdee": round(tdee, 1),
            "protein_ratio": protein_ratio,
            "carb_ratio": carb_ratio,
            "fat_ratio": fat_ratio,
        }

    @staticmethod
    def save_nutrition_goal(user_id: str, goal_data: Dict[str, Any],
                           calculation: Dict[str, Any]) -> NutritionGoal:
        db = SessionLocal()
        try:
            nutrition_goal = NutritionGoal(
                user_id=user_id,
                age=goal_data["age"],
                gender=goal_data["gender"],
                height=goal_data["height"],
                weight=goal_data["weight"],
                activity_level=goal_data["activity_level"],
                goal_type=goal_data["goal_type"],
                desired_weight=goal_data.get("desired_weight"),
                duration_weeks=goal_data.get("duration_weeks"),
                bmr=calculation.get("bmr"),
                tdee=calculation.get("tdee"),
            )
            db.add(nutrition_goal)
            db.commit()
            db.refresh(nutrition_goal)
            return nutrition_goal
        finally:
            db.close()

    @staticmethod
    def save_daily_plan(user_id: str, nutrition_goal_id: str,
                       calculation: Dict[str, Any]) -> DailyNutritionPlan:
        db = SessionLocal()
        try:
            daily_plan = DailyNutritionPlan(
                user_id=user_id,
                nutrition_goal_id=nutrition_goal_id,
                calories=calculation["calories"],
                protein=calculation["protein"],
                carbs=calculation["carbs"],
                fat=calculation["fat"],
                fiber=calculation["fiber"],
                protein_ratio=calculation.get("protein_ratio"),
                carb_ratio=calculation.get("carb_ratio"),
                fat_ratio=calculation.get("fat_ratio"),
            )
            db.add(daily_plan)
            db.commit()
            db.refresh(daily_plan)
            return daily_plan
        finally:
            db.close()