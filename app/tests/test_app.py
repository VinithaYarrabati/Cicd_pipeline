import pytest
from app.src.main import app

@pytest.fixture()
def client():
    app.testing = True
    with app.test_client() as c:
        yield c

def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"

def test_home(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "message" in res.get_json()
