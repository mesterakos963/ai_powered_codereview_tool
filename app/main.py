from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.review import router as review_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="AI Code Review Assistant",
        version="0.1.0",
        description="Backend API for AI-assisted Android and Kotlin code reviews.",
    )

    app.include_router(health_router)
    app.include_router(review_router)

    return app


app = create_app()
