import pytest
from app import app, add


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_add():
    assert add(2, 3) == 5


def test_home(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "message" in res.get_json()


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_add_route(client):
    assert client.get("/add?a=4&b=6").get_json() == {"result": 10}


def test_add_route_bad_input(client):
    assert client.get("/add?a=x&b=1").status_code == 400
