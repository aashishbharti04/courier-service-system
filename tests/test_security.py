"""Tests for password hashing."""

from __future__ import annotations

import pytest

from courier_service.security import hash_password, verify_password


def test_hash_is_not_plaintext() -> None:
    hashed = hash_password("super-secret")
    assert "super-secret" not in hashed
    assert hashed.startswith("pbkdf2_sha256$")


def test_verify_accepts_correct_password() -> None:
    hashed = hash_password("correct horse battery staple")
    assert verify_password("correct horse battery staple", hashed) is True


def test_verify_rejects_wrong_password() -> None:
    hashed = hash_password("hunter2")
    assert verify_password("hunter3", hashed) is False


def test_same_password_yields_different_hashes() -> None:
    assert hash_password("repeat") != hash_password("repeat")


def test_verify_handles_malformed_hash() -> None:
    assert verify_password("anything", "not-a-valid-hash") is False


def test_empty_password_rejected() -> None:
    with pytest.raises(ValueError):
        hash_password("")
