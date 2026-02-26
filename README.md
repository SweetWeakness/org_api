# Organizations API (FastAPI + SQLAlchemy + Alembic + Docker)

## Задание

### 1) Проектирование БД + миграции + тестовые данные
- Спроектирована БД: `database/models` - `make make_migration`.
- Миграции Alembic `make migrate`.
- Тестовые данные — скрипт `app/scripts/seed.py` - `make seed`.

### 2) Реализовано API согласно функционалу
Эндпоинты:

1) Организации в здании  
`GET /organizations/by-building/{building_id}`  
Ответ: организация + здание

2) Организации по виду деятельности (включая подкатегории)  
`GET /organizations/by-activity/{activity_id}`  
Ответ: организация + здание + деятельности

3) Поиск организаций по названию  
`GET /organizations/search?name=...`  
Ответ: организация + здание

4) Организация по id (полная карточка)  
`GET /organizations/{org_id}`  
Ответ: организация + здание + телефоны + деятельности

5) Геопоиск (bbox)** ** 
`GET /organizations/org_bbox?min_lat=...&max_lat=...&min_lon=...&max_lon=...`  
Ответ: организация + здание

Дополнительно (тестовый):
- Деятельность и ее подкатегории (для проверки задачи 2+5):  
`GET /activities/family/{activity_id}`  
Ответ: root + children + grandchildren

### 3) Docker
Проект запускается через `docker-compose.dev.yml` (PostgreSQL + API).

Доступны команды: `make up`, `make down`, `make logs`, `make init`.

### 4) Swagger / ReDoc
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

Все запросы требуют заголовок:
`X-API-Key: supersecret`

---

## Быстрый старт

1) Создать `.env` (можно скопировать из `.env.example`)
2) Поднять контейнеры с API и PostgreSQL
```bash
make up
```
3) Запустить инициализацию:

```bash
make init
```
