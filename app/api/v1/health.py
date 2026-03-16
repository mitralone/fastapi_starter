from fastapi import APIRouter, Request
from app.core.config import settings

router = APIRouter()


@router.get("/health")
async def health_check(request: Request):
    return {
        "status": "ok",
        "app": settings.app_name,
        "request_id": request.state.request_id,
    }