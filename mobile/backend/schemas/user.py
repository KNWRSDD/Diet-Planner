"""User schemas for the Mobile Backend."""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from uuid import UUID
from datetime import datetime


class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8)
    first_name: Optional[str] = None
    last_name: Optional[str] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: UUID
    email: str
    username: str
    role: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None


class UserProfileUpdate(BaseModel):
    gender: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    dietary_preferences: Optional[str] = None


class TrainerProfileCreate(BaseModel):
    experience_years: Optional[int] = None
    hourly_rate: Optional[float] = None
    bio: Optional[str] = None
    certifications: List[str] = []


class TrainerProfileResponse(BaseModel):
    id: UUID
    user_id: UUID
    experience_years: Optional[int]
    hourly_rate: Optional[float]
    bio: Optional[str]
    certifications: Optional[str]

    class Config:
        from_attributes = True


class ClientProfileCreate(BaseModel):
    plan: Optional[str] = None
    goals: List[str] = []
    medical_conditions: List[str] = []


class ClientProfileResponse(BaseModel):
    id: UUID
    user_id: UUID
    trainer_id: Optional[UUID]
    plan: Optional[str]
    goals: Optional[str]
    medical_conditions: Optional[str]

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int


class TokenData(BaseModel):
    user_id: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    token_type: Optional[str] = None


# Generic API response wrapper
from typing import Generic, TypeVar

T = TypeVar("T")


class APIResponse(BaseModel, Generic[T]):
    """Standard API response wrapper."""
    success: bool
    message: str = ""
    data: Optional[T] = None


class UserInfo(BaseModel):
    """User profile information."""
    id: str
    email: str
    username: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: str
    is_active: bool


class TokenResponse(BaseModel):
    """Login/refresh token response."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int