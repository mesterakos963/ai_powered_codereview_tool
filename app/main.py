from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.review import router as review_router
from app.core import Settings, get_settings


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Backend API for AI-assisted Android and Kotlin code reviews.",
    )

    app.include_router(health_router)
    app.include_router(review_router)

    return app


app = create_app()
