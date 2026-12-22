"""Models for Mobile backend - identical to Web backend."""
from .user import User
from .trainer_client import Trainer, Client

# Re-export for convenience
__all__ = ["User", "Trainer", "Client"]