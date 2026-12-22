import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, Boolean, Integer, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


def _utc_now():
    return datetime.now(timezone.utc)

class EmailVerificationToken(Base):
    """Token used for email verification."""
    __tablename__ = "email_verification_tokens"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    token_hash = Column(String(255), unique=True, nullable=False, index=True)
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=_utc_now, nullable=False)

    # Relationship
    user = relationship("User", back_populates="verification_tokens")

    __table_args = (
        Index("idx_email_verification_tokens_user_id", "user_id"),
    )


class PasswordResetToken(Base):
    """Token used for password reset."""
    __tablename__ = "password_reset_tokens"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    token_hash = Column(String(255), unique=True, nullable=False, index=True)
    expires_at = Column(DateTime, nullable=False)
    is_used = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=_utc_now, nullable=False)

    # Relationship
    user = relationship("User", back_populates="password_reset_tokens")

    __table_args = (
        Index("idx_password_reset_tokens_user_id_expires_at", "user_id", "expires_at"),
    )