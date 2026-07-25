from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.core.handlers import register_exception_handlers
from app.core.logger import get_logger, setup_logging

logger = get_logger(__name__)


def register_routers(app: FastAPI) -> None:
    """
    Register all API routers.
    """
    app.include_router(api_router)


def create_application() -> FastAPI:
    """
    Create and configure the FastAPI application.
    """
    setup_logging()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
    )

    register_exception_handlers(app)
    register_routers(app)

    logger.info("Application initialized successfully.")

    return app


app = create_application()