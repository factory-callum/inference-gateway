import pytest
from fastapi.testclient import TestClient

from app.main import app

ENDPOINT = "/v1/models/sentiment/predict"


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def test_healthz(client):
    assert client.get("/healthz").json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("text", "label"),
    [
        ("I love this, great product!", "positive"),
        ("Terrible support and the app is broken", "negative"),
    ],
)
def test_predict_label(client, text, label):
    r = client.post(ENDPOINT, json={"text": text})
    assert r.status_code == 200
    body = r.json()
    assert body["label"] == label
    assert 0.5 <= body["score"] <= 1.0
    assert body["model_version"] == "sentiment-v2.3.1"


def test_predict_rejects_empty_text(client):
    assert client.post(ENDPOINT, json={"text": ""}).status_code == 422
