def test_application_health(client):
    """
    Verify that the application health endpoint works.
    """

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "Game Hub API"


def test_database_health(client):
    """
    Verify that the application can communicate
    with the test PostgreSQL database.
    """

    response = client.get("/health/database")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "Game Hub API"