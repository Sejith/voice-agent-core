from pydantic import BaseModel


class HealthResponse(BaseModel):
    """
    Health status response payload.
    """

    status: str