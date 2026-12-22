from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID

class TokenData(BaseModel):
    email: Optional[str] = None

class UserBase(BaseModel):
    email: EmailStr
    full_name: str = Field(..., min_length=1, max_length=255)

class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=255)

class LoginCreate(BaseModel):
    """Schema for login - only email and password required."""
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=255)

class UserRead(UserBase):
    id: UUID
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class TokenBase(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenCreate(TokenBase):
    refresh_token: str

class TokenRead(TokenCreate):
    access_token_expires: datetime
    refresh_token_expires: datetime

    class Config:
        from_attributes = True

class Message(BaseModel):
    message: str


class PasswordResetRequest(BaseModel):
    """Schema for password reset request - only email required."""
    email: EmailStr


class PasswordResetVerify(BaseModel):
    """Schema for password reset verification - token and new password."""
    token: str
    new_password: str = Field(..., min_length=8, max_length=255)


class EmailVerificationRequest(BaseModel):
    """Schema for email verification request - only email required."""
    email: EmailStr


class EmailVerificationVerify(BaseModel):
    """Schema for email verification - token only."""
    token: str