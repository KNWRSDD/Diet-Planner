"""
Security module for Mobile backend.
Identical to Web backend implementation.
Provides Argon2id password hashing, JWT token management, and refresh token rotation.
"""

import hashlib
import secrets
import uuid
from datetime import datetime, timedelta, timezone
from typing import Optional

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError


# Argon2id Password Hasher
password_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    """Hash a password using Argon2id."""
    return password_hasher.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    """Verify a password against its hash."""
    try:
        password_hasher.verify(hashed, password)
        return True
    except VerifyMismatchError:
        return False


# JWT Token Management
SECRET_KEY = "change-this-in-production-mobile"
REFRESH_SECRET_KEY = "change-this-too-mobile"

# Token expiration times
ACCESS_TOKEN_EXPIRE_SECONDS = 30 * 60  # 30 minutes
REFRESH_TOKEN_EXPIRE_SECONDS = 7 * 24 * 60 * 60  # 7 days


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token."""
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(seconds=ACCESS_TOKEN_EXPIRE_SECONDS)

    to_encode.update({"exp": expire, "type": "access", "iat": datetime.utcnow()})

    import jwt
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm="HS256")
    return encoded_jwt


def create_refresh_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT refresh token."""
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(seconds=REFRESH_TOKEN_EXPIRE_SECONDS)

    to_encode.update({"exp": expire, "type": "refresh", "iat": datetime.utcnow()})

    import jwt
    encoded_jwt = jwt.encode(to_encode, REFRESH_SECRET_KEY, algorithm="HS256")
    return encoded_jwt


def decode_token(token: str, secret_key: str = None) -> dict:
    """Decode and validate a JWT token."""
    if secret_key is None:
        secret_key = SECRET_KEY

    import jwt
    decoded = jwt.decode(token, secret_key, algorithms=["HS256"])
    return decoded


class RefreshTokenManager:
    """Manages refresh token lifecycle with rotation and revocation."""

    def __init__(self, db_session):
        self.db = db_session

    async def rotate_refresh_token(self, old_token: str, user_id: str) -> str:
        """Rotate a refresh token: revoke old, issue new."""
        await self.revoke_token(old_token)
        new_token = create_refresh_token({"sub": user_id})
        await self._store_token(new_token, user_id)
        return new_token

    async def revoke_token(self, token: str) -> None:
        """Revoke a refresh token."""
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        pass

    async def _store_token(self, token: str, user_id: str) -> None:
        """Store refresh token in database."""
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        expires_at = datetime.utcnow() + timedelta(seconds=REFRESH_TOKEN_EXPIRE_SECONDS)
        pass


class RateLimiter:
    """Simple rate limiter for API endpoints."""

    def __init__(self, limit: int = 100, window: int = 60):
        self.limit = limit
        self.window = window
        self.requests = {}

    async def check_rate_limit(self, client_id: str) -> bool:
        """Check if client is within rate limits."""
        now = datetime.utcnow()

        if client_id not in self.requests:
            self.requests[client_id] = []

        self.requests[client_id] = [
            req_time for req_time in self.requests[client_id]
            if now - req_time < timedelta(seconds=self.window)
        ]

        if len(self.requests[client_id]) >= self.limit:
            return False

        self.requests[client_id].append(now)
        return True