# Basic Tests for PixLead AI

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_login():
    response = client.post("/login", json={
        "username": "admin",
        "password": "admin123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_leads():
    response = client.get("/leads")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_stats():
    response = client.get("/stats")
    assert response.status_code == 200
    assert "total_leads" in response.json()
