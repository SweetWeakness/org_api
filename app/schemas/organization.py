from pydantic import BaseModel, Field


# --- вложенные короткие схемы ---
class BuildingOut(BaseModel):
    id: int
    address: str
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)

    class Config:
        from_attributes = True


class ActivityOut(BaseModel):
    id: int
    name: str
    parent_id: int | None = None

    class Config:
        from_attributes = True


class PhoneOut(BaseModel):
    id: int
    phone: str

    class Config:
        from_attributes = True


# --- ответы под задачи ---
# Задача 1,3,6: организация + здание
class OrganizationWithBuildingOut(BaseModel):
    id: int
    name: str
    building: BuildingOut

    class Config:
        from_attributes = True


# 2+5
class OrganizationWithBuildingAndActivitiesOut(BaseModel):
    id: int
    name: str
    building: BuildingOut
    activities: list[ActivityOut]

    class Config:
        from_attributes = True


# Задача 4
class OrganizationFullOut(BaseModel):
    id: int
    name: str
    building: BuildingOut
    phones: list[PhoneOut]
    activities: list[ActivityOut]

    class Config:
        from_attributes = True
