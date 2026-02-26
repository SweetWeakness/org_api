from pydantic import BaseModel


class ActivityOut(BaseModel):
    id: int
    name: str
    parent_id: int | None = None

    class Config:
        from_attributes = True


class ActivityFamilyOut(BaseModel):
    root: ActivityOut
    children: list[ActivityOut]
    grandchildren: list[ActivityOut]

    class Config:
        from_attributes = True
