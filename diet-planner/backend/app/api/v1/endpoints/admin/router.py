"""Admin endpoints: user management, role promotion, platform stats.

All routes require the admin role via get_current_admin_user.
"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
import uuid

from app.core.database import get_db
from app.dependencies.auth import get_current_admin_user
from app.models.user import User, UserRole
from app.models.food import Food, FoodCategory
from app.models.diet_plan import DietPlan
from app.models.recipe import Recipe
from app.schemas.auth import UserRead
from app.schemas.admin import (
    AdminUserRead,
    AdminUserRoleUpdate,
    AdminUserActiveUpdate,
    AdminStatsRead,
)

router = APIRouter()


def _get_target_user(db: Session, user_id: uuid.UUID) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# ==================== User listing ====================

@router.get("/users", response_model=List[AdminUserRead], tags=["admin-users"])
def list_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
    search: Optional[str] = Query(None, description="Search email or full name"),
    role: Optional[str] = Query(None, pattern="^(user|trainer|admin)$"),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
):
    """List all users with optional search and role filter (Admin only)."""
    query = db.query(User)
    if search:
        like = f"%{search}%"
        query = query.filter(
            (User.email.ilike(like)) | (User.full_name.ilike(like))
        )
    if role:
        query = query.filter(User.role == UserRole(role))
    users = query.order_by(User.created_at.desc()).offset(skip).limit(limit).all()
    return users


@router.get("/users/{user_id}", response_model=AdminUserRead, tags=["admin-users"])
def get_user(
    user_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Get any user by ID (Admin only)."""
    return _get_target_user(db, user_id)


# ==================== Role & status management ====================

@router.patch("/users/{user_id}/role", response_model=AdminUserRead, tags=["admin-users"])
def update_user_role(
    user_id: uuid.UUID,
    payload: AdminUserRoleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Promote or demote a user's role (Admin only).

    Admins cannot change their own role — prevents locking out the last admin.
    """
    if user_id == current_user.id:
        raise HTTPException(
            status_code=400, detail="Admins cannot change their own role"
        )
    target = _get_target_user(db, user_id)
    try:
        target.role = UserRole(payload.role)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid role")
    db.commit()
    db.refresh(target)
    return target


@router.patch("/users/{user_id}/status", response_model=AdminUserRead, tags=["admin-users"])
def update_user_status(
    user_id: uuid.UUID,
    payload: AdminUserActiveUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Activate or deactivate a user account (Admin only).

    Deactivated users fail get_current_active_user, so their tokens stop working.
    Admins cannot deactivate themselves.
    """
    if user_id == current_user.id:
        raise HTTPException(
            status_code=400, detail="Admins cannot change their own status"
        )
    target = _get_target_user(db, user_id)
    target.is_active = payload.is_active
    db.commit()
    db.refresh(target)
    return target


@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["admin-users"])
def delete_user(
    user_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Permanently delete a user and all their data (Admin only).

    Admins cannot delete themselves.
    """
    if user_id == current_user.id:
        raise HTTPException(
            status_code=400, detail="Admins cannot delete their own account"
        )
    target = _get_target_user(db, user_id)
    db.delete(target)
    db.commit()
    return None


# ==================== Platform stats ====================

@router.get("/stats", response_model=AdminStatsRead, tags=["admin-stats"])
def get_admin_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
):
    """Platform-wide counters (Admin only)."""
    total_users = db.query(func.count(User.id)).scalar() or 0
    total_trainers = db.query(func.count(User.id)).filter(
        User.role == UserRole.TRAINER).scalar() or 0
    total_admins = db.query(func.count(User.id)).filter(
        User.role == UserRole.ADMIN).scalar() or 0
    active_users = db.query(func.count(User.id)).filter(
        User.is_active.is_(True)).scalar() or 0
    verified_users = db.query(func.count(User.id)).filter(
        User.is_verified.is_(True)).scalar() or 0
    return AdminStatsRead(
        total_users=total_users,
        total_trainers=total_trainers,
        total_admins=total_admins,
        active_users=active_users,
        verified_users=verified_users,
    )
