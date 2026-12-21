from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta, datetime, timezone
import uuid
import jwt as jwt_lib

from app.core.security import (
    get_password_hash, verify_password, create_access_token,
    create_refresh_token
)
from app.core.config import settings
from app.core.database import get_db
from app.dependencies.auth import get_current_active_user
from app.models.user import User
from app.models.token import RefreshToken
from app.models.verification import EmailVerificationToken, PasswordResetToken
from app.schemas.auth import UserCreate, LoginCreate, UserRead, TokenBase, TokenRead, Message, PasswordResetRequest, PasswordResetVerify, EmailVerificationRequest, EmailVerificationVerify

router = APIRouter()


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    existing_user = db.query(User).filter(User.email == user_in.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Create new user
    new_user = User(
        id=uuid.uuid4(),
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=get_password_hash(user_in.password),
        role="user",
        is_active=True,
        is_verified=False,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Create email verification token
    verification_token_str = str(uuid.uuid4())
    expires_at = datetime.now(timezone.utc) + timedelta(hours=24)
    db.add(EmailVerificationToken(
        id=uuid.uuid4(),
        user_id=new_user.id,
        token_hash=verification_token_str,
        expires_at=expires_at,
    ))
    db.commit()
    return new_user


@router.post("/login", response_model=TokenRead)
def login(user_in: LoginCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_in.email).first()
    if not user or not verify_password(user_in.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(subject=user.email)
    refresh_token = create_refresh_token(subject=user.email)

    return TokenRead(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        access_token_expires=datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        refresh_token_expires=datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
    )


@router.post("/verify-email", response_model=Message)
def verify_email(request: EmailVerificationVerify, db: Session = Depends(get_db)):
    """Verify user email using a token."""
    token_record = db.query(EmailVerificationToken).filter(
        EmailVerificationToken.token_hash == request.token
    ).first()
    if not token_record:
        raise HTTPException(status_code=400, detail="Invalid or expired verification token")

    if token_record.expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Verification token expired")

    user = db.query(User).filter(User.id == token_record.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.is_verified = True
    db.delete(token_record)
    db.commit()
    return Message(message="Email verified successfully")


@router.post("/request-password-reset", response_model=Message)
def request_password_reset(request: PasswordResetRequest, db: Session = Depends(get_db)):
    """Request a password reset token."""
    user = db.query(User).filter(User.email == request.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    token_str = str(uuid.uuid4())
    expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
    db.add(PasswordResetToken(
        id=uuid.uuid4(),
        user_id=user.id,
        token_hash=token_str,
        expires_at=expires_at,
        is_used=False,
    ))
    db.commit()
    return Message(message="Password reset token generated. Check email (simulated).")


@router.post("/reset-password", response_model=Message)
def reset_password(request: PasswordResetVerify, db: Session = Depends(get_db)):
    """Reset password using token and new password."""
    token_record = db.query(PasswordResetToken).filter(
        PasswordResetToken.token_hash == request.token
    ).first()
    if not token_record or token_record.is_used:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    if token_record.expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Token expired")

    user = db.query(User).filter(User.id == token_record.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.hashed_password = get_password_hash(request.new_password)
    token_record.is_used = True
    db.commit()
    return Message(message="Password reset successfully")


@router.post("/refresh", response_model=TokenBase)
def refresh_token(token_data: dict, db: Session = Depends(get_db)):
    """Refresh access token using refresh token."""
    refresh_token_str = token_data.get("refresh_token")
    if not refresh_token_str:
        raise HTTPException(status_code=401, detail="Refresh token not provided")

    try:
        payload = jwt_lib.decode(
            refresh_token_str, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
    except jwt_lib.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    new_access_token = create_access_token(subject=email)
    new_refresh_token = create_refresh_token(subject=email)

    return TokenBase(access_token=new_access_token, token_type="bearer")


@router.post("/logout", response_model=Message)
def logout(current_user: User = Depends(get_current_active_user)):
    return Message(message="Successfully logged out")


@router.get("/me", response_model=UserRead)
def get_current_user_info(current_user: User = Depends(get_current_active_user)):
    return current_user


@router.get("/summary", response_model=dict)
def get_user_summary(current_user: User = Depends(get_current_active_user)):
    """Get a summary of user's profile and statistics."""
    return {
        "user_id": str(current_user.id),
        "email": current_user.email,
        "full_name": current_user.full_name,
        "role": current_user.role.value if hasattr(current_user.role, 'value') else current_user.role,
    }