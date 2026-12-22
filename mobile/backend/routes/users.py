"""User routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, status
from uuid import UUID
from typing import Optional
from pydantic import BaseModel

from ...services.user import UserService
from ...schemas.user import UserUpdate, UserProfileUpdate, TrainerProfileCreate, ClientProfileCreate
from ...models.user import User
from ...routes.auth import get_current_user

router = APIRouter()


class MeResponse(BaseModel):
    id: str
    email: str
    username: str
    role: str


@router.get("/me", response_model=MeResponse)
def get_me(current: User = Depends(get_current_user)):
    return MeResponse(
        id=str(current.id),
        email=current.email,
        username=current.username,
        role=current.role,
    )


@router.put("/me", response_model=dict)
def update_me(user_data: UserUpdate, current: User = Depends(get_current_user)):
    user = UserService.update_user(current.id, user_data)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "id": str(user.id),
        "email": user.email,
        "username": user.username,
        "role": user.role,
    }


@router.post("/trainer/profile", response_model=dict)
def create_trainer_profile(trainer_data: TrainerProfileCreate, current: User = Depends(get_current_user)):
    profile = UserService.create_trainer_profile(current.id, trainer_data)
    if not profile:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "id": str(profile.id),
        "user_id": str(profile.user_id),
        "experience_years": profile.experience_years,
        "hourly_rate": profile.hourly_rate,
        "bio": profile.bio,
        "certifications": profile.certifications,
    }


@router.post("/trainer/assign-client", response_model=dict)
def assign_client(client_data: ClientProfileCreate, current: User = Depends(get_current_user)):
    profile = UserService.assign_client(current.id, client_data.user_id, client_data.plan)
    if not profile:
        raise HTTPException(status_code=404, detail="Client not found")
    return {
        "id": str(profile.id),
        "user_id": str(profile.user_id),
        "plan": profile.plan,
    }