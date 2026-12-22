"""Pytest fixtures for API tests.

Uses a separate SQLite database so tests never touch the dev database.
"""

import os
import sys

# Ensure app imports resolve when running pytest from backend/
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Point the app at a throwaway test database BEFORE any app import reads it.
_TEST_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_diet_planner.db")
os.environ["DATABASE_URL"] = f"sqlite:///{_TEST_DB}"

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.database import Base, engine


@pytest.fixture(scope="session", autouse=True)
def _create_tables():
    """Create all tables on the test database before the session starts."""
    if os.path.exists(_TEST_DB):
        os.remove(_TEST_DB)  # always start clean
    Base.metadata.create_all(bind=engine)
    yield
    engine.dispose()
    try:
        os.remove(_TEST_DB)
    except OSError:
        pass


@pytest.fixture()
def client():
    with TestClient(app) as c:
        yield c
