from fastapi import FastAPI


def create_app() -> FastAPI:
    return FastAPI(
        title="AI Code Review Assistant",
        version="0.1.0",
        description="Backend API for AI-assisted Android and Kotlin code reviews.",
    )


app = create_app()
