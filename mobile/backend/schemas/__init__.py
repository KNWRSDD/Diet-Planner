"""Schemas package for the Mobile Backend."""

from .user import (
    UserCreate, UserLogin, UserResponse, UserUpdate, Token, TokenData,
    APIResponse, UserInfo, TokenResponse
)
from .food import (
    FoodItemCreate, FoodItemResponse, FoodItemUpdate, FoodSearchResponse,
    PaginatedResponse, IndianCuisine, FoodItem
)
from .nutrition import (
    NutritionGoalCreate, NutritionGoalResponse, DailyNutritionPlanResponse,
    NutritionGoal, DailyNutritionPlan
)
from .diet import (
    DietPlanCreate, DietPlanResponse, DietPlanUpdate, DietPlanGenerate, DietPlanRequest
)
from .meal_log import (
    MealEntryCreate, MealLogCreate, MealEntryResponse, MealLogResponse, MealType, GoalType
)
from .water_log import WaterLogCreate, WaterLogResponse, WaterLogSummary
from .weight_log import WeightLogCreate, WeightLogResponse, WeightLogSummary
from .recipe import RecipeIngredientCreate, RecipeCreate, RecipeResponse, RecipeUpdate
from .grocery import GroceryItemCreate, GroceryItemResponse, GroceryItemUpdate
from .notification import NotificationCreate, NotificationResponse, MarkReadRequest
from .audit import AuditLogResponse

__all__ = [
    "UserCreate", "UserLogin", "UserResponse", "UserUpdate", "Token", "TokenData",
    "APIResponse", "UserInfo", "TokenResponse",
    "FoodItemCreate", "FoodItemResponse", "FoodItemUpdate", "FoodSearchResponse",
    "PaginatedResponse", "IndianCuisine", "FoodItem",
    "NutritionGoalCreate", "NutritionGoalResponse", "DailyNutritionPlanResponse",
    "NutritionGoal", "DailyNutritionPlan",
    "DietPlanCreate", "DietPlanResponse", "DietPlanUpdate", "DietPlanGenerate", "DietPlanRequest",
    "MealEntryCreate", "MealLogCreate", "MealEntryResponse", "MealLogResponse",
    "MealType", "GoalType",
    "WaterLogCreate", "WaterLogResponse", "WaterLogSummary",
    "WeightLogCreate", "WeightLogResponse", "WeightLogSummary",
    "RecipeIngredientCreate", "RecipeCreate", "RecipeResponse", "RecipeUpdate",
    "GroceryItemCreate", "GroceryItemResponse", "GroceryItemUpdate",
    "NotificationCreate", "NotificationResponse", "MarkReadRequest",
    "AuditLogResponse",
]