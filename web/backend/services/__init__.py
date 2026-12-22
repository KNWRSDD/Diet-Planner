"""Service layer for the Web Backend."""

from .auth import AuthService
from .user import UserService
from .food import FoodService
from .nutrition import NutritionService
from .diet import DietPlanService
from .meal_log import MealLogService
from .water_log import WaterLogService
from .weight_log import WeightLogService
from .recipe import RecipeService
from .grocery import GroceryService
from .notification import NotificationService
from .audit import AuditService

__all__ = [
    "AuthService",
    "UserService",
    "FoodService",
    "NutritionService",
    "DietPlanService",
    "MealLogService",
    "WaterLogService",
    "WeightLogService",
    "RecipeService",
    "GroceryService",
    "NotificationService",
    "AuditService",
]