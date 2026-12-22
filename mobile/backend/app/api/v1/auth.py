"""
Authentication API endpoints for Mobile backend.
Identical to Web backend implementation.
"""

from datetime import timedelta
from typing import Optional, Annotated

from fastapi import APIRouter, Depends, HTTPException, status, Body
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr, constr

from ...core.security import (
    verify_password, hash_password, create_access_token,
    create_refresh_token, decode_token, REFRESH_TOKEN_EXPIRE_SECONDS
)
from ...db.session import get_db
from ...models.user import User, Role
from schemas import APIResponse, TokenResponse, UserInfo


router = APIRouter()


# OAuth2 scheme for token authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


class TokenPayload(BaseModel):
    """JWT token payload."""
    sub: str  # user_id
    email: str
    role: str
    exp: int
    iat: int
    type: str = "access"


class RegisterRequest(BaseModel):
    """User registration request."""
    email: EmailStr
    password: constr(min_length=8)
    first_name: str
    last_name: str
    gender: Optional[str] = None


class LoginRequest(BaseModel):
    """User login request."""
    email: EmailStr
    password: str


class RefreshTokenRequest(BaseModel):
    """Refresh token request."""
    refresh_token: str


class LoginResponse(BaseModel):
    """Login response with tokens."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[object, Depends(get_db)]
) -> User:
    """Get current user from access token."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = decode_token(token)
        token_type: str = payload.get("type")
        if token_type != "access":
            raise credentials_exception
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except Exception:
        raise credentials_exception

    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise credentials_exception

    return user


async def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    """Get current active user."""
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


async def get_current_trainer(current_user: User = Depends(get_current_user)):
    """Get current trainer user."""
    if current_user.role.value != "trainer":
        raise HTTPException(
            status_code=403,
            detail="Trainer access required"
        )
    return current_user


async def get_current_client(current_user: User = Depends(get_current_user)):
    """Get current client user."""
    if current_user.role.value != "client":
        raise HTTPException(
            status_code=403,
            detail="Client access required"
        )
    return current_user


# Register Endpoint
@router.post("/auth/register", response_model=TokenResponse)
async def register(
    user_data: RegisterRequest,
    db: Annotated[object, Depends(get_db)]
):
    """Register a new user."""
    # Check if email already exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Create new user
    hashed_password = hash_password(user_data.password)
    new_user = User(
        email=user_data.email,
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        password_hash=hashed_password,
        gender=user_data.gender or "not_specified",
        role=Role.USER
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Create tokens
    access_token = create_access_token({"sub": str(new_user.id), "role": new_user.role.value if hasattr(new_user.role, 'value') else new_user.role})
    refresh_token = create_refresh_token({"sub": str(new_user.id)})

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        expires_in=30 * 60  # 30 minutes
    )


# Login Endpoint
@router.post("/auth/login", response_model=TokenResponse)
async def login(
    form_data: LoginRequest,
    db: Annotated[object, Depends(get_db)]
):
    """Authenticate user and return tokens."""
    user = db.query(User).filter(User.email == form_data.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    if not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Create tokens
    access_token = create_access_token({"sub": str(user.id), "role": user.role.value if hasattr(user.role, 'value') else user.role})
    refresh_token = create_refresh_token({"sub": str(user.id)})

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        expires_in=30 * 60
    )


# Logout Endpoint
@router.post("/auth/logout", response_model=APIResponse[None])
async def logout(
    refresh_token: RefreshTokenRequest = Body(...),
    current_user: User = Depends(get_current_active_user)
):
    """Logout user and revoke refresh token."""
    # In production, revoke the refresh token in database
    return APIResponse[None](
        success=True,
        message="Logged out successfully"
    )


# Token Refresh Endpoint
@router.post("/auth/refresh", response_model=TokenResponse)
async def refresh_token(
    refresh_token_data: RefreshTokenRequest,
    db: Annotated[object, Depends(get_db)]
):
    """Refresh access token."""
    from ...core.security import decode_token, REFRESH_SECRET_KEY

    try:
        payload = decode_token(refresh_token_data.refresh_token, REFRESH_SECRET_KEY)
        token_type = payload.get("type")
        if token_type != "refresh":
            raise HTTPException(status_code=401, detail="Invalid token type")

        user_id = payload.get("sub")
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")

        # Generate new tokens
        access_token = create_access_token({"sub": str(user.id), "role": user.role.value if hasattr(user.role, 'value') else user.role})
        new_refresh_token = create_refresh_token({"sub": str(user.id)})

        return TokenResponse(
            access_token=access_token,
            refresh_token=new_refresh_token,
            token_type="bearer",
            expires_in=30 * 60
        )
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid refresh token")