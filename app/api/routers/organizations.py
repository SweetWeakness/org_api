from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, require_api_key
from app.schemas import (
    OrganizationWithBuildingOut,
    OrganizationWithBuildingAndActivitiesOut,
    OrganizationFullOut,
)

from app.crud import organizations as org_repo
from app.crud import buildings as b_repo
from app.crud import activities as a_repo

router = APIRouter(dependencies=[Depends(require_api_key)])


# 1
@router.get(
    "/by-building/{building_id}",
    response_model=list[OrganizationWithBuildingOut],
    description="1) Получить список всех организаций в конкретном здании. Возвращает: организация + здание",
)
async def organizations_by_building(building_id: int, limit: int = 5, offset: int = 0, db: AsyncSession = Depends(get_db)):
    if not await b_repo.exists(db, building_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Building not found")
    return await org_repo.list_by_building(db, building_id, limit, offset)


# 2 + 5 (одним эндпоинтом)
@router.get("/by-activity/{activity_id}", response_model=list[OrganizationWithBuildingAndActivitiesOut],
            description="2+5) Возвращает организации по activity_id + всем потомкам (до 3 уровней). Возвращает: организация + здание + деятельности",
            )
async def organizations_by_activity(activity_id: int, limit: int = 5, offset: int = 0, db: AsyncSession = Depends(get_db)):
    if not await a_repo.exists(db, activity_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Activity not found")

    ids = await a_repo.tree_ids_3_levels(db, activity_id)  # root + потомки
    return await org_repo.list_by_activity_ids(db, ids, limit, offset)


# Задача 3
@router.get(
    "/org_bbox",
    response_model=list[OrganizationWithBuildingOut],
    description="3) Получить список организаций в прямоугольной области по координатам. Возвращает: организация + здание",
)
async def organizations_bbox(
    min_lat: float, max_lat: float, min_lon: float, max_lon: float,
    limit: int = 5, offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    return await org_repo.list_in_bbox(db, min_lat, max_lat, min_lon, max_lon, limit, offset)


# 4
@router.get(
    "/{org_id}",
    response_model=OrganizationFullOut,
    description="4) Получить полную информацию об организации по идентификатору. Возвращает: организация + здание + телефоны + деятельности",
)
async def organization_full(org_id: int, db: AsyncSession = Depends(get_db)):
    org = await org_repo.get_full(db, org_id)
    if not org:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Organization not found")
    return org


# 6
@router.get(
    "/search",
    response_model=list[OrganizationWithBuildingOut],
    description="6) Поиск организаций по названию (частичное совпадение). Возвращает: организация + здание",
)
async def organizations_search(name: str, limit: int = 5, offset: int = 0, db: AsyncSession = Depends(get_db)):
    return await org_repo.search_by_name(db, name, limit, offset)
