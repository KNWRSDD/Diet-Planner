"""Admin API endpoints for Mobile backend."""

from typing import Optional, List
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import desc

from .auth import get_current_user, get_current_active_user
from ...db.session import get_db
from ...models.user import User, Role
from schemas import AuditLogResponse, APIResponse, UserInfo


router = APIRouter()


# Sample audit logs
SAMPLE_AUDIT_LOGS = [
    {
        "id": "1",
        "user_id": "admin-1",
        "action": "user_created",
        "resource_type": "User",
        "resource_id": "user-1",
        "timestamp": "2024-01-15T10:00:00Z"
    }
]


async def admin_required(current_user: User = Depends(get_current_active_user)):
    """Check if current user is admin."""
    if current_user.role != Role.ADMIN:
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )
    return current_user


@router.get("/admin/users", response_model=APIResponse[List[UserInfo]])
async def list_users(
    role: Optional[str] = Query(None),
    is_active: Optional[bool] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current_user: User = Depends(admin_required)
):
    """List all users (admin only)."""
    # This would query the database in production
    # For now, return empty list
    return APIResponse[List[UserInfo]](
        success=True,
        data=[]
    )


@router.get("/admin/users/{user_id}", response_model=APIResponse[UserInfo])
async def get_user(
    user_id: str,
    current_user: User = Depends(admin_required)
):
    """Get a specific user by ID (admin only)."""
    # This would query the database in production
    return APIResponse[UserInfo](
        success=False,
        message="User not found"
    )


@router.put("/admin/users/{user_id}/role", response_model=APIResponse[UserInfo])
async def update_user_role(
    user_id: str,
    new_role: Role,
    current_user: User = Depends(admin_required)
):
    """Update user role (admin only)."""
    # This would update the database in production
    return APIResponse[UserInfo](
        success=False,
        message="User not found"
    )


@router.put("/admin/users/{user_id}/activate", response_model=APIResponse[UserInfo])
async def activate_user(
    user_id: str,
    current_user: User = Depends(admin_required)
):
    """Activate a user (admin only)."""
    # This would update the database in production
    return APIResponse[UserInfo](
        success=False,
        message="User not found"
    )


@router.put("/admin/users/{user_id}/deactivate", response_model=APIResponse[UserInfo])
async def deactivate_user(
    user_id: str,
    current_user: User = Depends(admin_required)
):
    """Deactivate a user (admin only)."""
    # This would update the database in production
    return APIResponse[UserInfo](
        success=False,
        message="User not found"
    )


@router.delete("/admin/users/{user_id}", response_model=APIResponse[bool])
async def delete_user(
    user_id: str,
    current_user: User = Depends(admin_required)
):
    """Delete a user (admin only)."""
    # This would delete from database in production
    return APIResponse[bool](
        success=False,
        message="User not found"
    )


@router.get("/admin/audit-logs", response_model=APIResponse[List[AuditLogResponse]])
async def list_audit_logs(
    action: Optional[str] = Query(None),
    resource_type: Optional[str] = Query(None),
    user_id: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(50, ge=1, le=100),
    current_user: User = Depends(admin_required)
):
    """List audit logs (admin only)."""
    filtered_logs = SAMPLE_AUDIT_LOGS.copy()

    if action:
        filtered_logs = [l for l in filtered_logs if l["action"] == action]

    if resource_type:
        filtered_logs = [l for l in filtered_logs if l["resource_type"] == resource_type]

    if user_id:
        filtered_logs = [l for l in filtered_logs if l["user_id"] == user_id]

    # Sort by timestamp descending
    filtered_logs.sort(key=lambda x: x["timestamp"], reverse=True)

    # Pagination
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    paginated = filtered_logs[start_idx:end_idx]

    logs = [AuditLogResponse(**l) for l in paginated]

    return APIResponse[List[AuditLogResponse]](
        success=True,
        data=logs
    )


@router.get("/admin/stats", response_model=APIResponse[dict])
async def get_stats(
    current_user: User = Depends(admin_required)
):
    """Get system statistics (admin only)."""
    return APIResponse[dict](
        success=True,
        data={
            "total_users": 0,
            "active_users": 0,
            "total_plans": 0,
            "total_meals_logged": 0,
            "system_uptime": "0 days",
            "last_updated": datetime.now(timezone.utc).isoformat()
        }
    )