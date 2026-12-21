from fastapi import APIRouter
from app.api.v1.endpoints.auth.router import router as auth_router
from app.api.v1.endpoints.profile.router import router as profile_router
from app.api.v1.endpoints.food.router import router as food_router
from app.api.v1.endpoints.diet_plan.router import router as diet_plan_router
from app.api.v1.endpoints.meal_tracking.router import router as meal_tracking_router
from app.api.v1.endpoints.weight_tracking.router import router as weight_tracking_router
from app.api.v1.endpoints.water_tracking.router import router as water_tracking_router
from app.api.v1.endpoints.trainer.router import router as trainer_router
from app.api.v1.endpoints.recipe.router import router as recipe_router
from app.api.v1.endpoints.admin.router import router as admin_router

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(profile_router, prefix="/profile", tags=["profile"])
api_router.include_router(food_router, prefix="/foods", tags=["foods"])
api_router.include_router(diet_plan_router, prefix="/diet-plans", tags=["diet-plans"])
api_router.include_router(meal_tracking_router, prefix="/meals", tags=["meal-tracking"])
api_router.include_router(weight_tracking_router, prefix="/weight", tags=["weight-tracking"])
api_router.include_router(water_tracking_router, prefix="/water", tags=["water-tracking"])
api_router.include_router(trainer_router, prefix="/trainer", tags=["trainer"])
api_router.include_router(recipe_router, prefix="/recipes", tags=["recipes"])
api_router.include_router(admin_router, prefix="/admin", tags=["admin"])
