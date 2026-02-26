from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db, require_api_key
from app.schemas import ActivityFamilyOut
from app.crud.activities import get_family

router = APIRouter(dependencies=[Depends(require_api_key)])


@router.get(
    "/family/{activity_id}",
    response_model=ActivityFamilyOut,
    description="Вернуть activity, её потомков (children) и внуков (grandchildren).",
)
async def activity_family(activity_id: int, db: AsyncSession = Depends(get_db)):
    data = await get_family(db, activity_id)
    if not data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Activity not found")
    return data
