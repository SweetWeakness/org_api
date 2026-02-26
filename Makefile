COMPOSE=docker compose -f docker-compose.dev.yml

up:
	$(COMPOSE) up -d --build

logs:
	$(COMPOSE) logs -f api

down:
	$(COMPOSE) down

make_migration:
	$(COMPOSE) run --rm api alembic revision --autogenerate

migrate:
	$(COMPOSE) run --rm api alembic upgrade head

seed:
	$(COMPOSE) run --rm api python -m app.scripts.seed

init: make_migration migrate seed
