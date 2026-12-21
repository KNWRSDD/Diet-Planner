from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID
from app.models.profile import SexEnum, ActivityLevelEnum, FitnessGoalEnum

class ProfileBase(BaseModel):
    age: Optional[int] = Field(None, ge=1, le=120)
    sex: Optional[SexEnum] = None
    height_cm: Optional[float] = Field(None, gt=0, le=300)
    current_weight_kg: Optional[float] = Field(None, gt=0, le=500)
    target_weight_kg: Optional[float] = Field(None, gt=0, le=500)
    activity_level: Optional[ActivityLevelEnum] = None
    fitness_goal: Optional[FitnessGoalEnum] = None
    dietary_preference: Optional[str] = Field(None, max_length=100)
    allergies: Optional[str] = Field(None, max_length=500)
    restrictions: Optional[str] = Field(None, max_length=500)

class ProfileCreate(ProfileBase):
    pass

class ProfileUpdate(ProfileBase):
    pass

class ProfileRead(ProfileBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
