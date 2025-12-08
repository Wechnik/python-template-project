import uvicorn
from dishka import AsyncContainer, make_async_container
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.config.ioc.di import get_providers
from src.config.logger import configure_logging
from src.config.settings import settings
from src.infrastructure.db.alembic.commands import migrate
from src.presentation.api.exception_handler import exception_handlers
from src.presentation.api.routers import root_router


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP.NAME,
        version=settings.APP.VERSION,
        exception_handlers=exception_handlers,
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
        swagger_ui_parameters={
            "defaultModelsExpandDepth": 0,
            "displayRequestDuration": True,
            "docExpansion": "list",
            "filter": True,
            "persistAuthorization": True,
            "withCredentials": True,
            "showCommonExtensions": True,
            "showSecurityDefinitions": True,
            "tryItOutEnabled": True,
            "requestSnippetsEnabled": True,
        },
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    container: AsyncContainer = make_async_container(*get_providers())
    setup_dishka(container, app)

    app.include_router(root_router)
    return app


def start_service() -> None:
    configure_logging(cfg=settings.LOGGER)
    migrate(revision="heads", db_url=settings.DATABASE.URL.get_secret_value())
    uvicorn.run(
        app=create_app(),
        host=settings.APP.ADDRESS,
        port=settings.APP.PORT,
        access_log=True,
        log_config=None,
    )


if __name__ == "__main__":
    start_service()
