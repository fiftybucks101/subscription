import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from app.core.config import settings
from app.db.base import Base
from app.db.session import get_db
from app.main import app


@pytest.fixture(scope="session")
def test_engine():
    """
    Create a database engine for automated tests.

    Safety rules:
    1. TEST_DATABASE_URL must exist.
    2. It must not point to the development database.
    3. Its database name must end with '_test'.
    """

    if not settings.test_database_url:
        raise RuntimeError(
            "TEST_DATABASE_URL is not configured."
        )

    test_url = make_url(settings.test_database_url)
    development_url = make_url(settings.database_url)

    # Prevent tests from using the development database.
    if test_url.database == development_url.database:
        raise RuntimeError(
            "Test database cannot be the development database."
        )

    # Require a clearly identifiable test database name.
    if not test_url.database or not test_url.database.endswith("_test"):
        raise RuntimeError(
            "Test database name must end with '_test'."
        )

    engine = create_engine(
        settings.test_database_url,
        pool_pre_ping=True,
    )

    # Create tables required by the registered models.
    Base.metadata.create_all(bind=engine)

    yield engine

    # Remove test tables after the test session.
    Base.metadata.drop_all(bind=engine)

    engine.dispose()


@pytest.fixture
def client(test_engine):
    """
    Create a FastAPI test client.

    Replace the normal database dependency with
    a session connected to the test database.
    """

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
    )

    def override_get_db():
        db = TestingSessionLocal()

        try:
            yield db
        finally:
            db.close()

    # Replace the normal database dependency.
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    # Remove overrides after testing.
    app.dependency_overrides.clear()