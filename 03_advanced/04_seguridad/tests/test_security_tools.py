import sys
from datetime import timedelta
from pathlib import Path

import pytest

MODULE_PATH = Path(__file__).resolve().parents[1]
sys.path.append(str(MODULE_PATH))

from security_tools import (  # noqa: E402
    create_access_token,
    decode_access_token,
    has_permission,
    hash_password,
    verify_password,
)


def test_hash_password() -> None:
    hashed_password = hash_password("secret123")

    assert hashed_password != "secret123"
    assert hashed_password.startswith("$2")


def test_hash_password_with_short_password() -> None:
    with pytest.raises(
        ValueError, match="La contraseña debe tener al menos 8 caracteres"
    ):
        hash_password("123")


def test_verify_password_success() -> None:
    hashed_password = hash_password("secret123")

    result = verify_password("secret123", hashed_password)

    assert result is True


def test_verify_password_failure() -> None:
    hashed_password = hash_password("secret123")

    result = verify_password("wrong-password", hashed_password)

    assert result is False


def test_create_and_decode_access_token() -> None:
    token = create_access_token("user@example.com")

    payload = decode_access_token(token)

    assert payload["sub"] == "user@example.com"


def test_decode_invalid_token() -> None:
    with pytest.raises(ValueError, match="Token inválido o expirado"):
        decode_access_token("invalid-token")


def test_decode_expired_token() -> None:
    token = create_access_token(
        "user@example.com",
        expires_delta=timedelta(seconds=-1),
    )

    with pytest.raises(ValueError, match="Token inválido o expirado"):
        decode_access_token(token)


def test_has_permission_success() -> None:
    permissions = ["orders:create", "orders:read"]

    result = has_permission(permissions, "orders:create")

    assert result is True


def test_has_permission_failure() -> None:
    permissions = ["orders:read"]

    result = has_permission(permissions, "orders:delete")

    assert result is False
