"""API tests for the chatbot service.

These do NOT make real OpenAI calls (that needs a paid key). They verify the
app loads, validation works, metadata is correct, and that a missing key is
reported cleanly. A live smoke test is provided separately and skips without a
key.
"""

import os

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_model_info():
    r = client.get("/model/info")
    assert r.status_code == 200
    body = r.json()
    assert body["provider"] == "OpenAI"
    assert body["api_key_env"] == "OPENAI_API_KEY"


def test_validation_empty_message():
    r = client.post("/predict", json={"message": ""})
    assert r.status_code == 422


def test_missing_key_returns_503(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    # reset the cached bot so it re-reads the (absent) key
    import chatbot.model as m

    m._BOT = None
    r = client.post("/predict", json={"message": "hi"})
    assert r.status_code == 503
    assert "OPENAI_API_KEY" in r.json()["detail"]


@pytest.mark.skipif(not os.getenv("OPENAI_API_KEY"), reason="needs a real OPENAI_API_KEY")
def test_live_chat():
    import chatbot.model as m

    m._BOT = None
    r = client.post("/predict", json={"message": "Say the single word: pong"})
    assert r.status_code == 200
    assert isinstance(r.json()["reply"], str)
