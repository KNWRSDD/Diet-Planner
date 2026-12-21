from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, or_
from typing import List, Optional
import uuid
from datetime import datetime

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user, get_current_admin_user
from app.models.user import User
from app.models.food import FoodCategory, Food
from app.schemas.food import (
    FoodCategoryCreate, FoodCategoryUpdate, FoodCategoryRead,
    FoodCreate, FoodUpdate, FoodRead, FoodWithCategory
)

router = APIRouter()


# ==================== Food Category Endpoints ====================

@router.post("/categories", response_model=FoodCategoryRead, status_code=status.HTTP_201_CREATED, tags=["food-categories"])
def create_food_category(
    category_in: FoodCategoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Create a new food category (Admin only)."""
    existing = db.query(FoodCategory).filter(FoodCategory.name == category_in.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Food category already exists")

    category = FoodCategory(
        id=uuid.uuid4(),
        name=category_in.name,
        description=category_in.description,
    )
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


@router.get("/categories", response_model=List[FoodCategoryRead], tags=["food-categories"])
def list_food_categories(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
):
    """List all food categories."""
    categories = db.query(FoodCategory).offset(skip).limit(limit).all()
    return categories


@router.get("/categories/{category_id}", response_model=FoodCategoryRead, tags=["food-categories"])
def get_food_category(
    category_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a food category by ID."""
    category = db.query(FoodCategory).filter(FoodCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Food category not found")
    return category


@router.put("/categories/{category_id}", response_model=FoodCategoryRead, tags=["food-categories"])
def update_food_category(
    category_id: uuid.UUID,
    category_in: FoodCategoryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Update a food category (Admin only)."""
    category = db.query(FoodCategory).filter(FoodCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Food category not found")

    update_data = category_in.dict(exclude_unset=True)
    if "name" in update_data:
        existing = db.query(FoodCategory).filter(FoodCategory.name == update_data["name"]).first()
        if existing and existing.id != category_id:
            raise HTTPException(status_code=400, detail="Food category name already exists")

    for field, value in update_data.items():
        setattr(category, field, value)

    db.commit()
    db.refresh(category)
    return category


@router.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["food-categories"])
def delete_food_category(
    category_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Delete a food category (Admin only)."""
    category = db.query(FoodCategory).filter(FoodCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Food category not found")

    db.delete(category)
    db.commit()
    return None


# ==================== Food Endpoints ====================

@router.post("/", response_model=FoodRead, status_code=status.HTTP_201_CREATED, tags=["foods"])
def create_food(
    food_in: FoodCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Create a new food item (Admin only)."""
    if food_in.barcode:
        existing = db.query(Food).filter(Food.barcode == food_in.barcode).first()
        if existing:
            raise HTTPException(status_code=400, detail="Food with this barcode already exists")

    if food_in.category_id:
        category = db.query(FoodCategory).filter(FoodCategory.id == food_in.category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Food category not found")

    food = Food(
        id=uuid.uuid4(),
        name=food_in.name,
        category_id=food_in.category_id,
        calories_per_100g=food_in.calories_per_100g,
        protein_g_per_100g=food_in.protein_g_per_100g,
        carbs_g_per_100g=food_in.carbs_g_per_100g,
        fat_g_per_100g=food_in.fat_g_per_100g,
        fiber_g_per_100g=food_in.fiber_g_per_100g,
        sugar_g_per_100g=food_in.sugar_g_per_100g,
        sodium_mg_per_100g=food_in.sodium_mg_per_100g,
        brand=food_in.brand,
        barcode=food_in.barcode,
        serving_size_g=food_in.serving_size_g,
        is_verified=food_in.is_verified,
    )
    db.add(food)
    db.commit()
    db.refresh(food)
    return food


@router.get("/", response_model=List[FoodWithCategory], tags=["foods"])
def list_foods(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    category_id: Optional[uuid.UUID] = Query(None),
    search: Optional[str] = Query(None),
    is_verified: Optional[bool] = Query(None),
):
    """List all foods with optional filtering."""
    query = db.query(Food).options(joinedload(Food.category))

    if category_id:
        query = query.filter(Food.category_id == category_id)
    if search:
        query = query.filter(or_(Food.name.ilike(f"%{search}%"), Food.brand.ilike(f"%{search}%")))
    if is_verified is not None:
        query = query.filter(Food.is_verified == is_verified)

    foods = query.offset(skip).limit(limit).all()
    result = []
    for food in foods:
        result.append(FoodWithCategory(
            id=food.id,
            name=food.name,
            category_id=food.category_id,
            calories_per_100g=food.calories_per_100g,
            protein_g_per_100g=food.protein_g_per_100g,
            carbs_g_per_100g=food.carbs_g_per_100g,
            fat_g_per_100g=food.fat_g_per_100g,
            fiber_g_per_100g=food.fiber_g_per_100g,
            sugar_g_per_100g=food.sugar_g_per_100g,
            sodium_mg_per_100g=food.sodium_mg_per_100g,
            brand=food.brand,
            barcode=food.barcode,
            serving_size_g=food.serving_size_g,
            is_verified=food.is_verified,
            created_at=food.created_at,
            updated_at=food.updated_at,
            category_name=food.category.name if food.category else None,
        ))
    return result


@router.get("/{food_id}", response_model=FoodWithCategory, tags=["foods"])
def get_food(
    food_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a food item by ID."""
    food = db.query(Food).options(joinedload(Food.category)).filter(Food.id == food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    return FoodWithCategory(
        id=food.id,
        name=food.name,
        category_id=food.category_id,
        calories_per_100g=food.calories_per_100g,
        protein_g_per_100g=food.protein_g_per_100g,
        carbs_g_per_100g=food.carbs_g_per_100g,
        fat_g_per_100g=food.fat_g_per_100g,
        fiber_g_per_100g=food.fiber_g_per_100g,
        sugar_g_per_100g=food.sugar_g_per_100g,
        sodium_mg_per_100g=food.sodium_mg_per_100g,
        brand=food.brand,
        barcode=food.barcode,
        serving_size_g=food.serving_size_g,
        is_verified=food.is_verified,
        created_at=food.created_at,
        updated_at=food.updated_at,
        category_name=food.category.name if food.category else None,
    )


@router.put("/{food_id}", response_model=FoodRead, tags=["foods"])
def update_food(
    food_id: uuid.UUID,
    food_in: FoodUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Update a food item (Admin only)."""
    food = db.query(Food).filter(Food.id == food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")

    update_data = food_in.dict(exclude_unset=True)

    if "barcode" in update_data and update_data["barcode"]:
        existing = db.query(Food).filter(Food.barcode == update_data["barcode"]).first()
        if existing and existing.id != food_id:
            raise HTTPException(status_code=400, detail="Food with this barcode already exists")

    if "category_id" in update_data and update_data["category_id"]:
        category = db.query(FoodCategory).filter(FoodCategory.id == update_data["category_id"]).first()
        if not category:
            raise HTTPException(status_code=404, detail="Food category not found")

    for field, value in update_data.items():
        setattr(food, field, value)

    db.commit()
    db.refresh(food)
    return food


@router.delete("/{food_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["foods"])
def delete_food(
    food_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Delete a food item (Admin only)."""
    food = db.query(Food).filter(Food.id == food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")

    db.delete(food)
    db.commit()
    return None
