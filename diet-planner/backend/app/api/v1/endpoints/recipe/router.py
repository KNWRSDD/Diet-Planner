"""Recipe and grocery list endpoints."""

import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user
from app.models.food import Food
from app.models.recipe import Difficulty, GroceryItem, GroceryList, Recipe, RecipeItem
from app.models.user import User
from app.schemas.recipe import (
    GroceryItemIn,
    GroceryListCreate,
    GroceryListRead,
    GroceryListUpdate,
    RecipeCreate,
    RecipeItemIn,
    RecipeItemRead,
    RecipeRead,
    RecipeUpdate,
)

router = APIRouter()


def _recalc_recipe_nutrition(db: Session, recipe: Recipe) -> None:
    """Aggregate item nutrition into per-serving totals."""
    totals = {"cal": 0.0, "p": 0.0, "c": 0.0, "f": 0.0}
    for item in recipe.items:
        food = item.food
        if food is None:
            continue
        scale = item.quantity_g / 100.0
        totals["cal"] += food.calories_per_100g * scale
        totals["p"] += food.protein_g_per_100g * scale
        totals["c"] += food.carbs_g_per_100g * scale
        totals["f"] += food.fat_g_per_100g * scale

    servings = recipe.servings or 1
    recipe.calories_per_serving = round(totals["cal"] / servings, 1)
    recipe.protein_g_per_serving = round(totals["p"] / servings, 1)
    recipe.carbs_g_per_serving = round(totals["c"] / servings, 1)
    recipe.fat_g_per_serving = round(totals["f"] / servings, 1)


def _serialize_item(db: Session, item: RecipeItem) -> RecipeItemRead:
    food = item.food
    return RecipeItemRead(
        id=item.id,
        food_id=item.food_id,
        quantity_g=item.quantity_g,
        position=item.position,
        notes=item.notes,
        food_name=food.name if food else "",
        calories_per_100g=food.calories_per_100g if food else 0,
        protein_g_per_100g=food.protein_g_per_100g if food else 0,
        carbs_g_per_100g=food.carbs_g_per_100g if food else 0,
        fat_g_per_100g=food.fat_g_per_100g if food else 0,
    )


def _serialize_recipe(recipe: Recipe, owner: User | None = None) -> RecipeRead:
    owner_name = ""
    if owner is not None:
        owner_name = owner.full_name or ""
    elif recipe.owner is not None:
        owner_name = recipe.owner.full_name or ""
    return RecipeRead(
        id=recipe.id,
        owner_id=recipe.owner_id,
        name=recipe.name,
        description=recipe.description,
        instructions=recipe.instructions,
        prep_time_min=recipe.prep_time_min,
        cook_time_min=recipe.cook_time_min,
        servings=recipe.servings,
        difficulty=recipe.difficulty.value if isinstance(recipe.difficulty, Difficulty)
        else str(recipe.difficulty),
        image_url=recipe.image_url,
        is_public=recipe.is_public,
        calories_per_serving=recipe.calories_per_serving,
        protein_g_per_serving=recipe.protein_g_per_serving,
        carbs_g_per_serving=recipe.carbs_g_per_serving,
        fat_g_per_serving=recipe.fat_g_per_serving,
        created_at=recipe.created_at,
        updated_at=recipe.updated_at,
        owner_name=owner_name,
        items=[
            RecipeItemRead(
                id=i.id,
                food_id=i.food_id,
                quantity_g=i.quantity_g,
                position=i.position,
                notes=i.notes,
                food_name=i.food.name if i.food else "",
                calories_per_100g=i.food.calories_per_100g if i.food else 0,
                protein_g_per_100g=i.food.protein_g_per_100g if i.food else 0,
                carbs_g_per_100g=i.food.carbs_g_per_100g if i.food else 0,
                fat_g_per_100g=i.food.fat_g_per_100g if i.food else 0,
            )
            for i in recipe.items
        ],
    )


def _get_owned_recipe(db: Session, recipe_id: uuid.UUID, user: User) -> Recipe:
    """Fetch a recipe the user may read (own, or public)."""
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    if recipe.owner_id != user.id and not recipe.is_public:
        raise HTTPException(status_code=403, detail="Not authorized to view this recipe")
    return recipe


def _get_editable_recipe(db: Session, recipe_id: uuid.UUID, user: User) -> Recipe:
    recipe = _get_owned_recipe(db, recipe_id, user)
    if recipe.owner_id != user.id:
        raise HTTPException(status_code=403, detail="Only the owner can modify this recipe")
    return recipe


# ---------- Recipes ----------

@router.post("/", response_model=RecipeRead, status_code=status.HTTP_201_CREATED)
def create_recipe(
    payload: RecipeCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Create a recipe with its ingredient items."""
    if payload.items:
        food_ids = {i.food_id for i in payload.items}
        found = db.query(Food).filter(Food.id.in_(food_ids)).all()
        if len(found) != len(food_ids):
            raise HTTPException(status_code=400, detail="One or more food items not found")

    recipe = Recipe(
        id=uuid.uuid4(),
        owner_id=current_user.id,
        name=payload.name,
        description=payload.description,
        instructions=payload.instructions,
        prep_time_min=payload.prep_time_min,
        cook_time_min=payload.cook_time_min,
        servings=payload.servings,
        difficulty=Difficulty(payload.difficulty),
        image_url=payload.image_url,
        is_public=payload.is_public,
    )
    for pos, item_in in enumerate(payload.items):
        recipe.items.append(RecipeItem(
            id=uuid.uuid4(),
            food_id=item_in.food_id,
            quantity_g=item_in.quantity_g,
            position=pos,
            notes=item_in.notes,
        ))
    db.add(recipe)
    db.commit()
    db.refresh(recipe)
    _recalc_recipe_nutrition(db, recipe)
    db.commit()
    db.refresh(recipe)
    return _serialize_recipe(recipe, current_user)


@router.get("/", response_model=list[RecipeRead])
def list_recipes(
    include_public: bool = Query(True, description="Also include public recipes from others"),
    search: str | None = Query(None, max_length=200),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """List own recipes (and optionally public ones from others)."""
    query = db.query(Recipe).filter(
        (Recipe.owner_id == current_user.id) | (Recipe.is_public == True)  # noqa: E712
    )
    if not include_public:
        query = db.query(Recipe).filter(Recipe.owner_id == current_user.id)
    if search:
        query = query.filter(Recipe.name.ilike(f"%{search}%"))
    recipes = query.order_by(Recipe.created_at.desc()).all()
    return [_serialize_recipe(r) for r in recipes]


@router.get("/mine", response_model=list[RecipeRead])
def list_my_recipes(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """List only the current user's recipes."""
    recipes = db.query(Recipe).filter(Recipe.owner_id == current_user.id) \
        .order_by(Recipe.created_at.desc()).all()
    return [_serialize_recipe(r) for r in recipes]


@router.get("/{recipe_id}", response_model=RecipeRead)
def get_recipe(
    recipe_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Get a single recipe (own or public)."""
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    if recipe.owner_id != current_user.id and not recipe.is_public:
        raise HTTPException(status_code=403, detail="Not authorized to view this recipe")
    return _serialize_recipe(recipe)


@router.put("/{recipe_id}", response_model=RecipeRead)
def update_recipe(
    recipe_id: uuid.UUID,
    payload: RecipeUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Update recipe metadata (not items — use the items endpoints)."""
    recipe = _get_editable_recipe(db, recipe_id, current_user)
    updates = payload.dict(exclude_unset=True)
    if "difficulty" in updates and updates["difficulty"] is not None:
        updates["difficulty"] = Difficulty(updates["difficulty"])
    for field, value in updates.items():
        setattr(recipe, field, value)
    db.commit()
    db.refresh(recipe)
    _recalc_recipe_nutrition(db, recipe)  # servings may have changed
    db.commit()
    db.refresh(recipe)
    return _serialize_recipe(recipe)


@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(
    recipe_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Delete a recipe."""
    recipe = _get_editable_recipe(db, recipe_id, current_user)
    db.delete(recipe)
    db.commit()


@router.post("/{recipe_id}/items", response_model=RecipeRead, status_code=status.HTTP_201_CREATED)
def add_recipe_item(
    recipe_id: uuid.UUID,
    payload: RecipeItemIn,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Add an ingredient to a recipe."""
    recipe = _get_editable_recipe(db, recipe_id, current_user)
    food = db.query(Food).filter(Food.id == payload.food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")

    recipe.items.append(RecipeItem(
        id=uuid.uuid4(),
        food_id=payload.food_id,
        quantity_g=payload.quantity_g,
        position=len(recipe.items),
        notes=payload.notes,
    ))
    db.commit()
    db.refresh(recipe)
    _recalc_recipe_nutrition(db, recipe)
    db.commit()
    db.refresh(recipe)
    return _serialize_recipe(recipe)


@router.delete("/{recipe_id}/items/{item_id}", response_model=RecipeRead)
def remove_recipe_item(
    recipe_id: uuid.UUID,
    item_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Remove an ingredient from a recipe."""
    recipe = _get_editable_recipe(db, recipe_id, current_user)
    item = next((i for i in recipe.items if i.id == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found in recipe")
    db.delete(item)
    db.commit()
    db.refresh(recipe)
    _recalc_recipe_nutrition(db, recipe)
    db.commit()
    db.refresh(recipe)
    return _serialize_recipe(recipe)


# ---------- Grocery lists ----------

def _serialize_grocery_list(gl: GroceryList) -> GroceryListRead:
    return GroceryListRead(
        id=gl.id,
        owner_id=gl.owner_id,
        name=gl.name,
        notes=gl.notes,
        source_recipe_id=gl.source_recipe_id,
        created_at=gl.created_at,
        items=[
            {
                "id": i.id,
                "food_id": i.food_id,
                "quantity_g": i.quantity_g,
                "checked": i.checked,
                "food_name": i.food.name if i.food else "",
            }
            for i in gl.items
        ],
    )


@router.post("/grocery-lists", response_model=GroceryListRead,
             status_code=status.HTTP_201_CREATED)
def create_grocery_list(
    payload: GroceryListCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Create a grocery list, optionally from a recipe's ingredients."""
    gl = GroceryList(
        id=uuid.uuid4(),
        owner_id=current_user.id,
        name=payload.name,
        notes=payload.notes,
        source_recipe_id=payload.source_recipe_id,
    )

    items_in = list(payload.items)
    if payload.source_recipe_id:
        source = db.query(Recipe).filter(Recipe.id == payload.source_recipe_id).first()
        if not source:
            raise HTTPException(status_code=404, detail="Source recipe not found")
        if source.owner_id != current_user.id and not source.is_public:
            raise HTTPException(status_code=403,
                                detail="Not authorized to use this recipe")
        items_in.extend(GroceryItemIn(food_id=i.food_id, quantity_g=i.quantity_g)
                        for i in source.items)

    if not items_in:
        raise HTTPException(status_code=400,
                            detail="Provide items or a source_recipe_id")

    # Merge duplicate foods by summing quantities.
    merged: dict = {}
    for item_in in items_in:
        merged[item_in.food_id] = merged.get(item_in.food_id, 0) + item_in.quantity_g

    valid_foods = {f.id: f for f in db.query(Food).filter(Food.id.in_(merged)).all()}
    if len(valid_foods) != len(merged):
        raise HTTPException(status_code=400, detail="One or more food items not found")

    for food_id, qty in merged.items():
        gl.items.append(GroceryItem(id=uuid.uuid4(), food_id=food_id, quantity_g=qty))

    db.add(gl)
    db.commit()
    db.refresh(gl)
    return _serialize_grocery_list(gl)


@router.get("/grocery-lists", response_model=list[GroceryListRead])
def list_grocery_lists(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """List the current user's grocery lists."""
    lists = db.query(GroceryList).filter(GroceryList.owner_id == current_user.id) \
        .order_by(GroceryList.created_at.desc()).all()
    return [_serialize_grocery_list(gl) for gl in lists]


@router.get("/grocery-lists/{list_id}", response_model=GroceryListRead)
def get_grocery_list(
    list_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Get one grocery list."""
    gl = db.query(GroceryList).filter(
        GroceryList.id == list_id, GroceryList.owner_id == current_user.id
    ).first()
    if not gl:
        raise HTTPException(status_code=404, detail="Grocery list not found")
    return _serialize_grocery_list(gl)


@router.put("/grocery-lists/{list_id}", response_model=GroceryListRead)
def update_grocery_list(
    list_id: uuid.UUID,
    payload: GroceryListUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Rename / re-note a grocery list."""
    gl = db.query(GroceryList).filter(
        GroceryList.id == list_id, GroceryList.owner_id == current_user.id
    ).first()
    if not gl:
        raise HTTPException(status_code=404, detail="Grocery list not found")
    for field, value in payload.dict(exclude_unset=True).items():
        setattr(gl, field, value)
    db.commit()
    db.refresh(gl)
    return _serialize_grocery_list(gl)


@router.delete("/grocery-lists/{list_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_grocery_list(
    list_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Delete a grocery list."""
    gl = db.query(GroceryList).filter(
        GroceryList.id == list_id, GroceryList.owner_id == current_user.id
    ).first()
    if not gl:
        raise HTTPException(status_code=404, detail="Grocery list not found")
    db.delete(gl)
    db.commit()


@router.patch("/grocery-lists/{list_id}/items/{item_id}", response_model=GroceryListRead)
def toggle_grocery_item(
    list_id: uuid.UUID,
    item_id: uuid.UUID,
    checked: bool = Query(..., description="New checked state"),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    """Check/uncheck an item on a grocery list."""
    gl = db.query(GroceryList).filter(
        GroceryList.id == list_id, GroceryList.owner_id == current_user.id
    ).first()
    if not gl:
        raise HTTPException(status_code=404, detail="Grocery list not found")
    item = next((i for i in gl.items if i.id == item_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found on list")
    item.checked = checked
    db.commit()
    db.refresh(gl)
    return _serialize_grocery_list(gl)
