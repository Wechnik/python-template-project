# Python Template Project

Производственный шаблон Python-приложения с архитектурой Clean Architecture, FastAPI, асинхронной работой с БД и полным набором инструментов для разработки.

## 📋 Содержание

- [Описание](#описание)
- [Архитектура](#архитектура)
- [Технологический стек](#технологический-стек)
- [Требования](#требования)
- [Быстрый старт](#быстрый-старт)
- [Настройка нового проекта](#настройка-нового-проекта)
- [Разработка](#разработка)
- [Тестирование](#тестирование)
- [Миграции БД](#миграции-бд)
- [Docker](#docker)
- [Переменные окружения](#переменные-окружения)
- [Структура проекта](#структура-проекта)

## Описание

Этот шаблон предоставляет готовую структуру для создания масштабируемых Python-приложений с четким разделением ответственности между слоями. Проект следует принципам Clean Architecture и включает все необходимые инструменты для разработки, тестирования и развертывания.

## Архитектура

Проект построен на основе **Clean Architecture** с разделением на 4 основных слоя:

1. **Domain** — чистая бизнес-логика: сущности, value objects, enums, доменные сервисы
2. **Application** — use cases, DTOs, интерфейсы репозиториев, маппинг
3. **Infrastructure** — реализация репозиториев, ORM модели, внешние клиенты (HTTP, Kafka, Redis)
4. **Presentation** — API слой (FastAPI): роутеры, контроллеры, схемы запросов/ответов

### Правила зависимостей

- ✅ `presentation → application`
- ✅ `application → domain`
- ✅ `infrastructure → application/domain`
- ❌ `domain → infrastructure/frameworks` (запрещено)
- ❌ Циклические зависимости (запрещено)

## Технологический стек

- **Python 3.13+** — язык программирования
- **FastAPI** — веб-фреймворк для API
- **SQLAlchemy 2.0** (async) — ORM для работы с БД
- **Alembic** — миграции БД
- **PostgreSQL** — база данных
- **Dishka** — dependency injection контейнер
- **Pydantic 2.x** — валидация данных
- **Structlog** — структурированное логирование
- **Pytest** — фреймворк для тестирования
- **Ruff** — линтер и форматтер
- **MyPy** — проверка типов
- **uv** — менеджер пакетов и виртуальных окружений
- **Docker** — контейнеризация

## Требования

- **Python 3.13+**
- **uv** — менеджер пакетов ([установка](https://github.com/astral-sh/uv))
- **PostgreSQL 12+** (или Docker для локальной БД)
- **Docker** и **Docker Compose** (опционально, для контейнеризации)

## Быстрый старт

### 1. Клонирование и установка зависимостей

```bash
# Клонируйте репозиторий
git clone <repository-url>
cd python-template-project

# Установите зависимости
make install
# или
uv sync --all-extras --all-groups
```

### 2. Настройка базы данных

#### Вариант A: Локальная PostgreSQL

Убедитесь, что PostgreSQL запущен и создайте базу данных:

```bash
createdb python_template_project
```

#### Вариант B: Docker контейнер

```bash
make local-db
# или
docker run -d --name python-template-project-db \
    -e POSTGRES_USER=postgres \
    -e POSTGRES_PASSWORD=postgres \
    -e POSTGRES_DB=python_template_project \
    -p 5432:5432 postgres
```

### 3. Настройка переменных окружения

Создайте файл `.env` в корне проекта (опционально, значения по умолчанию уже настроены):

```bash
# Приложение
APP_NAME=python-template-project
APP_VERSION=0.1.0
APP_ADDRESS=0.0.0.0
APP_PORT=8080

# База данных
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=postgres
DB_NAME=python_template_project

# Аутентификация
AUTH_PRIVATE_KEY=your_private_key_here
AUTH_PUBLIC_KEY=your_public_key_here
AUTH_ALGORITHM=HS256

# Логирование
LOGGING_LEVEL=INFO
LOGGING_RENDER_JSON_LOGS=false
```

### 4. Применение миграций

```bash
make migrate
# или
uv run alembic -c src/infrastructure/db/alembic/alembic.ini upgrade heads
```

### 5. Запуск приложения

```bash
uv run python src/main.py
# или
uv run uvicorn src.main:create_app --factory --host 0.0.0.0 --port 8080
```

Приложение будет доступно по адресу:
- **API**: http://localhost:8080
- **Swagger UI**: http://localhost:8080/api/docs
- **ReDoc**: http://localhost:8080/api/redoc

## Настройка нового проекта

### Шаг 1: Переименование проекта

1. Обновите `pyproject.toml`:
   ```toml
   [project]
   name = "your-project-name"
   description = "Your project description"
   ```

2. Обновите настройки в `src/config/settings.py`:
   ```python
   class AppSettings(BaseSettings):
       NAME: str = "your-project-name"
       VERSION: str = "0.1.0"
   ```

3. Обновите имя базы данных в `src/config/settings.py`:
   ```python
   class DatabaseSettings(BaseSettings):
       NAME: str = "your_project_name"
   ```

4. Обновите `Dockerfile` и `Makefile` (замените `python-template-project` на ваше имя проекта)

### Шаг 2: Настройка базы данных

1. Создайте базу данных:
   ```bash
   createdb your_project_name
   ```

2. Обновите переменные окружения для подключения к БД

### Шаг 3: Создание первой миграции

```bash
make migrations
# или
uv run alembic -c src/infrastructure/db/alembic/alembic.ini revision --autogenerate -m "initial migration"
```

Проверьте сгенерированную миграцию в `src/infrastructure/db/alembic/versions/` и примените:

```bash
make migrate
```

### Шаг 4: Настройка DI контейнера

Добавьте провайдеры в `src/config/ioc/di.py`:

```python
from dishka import Provider
from src.config.ioc.providers import get_database_provider, get_repository_provider

def get_providers() -> list[Provider]:
    return [
        get_database_provider(),
        get_repository_provider(),
        # добавьте другие провайдеры
    ]
```

### Шаг 5: Создание первого функционала

Следуйте структуре проекта:

1. **Domain**: создайте сущности в `src/domain/entities/`
2. **Application**: создайте use cases в `src/application/use_cases/` и DTOs в `src/application/dtos/`
3. **Infrastructure**: создайте ORM модели в `src/infrastructure/db/models/` и репозитории в `src/infrastructure/db/repositories/`
4. **Presentation**: создайте схемы в `src/presentation/api/v1/schemas/`, контроллеры в `src/presentation/api/v1/controllers/` и роутеры в `src/presentation/api/v1/routers/`

## Разработка

### Установка зависимостей для разработки

```bash
make install
```

Это установит все зависимости, включая dev-группы (lint, test).

### Запуск линтера

```bash
make lint
# или
uv run ruff check src --config pyproject.toml
```

### Проверка типов

```bash
make types
# или
uv run mypy --explicit-package-bases --config-file pyproject.toml src
```

### Форматирование и автоисправление

```bash
make fix
# или
uv run ruff format --config pyproject.toml .
uv run ruff check --fix src --config pyproject.toml
```

### Полная проверка качества

```bash
make quality
```

Выполняет: lint → types → fix → tests

## Тестирование

### Запуск всех тестов

```bash
make test
# или
uv run pytest -vv -x
```

### Запуск с покрытием

```bash
make test-coverage
# или
uv run coverage run -a -m pytest && uv run coverage report
```

### Структура тестов

```
tests/
├── domain/          # Unit тесты доменной логики
├── application/     # Unit тесты use cases (с моками)
├── infrastructure/  # Integration тесты репозиториев
├── api/             # API тесты (end-to-end)
├── fixtures/        # Тестовые фикстуры
└── factories/       # Фабрики для тестовых данных
```

### Целевые показатели покрытия

- Domain: 100%
- Application: 90%
- Infrastructure: 70%
- API: 70%

## Миграции БД

### Создание новой миграции

```bash
make migrations
# или
uv run alembic -c src/infrastructure/db/alembic/alembic.ini revision --autogenerate -m "description"
```

### Применение миграций

```bash
make migrate
# или
uv run alembic -c src/infrastructure/db/alembic/alembic.ini upgrade heads
```

### Откат миграции

```bash
make downgrade
# или
uv run alembic -c src/infrastructure/db/alembic/alembic.ini downgrade -1
```

### Правила именования миграций

Миграции автоматически получают имена в формате: `{номер}{действие}{сущность}.py`

Например: `0001_create_users.py`, `0002_add_email_index.py`

## Docker

### Сборка образа

```bash
make build
# или
docker build -t python-template-project .
```

### Запуск контейнера

```bash
make run
# или
docker run -d --name python-template-project -p 8080:8080 python-template-project
```

### Docker Compose

Если у вас есть `docker-compose.yml`:

```bash
# Запуск
make up
# или
docker compose --profile api up -d --build

# Остановка
make stop

# Перезапуск
make restart

# Логи
make logs

# Остановка и удаление
make down
```

### Локальная БД в Docker

```bash
make local-db
```

## Переменные окружения

Все настройки можно переопределить через переменные окружения с префиксами:

### Приложение (`APP_*`)

- `APP_NAME` — имя приложения (по умолчанию: `python-template-project`)
- `APP_VERSION` — версия (по умолчанию: `0.1.0`)
- `APP_ADDRESS` — адрес для биндинга (по умолчанию: `0.0.0.0`)
- `APP_PORT` — порт (по умолчанию: `8080`)

### База данных (`DB_*`)

- `DB_HOST` — хост БД (по умолчанию: `localhost`)
- `DB_PORT` — порт БД (по умолчанию: `5432`)
- `DB_USER` — пользователь БД (по умолчанию: `postgres`)
- `DB_PASSWORD` — пароль БД (по умолчанию: `postgres`)
- `DB_NAME` — имя БД (по умолчанию: `python_template_project`)

### Аутентификация (`AUTH_*`)

- `AUTH_PRIVATE_KEY` — приватный ключ для JWT
- `AUTH_PUBLIC_KEY` — публичный ключ для JWT
- `AUTH_ALGORITHM` — алгоритм подписи (по умолчанию: `HS256`)

### Логирование (`LOGGING_*`)

- `LOGGING_LEVEL` — уровень логирования (по умолчанию: `INFO`)
- `LOGGING_RENDER_JSON_LOGS` — формат JSON для логов (по умолчанию: `false`)
- `LOGGING_PATH` — путь к файлу логов (опционально)

## Структура проекта

```
python-template-project/
├── src/                          # Исходный код
│   ├── application/              # Слой приложения
│   │   ├── dtos/                # Data Transfer Objects
│   │   ├── exceptions/          # Исключения приложения
│   │   ├── interfaces/          # Интерфейсы репозиториев
│   │   ├── mappers/             # Мапперы DTO ↔ Entity
│   │   └── use_cases/           # Use cases (бизнес-логика)
│   ├── config/                  # Конфигурация
│   │   ├── ioc/                 # Dependency Injection
│   │   │   ├── di.py            # Главный DI контейнер
│   │   │   └── providers.py     # Провайдеры зависимостей
│   │   ├── constants.py         # Константы
│   │   ├── logger.py            # Настройка логирования
│   │   └── settings.py          # Настройки приложения
│   ├── domain/                  # Доменный слой
│   │   ├── entities/            # Доменные сущности
│   │   ├── enums/               # Перечисления
│   │   ├── exceptions/          # Доменные исключения
│   │   ├── services/            # Доменные сервисы
│   │   └── value_objects/       # Value Objects
│   ├── infrastructure/          # Слой инфраструктуры
│   │   ├── db/                  # Работа с БД
│   │   │   ├── alembic/         # Миграции Alembic
│   │   │   ├── mappers/         # Мапперы Entity ↔ ORM
│   │   │   ├── models/          # ORM модели (SQLAlchemy)
│   │   │   ├── repositories/    # Реализация репозиториев
│   │   │   ├── uow/             # Unit of Work
│   │   │   ├── base.py          # Базовый класс для моделей
│   │   │   └── session.py       # Настройка сессий БД
│   │   ├── exceptions/          # Исключения инфраструктуры
│   │   └── http_clients/        # HTTP клиенты
│   ├── presentation/            # Слой представления
│   │   ├── api/                 # FastAPI
│   │   │   ├── v1/              # API версия 1
│   │   │   │   ├── controllers/ # Контроллеры
│   │   │   │   ├── mappers/     # Мапперы Request/Response ↔ DTO
│   │   │   │   ├── routers/     # Роутеры
│   │   │   │   └── schemas/     # Pydantic схемы
│   │   │   ├── exception_handler.py # Обработка исключений
│   │   │   └── routers.py       # Главный роутер
│   │   └── boundary.py          # Граница представления
│   └── main.py                  # Точка входа
├── tests/                       # Тесты
│   ├── api/                     # API тесты
│   ├── application/             # Тесты use cases
│   ├── domain/                  # Тесты доменной логики
│   ├── infrastructure/          # Тесты инфраструктуры
│   ├── factories/               # Фабрики тестовых данных
│   ├── fixtures/                # Фикстуры
│   └── conftest.py              # Конфигурация pytest
├── context/                     # Контекстные правила проекта
├── Dockerfile                   # Docker образ
├── Makefile                     # Команды для разработки
├── pyproject.toml               # Конфигурация проекта и зависимостей
├── uv.lock                      # Lock файл зависимостей
└── README.md                    # Документация
```

## Полезные команды Make

```bash
# Установка
make install

# Миграции
make migrate          # Применить миграции
make downgrade        # Откатить последнюю миграцию
make migrations       # Создать новую миграцию

# Тестирование и качество
make test             # Запустить тесты
make test-coverage    # Тесты с покрытием
make lint             # Линтер
make types            # Проверка типов
make fix              # Форматирование и автоисправление
make quality          # Все проверки качества

# Docker
make build            # Собрать образ
make run              # Запустить контейнер
make local-db         # Запустить локальную БД
make up               # Docker Compose up
make down             # Docker Compose down
make logs             # Показать логи

# Справка
make help             # Показать все доступные команды
```

## Принципы разработки

### Naming Conventions

- **Классы**: `PascalCase` (например, `UserEntity`, `CreateUserUseCase`)
- **Переменные/функции/таблицы**: `snake_case` (например, `user_id`, `create_user`)
- **Константы**: `UPPER_CASE` (например, `MAX_RETRIES`)
- **Сущности**: `{Name}Entity` (например, `UserEntity`)
- **DTOs**: `{Context}DTO` (например, `UserDTO`)
- **Use Cases**: `{Action}{Context}UseCase` (например, `CreateUserUseCase`)
- **Репозитории**: интерфейс `{Context}Repository`, реализация `{Context}{Tech}Repository`
- **ORM модели**: `{Context}Model` (например, `UserModel`)
- **API схемы**: `{Context}{Action}Request`, `{Context}Response`

### Async/await

- Все I/O операции должны быть асинхронными
- Доменный слой — синхронный (чистая бизнес-логика)
- Application, Infrastructure, Presentation — асинхронные
- Используйте `httpx.AsyncClient` вместо `requests`
- Используйте `asyncio.gather` для параллельных операций

### Обработка ошибок

- Доменные ошибки в `src/domain/exceptions/`
- Ошибки приложения в `src/application/exceptions/`
- Ошибки инфраструктуры в `src/infrastructure/exceptions/`
- Глобальный обработчик в `src/presentation/api/exception_handler.py` конвертирует ошибки в HTTP статусы

### Логирование

- Используйте структурированное логирование (structlog)
- Логируйте в Infrastructure и Presentation слоях
- Не логируйте в Domain слое
- Включайте `trace_id` для трейсинга

## Дополнительные ресурсы

- [FastAPI документация](https://fastapi.tiangolo.com/)
- [SQLAlchemy 2.0 документация](https://docs.sqlalchemy.org/en/20/)
- [Alembic документация](https://alembic.sqlalchemy.org/)
- [Dishka документация](https://dishka.readthedocs.io/)
- [Pydantic документация](https://docs.pydantic.dev/)
- [uv документация](https://github.com/astral-sh/uv)

