from fastapi.testclient import TestClient

from fable6.api import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["name"] == "FABLE 6"


def test_model_endpoint_does_not_claim_fake_inference() -> None:
    response = client.get("/v1/model")
    assert response.status_code == 200
    payload = response.json()
    assert payload["model_configured"] is False
    assert payload["inference_ready"] is False
