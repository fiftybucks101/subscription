from fastapi import APIRouter

from app.dependencies import DatabaseSession
from app.modules.health import service
from app.modules.health.schemas import HealthResponse

router = APIRouter(
    tags=["Health"],
)


@router.get(
    "/health",
    response_model=HealthResponse,
)
def application_health():
    """
    Check whether the API application is running.
    """

    return service.get_application_health()


@router.get(
    "/health/database",
    response_model=HealthResponse,
)
def database_health(db: DatabaseSession):
    """
    Check whether PostgreSQL is reachable.
    """

    return service.get_database_health(db)