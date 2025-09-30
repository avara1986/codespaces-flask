from flask.testing import FlaskClient
from app import app
import pytest


@pytest.fixture()
def client() -> FlaskClient:
    return app.test_client()


def test_index(client):
    response = client.get("/")
    assert response.status_code == 403


def test_signup_valid_user(client):
    response = client.post(
        "/signup",
        data='{"username": "alberto", "password": "atoughone"}',
        headers={"Content-Type": "application/json"},
    )
    assert response.status_code == 201, response.data


def test_signup_invalid_credentials(client):
    response = client.post("/signup", data={})
    assert response.status_code == 400, response

def test_login(client: FlaskClient):
    client.post(
        "/signup",
        data='{"username": "alberto", "password": "atoughone"}',
        headers={"Content-Type": "application/json"},
    )
    login_response = client.post(
        "/login",
        data='{"username": "alberto", "password": "atoughone"}',
        headers={"Content-Type": "application/json"},
    )

    assert "Set-Cookies" in login_response.headers, f"wrong headers in {login_response.data}"

