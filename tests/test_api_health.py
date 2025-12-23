import os
import requests

BASE = os.getenv("APP_BASE_URL", "http://localhost:8000")

def test_healthz():
    r = requests.get(f"{BASE}/healthz", timeout=5)
    assert r.status_code == 200
    assert r.json()["ok"] is True
