import logging

from fastapi import FastAPI, HTTPException, Request

from app.core.exceptions import AppException
from fastapi.exceptions import RequestValidationError
from app.utils.response import error_response

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """
    Registers all global exception handlers.
    """

    @app.exception_handler(AppException)
    async def app_exception_handler(
        request: Request,
        exc: AppException,
    ):
        logger.error(exc.message)

        return error_response(
            status_code=exc.status_code,
            message=exc.message,
        )

    @app.exception_handler(HTTPException)
    async def http_exception_handler(
        request: Request,
        exc: HTTPException,
    ):
        logger.error(str(exc.detail))

        return error_response(
            status_code=exc.status_code,
            message=str(exc.detail),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ):
        """
        Handles request validation errors.
        """
        logger.error(str(exc))

        return error_response(
            status_code=422,
            message="Validation failed",
            data=exc.errors(),
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(
        request: Request,
        exc: Exception,
    ):
        logger.exception(exc)

        return error_response(
            status_code=500,
            message="Internal server error",
        )