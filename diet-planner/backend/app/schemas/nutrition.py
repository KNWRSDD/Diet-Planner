"""Nutrition schemas for calculated targets."""

from pydantic import BaseModel


class NutritionTargetsRead(BaseModel):
    """Personalized daily nutrition targets."""
    calories: int
    protein_g: int
    carbs_g: int
    fat_g: int
    fiber_g: int
    sugar_g: int
    sodium_mg: int
