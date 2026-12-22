"""User models for the Web Backend."""

import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Boolean, Integer, Text, ForeignKey, Table, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from enum import Enum

from ..database import Base


class Role(str, Enum):
    USER = "user"
    TRAINER = "trainer"
    ADMIN = "admin"


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    NOT_SPECIFIED = "not_specified"


class ActivityLevel(str, Enum):
    SEDENTARY = "sedentary"
    LIGHT = "light"
    MODERATE = "moderate"
    ACTIVE = "active"
    VERY_ACTIVE = "very_active"


# Association table for trainer specialization
trainer_specialization = Table(
    "trainer_specialization",
    Base.metadata,
    Column("trainer_id", UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True),
    Column("certification", String(100), nullable=False),
)

# Association table for trainer-client relationships
trainer_clients = Table(
    "trainer_clients",
    Base.metadata,
    Column("trainer_id", UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True),
    Column("client_id", UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True),
    Column("assigned_at", DateTime(timezone=True), server_default=func.now()),
    Column("plan", String(200), nullable=True),
)


class User(Base):
    """Main user model."""
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    first_name = Column(String(100), nullable=True)
    last_name = Column(String(100), nullable=True)
    role = Column(String(20), default=Role.USER.value, nullable=False)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    profile = relationship("UserProfile", back_populates="user", uselist=False)
    trainer_profile = relationship("TrainerProfile", back_populates="trainer", uselist=False)
    client_profiles = relationship(
        "ClientProfile",
        back_populates="client",
        secondary=trainer_clients,
        overlaps="clients_assigned"
    )
    clients_assigned = relationship(
        "User",
        secondary=trainer_clients,
        primaryjoin="User.id == trainer_clients.c.trainer_id",
        secondaryjoin="User.id == trainer_clients.c.client_id",
        backref="assigned_to",
        overlaps="client_profiles"
    )
    diet_plans = relationship("DietPlan", back_populates="user")
    meal_logs = relationship("MealLog", back_populates="user")
    weight_logs = relationship("WeightLog", back_populates="user")
    notifications = relationship("Notification", back_populates="user")
    audit_logs = relationship("AuditLog", back_populates="user")

    def __repr__(self) -> str:
        return f"<User(id={self.id}, email={self.email}, username={self.username})>"


class UserProfile(Base):
    """Extended user profile with personal information."""
    __tablename__ = "user_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False)
    gender = Column(String(20), default=Gender.NOT_SPECIFIED.value)
    height = Column(Integer, nullable=True)  # in cm
    weight = Column(Integer, nullable=True)  # in kg
    birth_date = Column(DateTime(timezone=True), nullable=True)
    phone = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)
    dietary_preferences = Column(String(200), nullable=True)  # comma-separated

    user = relationship("User", back_populates="profile")

    def __repr__(self) -> str:
        return f"<UserProfile(user_id={self.user_id})>"


class TrainerProfile(Base):
    """Trainer-specific profile."""
    __tablename__ = "trainer_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False)
    experience_years = Column(Integer, default=0)
    hourly_rate = Column(Integer, nullable=True)  # in local currency
    bio = Column(Text, nullable=True)
    certifications = Column(String(500), nullable=True)  # comma-separated

    trainer = relationship("User", back_populates="trainer_profile")

    def __repr__(self) -> str:
        return f"<TrainerProfile(user_id={self.user_id})>"


class ClientProfile(Base):
    """Client-specific profile (for trainer management)."""
    __tablename__ = "client_profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False)
    plan = Column(String(200), nullable=True)
    goals = Column(String(500), nullable=True)  # comma-separated
    medical_conditions = Column(String(500), nullable=True)  # comma-separated

    client = relationship("User", back_populates="client_profiles")

    def __repr__(self) -> str:
        return f"<ClientProfile(user_id={self.user_id})>"