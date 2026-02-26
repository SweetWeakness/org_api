from fastapi import FastAPI

from app.settings import settings
from app.api.routers import organizations
from app.api.routers import activities


app = FastAPI(
    title="Organizations API",
    version="0.1.0",
    debug=settings.DEBUG,
    description="""
## API для чтения справочника организаций

Авторизация
`X-API-Key: supersecret`

Эндпоинты:

1. **Организации в здании**  
`GET /organizations/by-building/{building_id}`  
Возвращает: организация + здание

2. **Организации по виду деятельности (включая подкатегории)**  
`GET /organizations/by-activity/{activity_id}`  
Возвращает: организация + здание

3. **Получить список организаций в прямоугольной области по координатам**  
`GET /organizations/org_bbox?min_lat=...&max_lat=...&min_lon=...&max_lon=...`  
Возвращает: организация + здание

4. **Организация по id (полная карточка)**  
`GET /organizations/{org_id}`  
Возвращает: организация + здание + телефоны + деятельности (без подкатегорий)

5. см (2).

6. **Поиск по названию**  
`GET /organizations/search?name=...`  
Возвращает: организация + здание

### Вспомогательные (для теста)
**Деятельность и ее подкатегории (для проверки задачи 2+5)**  
`GET /activities/family/{activity_id}`  
Возвращает: root + children + grandchildren
""",
)

app.include_router(organizations.router, prefix="/organizations", tags=["Organizations"])
app.include_router(activities.router, prefix="/activities", tags=["Activities"])
