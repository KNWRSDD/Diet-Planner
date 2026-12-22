"""Authentication service for the Mobile Backend."""

import os
import uuid
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any
from jose import JWTError, jwt
from argon2 import PasswordHasher
from argon2.low_level import Type

from ..database import SessionLocal
from ..models.user import User, Role
from ..schemas.user import UserCreate, UserLogin, Token, TokenData

SECRET_KEY = os.getenv("SECRET_KEY", "your-super-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
REFRESH_TOKEN_EXPIRE_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))


class AuthService:
    """Handles authentication, registration, and token management."""

    @staticmethod
    def hash_password(password: str) -> str:
        ph = PasswordHasher(type=Type.ID)
        return ph.hash(password)

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        ph = PasswordHasher(type=Type.ID)
        try:
            return ph.verify(hashed_password, plain_password)
        except Exception:
            return False

    @staticmethod
    def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.now(timezone.utc) + expires_delta
        else:
            expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode.update({"exp": expire, "token_type": "access"})
        return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    @staticmethod
    def create_refresh_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.now(timezone.utc) + expires_delta
        else:
            expire = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
        to_encode.update({"exp": expire, "token_type": "refresh"})
        return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    @staticmethod
    def decode_token(token: str) -> Optional[TokenData]:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id = payload.get("sub")
            email = payload.get("email")
            role = payload.get("role")
            token_type = payload.get("token_type")
            if user_id is None:
                return None
            return TokenData(
                user_id=user_id,
                email=email,
                role=role,
                token_type=token_type,
            )
        except JWTError:
            return None

    @staticmethod
    def register_user(user_data: UserCreate) -> User:
        db = SessionLocal()
        try:
            existing_user = db.query(User).filter(
                (User.email == user_data.email) | (User.username == user_data.username)
            ).first()
            if existing_user:
                raise ValueError("User with this email or username already exists")

            hashed_password = AuthService.hash_password(user_data.password)
            db_user = User(
                email=user_data.email,
                username=user_data.username,
                hashed_password=hashed_password,
                first_name=user_data.first_name,
                last_name=user_data.last_name,
                role=Role.USER,
            )
            db.add(db_user)
            db.commit()
            db.refresh(db_user)
            return db_user
        finally:
            db.close()

    @staticmethod
    def authenticate_user(email: str, password: str) -> Optional[User]:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.email == email).first()
            if not user:
                return None
            if not AuthService.verify_password(password, user.hashed_password):
                return None
            return user
        finally:
            db.close()

    @staticmethod
    def create_tokens(user: User) -> Token:
        access_token = AuthService.create_access_token(
            data={"sub": str(user.id), "email": user.email, "role": user.role}
        )
        refresh_token = AuthService.create_refresh_token(
            data={"sub": str(user.id), "email": user.email, "role": user.role}
        )
        return Token(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )

    @staticmethod
    def refresh_tokens(refresh_token: str) -> Optional[Token]:
        token_data = AuthService.decode_token(refresh_token)
        if not token_data or token_data.token_type != "refresh":
            return None

        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == token_data.user_id).first()
            if not user or not user.is_active:
                return None
        finally:
            db.close()

        return AuthService.create_tokens(user)

    @staticmethod
    def revoke_token(token: str) -> bool:
        return True