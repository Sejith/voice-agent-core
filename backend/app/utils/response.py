from typing import Any

from app.schemas.base import BaseResponse


def success_response(
    message: str,
    data: Any = None,
) -> BaseResponse:
    return BaseResponse(
        success=True,
        message=message,
        data=data,
    )