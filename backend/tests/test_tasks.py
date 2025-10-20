import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_create_and_get_task():
    payload = {"title": "Test task", "description": "Desc", "status": "pending"}

    # unauthorized create
    r = client.post("/tasks/", json=payload)
    assert r.status_code == 401

    # authorized create
    r = client.post("/tasks/", json=payload, headers={"x-api-token": "secret-token"})
    assert r.status_code == 201
    data = r.json()
    task_id = data["id"]
    assert data["title"] == "Test task"
    assert data["status"] == "pending"

    # get by id
    r = client.get(f"/tasks/{task_id}")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == task_id


def test_filter_by_status():
    # create a couple of tasks with different status
    client.post(
        "/tasks/",
        json={"title": "A", "status": "pending"},
        headers={"x-api-token": "secret-token"},
    )
    client.post(
        "/tasks/",
        json={"title": "B", "status": "done"},
        headers={"x-api-token": "secret-token"},
    )

    r = client.get("/tasks/?status=done")
    assert r.status_code == 200
    data = r.json()
    assert all(item["status"] == "done" for item in data)


