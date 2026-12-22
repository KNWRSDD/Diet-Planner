from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from datetime import date

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user
from app.models.user import User
from app.models.weight_tracking import WeightEntry
from app.models.profile import UserProfile
from app.schemas.weight_tracking import (
    WeightEntryCreate, WeightEntryUpdate, WeightEntryRead, WeightProgress
)

router = APIRouter()


@router.post("/", response_model=WeightEntryRead, status_code=status.HTTP_201_CREATED, tags=["weight-tracking"])
def create_weight_entry(
    entry_in: WeightEntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Create a weight entry."""
    entry = WeightEntry(
        id=uuid.uuid4(),
        user_id=current_user.id,
        weight_kg=entry_in.weight_kg,
        date=entry_in.date,
        notes=entry_in.notes,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


@router.get("/", response_model=List[WeightEntryRead], tags=["weight-tracking"])
def list_weight_entries(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    date_from: Optional[date] = Query(None),
    date_to: Optional[date] = Query(None),
):
    """List weight entries for the current user."""
    query = db.query(WeightEntry).filter(WeightEntry.user_id == current_user.id)
    if date_from:
        query = query.filter(WeightEntry.date >= date_from)
    if date_to:
        query = query.filter(WeightEntry.date <= date_to)

    entries = query.order_by(WeightEntry.date.desc()).offset(skip).limit(limit).all()
    return entries


@router.get("/progress", response_model=WeightProgress, tags=["weight-tracking"])
def get_weight_progress(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get weight progress summary for the current user."""
    entries = db.query(WeightEntry).filter(
        WeightEntry.user_id == current_user.id
    ).order_by(WeightEntry.date.asc()).all()

    if not entries:
        return WeightProgress(entries_count=0)

    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    start_weight = entries[0].weight_kg
    current_weight = entries[-1].weight_kg
    target_weight = profile.target_weight_kg if profile else None

    change_kg = round(current_weight - start_weight, 2)
    change_percent = round((change_kg / start_weight) * 100, 2) if start_weight else 0

    return WeightProgress(
        start_weight_kg=start_weight,
        current_weight_kg=current_weight,
        target_weight_kg=target_weight,
        change_kg=change_kg,
        change_percent=change_percent,
        entries_count=len(entries),
    )


@router.get("/{entry_id}", response_model=WeightEntryRead, tags=["weight-tracking"])
def get_weight_entry(
    entry_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a weight entry by ID."""
    entry = db.query(WeightEntry).filter(WeightEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Weight entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this weight entry")
    return entry


@router.put("/{entry_id}", response_model=WeightEntryRead, tags=["weight-tracking"])
def update_weight_entry(
    entry_id: uuid.UUID,
    entry_in: WeightEntryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a weight entry."""
    entry = db.query(WeightEntry).filter(WeightEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Weight entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this weight entry")

    update_data = entry_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(entry, field, value)

    db.commit()
    db.refresh(entry)
    return entry


@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["weight-tracking"])
def delete_weight_entry(
    entry_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Delete a weight entry."""
    entry = db.query(WeightEntry).filter(WeightEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Weight entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this weight entry")

    db.delete(entry)
    db.commit()
    return None
