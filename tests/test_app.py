import pytest

from src.app import tasks


@pytest.fixture(autouse=True)
def clear_tasks():
    """Clear tasks list before each test to ensure test isolation."""
    tasks.clear()


def test_home(client):
    """Test the home route '/'."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["app"] == "Todo API"
    assert data["status"] == "ok"
    assert "version" in data


def test_health(client):
    """Test the health route '/health'."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"


def test_version(client):
    """Test the version route '/version'."""
    response = client.get("/version")
    assert response.status_code == 200
    data = response.get_json()
    assert "version" in data


def test_get_tasks_empty(client):
    """Test GET /tasks when no tasks exist."""
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.get_json()
    assert data == []


def test_create_task_success(client):
    """Test POST /tasks with valid title."""
    payload = {"title": "Acheter du pain"}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 201
    data = response.get_json()
    assert data["id"] == 1
    assert data["title"] == "Acheter du pain"
    assert data["done"] is False

    # Verify task was added
    response_get = client.get("/tasks")
    assert len(response_get.get_json()) == 1


def test_create_task_missing_title(client):
    """Test POST /tasks when title is missing."""
    payload = {}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 400
    data = response.get_json()
    assert data["error"] == "title is required"


def test_create_task_no_json(client):
    """Test POST /tasks when no JSON is provided."""
    response = client.post("/tasks")
    assert response.status_code == 400
    data = response.get_json()
    assert data["error"] == "title is required"
