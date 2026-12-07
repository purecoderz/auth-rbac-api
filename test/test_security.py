from datetime import timedelta
import jwt

from app.security import (
    ALGORITHM,
    create_access_token,
    decode_access_token,
    hashpassword,
    verify_password,
)


def test_hash_is_not_plaintext():
    assert hashpassword("lagos2026") != "lagos2026"


def test_same_password_produces_different_hashes():
    first = hashpassword("lagos2026")
    second = hashpassword("lagos2026")

    assert first != second


def test_verify_password():
    first = hashpassword("lagos2026")
    assert verify_password("lagos2026", first) is True
    assert verify_password("wrongpassword", first) is False


def test_create_and_decode_access_token():
    data = {"sub": "42", "role": "admin"}
    token = create_access_token(data)

    assert isinstance(token, str)
    assert "exp" not in data  # input dict is not mutated

    payload = decode_access_token(token)
    assert payload is not None
    assert payload["sub"] == "42"
    assert payload["role"] == "admin"
    assert "exp" in payload


def test_expired_access_token_returns_none():
    token = create_access_token(
        {"sub": "42"}, expires_delta=timedelta(seconds=-1)
    )
    assert decode_access_token(token) is None


def test_tampered_or_malformed_token_returns_none():
    valid_token = create_access_token({"sub": "42"})
    last_char = "a" if valid_token[-2] != "a" else "b"
    tampered_token = valid_token[:-2] + last_char + valid_token[-1]
    wrong_key_token = jwt.encode(
        {"sub": "42"}, key="wrong-secret-key-at-least-32-bytes-long", algorithm=ALGORITHM
    )

    assert decode_access_token("not-a-jwt") is None
    assert decode_access_token(tampered_token) is None
    assert decode_access_token(wrong_key_token) is None
