from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from datetime import date, datetime, timezone

from app.core.database import get_db
from app.dependencies.auth import get_current_active_user
from app.models.user import User
from app.models.water_tracking import WaterEntry
from app.schemas.water_tracking import (
    WaterEntryCreate, WaterEntryUpdate, WaterEntryRead, DailyWaterSummary
)

router = APIRouter()


@router.post("/", response_model=WaterEntryRead, status_code=status.HTTP_201_CREATED, tags=["water-tracking"])
def create_water_entry(
    entry_in: WaterEntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Create a water intake entry."""
    entry = WaterEntry(
        id=uuid.uuid4(),
        user_id=current_user.id,
        amount_ml=entry_in.amount_ml,
        date=entry_in.date,
        time=datetime.now(timezone.utc),
        notes=entry_in.notes,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


@router.get("/", response_model=List[WaterEntryRead], tags=["water-tracking"])
def list_water_entries(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    entry_date: Optional[date] = Query(None),
    date_from: Optional[date] = Query(None),
    date_to: Optional[date] = Query(None),
):
    """List water entries for the current user."""
    query = db.query(WaterEntry).filter(WaterEntry.user_id == current_user.id)
    if entry_date:
        query = query.filter(WaterEntry.date == entry_date)
    if date_from:
        query = query.filter(WaterEntry.date >= date_from)
    if date_to:
        query = query.filter(WaterEntry.date <= date_to)

    entries = query.order_by(WaterEntry.date.desc(), WaterEntry.time.desc()).offset(skip).limit(limit).all()
    return entries


@router.get("/summary", response_model=DailyWaterSummary, tags=["water-tracking"])
def get_daily_water_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    summary_date: date = Query(...),
):
    """Get water intake summary for a specific date."""
    entries = db.query(WaterEntry).filter(
        WaterEntry.user_id == current_user.id,
        WaterEntry.date == summary_date,
    ).all()

    total_ml = sum(entry.amount_ml for entry in entries)
    # Simple hydration goal: 35ml per kg body weight (default 2000ml)
    goal_ml = 2000

    return DailyWaterSummary(
        date=summary_date,
        total_ml=round(total_ml, 2),
        goal_ml=goal_ml,
        entries_count=len(entries),
    )


@router.get("/{entry_id}", response_model=WaterEntryRead, tags=["water-tracking"])
def get_water_entry(
    entry_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Get a water entry by ID."""
    entry = db.query(WaterEntry).filter(WaterEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Water entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this water entry")
    return entry


@router.put("/{entry_id}", response_model=WaterEntryRead, tags=["water-tracking"])
def update_water_entry(
    entry_id: uuid.UUID,
    entry_in: WaterEntryUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Update a water entry."""
    entry = db.query(WaterEntry).filter(WaterEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Water entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this water entry")

    update_data = entry_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(entry, field, value)

    db.commit()
    db.refresh(entry)
    return entry


@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["water-tracking"])
def delete_water_entry(
    entry_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Delete a water entry."""
    entry = db.query(WaterEntry).filter(WaterEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Water entry not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this water entry")

    db.delete(entry)
    db.commit()
    return None