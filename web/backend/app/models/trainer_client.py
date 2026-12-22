"""
Trainer model for both Web and Mobile backends.
This model must be identical across both ecosystems.
"""

from sqlalchemy import (
    String, Text, Integer, Boolean,
    CheckConstraint, Index
)
from sqlalchemy.orm import Mapped, mapped_column

from .user import Base


class Trainer(Base):
    """Trainer entity shared across web and mobile backends."""

    __tablename__ = "trainers"

    # Primary key - references users table via user_id
    user_id: Mapped[str] = mapped_column(
        String(36),  # UUID as string
        primary_key=True,
        unique=True
    )

    # Specialization and experience
    specialization: Mapped[str] = mapped_column(
        String(255),  # JSON array of specializations
        nullable=False
    )
    experience_years: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    # Certifications
    certifications: Mapped[str] = mapped_column(
        Text,  # JSON array of certifications
        nullable=True
    )

    # Profile information
    bio: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True
    )
    hourly_rate: Mapped[Optional[float]] = mapped_column(
        nullable=True
    )

    # Status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        # Will use parent's created_at if needed
        # This will be set via trigger or application logic
        nullable=False,
        default=lambda: datetime.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        nullable=False,
        default=lambda: datetime.now(),
        onupdate=lambda: datetime.now()
    )

    # Constraints
    __table_args__ = (
        CheckConstraint(
            "experience_years >= 0",
            name="chk_trainer_experience"
        ),
        CheckConstraint(
            "is_active IN (TRUE, FALSE)",
            name="chk_trainer_is_active"
        ),
        Index("ix_trainers_user_id", "user_id"),
    )


class Client(Base):
    """Client entity shared across web and mobile backends."""

    __tablename__ = "clients"

    # Primary key - references users table via user_id
    user_id: Mapped[str] = mapped_column(
        String(36),  # UUID as string
        primary_key=True,
        unique=True
    )

    # Trainer assignment
    assigned_trainer_id: Mapped[Optional[str]] = mapped_column(
        String(36),  # UUID of assigned trainer
        nullable=True
    )

    # Client goals and conditions
    goals: Mapped[str] = mapped_column(
        Text,  # JSON array of goal strings
        nullable=False
    )
    medical_conditions: Mapped[Optional[str]] = mapped_column(
        Text,  # JSON array of medical conditions
        nullable=True
    )

    # Progress tracking
    current_weight: Mapped[Optional[float]] = mapped_column(
        nullable=True
    )
    target_weight: Mapped[Optional[float]] = mapped_column(
        nullable=True
    )

    # Status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        nullable=False,
        default=lambda: datetime.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        nullable=False,
        default=lambda: datetime.now(),
        onupdate=lambda: datetime.now()
    )

    # Constraints
    __table_args__ = (
        CheckConstraint(
            "is_active IN (TRUE, FALSE)",
            name="chk_client_is_active"
        ),
        Index("ix_clients_trainer_id", "assigned_trainer_id"),
        Index("ix_clients_user_id", "user_id"),
    )