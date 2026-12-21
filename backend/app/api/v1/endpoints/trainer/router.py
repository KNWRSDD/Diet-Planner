from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timezone
import uuid

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user, get_current_verified_user
from app.models.user import User, UserRole
from app.models.trainer import TrainerClient, ConnectionStatus, InvitedBy
from app.models.profile import UserProfile
from app.schemas.trainer import (
    ConnectionInvite, ConnectionRead, ConnectionRespond,
    ClientSummary, TrainerSummary
)

router = APIRouter()


# ==================== Connection Endpoints ====================

@router.post("/invite", response_model=ConnectionRead, status_code=status.HTTP_201_CREATED, tags=["trainer"])
def invite_client(
    invite_in: ConnectionInvite,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_verified_user),
):
    """Invite a client to connect with you as a trainer.

    Only users with 'trainer' role can invite clients.
    The invited party must respond to the invitation.
    """
    if current_user.role != UserRole.TRAINER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only trainers can invite clients"
        )

    # Find the user by email
    client = db.query(User).filter(User.email == invite_in.email).first()
    if not client:
        raise HTTPException(status_code=404, detail="User not found")

    # Cannot invite oneself
    if client.id == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot invite yourself")

    # Check if already connected
    existing = db.query(TrainerClient).filter(
        TrainerClient.trainer_id == current_user.id,
        TrainerClient.client_id == client.id,
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Already connected with this user")

    # Check if the current user is already a client of this user
    existing_reverse = db.query(TrainerClient).filter(
        TrainerClient.trainer_id == client.id,
        TrainerClient.client_id == current_user.id,
    ).first()
    if existing_reverse:
        raise HTTPException(status_code=400, detail="User is already your client")

    # Create pending connection
    connection = TrainerClient(
        id=uuid.uuid4(),
        trainer_id=current_user.id,
        client_id=client.id,
        status=ConnectionStatus.PENDING,
        invited_by=InvitedBy.TRAINER,
        message=invite_in.message,
    )
    db.add(connection)
    db.commit()
    db.refresh(connection)

    return _enrich_connection_read(connection, db)


@router.post("/respond/{connection_id}", response_model=ConnectionRead, tags=["trainer"])
def respond_to_invitation(
    connection_id: uuid.UUID,
    response_in: ConnectionRespond,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_verified_user),
):
    """Accept or reject a pending connection invitation.

    This endpoint is for clients to respond to trainer invitations.
    """
    connection = db.query(TrainerClient).filter(TrainerClient.id == connection_id).first()
    if not connection:
        raise HTTPException(status_code=404, detail="Connection not found")

    # Verify the current user is the client in this connection
    if connection.client_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to respond to this invitation"
        )

    if connection.status != ConnectionStatus.PENDING:
        raise HTTPException(status_code=400, detail="Connection is not pending")

    if response_in.action == "accept":
        connection.status = ConnectionStatus.ACCEPTED
    elif response_in.action == "reject":
        connection.status = ConnectionStatus.REJECTED
    else:
        raise HTTPException(status_code=400, detail="Invalid action. Must be 'accept' or 'reject'")

    connection.responded_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(connection)

    return _enrich_connection_read(connection, db)


# ==================== Connection Management ====================

@router.get("/me", response_model=List[ConnectionRead], tags=["trainer"])
def list_my_connections(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    status_filter: Optional[str] = Query(None),
):
    """List all connections for the current user.

    For trainers: lists their clients
    For clients: lists their trainer
    """
    if current_user.role != UserRole.TRAINER and current_user.role != UserRole.USER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Users can only view their connections"
        )

    query = db.query(TrainerClient)
    if current_user.role == UserRole.TRAINER:
        query = query.filter(TrainerClient.trainer_id == current_user.id)
    else:
        query = query.filter(TrainerClient.client_id == current_user.id)

    if status_filter:
        try:
            query = query.filter(TrainerClient.status == ConnectionStatus(status_filter))
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid status filter")

    connections = query.all()
    return [_enrich_connection_read(conn, db) for conn in connections]


@router.get("/me/active", response_model=List[ConnectionRead], tags=["trainer"])
def list_active_connections(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """List only accepted/active connections for the current user."""
    connections = list_my_connections(db, current_user)
    return [c for c in connections if c.status == "accepted"]


@router.delete("/{connection_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["trainer"])
def disconnect_from_client(
    connection_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Disconnect from a client (trainer only)."""
    connection = db.query(TrainerClient).filter(TrainerClient.id == connection_id).first()
    if not connection:
        raise HTTPException(status_code=404, detail="Connection not found")

    if current_user.role != UserRole.TRAINER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only trainers can disconnect"
        )

    if connection.trainer_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to disconnect this connection"
        )

    db.delete(connection)
    db.commit()
    return None


# ==================== Trainer Dashboard Endpoints ====================

@router.get("/client-summaries", response_model=List[ClientSummary], tags=["trainer"])
def get_my_clients(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get summaries of all accepted clients for trainer dashboard."""
    if current_user.role != UserRole.TRAINER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only trainers can view their clients"
        )

    connections = db.query(TrainerClient).filter(
        TrainerClient.trainer_id == current_user.id,
        TrainerClient.status == ConnectionStatus.ACCEPTED,
    ).all()

    result = []
    for conn in connections:
        client = db.query(User).filter(User.id == conn.client_id).first()
        if client:
            result.append(ClientSummary(
                connection_id=conn.id,
                client_id=conn.client_id,
                client_name=client.full_name,
                client_email=client.email,
                connected_since=conn.created_at,
            ))

    return result


# ==================== Utility ====================

def _enrich_connection_read(connection: TrainerClient, db: Session) -> ConnectionRead:
    """Enrich connection read with user names and emails."""
    trainer = db.query(User).filter(User.id == connection.trainer_id).first()
    client = db.query(User).filter(User.id == connection.client_id).first()

    return ConnectionRead(
        id=connection.id,
        trainer_id=connection.trainer_id,
        client_id=connection.client_id,
        status=connection.status.value,
        invited_by=connection.invited_by.value,
        message=connection.message,
        created_at=connection.created_at,
        responded_at=connection.responded_at,
        trainer_name=trainer.full_name if trainer else None,
        client_name=client.full_name if client else None,
        trainer_email=trainer.email if trainer else None,
        client_email=client.email if client else None,
    )