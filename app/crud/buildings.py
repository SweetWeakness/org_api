from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from database.models.building import Building


async def exists(db: AsyncSession, building_id: int) -> bool:
    return bool(await db.scalar(select(Building.id).where(Building.id == building_id)))
