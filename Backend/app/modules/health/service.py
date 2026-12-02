import logging

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import AppException
from app.modules.health import repository
from app.modules.health.schemas import HealthResponse

logger = logging.getLogger(__name__)


def get_application_health() -> HealthResponse:
    """
    Return the basic application health status.
    """

    return HealthResponse(
        status="healthy",
        application=settings.app_name,
    )


def get_database_health(db: Session) -> HealthResponse:
    """
    Check whether the application can communicate
    with PostgreSQL.
    """

    try:
        repository.check_database_connection(db)

        return HealthResponse(
            status="healthy",
            application=settings.app_name,
        )

    except SQLAlchemyError as exc:
        logger.exception("Database health check failed")

        raise AppException(
            message="Database connection is unavailable.",
            status_code=503,
            error_code="DATABASE_UNAVAILABLE",
        ) from exc