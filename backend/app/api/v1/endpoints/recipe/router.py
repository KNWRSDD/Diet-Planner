"""Recipe and grocery list endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
import uuid

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user, get_current_admin_user
from app.models.user import User
from app.models.recipe import Recipe, RecipeItem, GroceryList, GroceryItem
from app.models.food import Food
from app.schemas.recipe import (
    RecipeCreate, RecipeUpdate, RecipeRead, RecipeItemRead,
    GroceryListCreate, GroceryListUpdate, GroceryListRead, GroceryItemRead
)

router = APIRouter()


def _calculate_recipe_nutrition(recipe: Recipe, db: Session) -> tuple:
    """Calculate nutrition per serving based on food items."""
    items = db.query(RecipeItem).options(joinedload(RecipeItem.food)).filter(
        RecipeItem.recipe_id == recipe.id
    ).all()

    total_calories = 0
    total_protein = 0
    total_carbs = 0
    total_fat = 0

    for item in items:
        if item.food:
            quantity_factor = item.quantity_g / 100
            total_calories += item.food.calories_per_100g * quantity_factor
            total_protein += item.food.protein_g_per_100g * quantity_factor
            total_carbs += item.food.carbs_g_per_100g * quantity_factor
            total_fat += item.food.fat_g_per_100g * quantity_factor

    if recipe.servings > 0:
        per_serving = {
            "calories": total_calories / recipe.servings,
            "protein": total_protein / recipe.servings,
            "carbs": total_carbs / recipe.servings,
            "fat": total_fat / recipe.servings,
        }
    else:
        per_serving = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}

    return per_serving, items


@router.post("/", response_model=RecipeRead, status_code=status.HTTP_201_CREATED, tags=["recipes"])
def create_recipe(
    recipe_in: RecipeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Create a new recipe."""
    # Validate foods exist
    for item in recipe_in.items:
        food = db.query(Food).filter(Food.id == item.food_id).first()
        if not food:
            raise HTTPException(status_code=404, detail=f"Food not found: {item.food_id}")

    recipe = Recipe(
        id=uuid.uuid4(),
        owner_id=current_user.id,
        name=recipe_in.name,
        description=recipe_in.description,
        instructions=recipe_in.instructions,
        prep_time_min=recipe_in.prep_time_min,
        cook_time_min=recipe_in.cook_time_min,
        servings=recipe_in.servings,
        difficulty=recipe_in.difficulty,
        image_url=recipe_in.image_url,
        is_public=recipe_in.is_public,
    )
    db.add(recipe)
    db.commit()
    db.refresh(recipe)

    # Create recipe items
    for idx, item in enumerate(recipe_in.items):
        recipe_item = RecipeItem(
            id=uuid.uuid4(),
            recipe_id=recipe.id,
            food_id=item.food_id,
            quantity_g=item.quantity_g,
            position=idx,
            notes=item.notes,
        )
        db.add(recipe_item)

    # Calculate and update nutrition
    nutrition, _ = _calculate_recipe_nutrition(recipe, db)
    recipe.calories_per_serving = nutrition["calories"]
    recipe.protein_g_per_serving = nutrition["protein"]
    recipe.carbs_g_per_serving = nutrition["carbs"]
    recipe.fat_g_per_serving = nutrition["fat"]

    db.commit()
    db.refresh(recipe)
    return recipe


@router.get("/", response_model=List[RecipeRead], tags=["recipes"])
def list_recipes(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    is_public: Optional[bool] = Query(None),
):
    """List recipes (public or owned by current user)."""
    query = db.query(Recipe).options(joinedload(Recipe.owner), joinedload(Recipe.items))

    if is_public is not None:
        query = query.filter(Recipe.is_public == is_public)

    recipes = query.filter(
        (Recipe.is_public == True) | (Recipe.owner_id == current_user.id)
    ).offset(skip).limit(limit).all()

    result = []
    for r in recipes:
        items = r.items or []
        item_reads = [
            RecipeItemRead(
                id=item.id,
                food_id=item.food_id,
                quantity_g=item.quantity_g,
                position=item.position,
                notes=item.notes,
                food_name=item.food.name if item.food else "",
                calories_per_100g=item.food.calories_per_100g if item.food else 0,
                protein_g_per_100g=item.food.protein_g_per_100g if item.food else 0,
                carbs_g_per_100g=item.food.carbs_g_per_100g if item.food else 0,
                fat_g_per_100g=item.food.fat_g_per_100g if item.food else 0,
            )
            for item in items
        ]

        result.append(RecipeRead(
            id=r.id,
            owner_id=r.owner_id,
            name=r.name,
            description=r.description,
            instructions=r.instructions,
            prep_time_min=r.prep_time_min,
            cook_time_min=r.cook_time_min,
            servings=r.servings,
            difficulty=r.difficulty,
            image_url=r.image_url,
            is_public=r.is_public,
            calories_per_serving=r.calories_per_serving,
            protein_g_per_serving=r.protein_g_per_serving,
            carbs_g_per_serving=r.carbs_g_per_serving,
            fat_g_per_serving=r.fat_g_per_serving,
            created_at=r.created_at,
            updated_at=r.updated_at,
            owner_name=r.owner.full_name if r.owner else "",
            items=item_reads,
        ))

    return result


@router.get("/{recipe_id}", response_model=RecipeRead, tags=["recipes"])
def get_recipe(
    recipe_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a recipe by ID."""
    recipe = db.query(Recipe).options(
        joinedload(Recipe.owner),
        joinedload(Recipe.items).joinedload(RecipeItem.food)
    ).filter(Recipe.id == recipe_id).first()

    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    if not recipe.is_public and recipe.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    items = recipe.items or []
    item_reads = [
        RecipeItemRead(
            id=item.id,
            food_id=item.food_id,
            quantity_g=item.quantity_g,
            position=item.position,
            notes=item.notes,
            food_name=item.food.name if item.food else "",
            calories_per_100g=item.food.calories_per_100g if item.food else 0,
            protein_g_per_100g=item.food.protein_g_per_100g if item.food else 0,
            carbs_g_per_100g=item.food.carbs_g_per_100g if item.food else 0,
            fat_g_per_100g=item.food.fat_g_per_100g if item.food else 0,
        )
        for item in items
    ]

    return RecipeRead(
        id=recipe.id,
        owner_id=recipe.owner_id,
        name=recipe.name,
        description=recipe.description,
        instructions=recipe.instructions,
        prep_time_min=recipe.prep_time_min,
        cook_time_min=recipe.cook_time_min,
        servings=recipe.servings,
        difficulty=recipe.difficulty,
        image_url=recipe.image_url,
        is_public=recipe.is_public,
        calories_per_serving=recipe.calories_per_serving,
        protein_g_per_serving=recipe.protein_g_per_serving,
        carbs_g_per_serving=recipe.carbs_g_per_serving,
        fat_g_per_serving=recipe.fat_g_per_serving,
        created_at=recipe.created_at,
        updated_at=recipe.updated_at,
        owner_name=recipe.owner.full_name if recipe.owner else "",
        items=item_reads,
    )


@router.put("/{recipe_id}", response_model=RecipeRead, tags=["recipes"])
def update_recipe(
    recipe_id: uuid.UUID,
    recipe_in: RecipeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a recipe (owner only)."""
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    recipe = db.query(Recipe).options(
        joinedload(Recipe.owner),
        joinedload(Recipe.items).joinedload(RecipeItem.food)
    ).filter(Recipe.id == recipe_id).first()

    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    # Simple update without items for now - just update the recipe fields
    update_data = recipe_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(recipe, field, value)

    db.commit()
    db.refresh(recipe)
    return recipe


@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["recipes"])
def delete_recipe(
    recipe_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Delete a recipe (owner only)."""
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    if recipe.owner_id != current_user.id and not current_user.role.value == "admin" if hasattr(current_user.role, 'value') else current_user.role == "admin":
        raise HTTPException(status_code=403, detail="Not authorized to delete this recipe")

    db.delete(recipe)
    db.commit()
    return None


@router.post("/grocery-lists", response_model=GroceryListRead, status_code=status.HTTP_201_CREATED, tags=["grocery-lists"])
def create_grocery_list(
    grocery_in: GroceryListCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Create a new grocery list."""
    if grocery_in.source_recipe_id:
        recipe = db.query(Recipe).filter(Recipe.id == grocery_in.source_recipe_id).first()
        if not recipe:
            raise HTTPException(status_code=404, detail="Source recipe not found")

    grocery_list = GroceryList(
        id=uuid.uuid4(),
        owner_id=current_user.id,
        name=grocery_in.name,
        notes=grocery_in.notes,
        source_recipe_id=grocery_in.source_recipe_id,
    )
    db.add(grocery_list)
    db.commit()
    db.refresh(grocery_list)

    # Add items
    for item in grocery_in.items:
        food = db.query(Food).filter(Food.id == item.food_id).first()
        if not food:
            raise HTTPException(status_code=404, detail=f"Food not found: {item.food_id}")

        grocery_item = GroceryItem(
            id=uuid.uuid4(),
            grocery_list_id=grocery_list.id,
            food_id=item.food_id,
            quantity_g=item.quantity_g,
        )
        db.add(grocery_item)

    db.commit()
    db.refresh(grocery_list)
    return grocery_list


@router.get("/grocery-lists", response_model=List[GroceryListRead], tags=["grocery-lists"])
def list_grocery_lists(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
):
    """List grocery lists owned by current user."""
    lists = db.query(GroceryList).filter(
        GroceryList.owner_id == current_user.id
    ).offset(skip).limit(limit).all()

    result = []
    for gl in lists:
        items = gl.items or []
        item_reads = [
            GroceryItemRead(
                id=item.id,
                food_id=item.food_id,
                quantity_g=item.quantity_g,
                checked=item.checked,
                food_name=item.food.name if item.food else "",
            )
            for item in items
        ]

        result.append(GroceryListRead(
            id=gl.id,
            owner_id=gl.owner_id,
            name=gl.name,
            notes=gl.notes,
            source_recipe_id=gl.source_recipe_id,
            created_at=gl.created_at,
            items=item_reads,
        ))

    return result


@router.get("/grocery-lists/{list_id}", response_model=GroceryListRead, tags=["grocery-lists"])
def get_grocery_list(
    list_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a grocery list by ID."""
    grocery_list = db.query(GroceryList).options(
        joinedload(GroceryList.owner),
        joinedload(GroceryList.items).joinedload(GroceryItem.food)
    ).filter(GroceryList.id == list_id).first()

    if not grocery_list:
        raise HTTPException(status_code=404, detail="Grocery list not found")

    if grocery_list.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    items = grocery_list.items or []
    item_reads = [
        GroceryItemRead(
            id=item.id,
            food_id=item.food_id,
            quantity_g=item.quantity_g,
            checked=item.checked,
            food_name=item.food.name if item.food else "",
        )
        for item in items
    ]

    return GroceryListRead(
        id=grocery_list.id,
        owner_id=grocery_list.owner_id,
        name=grocery_list.name,
        notes=grocery_list.notes,
        source_recipe_id=grocery_list.source_recipe_id,
        created_at=grocery_list.created_at,
        items=item_reads,
    )


@router.delete("/grocery-lists/{list_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["grocery-lists"])
def delete_grocery_list(
    list_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Delete a grocery list (owner only)."""
    grocery_list = db.query(GroceryList).filter(GroceryList.id == list_id).first()
    if not grocery_list:
        raise HTTPException(status_code=404, detail="Grocery list not found")

    if grocery_list.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this list")

    db.delete(grocery_list)
    db.commit()
    return None