from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_completed_event_maps_to_ready_for_follow_up():
    payload = {
        "event_id": "evt_001",
        "event_type": "conversation.completed",
        "customer_name": "Jane Doe",
        "phone": "+12025550101",
        "conversation_id": "conv_123",
        "outcome": "completed",
        "summary": "Customer completed onboarding successfully.",
        "confidence": 0.94
    }

    response = client.post("/webhooks/agent", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "ready_for_follow_up"


def test_low_confidence_event_requires_review():
    payload = {
        "event_id": "evt_002",
        "event_type": "conversation.review_required",
        "customer_name": "John Doe",
        "phone": "+12025550102",
        "conversation_id": "conv_456",
        "outcome": "review_required",
        "summary": "One answer was ambiguous.",
        "confidence": 0.62
    }

    response = client.post("/webhooks/agent", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "needs_human_review"
