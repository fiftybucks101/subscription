import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.exceptions import AppException
from app.core.logging import configure_logging
from app.modules.health.router import router as health_router

# Configure application logging.
configure_logging(settings.log_level)

logger = logging.getLogger(__name__)


# Create FastAPI application.
app = FastAPI(
    title=settings.app_name,
    description="Backend API for Game Hub.",
    version="0.2.0",
    debug=settings.debug,
)


# Allow the frontend to communicate with the backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register the health module.
app.include_router(health_router)


@app.exception_handler(AppException)
async def application_exception_handler(
    request: Request,
    exc: AppException,
):
    """
    Handle known application exceptions.
    """

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.error_code,
                "message": exc.message,
            }
        },
    )


@app.exception_handler(Exception)
async def unexpected_exception_handler(
    request: Request,
    exc: Exception,
):
    """
    Handle unexpected application errors.

    Do not expose internal exception details
    to the API client.
    """

    logger.exception("Unexpected application error")

    return JSONResponse(
        status_code=500,
        content={
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occurred.",
            }
        },
    )


@app.get("/")
def root():
    return {
        "message": "Welcome to Game Hub API"
    }