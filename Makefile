# ============================================
# 🚀 1. Installation & Environment
# ============================================

.PHONY: install
install:
	uv sync --all-extras --all-groups


# ============================================
# 🔄 2. Database Migrations (Alembic)
# ============================================

.PHONY: migrate
migrate:
	uv run alembic -c src/infrastructure/db/alembic/alembic.ini upgrade heads

.PHONY: downgrade
downgrade:
	uv run alembic -c src/infrastructure/db/alembic/alembic.ini downgrade -1

.PHONY: migrations
migrations:
	uv run alembic -c src/infrastructure/db/alembic.ini revision --autogenerate


# ============================================
# 🧪 3. Testing & Quality
# ============================================

.PHONY: test
test:
	uv run pytest -vv -x

.PHONY: test-coverage
test-coverage:
	uv run coverage run -a -m pytest && uv run coverage report

.PHONY: lint
lint:
	uv run ruff check src --config pyproject.toml

.PHONY: types
types:
	uv run mypy --explicit-package-bases --config-file pyproject.toml src

.PHONY: fix
fix:
	uv run ruff format --config pyproject.toml . && uv run ruff check --fix src --config pyproject.toml

.PHONY: quality
quality: lint types fix tests


# ============================================
# 🐳 4. Docker: Build, Run & Management
# ============================================

## Build image
.PHONY: build
build:
	docker build -t python-template-project .

## Run application container
.PHONY: run
run:
	docker run -d --name python-template-project -p 8080:8080 python-template-project

## Run local PostgreSQL container
.PHONY: local-db
local-db:
	docker run -d --name python-template-project-db \
		-e POSTGRES_USER=postgres \
		-e POSTGRES_PASSWORD=postgres \
		-e POSTGRES_DB=python_template_project \
		-p 5432:5432 postgres

## Run using Docker Compose
.PHONY: up
up:
	docker compose --profile api up -d --build

## Stop containers
.PHONY: stop
stop:
	docker compose --profile api stop

## Restart containers
.PHONY: restart
restart:
	docker compose --profile api restart

## Show logs
.PHONY: logs
logs:
	docker compose --profile api logs -f

## Stop and remove containers
.PHONY: down
down:
	docker compose --profile api down


# ============================================
# 🧹 5. Docker Cleanup
# ============================================

.PHONY: remove-image
remove-image:
	docker rmi -f python-template-project

# ============================================
# Help
# ============================================
.PHONY: help
help:
	@echo "Available commands:"
	@echo ""
	@echo "📦 Installation & Environment:"
	@echo "  make install             - Install all dependencies with uv"
	@echo ""
	@echo "🗄️  Database migrations:"
	@echo "  make migrate             - Apply all migrations (upgrade heads)"
	@echo "  make downgrade           - Roll back last migration"
	@echo "  make migrations          - Create new migration (autogenerate)"
	@echo ""
	@echo "🧪 Tests & Quality:"
	@echo "  make test               - Run tests"
	@echo "  make test-coverage      - Run tests with coverage report"
	@echo "  make lint                - Run linter (ruff)"
	@echo "  make types               - Run mypy type checking"
	@echo "  make fix                 - Format and auto-fix code"
	@echo "  make quality             - Run all quality checks (lint, types, fix, tests)"
	@echo ""
	@echo "🐳 Docker build & run:"
	@echo "  make build               - Build application Docker image"
	@echo "  make run                 - Run application container"
	@echo "  make local-db            - Run local PostgreSQL container"
	@echo "  make up                  - Start services using docker-compose"
	@echo "  make stop                - Stop services using docker-compose"
	@echo "  make restart             - Restart services using docker-compose"
	@echo "  make logs                - Show docker-compose logs (follow)"
	@echo "  make down                - Stop and remove services using docker-compose"
	@echo ""
	@echo "🧹 Cleanup:"
	@echo "  make remove-image        - Remove project Docker image"
	@echo ""
