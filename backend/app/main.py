"""Application entry point for the backend API."""

from fastapi import FastAPI

from app.api.routes import router


def create_app() -> FastAPI:
    """Create and configure the API application."""
    application = FastAPI(
        title="Machine Element Design Engine",
        version="0.1.0",
        description="Backend API foundation for machine element design workflows.",
    )
    application.include_router(router)
    return application


app = create_app()
