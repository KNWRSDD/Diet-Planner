"""Audit logging service for the Web Backend."""

from typing import Optional
from uuid import UUID
from ..database import SessionLocal
from ..models.audit import AuditLog


class AuditService:
    """Handles audit logging operations."""

    @staticmethod
    def log_action(user_id: Optional[str], action: str, resource_type: str,
                  resource_id: Optional[str] = None,
                  old_values: Optional[str] = None,
                  new_values: Optional[str] = None,
                  ip_address: Optional[str] = None,
                  user_agent: Optional[str] = None) -> AuditLog:
        db = SessionLocal()
        try:
            audit_log = AuditLog(
                user_id=user_id,
                action=action,
                resource_type=resource_type,
                resource_id=resource_id,
                old_values=old_values,
                new_values=new_values,
                ip_address=ip_address,
                user_agent=user_agent,
            )
            db.add(audit_log)
            db.commit()
            db.refresh(audit_log)
            return audit_log
        finally:
            db.close()