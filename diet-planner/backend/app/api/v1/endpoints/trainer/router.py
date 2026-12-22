"""Trainer-client connection endpoints.

Trainers invite clients; clients can also request a trainer.
Connections must be accepted before either side can see the other's data.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import uuid
from datetime import datetime, timezone

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user
from app.models.user import User, UserRole
from app.models.trainer import TrainerClient, ConnectionStatus, InvitedBy
from app.schemas.trainer import (
    ConnectionInvite, ConnectionRespond, ConnectionRead,
    ClientSummary, TrainerSummary,
)

router = APIRouter()


def _connection_read(conn: TrainerClient, trainer: User, client: User) -> ConnectionRead:
    return ConnectionRead(
        id=conn.id,
        trainer_id=conn.trainer_id,
        client_id=conn.client_id,
        status=conn.status.value if hasattr(conn.status, "value") else str(conn.status),
        invited_by=conn.invited_by.value if hasattr(conn.invited_by, "value") else str(conn.invited_by),
        message=conn.message,
        created_at=conn.created_at,
        responded_at=conn.responded_at,
        trainer_name=trainer.full_name,
        client_name=client.full_name,
        trainer_email=trainer.email,
        client_email=client.email,
    )


@router.post("/invite", response_model=ConnectionRead, status_code=status.HTTP_201_CREATED)
def invite_connection(
    invite_in: ConnectionInvite,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Invite a counterpart: a trainer invites a client by email, or a client invites a trainer."""
    target = db.query(User).filter(User.email == invite_in.email.lower()).first()
    if not target:
        raise HTTPException(status_code=404, detail="No user found with that email")
    if target.id == current_user.id:
        raise HTTPException(status_code=400, detail="You cannot invite yourself")

    # Determine direction
    if current_user.role == UserRole.TRAINER:
        if target.role == UserRole.TRAINER:
            raise HTTPException(status_code=400, detail="A trainer cannot connect to another trainer")
        trainer, client = current_user, target
        invited_by = InvitedBy.TRAINER
    else:
        if target.role != UserRole.TRAINER:
            raise HTTPException(status_code=400, detail="A client can only invite a trainer")
        trainer, client = target, current_user
        invited_by = InvitedBy.CLIENT

    existing = db.query(TrainerClient).filter(
        TrainerClient.trainer_id == trainer.id,
        TrainerClient.client_id == client.id,
    ).first()
    if existing:
        if existing.status == ConnectionStatus.ACCEPTED:
            raise HTTPException(status_code=400, detail="Already connected")
        raise HTTPException(status_code=400, detail="An invitation is already pending")

    conn = TrainerClient(
        id=uuid.uuid4(),
        trainer_id=trainer.id,
        client_id=client.id,
        status=ConnectionStatus.PENDING,
        invited_by=invited_by,
        message=invite_in.message,
    )
    db.add(conn)
    db.commit()
    db.refresh(conn)
    return _connection_read(conn, trainer, client)


@router.get("/connections", response_model=List[ConnectionRead])
def list_my_connections(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    status_filter: ConnectionStatus | None = None,
):
    """List connections for the current user (as trainer or client)."""
    query = db.query(TrainerClient).filter(
        (TrainerClient.trainer_id == current_user.id) | (TrainerClient.client_id == current_user.id)
    )
    if status_filter is not None:
        query = query.filter(TrainerClient.status == status_filter)

    conns = query.all()

    user_ids = {c.trainer_id for c in conns} | {c.client_id for c in conns}
    users = {u.id: u for u in db.query(User).filter(User.id.in_(user_ids)).all()} if user_ids else {}

    return [
        _connection_read(
            c,
            users.get(c.trainer_id, User(full_name="Unknown", email="")),
            users.get(c.client_id, User(full_name="Unknown", email="")),
        )
        for c in conns
    ]


@router.get("/pending", response_model=List[ConnectionRead])
def list_pending_invites(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """List pending invitations addressed to the current user."""
    conns = db.query(TrainerClient).filter(
        ((TrainerClient.trainer_id == current_user.id) | (TrainerClient.client_id == current_user.id)),
        TrainerClient.status == ConnectionStatus.PENDING,
    ).all()

    user_ids = {c.trainer_id for c in conns} | {c.client_id for c in conns}
    users = {u.id: u for u in db.query(User).filter(User.id.in_(user_ids)).all()} if user_ids else {}

    return [
        _connection_read(
            c,
            users.get(c.trainer_id, User(full_name="Unknown", email="")),
            users.get(c.client_id, User(full_name="Unknown", email="")),
        )
        for c in conns
    ]


@router.post("/connections/{connection_id}/respond", response_model=ConnectionRead)
def respond_to_connection(
    connection_id: uuid.UUID,
    respond_in: ConnectionRespond,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Accept or reject a pending connection. Only the invited party can respond."""
    conn = db.query(TrainerClient).filter(TrainerClient.id == connection_id).first()
    if not conn:
        raise HTTPException(status_code=404, detail="Connection not found")

    # Only the invited side may respond
    if conn.invited_by == InvitedBy.TRAINER and conn.client_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only the invited client can respond to this invitation")
    if conn.invited_by == InvitedBy.CLIENT and conn.trainer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only the invited trainer can respond to this request")

    if conn.status != ConnectionStatus.PENDING:
        raise HTTPException(status_code=400, detail="This connection has already been responded to")

    if respond_in.action == "accept":
        conn.status = ConnectionStatus.ACCEPTED
    else:
        conn.status = ConnectionStatus.REJECTED
    conn.responded_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(conn)

    trainer = db.query(User).filter(User.id == conn.trainer_id).first()
    client = db.query(User).filter(User.id == conn.client_id).first()
    return _connection_read(conn, trainer, client)


@router.delete("/connections/{connection_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_connection(
    connection_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Remove (disconnect) an existing connection. Either party may disconnect."""
    conn = db.query(TrainerClient).filter(TrainerClient.id == connection_id).first()
    if not conn:
        raise HTTPException(status_code=404, detail="Connection not found")
    if current_user.id not in (conn.trainer_id, conn.client_id):
        raise HTTPException(status_code=403, detail="Not authorized to remove this connection")

    db.delete(conn)
    db.commit()
    return None


@router.get("/clients", response_model=List[ClientSummary])
def list_my_clients(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Trainer view: list accepted clients."""
    if current_user.role != UserRole.TRAINER:
        raise HTTPException(status_code=403, detail="Trainer access required")

    conns = db.query(TrainerClient).filter(
        TrainerClient.trainer_id == current_user.id,
        TrainerClient.status == ConnectionStatus.ACCEPTED,
    ).all()

    client_ids = [c.client_id for c in conns]
    clients = {u.id: u for u in db.query(User).filter(User.id.in_(client_ids)).all()} if client_ids else {}

    return [
        ClientSummary(
            connection_id=c.id,
            client_id=c.client_id,
            client_name=clients[c.client_id].full_name if c.client_id in clients else "Unknown",
            client_email=clients[c.client_id].email if c.client_id in clients else "",
            connected_since=c.responded_at or c.created_at,
        )
        for c in conns
    ]


@router.get("/trainers", response_model=List[TrainerSummary])
def list_my_trainers(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Client view: list accepted trainers."""
    conns = db.query(TrainerClient).filter(
        TrainerClient.client_id == current_user.id,
        TrainerClient.status == ConnectionStatus.ACCEPTED,
    ).all()

    trainer_ids = [c.trainer_id for c in conns]
    trainers = {u.id: u for u in db.query(User).filter(User.id.in_(trainer_ids)).all()} if trainer_ids else {}

    return [
        TrainerSummary(
            connection_id=c.id,
            trainer_id=c.trainer_id,
            trainer_name=trainers[c.trainer_id].full_name if c.trainer_id in trainers else "Unknown",
            trainer_email=trainers[c.trainer_id].email if c.trainer_id in trainers else "",
            connected_since=c.responded_at or c.created_at,
        )
        for c in conns
    ]
