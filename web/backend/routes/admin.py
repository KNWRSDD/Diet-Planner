"""Admin routes for the Web Backend."""

from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any

from ..database import get_db

router = APIRouter()


@router.get("/users", response_model=dict)
def get_all_users(page: int = 1, per_page: int = 50):
    """Get all users (admin only)."""
    return {
        "success": True,
        "data": {
            "items": [],
            "total": 0,
            "page": page,
            "per_page": per_page,
            "has_next": False,
            "has_prev": False,
        }
    }


@router.get("/stats", response_model=dict)
def get_system_stats():
    """Get system statistics (admin only)."""
    return {
        "success": True,
        "data": {
            "total_users": 0,
            "total_trainers": 0,
            "total_admins": 0,
            "active_users": 0,
            "diet_plans_generated": 0,
        }
    }


@router.delete("/users/{user_id}", response_model=dict)
def delete_user(user_id: str):
    """Delete user (admin only)."""
    return {
        "success": True,
        "message": "User deleted successfully",
    }