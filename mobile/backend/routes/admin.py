"""Admin routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional

from ...services.user import UserService
from ...routes.auth import get_current_user, get_current_active_user
from ...models.user import User

router = APIRouter()


@router.get("/users")
def list_users(page: int = Query(1, ge=1), per_page: int = Query(20, ge=1, le=100),
               current: User = Depends(get_current_active_user)):
    if current.role.value != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    # Placeholder implementation
    return {"items": [], "total": 0, "page": page, "per_page": per_page}


@router.get("/stats")
def get_stats(current: User = Depends(get_current_active_user)):
    if current.role.value != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return {
        "total_users": 0,
        "total_trainers": 0,
        "total_clients": 0,
    }


@router.delete("/users/{user_id}")
def delete_user(user_id: str, current: User = Depends(get_current_active_user)):
    if current.role.value != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return {"message": "User deleted"}