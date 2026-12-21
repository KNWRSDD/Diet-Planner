"""Nutrition calculation engine for TDEE, macros, and calorie targets."""

from dataclasses import dataclass
from typing import Optional
from app.models.profile import SexEnum, ActivityLevelEnum, FitnessGoalEnum


@dataclass
class NutritionTargets:
    """Calculated nutrition targets for a user."""
    calories: int
    protein_g: int
    carbs_g: int
    fat_g: int
    fiber_g: int
    sugar_g: int
    sodium_mg: int


@dataclass
class BMRResult:
    """Basal Metabolic Rate calculation result."""
    bmr: float
    formula_used: str


def calculate_bmr(
    weight_kg: float,
    height_cm: float,
    age: int,
    sex: SexEnum,
) -> BMRResult:
    """
    Calculate Basal Metabolic Rate using the Mifflin-St Jeor Equation.

    BMR (men) = 10 × weight(kg) + 6.25 × height(cm) - 5 × age(y) + 5
    BMR (women) = 10 × weight(kg) + 6.25 × height(cm) - 5 × age(y) - 161
    """
    if sex == SexEnum.MALE:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
        formula = "Mifflin-St Jeor (male)"
    elif sex == SexEnum.FEMALE:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
        formula = "Mifflin-St Jeor (female)"
    else:
        # For 'other', average the male and female formulas
        bmr_male = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
        bmr_female = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
        bmr = (bmr_male + bmr_female) / 2
        formula = "Mifflin-St Jeor (averaged for other)"

    return BMRResult(bmr=round(bmr, 2), formula_used=formula)


ACTIVITY_MULTIPLIERS = {
    ActivityLevelEnum.SEDENTARY: 1.2,
    ActivityLevelEnum.LIGHT: 1.375,
    ActivityLevelEnum.MODERATE: 1.55,
    ActivityLevelEnum.ACTIVE: 1.725,
    ActivityLevelEnum.VERY_ACTIVE: 1.9,
}


def calculate_tdee(bmr: float, activity_level: ActivityLevelEnum) -> float:
    """
    Calculate Total Daily Energy Expenditure.

    TDEE = BMR × Activity Multiplier
    """
    multiplier = ACTIVITY_MULTIPLIERS.get(activity_level, 1.2)
    return round(bmr * multiplier, 2)


GOAL_CALORIE_ADJUSTMENTS = {
    FitnessGoalEnum.WEIGHT_LOSS: -500,      # ~0.5 kg/week loss
    FitnessGoalEnum.MAINTENANCE: 0,
    FitnessGoalEnum.WEIGHT_GAIN: +500,      # ~0.5 kg/week gain
    FitnessGoalEnum.GENERAL_FITNESS: 0,
}


def calculate_target_calories(tdee: float, fitness_goal: FitnessGoalEnum) -> int:
    """
    Calculate target daily calories based on TDEE and fitness goal.
    """
    adjustment = GOAL_CALORIE_ADJUSTMENTS.get(fitness_goal, 0)
    return max(int(round(tdee + adjustment)), 1200)  # Minimum 1200 kcal


def calculate_macros(
    calories: int,
    weight_kg: float,
    fitness_goal: FitnessGoalEnum,
) -> dict:
    """
    Calculate macronutrient targets in grams.

    Protein: 1.6-2.2g per kg of body weight (higher for weight loss/gain)
    Fat: 25-35% of total calories
    Carbs: Remainder
    """
    # Protein per kg based on goal
    if fitness_goal == FitnessGoalEnum.WEIGHT_LOSS:
        protein_per_kg = 2.2  # Higher protein to preserve muscle during deficit
    elif fitness_goal == FitnessGoalEnum.WEIGHT_GAIN:
        protein_per_kg = 1.8
    else:
        protein_per_kg = 1.6

    protein_g = round(weight_kg * protein_per_kg)
    protein_calories = protein_g * 4

    # Fat: 25-30% of calories
    fat_percent = 0.30 if fitness_goal == FitnessGoalEnum.WEIGHT_LOSS else 0.25
    fat_calories = calories * fat_percent
    fat_g = round(fat_calories / 9)

    # Carbs: remainder
    carb_calories = calories - protein_calories - (fat_g * 9)
    carb_calories = max(carb_calories, 0)
    carbs_g = round(carb_calories / 4)

    return {
        "protein_g": max(protein_g, 0),
        "fat_g": max(fat_g, 0),
        "carbs_g": max(carbs_g, 0),
    }


def calculate_micros(calories: int) -> dict:
    """
    Calculate micronutrient/fiber/sugar/sodium targets.

    Fiber: 14g per 1000 calories (AHA recommendation)
    Sugar: <10% of calories (WHO recommendation) -> grams
    Sodium: 2300mg upper limit (AHA)
    """
    fiber_g = round(calories * 14 / 1000)
    sugar_g = round((calories * 0.10) / 4)  # 10% of calories from sugar, 4 cal/g
    sodium_mg = 2300  # Upper limit

    return {
        "fiber_g": fiber_g,
        "sugar_g": sugar_g,
        "sodium_mg": sodium_mg,
    }


def calculate_nutrition_targets(
    weight_kg: float,
    height_cm: float,
    age: int,
    sex: SexEnum,
    activity_level: ActivityLevelEnum,
    fitness_goal: FitnessGoalEnum,
) -> NutritionTargets:
    """
    Full nutrition calculation pipeline.

    Returns calories, protein, carbs, fat, fiber, sugar, sodium targets.
    """
    bmr_result = calculate_bmr(weight_kg, height_cm, age, sex)
    tdee = calculate_tdee(bmr_result.bmr, activity_level)
    target_calories = calculate_target_calories(tdee, fitness_goal)

    macros = calculate_macros(target_calories, weight_kg, fitness_goal)
    micros = calculate_micros(target_calories)

    return NutritionTargets(
        calories=target_calories,
        protein_g=macros["protein_g"],
        carbs_g=macros["carbs_g"],
        fat_g=macros["fat_g"],
        fiber_g=micros["fiber_g"],
        sugar_g=micros["sugar_g"],
        sodium_mg=micros["sodium_mg"],
    )


def calculate_nutrition_for_food(
    food_calories_per_100g: float,
    food_protein_g_per_100g: float,
    food_carbs_g_per_100g: float,
    food_fat_g_per_100g: float,
    food_fiber_g_per_100g: float,
    food_sugar_g_per_100g: float,
    food_sodium_mg_per_100g: float,
    quantity_g: float,
) -> dict:
    """
    Calculate nutrition values for a given quantity of food.

    All food nutrition values are per 100g. quantity_g is the amount consumed.
    """
    factor = quantity_g / 100.0
    return {
        "calories": round(food_calories_per_100g * factor, 2),
        "protein_g": round(food_protein_g_per_100g * factor, 2),
        "carbs_g": round(food_carbs_g_per_100g * factor, 2),
        "fat_g": round(food_fat_g_per_100g * factor, 2),
        "fiber_g": round(food_fiber_g_per_100g * factor, 2),
        "sugar_g": round(food_sugar_g_per_100g * factor, 2),
        "sodium_mg": round(food_sodium_mg_per_100g * factor, 2),
    }
