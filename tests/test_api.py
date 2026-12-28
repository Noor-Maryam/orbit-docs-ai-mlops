
import os
os.environ["ORBIT_VERSION"] = "1.1.0"

from fastapi.testclient import TestClient
from app.main import app
from evaluation.release_gate import check_release

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_version():
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json()["version"] == "1.1.0"

def test_valid_question():
    response = client.post(
        "/ask",
        json={"question": "How do I reset my password?"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["request_id"]

def test_invalid_question():
    response = client.post("/ask", json={"question": "ab"})
    assert response.status_code == 422

def test_missing_question():
    response = client.post("/ask", json={})
    assert response.status_code == 422

def test_release_gate_approved():
    result = check_release({
        "accuracy": 1.0,
        "coverage": 1.0
    })
    assert result["release_approved"] is True

def test_release_gate_blocked():
    result = check_release({
        "accuracy": 0.45,
        "coverage": 0.45
    })
    assert result["release_approved"] is False
