from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.sources import router as sources_router
from app.config import settings
from app.api.articles import router as articles_router

app = FastAPI(title=settings.app_name)

app.include_router(health_router)
app.include_router(sources_router)
app.include_router(articles_router)