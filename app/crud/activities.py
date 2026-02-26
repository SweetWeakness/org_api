from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from database.models.activity import Activity


async def exists(db: AsyncSession, activity_id: int) -> bool:
    return bool(await db.scalar(select(Activity.id).where(Activity.id == activity_id)))


async def tree_ids_3_levels(db: AsyncSession, root_id: int) -> list[int]:
    # root + children + grandchildren
    ids = {root_id}

    children = (await db.scalars(select(Activity.id).where(Activity.parent_id == root_id))).all()

    ids.update(children)

    if children:
        grands = (await db.scalars(select(Activity.id).where(Activity.parent_id.in_(children)))).all()
        ids.update(grands)

    return list(ids)


async def get_family(db: AsyncSession, root_id: int):
    root = await db.scalar(select(Activity).where(Activity.id == root_id))
    if not root:
        return None

    children = (await db.scalars(select(Activity).where(Activity.parent_id == root_id))).all()
    child_ids = [c.id for c in children]

    grandchildren = []
    if child_ids:
        grandchildren = (await db.scalars(select(Activity).where(Activity.parent_id.in_(child_ids)))).all()

    return {
        "root": root,
        "children": list(children),
        "grandchildren": list(grandchildren),
    }
