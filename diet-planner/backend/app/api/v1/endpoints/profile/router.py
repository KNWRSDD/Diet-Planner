from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import uuid

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user
from app.models.user import User
from app.models.profile import UserProfile
from app.nutrition.engine import calculate_nutrition_targets
from app.schemas.profile import ProfileCreate, ProfileUpdate, ProfileRead
from app.schemas.nutrition import NutritionTargetsRead

router = APIRouter()

@router.get("/", response_model=ProfileRead)
def get_user_profile(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get current user's profile."""
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Please create one.")
    return profile

@router.post("/", response_model=ProfileRead, status_code=status.HTTP_201_CREATED)
def create_user_profile(
    profile_in: ProfileCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create current user's profile."""
    existing_profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    if existing_profile:
        raise HTTPException(status_code=400, detail="Profile already exists. Use PUT to update.")

    profile = UserProfile(
        id=uuid.uuid4(),
        user_id=current_user.id,
        **profile_in.dict(exclude_unset=True)
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile

@router.put("/", response_model=ProfileRead)
def update_user_profile(
    profile_in: ProfileUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Update current user's profile."""
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    if not profile:
        # Create if not exists
        profile = UserProfile(
            id=uuid.uuid4(),
            user_id=current_user.id,
            **profile_in.dict(exclude_unset=True)
        )
        db.add(profile)
    else:
        update_data = profile_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(profile, field, value)

    db.commit()
    db.refresh(profile)
    return profile


@router.get("/nutrition-targets", response_model=NutritionTargetsRead)
def get_nutrition_targets(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Calculate personalized daily nutrition targets from the user's profile.

    Uses Mifflin-St Jeor BMR x activity multiplier, adjusted for fitness goal.
    """
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Please create one first.")

    required = {
        "age": profile.age,
        "sex": profile.sex,
        "height_cm": profile.height_cm,
        "current_weight_kg": profile.current_weight_kg,
        "activity_level": profile.activity_level,
        "fitness_goal": profile.fitness_goal,
    }
    missing = [name for name, value in required.items() if value is None]
    if missing:
        raise HTTPException(
            status_code=400,
            detail=f"Profile is missing required fields for nutrition calculation: {', '.join(missing)}"
        )

    targets = calculate_nutrition_targets(
        weight_kg=profile.current_weight_kg,
        height_cm=profile.height_cm,
        age=profile.age,
        sex=profile.sex,
        activity_level=profile.activity_level,
        fitness_goal=profile.fitness_goal,
    )
    return targets
