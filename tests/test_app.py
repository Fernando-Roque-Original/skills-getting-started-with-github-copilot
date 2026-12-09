from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_get_activities_returns_expanded_catalog():
    resp = client.get("/activities")
    assert resp.status_code == 200
    data = resp.json()
    assert "Soccer" in data
    assert "Robotics Team" in data
    assert len(data) >= 7


def test_signup_and_duplicate_rejection():
    email = "ghw-test-student@mergington.edu"
    first = client.post(f"/activities/Soccer/signup?email={email}")
    assert first.status_code == 200
    second = client.post(f"/activities/Soccer/signup?email={email}")
    assert second.status_code == 400
    assert "already signed up" in second.json()["detail"].lower()