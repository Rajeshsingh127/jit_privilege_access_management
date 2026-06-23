from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# -------------------------
# CHANGE THESE IF NEEDED
# -------------------------

USER_USERNAME = "test2"
USER_PASSWORD = "hello@123"

ADMIN_USERNAME = "test1"
ADMIN_PASSWORD = "hello@123"

LOGIN_URL = "/auth/login"
RESOURCES_URL = "/resources"
AUDIT_LOGS_URL = "/audit/"
APPROVE_REQUEST_URL = "/access-requests/1/approve"
REJECT_REQUEST_URL = "/access-requests/1/reject"


# -------------------------
# HELPERS
# -------------------------

def login(username: str, password: str) -> str:
    response = client.post(LOGIN_URL, json={
        "username": username,
        "password": password
    })

    assert response.status_code == 200, response.text

    data = response.json()
    assert "token" in data

    return data["token"]


def auth_headers(token: str):
    return {
        "Authorization": f"Bearer {token}"
    }


# -------------------------
# TESTS
# -------------------------

def test_login_normal_user():
    token = login(USER_USERNAME, USER_PASSWORD)
    assert token is not None


def test_login_admin_user():
    token = login(ADMIN_USERNAME, ADMIN_PASSWORD)
    assert token is not None


def test_resources_without_token_should_fail():
    response = client.get(RESOURCES_URL)

    assert response.status_code == 401


def test_resources_with_user_token_should_work():
    token = login(USER_USERNAME, USER_PASSWORD)

    response = client.get(
        RESOURCES_URL,
        headers=auth_headers(token)
    )

    assert response.status_code == 200, response.text


def test_normal_user_cannot_approve_request():
    token = login(USER_USERNAME, USER_PASSWORD)

    response = client.put(
        APPROVE_REQUEST_URL,
        headers=auth_headers(token)
    )

    assert response.status_code == 403, response.text


def test_admin_can_approve_request_or_request_not_found():
    token = login(ADMIN_USERNAME, ADMIN_PASSWORD)

    response = client.put(
        APPROVE_REQUEST_URL,
        headers=auth_headers(token)
    )

    assert response.status_code in [200, 400, 404], response.text


def test_normal_user_cannot_reject_request():
    token = login(USER_USERNAME, USER_PASSWORD)

    response = client.put(
        REJECT_REQUEST_URL,
        headers=auth_headers(token)
    )

    assert response.status_code == 403, response.text


def test_admin_can_reject_request_or_request_not_found():
    token = login(ADMIN_USERNAME, ADMIN_PASSWORD)

    response = client.put(
        REJECT_REQUEST_URL,
        headers=auth_headers(token)
    )

    assert response.status_code in [200, 400, 404], response.text