"""Audit service for the Mobile Backend."""

from typing import Optional, Dict, Any
from ..database import SessionLocal
from ..models.audit import AuditLog


class AuditService:
    """Handles audit logging operations."""

    @staticmethod
    def log_action(user_id: Optional[str], action: str, resource_type: str,
                  resource_id: Optional[str] = None,
                  old_values: Optional[Dict[str, Any]] = None,
                  new_values: Optional[Dict[str, Any]] = None,
                  ip_address: Optional[str] = None,
                  user_agent: Optional[str] = None) -> AuditLog:
        import json
        db = SessionLocal()
        try:
            audit_log = AuditLog(
                user_id=user_id,
                action=action,
                resource_type=resource_type,
                resource_id=resource_id,
                old_values=json.dumps(old_values) if old_values else None,
                new_values=json.dumps(new_values) if new_values else None,
                ip_address=ip_address,
                user_agent=user_agent,
            )
            db.add(audit_log)
            db.commit()
            db.refresh(audit_log)
            return audit_log
        finally:
            db.close()