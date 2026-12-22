"""
User model for Mobile backend.
Identical to Web backend implementation.
"""

import uuid
import enum
from datetime import datetime, timezone
from typing import Optional
from sqlalchemy import (
    DateTime, String, Text, Boolean, UUID, Integer,
    CheckConstraint, Index
)
from sqlalchemy.orm import Mapped, mapped_column

from ..db.session import Base


class Role(str, enum.Enum):
    """User role enumeration."""
    USER = "user"
    CLIENT = "client"
    TRAINER = "trainer"
    ADMIN = "admin"


class User(Base):
    """User entity shared across web and mobile backends."""

    __tablename__ = "users"

    # Primary key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(),
        primary_key=True,
        default=uuid.uuid4
    )

    # Authentication fields
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True
    )
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Profile fields
    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Optional fields
    phone: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True
    )
    date_of_birth: Mapped[Optional[str]] = mapped_column(
        String(10),
        nullable=True
    )
    gender: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True
    )
    height_cm: Mapped[Optional[float]] = mapped_column(
        nullable=True
    )
    weight_kg: Mapped[Optional[float]] = mapped_column(
        nullable=True
    )

    # Role and status
    role: Mapped[Role] = mapped_column(
        String(20),
        nullable=False,
        default=Role.USER
    )
    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    # Soft delete
    deleted_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    # Constraints
    __table_args__ = (
        CheckConstraint(
            "role IN ('user', 'client', 'trainer', 'admin')",
            name="chk_user_role"
        ),
        CheckConstraint(
            "is_active IN (TRUE, FALSE)",
            name="chk_user_is_active"
        ),
        Index("ix_users_email", "email"),
        Index("ix_users_role", "role"),
        Index("ix_users_active", "is_active"),
    )