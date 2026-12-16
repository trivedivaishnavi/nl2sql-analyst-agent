from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_schema_has_tables():
    r = client.get("/schema")
    assert r.status_code == 200
    assert "customer" in r.json()["schema"]

import os
import pytest

@pytest.mark.skipif(not os.environ.get("GROQ_API_KEY"), reason="needs GROQ_API_KEY")
def test_ask_returns_sql_and_rows():
    r = client.post("/ask", json={"question": "How many customers are there?"})
    assert r.status_code == 200
    body = r.json()
    assert body["error"] is None
    assert body["sql"].upper().startswith(("SELECT", "WITH"))
    assert body["rows"] is not None