"""Authentication routes for the Mobile Backend."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from typing import Optional, Annotated

from ...services.auth import AuthService, SECRET_KEY
from ...schemas.user import UserCreate, UserLogin, Token, TokenData
from ...models.user import User

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

ALGORITHM = "HS256"

# Database session import
from ...database import SessionLocal


def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        # Fetch user from database
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if user is None:
                raise HTTPException(status_code=401, detail="User not found")
            return user
        finally:
            db.close()
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


async def get_current_active_user(current_user: User = Depends(get_current_user)):
    """Get the current active (authenticated) user."""
    return current_user


async def get_current_trainer(current_user: User = Depends(get_current_user)):
    """Get the current user only if they are a trainer."""
    if current_user.role.value != "trainer":
        raise HTTPException(status_code=403, detail="Trainer access required")
    return current_user


async def get_current_client(current_user: User = Depends(get_current_user)):
    """Get the current user only if they are a client."""
    if current_user.role.value != "client":
        raise HTTPException(status_code=403, detail="Client access required")
    return current_user


@router.post("/register", response_model=dict)
def register(user_data: UserCreate):
    try:
        user = AuthService.register_user(user_data)
        tokens = AuthService.create_tokens(user)
        return {
            "user": {
                "id": str(user.id),
                "email": user.email,
                "username": user.username,
                "role": user.role,
            },
            "tokens": {
                "access_token": tokens.access_token,
                "refresh_token": tokens.refresh_token,
                "token_type": tokens.token_type,
                "expires_in": tokens.expires_in,
            },
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=dict)
def login(user_data: UserLogin):
    user = AuthService.authenticate_user(user_data.email, user_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    tokens = AuthService.create_tokens(user)
    return {
        "tokens": {
            "access_token": tokens.access_token,
            "refresh_token": tokens.refresh_token,
            "token_type": tokens.token_type,
            "expires_in": tokens.expires_in,
        },
        "user": {
            "id": str(user.id),
            "email": user.email,
            "username": user.username,
            "role": user.role,
        },
    }


@router.post("/refresh", response_model=dict)
def refresh(refresh_token: str):
    tokens = AuthService.refresh_tokens(refresh_token)
    if not tokens:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    return {
        "access_token": tokens.access_token,
        "refresh_token": tokens.refresh_token,
        "token_type": tokens.token_type,
        "expires_in": tokens.expires_in,
    }


@router.post("/logout")
def logout(token: str = Depends(oauth2_scheme)):
    AuthService.revoke_token(token)
    return {"message": "Logged out successfully"}