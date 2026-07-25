from fastapi import APIRouter

from app.schemas import BaseResponse, HealthResponse
from app.utils.response import success_response

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get(
    "/",
    response_model=BaseResponse,
    summary="Health Check",
    description="Returns the health status of the Voice Agent Core service.",
)
async def health_check() -> BaseResponse:
    """
    Returns the health status of the application.
    """
    return success_response(
        message="Health check successful",
        data=HealthResponse(status="healthy"),
    )