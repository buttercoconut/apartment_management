# routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel, Field
from typing import List

from .dependencies import get_db
from ..services.complaint_service import create_complaint, update_status
from ..services.resident_service import get_resident
from .models import ComplaintStatus

router = APIRouter(prefix="/complaints", tags=["complaints"])

class ComplaintCreate(BaseModel):
    resident_id: int = Field(..., gt=0)
    title: str = Field(..., max_length=200)
    description: str

class ComplaintOut(BaseModel):
    id: int
    resident_id: int
    title: str
    description: str
    status: ComplaintStatus
    created_at: str
    updated_at: str

    class Config:
        orm_mode = True

@router.post("/", response_model=ComplaintOut, status_code=status.HTTP_201_CREATED)
async def submit_complaint(
    payload: ComplaintCreate,
    db: AsyncSession = Depends(get_db),
):
    # Validate resident exists
    resident = await get_resident(db, payload.resident_id)
    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")
    complaint = await create_complaint(db, payload.resident_id, payload.title, payload.description)
    return complaint

@router.patch("/{complaint_id}/status", response_model=ComplaintOut)
async def change_status(
    complaint_id: int,
    status: ComplaintStatus,
    db: AsyncSession = Depends(get_db),
):
    complaint = await update_status(db, complaint_id, status)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint

# Additional endpoints (list, delete, etc.) can be added here
