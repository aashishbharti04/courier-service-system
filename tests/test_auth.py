"""Tests for the authentication service (against in-memory SQLite)."""

from __future__ import annotations

import pytest

from courier_service.database import Database
from courier_service.services import auth as auth_service
from courier_service.validators import ValidationError


def test_register_then_login(db: Database) -> None:
    user = auth_service.register(db, "alice", "password1", "password1")
    assert user.username == "alice"
    assert user.id > 0

    logged_in = auth_service.login(db, "alice", "password1")
    assert logged_in.username == "alice"


def test_register_rejects_mismatched_passwords(db: Database) -> None:
    with pytest.raises(auth_service.AuthError):
        auth_service.register(db, "bob", "password1", "password2")


def test_register_rejects_duplicate_username(db: Database) -> None:
    auth_service.register(db, "carol", "password1", "password1")
    with pytest.raises(auth_service.AuthError):
        auth_service.register(db, "carol", "password9", "password9")


def test_register_rejects_short_password(db: Database) -> None:
    with pytest.raises(ValidationError):
        auth_service.register(db, "dave", "123", "123")


def test_login_wrong_password_fails(db: Database) -> None:
    auth_service.register(db, "erin", "password1", "password1")
    with pytest.raises(auth_service.AuthError):
        auth_service.login(db, "erin", "wrongpass")


def test_login_unknown_user_fails(db: Database) -> None:
    with pytest.raises(auth_service.AuthError):
        auth_service.login(db, "nobody", "password1")
