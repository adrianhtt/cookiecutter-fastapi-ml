from fastapi.testclient import TestClient

from app.config import settings
from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_ready():
    assert client.get("/ready").json()["status"] == "ready"


def test_predict_requires_auth():
    assert client.post("/predict", json={"features": [1, 2, 3]}).status_code == 401


def test_predict_ok():
    r = client.post(
        "/predict",
        json={"features": [1.0, 2.0, 3.0]},
        headers={"Authorization": f"Bearer {settings.api_token}"},
    )
    assert r.status_code == 200
    assert r.json()["prediction"] == 2.0
