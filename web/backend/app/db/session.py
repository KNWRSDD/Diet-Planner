"""
Database session configuration for both Web and Mobile backends.
Uses SQLAlchemy 2.0 with async support.
Both backends must implement this identically.
"""

from sqlalchemy import (
    create_engine, MetaData, Table, Column, Integer, String, Float, Boolean,
    DateTime, Text, UUID, Enum as SQLEnum, Index
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import AsyncAdaptedQueuePool, NullPool
from typing import Generator

from .security import REFRESH_TOKEN_EXPIRE_SECONDS

# Database configuration
# In production, use connection string from environment variables
# DATABASE_URL = "postgresql://user:password@localhost/diet_planner_db"
DATABASE_URL = "postgresql://localhost/diet_planner_db"

# SQLAlchemy engine
# echo=True logs all SQL statements (disable in production)
engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_size=10,
    max_overflow=20,
    pool_timeout=30,
    poolclass=NullPool,  # Use NullPool for async or AsyncAdaptedQueuePool
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# SQLAlchemy 2.0 declarative base
metadata = MetaData(naming_convention={
    "ix": "ix_%(column_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(referred_table_name)s_%(column_0_name)s",
    "pk": "pk_%(table_name)s",
})

Base = declarative_base(metadata=metadata)


def get_db() -> Generator[Session, None, None]:
    """
    Dependency to get database session.

    Yields:
        SQLAlchemy Session
    """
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