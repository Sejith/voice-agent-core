from fastapi import APIRouter
from app.schemas.base import BaseResponse
from app.schemas.health import HealthResponse

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)

@router.get("/")
async def health_check():
    return BaseResponse(
    success=True,
    message="Health check successful",
    data=HealthResponse(
        status="healthy"
    )
)