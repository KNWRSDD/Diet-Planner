"""User schemas for the Web Backend."""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID


# User authentication schemas
class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8, max_length=128)
    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: UUID
    email: str
    username: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: str
    is_active: bool
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenData(BaseModel):
    user_id: Optional[UUID] = None
    email: Optional[str] = None
    role: Optional[str] = None


# Profile schemas
class UserProfileUpdate(BaseModel):
    gender: Optional[str] = None
    height: Optional[int] = None
    weight: Optional[int] = None
    birth_date: Optional[datetime] = None
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    dietary_preferences: Optional[str] = None


class TrainerProfileCreate(BaseModel):
    experience_years: int = Field(..., ge=0)
    hourly_rate: Optional[float] = Field(None, ge=0)
    bio: Optional[str] = None
    certifications: Optional[List[str]] = None


class TrainerProfileResponse(BaseModel):
    user_id: UUID
    experience_years: int
    hourly_rate: Optional[float]
    bio: Optional[str]
    certifications: Optional[List[str]]

    class Config:
        from_attributes = True


class ClientProfileCreate(BaseModel):
    plan: Optional[str] = None
    goals: Optional[List[str]] = None
    medical_conditions: Optional[List[str]] = None


class ClientProfileResponse(BaseModel):
    client_id: UUID
    user_id: UUID
    assigned_trainer_id: Optional[UUID] = None
    plan: Optional[str]
    goals: Optional[List[str]]
    medical_conditions: Optional[List[str]]

    class Config:
        from_attributes = True