from fastapi import FastAPI
from app.core.logging import setup_logging
from app.core.middleware import register_middleware
from app.api.router import api_router
from app.core.config import settings


setup_logging()

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
)

register_middleware(app)

app.include_router(api_router)