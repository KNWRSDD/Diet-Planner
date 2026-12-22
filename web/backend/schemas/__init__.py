"""API schemas for the Web Backend."""

from .user import (
    UserCreate,
    UserLogin,
    UserResponse,
    UserUpdate,
    Token,
    TokenData,
    UserProfileUpdate,
    TrainerProfileCreate,
    TrainerProfileResponse,
    ClientProfileCreate,
    ClientProfileResponse,
)
from .food import FoodItemCreate, FoodItemResponse, FoodItemUpdate, FoodSearchResponse
from .nutrition import NutritionGoalCreate, NutritionGoalResponse, DailyNutritionPlanResponse
from .diet import DietPlanCreate, DietPlanResponse, DietPlanUpdate
from .meal_log import MealLogCreate, MealLogResponse, MealEntryCreate
from .water_log import WaterLogCreate, WaterLogResponse
from .weight_log import WeightLogCreate, WeightLogResponse
from .recipe import RecipeCreate, RecipeResponse, RecipeUpdate, RecipeIngredientCreate
from .grocery import GroceryItemCreate, GroceryItemResponse, GroceryItemUpdate
from .notification import NotificationCreate, NotificationResponse
from .audit import AuditLogResponse

__all__ = [
    # User schemas
    "UserCreate",
    "UserLogin",
    "UserResponse",
    "UserUpdate",
    "Token",
    "TokenData",
    "UserProfileUpdate",
    "TrainerProfileCreate",
    "TrainerProfileResponse",
    "ClientProfileCreate",
    "ClientProfileResponse",
    # Food schemas
    "FoodItemCreate",
    "FoodItemResponse",
    "FoodItemUpdate",
    "FoodSearchResponse",
    # Nutrition schemas
    "NutritionGoalCreate",
    "NutritionGoalResponse",
    "DailyNutritionPlanResponse",
    # Diet schemas
    "DietPlanCreate",
    "DietPlanResponse",
    "DietPlanUpdate",
    # Meal log schemas
    "MealLogCreate",
    "MealLogResponse",
    "MealEntryCreate",
    # Water log schemas
    "WaterLogCreate",
    "WaterLogResponse",
    # Weight log schemas
    "WeightLogCreate",
    "WeightLogResponse",
    # Recipe schemas
    "RecipeCreate",
    "RecipeResponse",
    "RecipeUpdate",
    "RecipeIngredientCreate",
    # Grocery schemas
    "GroceryItemCreate",
    "GroceryItemResponse",
    "GroceryItemUpdate",
    # Notification schemas
    "NotificationCreate",
    "NotificationResponse",
    # Audit schemas
    "AuditLogResponse",
]