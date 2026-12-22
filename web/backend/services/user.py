"""User service for the Web Backend."""

from typing import Optional, List
from uuid import UUID
from ..database import SessionLocal
from ..models.user import User, UserProfile, TrainerProfile, ClientProfile
from ..schemas.user import UserUpdate, UserProfileUpdate, TrainerProfileCreate, ClientProfileCreate


class UserService:
    """Handles user profile and trainer/client management."""

    @staticmethod
    def get_user_by_id(user_id: UUID) -> Optional[User]:
        db = SessionLocal()
        try:
            return db.query(User).filter(User.id == user_id).first()
        finally:
            db.close()

    @staticmethod
    def get_user_by_email(email: str) -> Optional[User]:
        db = SessionLocal()
        try:
            return db.query(User).filter(User.email == email).first()
        finally:
            db.close()

    @staticmethod
    def update_user(user_id: UUID, user_data: UserUpdate) -> Optional[User]:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                return None
            if user_data.username is not None:
                user.username = user_data.username
            if user_data.first_name is not None:
                user.first_name = user_data.first_name
            if user_data.last_name is not None:
                user.last_name = user_data.last_name
            db.commit()
            db.refresh(user)
            return user
        finally:
            db.close()

    @staticmethod
    def update_profile(user_id: UUID, profile_data: UserProfileUpdate) -> Optional[UserProfile]:
        db = SessionLocal()
        try:
            profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
            if not profile:
                # Create new profile
                profile = UserProfile(user_id=user_id)
                db.add(profile)
                db.flush()
            if profile_data.gender is not None:
                profile.gender = profile_data.gender
            if profile_data.height is not None:
                profile.height = profile_data.height
            if profile_data.weight is not None:
                profile.weight = profile_data.weight
            if profile_data.phone is not None:
                profile.phone = profile_data.phone
            if profile_data.address is not None:
                profile.address = profile_data.address
            if profile_data.dietary_preferences is not None:
                profile.dietary_preferences = profile_data.dietary_preferences
            db.commit()
            db.refresh(profile)
            return profile
        finally:
            db.close()

    @staticmethod
    def create_trainer_profile(user_id: UUID, trainer_data: TrainerProfileCreate) -> Optional[TrainerProfile]:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                return None
            if user.role != "trainer":
                user.role = "trainer"
            trainer_profile = TrainerProfile(
                user_id=user_id,
                experience_years=trainer_data.experience_years,
                hourly_rate=trainer_data.hourly_rate,
                bio=trainer_data.bio,
                certifications=",".join(trainer_data.certifications) if trainer_data.certifications else None,
            )
            db.add(trainer_profile)
            db.commit()
            db.refresh(trainer_profile)
            return trainer_profile
        finally:
            db.close()

    @staticmethod
    def assign_client(trainer_id: UUID, client_user_id: UUID, plan: Optional[str] = None) -> Optional[ClientProfile]:
        """Assign a client to a trainer."""
        db = SessionLocal()
        try:
            client_profile = ClientProfile(
                user_id=client_user_id,
                plan=plan,
                goals=[],
                medical_conditions=[],
            )
            db.add(client_profile)
            db.commit()
            db.refresh(client_profile)
            return client_profile
        finally:
            db.close()