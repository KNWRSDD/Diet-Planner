"""Route registration for the Web Backend."""

from fastapi import APIRouter

from .auth import router as auth_router
from .users import router as users_router
from .food import router as food_router
from .nutrition import router as nutrition_router
from .diet import router as diet_router
from .meals import router as meals_router
from .water import router as water_router
from .weight import router as weight_router
from .recipes import router as recipes_router
from .groceries import router as groceries_router
from .notifications import router as notifications_router
from .admin import router as admin_router

router = APIRouter()

router.include_router(auth_router, prefix="/auth", tags=["Authentication"])
router.include_router(users_router, prefix="/users", tags=["Users"])
router.include_router(food_router, prefix="/foods", tags=["Food Database"])
router.include_router(nutrition_router, prefix="/nutrition", tags=["Nutrition Calculator"])
router.include_router(diet_router, prefix="/diet-plans", tags=["Diet Planning"])
router.include_router(meals_router, prefix="/meals", tags=["Meal Tracking"])
router.include_router(water_router, prefix="/water", tags=["Water Tracking"])
router.include_router(weight_router, prefix="/weight", tags=["Weight Tracking"])
router.include_router(recipes_router, prefix="/recipes", tags=["Recipes"])
router.include_router(groceries_router, prefix="/groceries", tags=["Grocery Lists"])
router.include_router(notifications_router, prefix="/notifications", tags=["Notifications"])
router.include_router(admin_router, prefix="/admin", tags=["Admin"])

__all__ = ["router"]