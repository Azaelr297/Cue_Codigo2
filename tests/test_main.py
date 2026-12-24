import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client():
    with TestClient(create_app()) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_starts_empty(client):
    response = client.get("/tareas")
    assert response.status_code == 200
    assert response.json() == []


def test_create_task_and_list(client):
    created = client.post("/tareas", json={"titulo": "Revisar lote"})
    assert created.status_code == 201
    task = created.json()
    assert task["id"] == 1
    assert task["titulo"] == "Revisar lote"

    listed = client.get("/tareas")
    assert listed.status_code == 200
    assert listed.json() == [task]
