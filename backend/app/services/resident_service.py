# resident_service.py
from sqlalchemy.ext.asyncio import AsyncSession
from ..api.models import Resident

async def get_resident(db: AsyncSession, resident_id: int) -> Resident | None:
    result = await db.get(Resident, resident_id)
    return result

# Additional CRUD functions can be added here
