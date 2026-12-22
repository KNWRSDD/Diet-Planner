"""
Database session configuration for Mobile backend.
Identical to web backend implementation.
Uses SQLAlchemy 2.0 with async support.
"""

from sqlalchemy import (
    create_engine, MetaData, Table, Column, Integer, String, Float, Boolean,
    DateTime, Text, UUID, Enum as SQLEnum, Index
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import AsyncAdaptedQueuePool, NullPool
from typing import Generator

# Database configuration
# In production, use connection string from environment variables
# DATABASE_URL = "postgresql://user:password@localhost:5433/diet_planner_mobile_db"
DATABASE_URL = "postgresql://localhost/diet_planner_mobile_db"

# SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_size=10,
    max_overflow=20,
    pool_timeout=30,
    poolclass=NullPool,
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# SQLAlchemy 2.0 declarative base with naming conventions
metadata = MetaData(naming_convention={
    "ix": "ix_%(column_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(referred_table_name)s_%(column_0_name)s",
    "pk": "pk_%(table_name)s",
})

Base = declarative_base(metadata=metadata)


def get_db() -> Generator[Session, None, None]:
    """Dependency to get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables() -> None:
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)


def drop_tables() -> None:
    """Drop all database tables."""
    Base.metadata.drop_all(bind=engine)