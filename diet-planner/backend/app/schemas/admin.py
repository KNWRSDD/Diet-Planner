from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from uuid import UUID
from enum import Enum


class AdminListQuery(BaseModel):
    """Query params for admin user listing."""
    search: Optional[str] = None
    role: Optional[str] = None
    skip: int = Field(default=0, ge=0)
    limit: int = Field(default=50, ge=1, le=100)


class AdminUserRead(BaseModel):
    id: UUID
    email: EmailStr
    full_name: str
    role: str
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class AdminUserRoleUpdate(BaseModel):
    """Promote/demote a user's role."""
    role: str = Field(..., pattern="^(user|trainer|admin)$")


class AdminUserActiveUpdate(BaseModel):
    is_active: bool


class AdminStatsRead(BaseModel):
    total_users: int
    total_trainers: int
    total_admins: int
    active_users: int
    verified_users: int


class AdminUserDelete(BaseModel):
    """Guard so an admin can't delete themselves."""
    pass
