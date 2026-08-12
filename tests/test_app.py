import pytest

from src.app import create_app


@pytest.fixture
def client():
    app = create_app({"TESTING": True})
    with app.test_client() as client:
        yield client


def test_index(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.get_json().get("message") == "Hello from Flask app"


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json().get("status") == "ok"


def test_add_success(client):
    r = client.get("/add?a=2&b=3")
    assert r.status_code == 200
    assert r.get_json().get("result") == 5.0


def test_add_invalid(client):
    r = client.get("/add?a=foo&b=3")
    assert r.status_code == 400
    assert "error" in r.get_json()


def test_multiply_success(client):
    r = client.get("/multiply?a=2&b=3")
    assert r.status_code == 200
    assert r.get_json().get("result") == 6.0


def test_multiply_invalid(client):
    r = client.get("/multiply?a=foo&b=3")
    assert r.status_code == 400
    assert "error" in r.get_json()
