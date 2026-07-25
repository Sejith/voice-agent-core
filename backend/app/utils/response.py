from typing import Any

from app.schemas.base import BaseResponse
from fastapi.responses import JSONResponse


def success_response(
    message: str,
    data: Any = None,
) -> BaseResponse:
    return BaseResponse(
        success=True,
        message=message,
        data=data,
    )


def error_response(
    status_code: int,
    message: str,
    data: Any | None = None,
) -> JSONResponse:
    """
    Creates a standardized error response.
    """
    return JSONResponse(
        status_code=status_code,
        content=BaseResponse(
            success=False,
            message=message,
            data=data,
        ).model_dump(),
    )