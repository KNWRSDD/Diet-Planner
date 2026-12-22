"""User profile API endpoints for Mobile backend."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status, Body

from .auth import get_current_user, get_current_active_user
from ...db.session import get_db
from ...models.user import User
from schemas import APIResponse, UserInfo, GoalType


router = APIRouter()


# Get Current User Profile
@router.get("/users/me", response_model=UserInfo)
async def get_profile(current_user: User = Depends(get_current_active_user)):
    """Get current user profile."""
    return UserInfo(
        id=str(current_user.id),
        email=current_user.email,
        username=current_user.first_name + " " + current_user.last_name,
        first_name=current_user.first_name,
        last_name=current_user.last_name,
        role=current_user.role.value if hasattr(current_user.role, 'value') else current_user.role,
        is_active=current_user.is_active
    )


# Update User Profile
@router.put("/users/me", response_model=APIResponse[UserInfo])
async def update_profile(
    update_data: dict,
    current_user: User = Depends(get_current_active_user),
    db: Annotated[object, Depends(get_db)]
):
    """Update current user profile."""
    if "first_name" in update_data:
        current_user.first_name = update_data["first_name"]
    if "last_name" in update_data:
        current_user.last_name = update_data["last_name"]
    if "height_cm" in update_data:
        current_user.height_cm = update_data["height_cm"]
    if "weight_kg" in update_data:
        current_user.weight_kg = update_data["weight_kg"]
    if "age" in update_data:
        pass  # Age is calculated from date_of_birth
    if "activity_level" in update_data:
        pass  # Store activity level
    if "goal_type" in update_data:
        pass  # Store goal type

    db.commit()
    db.refresh(current_user)

    return APIResponse[UserInfo](
        success=True,
        message="Profile updated successfully",
        data=UserInfo(
            id=str(current_user.id),
            email=current_user.email,
            username=current_user.first_name + " " + current_user.last_name,
            first_name=current_user.first_name,
            last_name=current_user.last_name,
            role=current_user.role.value if hasattr(current_user.role, 'value') else current_user.role,
            is_active=current_user.is_active
        )
    )