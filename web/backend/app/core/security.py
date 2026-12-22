"""
Security module for both Web and Mobile backends.
Provides Argon2id password hashing, JWT token management, and refresh token rotation.
Both backends must implement this identically.
"""

import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError


# Argon2id Password Hasher
# Uses Argon2id which is the recommended variant
password_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    """
    Hash a password using Argon2id.

    Args:
        password: Plaintext password

    Returns:
        Hashed password string with parameters embedded
    """
    return password_hasher.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    """
    Verify a password against its hash.

    Args:
        password: Plaintext password to verify
        hashed: Hashed password from database

    Returns:
        True if password matches, False otherwise
    """
    try:
        password_hasher.verify(hashed, password)
        return True
    except VerifyMismatchError:
        return False


# JWT Token Management
# Secret key should be loaded from environment variables
# In production: SECRET_KEY = os.environ.get("SECRET_KEY")
SECRET_KEY = "change-this-in-production"
REFRESH_SECRET_KEY = "change-this-too"

# Token expiration times (in seconds)
ACCESS_TOKEN_EXPIRE_SECONDS = 30 * 60  # 30 minutes
REFRESH_TOKEN_EXPIRE_SECONDS = 7 * 24 * 60 * 60  # 7 days


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token.

    Args:
        data: Dictionary of claims to encode
        expires_delta: Optional timedelta for expiration

    Returns:
        Encoded JWT token string
    """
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
    """
    Create a JWT refresh token.

    Args:
        data: Dictionary of claims to encode
        expires_delta: Optional timedelta for expiration

    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(seconds=REFRESH_TOKEN_EXPIRE_SECONDS)

    to_encode.update({"exp": expire, "type": "refresh", "iat": datetime.utcnow()})

    encoded_jwt = jwt.encode(to_encode, REFRESH_SECRET_KEY, algorithm="HS256")
    return encoded_jwt


def decode_token(token: str, secret_key: str = None) -> dict:
    """
    Decode and validate a JWT token.

    Args:
        token: JWT token string
        secret_key: Secret key for verification (uses global if not provided)

    Returns:
        Decoded token payload

    Raises:
        jwt.ExpiredSignatureError: If token is expired
        jwt.InvalidTokenError: If token is invalid
    """
    if secret_key is None:
        secret_key = SECRET_KEY

    import jwt
    decoded = jwt.decode(token, secret_key, algorithms=["HS256"])
    return decoded


# Refresh Token Rotation & Revocation
class RefreshTokenManager:
    """Manages refresh token lifecycle with rotation and revocation."""

    def __init__(self, db_session):
        self.db = db_session

    async def rotate_refresh_token(self, old_token: str, user_id: str) -> str:
        """
        Rotate a refresh token: revoke old, issue new.

        Args:
            old_token: The current refresh token
            user_id: User ID associated with the token

        Returns:
            New refresh token
        """
        # Revoke old token
        await self.revoke_token(old_token)

        # Create new refresh token
        new_token = create_refresh_token({"sub": user_id})

        # Store new token in database
        await self._store_token(new_token, user_id)

        return new_token

    async def revoke_token(self, token: str) -> None:
        """Revoke a refresh token by storing it as revoked."""
        # Hash the token and mark as revoked in database
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        # Implementation depends on database schema
        pass

    async def _store_token(self, token: str, user_id: str) -> None:
        """Store refresh token in database with expiration."""
        token_hash = hashlib.sha256(token.encode()).hexdigest()
        expires_at = datetime.utcnow() + timedelta(seconds=REFRESH_TOKEN_EXPIRE_SECONDS)

        # Database insertion - implementation depends on schema
        pass


# Rate limiting helper
class RateLimiter:
    """Simple rate limiter for API endpoints."""

    def __init__(self, limit: int = 100, window: int = 60):
        """
        Args:
            limit: Maximum requests allowed
            window: Time window in seconds
        """
        self.limit = limit
        self.window = window
        self.requests = {}

    async def check_rate_limit(self, client_id: str) -> bool:
        """
        Check if client is within rate limits.

        Args:
            client_id: Identifier for the client (IP address, user ID, etc.)

        Returns:
            True if within limits, False if rate limited
        """
        now = datetime.utcnow()

        if client_id not in self.requests:
            self.requests[client_id] = []

        # Remove old requests outside the window
        self.requests[client_id] = [
            req_time for req_time in self.requests[client_id]
            if now - req_time < timedelta(seconds=self.window)
        ]

        # Check if under limit
        if len(self.requests[client_id]) >= self.limit:
            return False

        # Add current request
        self.requests[client_id].append(now)
        return True