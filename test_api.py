
import pytest
from fastapi.testclient import TestClient

from app.main import app, DATA_FILE

client = TestClient(app)


@pytest.fixture(autouse=True)
def restore_data():
    original = DATA_FILE.read_text(encoding="utf-8")

    yield

    DATA_FILE.write_text(original, encoding="utf-8")


def test_list_applications():
    response = client.get("/applications")

    assert response.status_code == 200
    assert response.json()["count"] == 24


def test_create_application():
    payload = {
        "application_id": "APPLICATION-TEST-999",
        "role": "agent",
        "status": "pending",
        "submitted_date": "Test Date",
        "reviewer_role": "viewer"
    }

    response = client.post(
        "/applications",
        json=payload
    )

    assert response.status_code == 201


def test_missing_input():
    response = client.post(
        "/applications",
        json={"application_id": "TEST"}
    )

    assert response.status_code == 422


def test_invalid_status():
    payload = {
        "application_id": "APPLICATION-TEST-998",
        "role": "agent",
        "status": "invalid",
        "submitted_date": "Test Date",
        "reviewer_role": "viewer"
    }

    response = client.post(
        "/applications",
        json=payload
    )

    assert response.status_code == 422


def test_update_status():
    response = client.patch(
        "/applications/APPLICATION-0001/status",
        json={"status": "closed"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "closed"
