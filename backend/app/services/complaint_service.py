# complaint_service.py
from sqlalchemy.ext.asyncio import AsyncSession
from ..api.models import Complaint, ComplaintStatus
from datetime import datetime

async def create_complaint(db: AsyncSession, resident_id: int, title: str, description: str) -> Complaint:
    complaint = Complaint(
        resident_id=resident_id,
        title=title,
        description=description,
        status=ComplaintStatus.PENDING,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    db.add(complaint)
    await db.commit()
    await db.refresh(complaint)
    return complaint

async def update_status(db: AsyncSession, complaint_id: int, status: ComplaintStatus) -> Complaint | None:
    complaint = await db.get(Complaint, complaint_id)
    if not complaint:
        return None
    complaint.status = status
    complaint.updated_at = datetime.utcnow()
    await db.commit()
    await db.refresh(complaint)
    return complaint

# More service functions (list, delete, etc.) can be added
