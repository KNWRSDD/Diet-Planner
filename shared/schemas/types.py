"""
Shared Type Definitions for Web and Mobile Backend APIs
This module defines common response contracts that both backends must follow.
"""

from enum import Enum
from typing import Optional, List, Generic, TypeVar
from pydantic import BaseModel, Field
from datetime import datetime


# Common Enums for Cross-Platform Consistency
class Role(str, Enum):
    USER = "user"
    TRAINER = "trainer"
    ADMIN = "admin"


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    NOT_SPECIFIED = "not_specified"


class MealType(str, Enum):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"
    DESSERT = "dessert"


class MealFrequency(str, Enum):
    TWICE_DAILY = "twice_daily"
    THREE_TIMES_DAILY = "three_times_daily"
    FOUR_TIMES_DAILY = "four_times_daily"
    FIVE_TIMES_DAILY = "five_times_daily"


class IndianCuisine(str, Enum):
    NORTH_INDIAN = "north_indian"
    SOUTH_INDIAN = "south_indian"
    EAST_INDIAN = "east_indian"
    WEST_INDIAN = "west_indian"
    GUJARATI = "gujarati"
    PUNJABI = "punjabi"
    MAHARASHTRIAN = "maharashtrian"
    BENGALI = "bengali"
    KERALA = "kerala"
    ORISSA = "orissa"
    DELHI = "delhi"
    MUMBAI = "mumbai"


class GoalType(str, Enum):
    WEIGHT_LOSS = "weight_loss"
    MUSCLE_GAIN = "muscle_gain"
    MAINTENANCE = "maintenance"
    HEALTH_FOCUS = "health_focus"


# Common Response Models
T = TypeVar('T')


class APIResponse(BaseModel, Generic[T]):
    """Standard API response contract for all backends."""
    success: bool
    message: Optional[str] = None
    data: Optional[T] = None
    errors: Optional[List[str]] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Operation completed successfully",
                "data": {},
                "errors": None,
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class PaginatedResponse(BaseModel, Generic[T]):
    """Standard paginated response contract."""
    items: List[T]
    total: int
    page: int
    per_page: int
    has_next: bool
    has_prev: bool


# Authentication Response Models
class TokenResponse(BaseModel):
    """JWT token response contract."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class UserInfo(BaseModel):
    """User information response contract."""
    id: str
    email: str
    username: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Role
    is_active: bool


class TokenPayload(BaseModel):
    """JWT token payload structure."""
    user_id: str
    email: str
    role: Role
    token_type: str
    exp: int
    iat: int


# Nutrition Models
class FoodItem(BaseModel):
    """Food item definition contract."""
    id: str
    name: str
    serving_size: float  # in grams
    calories: float
    protein: float  # in grams
    carbs: float  # in grams
    fat: float  # in grams
    fiber: float  # in grams
    sugar: float  # in grams
    sodium: float  # in mg
    calcium: float  # in mg
    iron: float  # in mg
    vitamin_c: float  # in mg
    cuisine_type: Optional[IndianCuisine] = None
    is_indian_food: bool = False


class NutritionGoal(BaseModel):
    """Nutrition calculation goal parameters."""
    age: int
    gender: Gender
    height: float  # in cm
    weight: float  # in kg
    activity_level: str  # sedentary, light, moderate, active, very_active
    goal_type: GoalType
    desired_weight: Optional[float] = None
    duration_weeks: Optional[int] = None


class DailyNutritionPlan(BaseModel):
    """Calculated daily nutrition plan."""
    calories: float
    protein: float
    carbs: float
    fat: float
    fiber: float


# Diet Planning Contracts
class DietPlanRequest(BaseModel):
    """Request for diet plan generation."""
    user_id: str
    nutrition_goal: NutritionGoal
    preferred_cuisines: Optional[List[IndianCuisine]] = None
    meal_frequency: MealFrequency = MealFrequency.THREE_TIMES_DAILY
    allergies: Optional[List[str]] = None
    dietary_restrictions: Optional[List[str]] = None
    budget_range: Optional[tuple] = None  # (min_price, max_price)


class DietPlanResponse(BaseModel):
    """Generated diet plan response."""
    plan_id: str
    user_id: str
    generated_date: datetime
    calories: float
    meals: List[dict]  # Detailed meal breakdown
    nutrition_summary: DailyNutritionPlan
    shopping_list: List[dict]
    grocery_list: Optional[List[dict]] = None


# Progress Tracking Contracts
class ProgressEntry(BaseModel):
    """Weight/progress tracking entry."""
    id: str
    user_id: str
    date: datetime
    weight: float  # in kg
    notes: Optional[str] = None


class MealLog(BaseModel):
    """Meal tracking log entry."""
    id: str
    user_id: str
    date: datetime
    meal_type: MealType
    food_items: List[dict]
    total_calories: float
    total_protein: float
    total_carbs: float
    total_fat: float


# Trainer Management Contracts
class TrainerProfile(BaseModel):
    """Trainer profile information."""
    trainer_id: str
    user_id: str
    specialization: List[str]
    experience_years: int
    certifications: List[str]
    bio: Optional[str] = None
    hourly_rate: Optional[float] = None


class ClientProfile(BaseModel):
    """Client profile assigned to trainer."""
    client_id: str
    user_id: str
    assigned_trainer_id: str
    plan: Optional[str] = None
    goals: List[str]
    medical_conditions: Optional[List[str]] = None


# Common Error Response
class ErrorDetail(BaseModel):
    """Error detail contract."""
    code: str
    message: str
    details: Optional[dict] = None


class ErrorResponse(BaseModel):
    """Standard error response contract."""
    success: bool = False
    error: ErrorDetail
    timestamp: datetime = Field(default_factory=datetime.utcnow)