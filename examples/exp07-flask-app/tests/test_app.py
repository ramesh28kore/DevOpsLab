"""Unit tests for the registration app (run by Jenkins in Exercise 5)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import app, registrations  # noqa: E402

GOOD = {"name": "Rama", "email": "rama@example.com", "phone": "9876543210", "event": "Hackathon"}


def client():
    app.config["TESTING"] = True
    registrations.clear()
    return app.test_client()


def test_home_page_loads():
    res = client().get("/")
    assert res.status_code == 200
    assert b"TechFest 2026 Registration" in res.data


def test_health():
    assert client().get("/health").get_json() == {"status": "UP"}


def test_valid_registration():
    res = client().post("/register", json=GOOD)
    assert res.status_code == 201
    assert res.get_json()["count"] == 1


def test_invalid_registration():
    res = client().post("/register", json={**GOOD, "email": "rama@", "phone": "12345"})
    assert res.status_code == 400
    assert len(res.get_json()["errors"]) == 2
