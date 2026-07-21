from pydantic import BaseModel, Field
from typing import Any


class BaseResponse(BaseModel):
    """
    Base response schema for all API responses.
    """

    success: bool = Field(
        ...,
        description="Indicates whether the request was successful."
    )

    message: str = Field(
        ...,
        description="A human-readable response message."
    )

    data: Any | None = Field(
        default=None,
        description="Response payload."
    )