from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload, selectinload

from database.models.organization import Organization
from database.models.building import Building
from database.models.links import organization_activities


# Задача 1
async def list_by_building(db: AsyncSession, building_id: int, limit: int, offset: int):
    stmt = (
        select(Organization)
        .where(Organization.building_id == building_id)
        .options(joinedload(Organization.building))
        .limit(limit).offset(offset)
    )
    res = await db.scalars(stmt)
    return list(res.all())


# Задача 2 + 5
async def list_by_activity_ids(db: AsyncSession, activity_ids: list[int], limit: int, offset: int):
    subq = (
        select(organization_activities.c.organization_id)
        .where(organization_activities.c.activity_id.in_(activity_ids))
    )
    stmt = (
        select(Organization)
        .where(Organization.id.in_(subq))
        .options(joinedload(Organization.building),
                 selectinload(Organization.activities))
        .limit(limit).offset(offset)
    )
    res = await db.scalars(stmt)
    return list(res.all())


# Задача 6
async def search_by_name(db: AsyncSession, name: str, limit: int, offset: int):
    stmt = (
        select(Organization)
        .where(Organization.name.ilike(f"%{name}%"))
        .options(joinedload(Organization.building))
        .limit(limit).offset(offset)
    )
    res = await db.scalars(stmt)
    return list(res.all())


# Задача 4
async def get_full(db: AsyncSession, org_id: int):
    stmt = (
        select(Organization)
        .where(Organization.id == org_id)
        .options(
            joinedload(Organization.building),
            selectinload(Organization.phones),
            selectinload(Organization.activities),
        )
    )
    return await db.scalar(stmt)


# Задача 3
async def list_in_bbox(
    db: AsyncSession,
    min_lat: float, max_lat: float, min_lon: float, max_lon: float,
    limit: int, offset: int
):
    stmt = (
        select(Organization)
        .join(Building, Organization.building_id == Building.id)
        .where(
            Building.latitude.between(min_lat, max_lat),
            Building.longitude.between(min_lon, max_lon),
        )
        .options(joinedload(Organization.building))
        .limit(limit).offset(offset)
    )
    res = await db.scalars(stmt)
    return list(res.all())
