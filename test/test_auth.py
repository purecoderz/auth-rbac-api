import pytest


def test_register_success(client):
    response = client.post(
        "/auth/register",
        json={"email": "Sammy@Gmail.com", "password": "Password123!"},
    )
    assert response.status_code == 201

    data = response.json()
    assert data["email"] == "sammy@gmail.com"
    assert "id" in data
    assert "hashed_password" not in data
    assert "password" not in data


def test_register_duplicate_email(client):
    response = client.post(
        "/auth/register",
        json={"email": "Sammy@Gmail.com", "password": "Password123!"},
    )
    assert response.status_code == 201

    response = client.post(
        "/auth/register",
        json={"email": "SAMMY@GMAIL.COM", "password": "Password123!"},
    )
    assert response.status_code == 409


@pytest.mark.parametrize(
    "weak_password",
    [
        "Pass1!",        # too short (< 8 chars)
        "password123!",  # missing uppercase
        "PASSWORD123!",  # missing lowercase
        "Password!",     # missing number
        "Password123",   # missing special character
        "Pass word1!",   # contains internal whitespace
    ],
)
def test_register_weak_password_rejected(client, weak_password):
    response = client.post(
        "/auth/register",
        json={"email": "sammy@gmail.com", "password": weak_password},
    )
    assert response.status_code == 422
