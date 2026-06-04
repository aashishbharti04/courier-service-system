"""Tests for input validation."""

from __future__ import annotations

import pytest

from courier_service.validators import (
    ValidationError,
    validate_mobile,
    validate_non_empty,
    validate_password,
    validate_username,
)


@pytest.mark.parametrize("value", ["9876543210", "+919876543210", " 98765 43210 "])
def test_valid_mobiles(value: str) -> None:
    assert validate_mobile(value).replace("+", "").isdigit()


@pytest.mark.parametrize("value", ["", "abc", "12", "12345678901234567890"])
def test_invalid_mobiles(value: str) -> None:
    with pytest.raises(ValidationError):
        validate_mobile(value)


def test_mobile_preserves_leading_zero() -> None:
    # The original int(input()) approach dropped leading zeros; we keep them.
    assert validate_mobile("0123456789") == "0123456789"


@pytest.mark.parametrize("value", ["user", "user_1", "a.b-c", "User.Name_99"])
def test_valid_usernames(value: str) -> None:
    assert validate_username(value) == value


@pytest.mark.parametrize("value", ["ab", "has space", "no!", "x" * 33])
def test_invalid_usernames(value: str) -> None:
    with pytest.raises(ValidationError):
        validate_username(value)


def test_password_min_length() -> None:
    with pytest.raises(ValidationError):
        validate_password("12345")
    assert validate_password("123456") == "123456"


def test_non_empty_trims() -> None:
    assert validate_non_empty("  hi  ", "Field") == "hi"
    with pytest.raises(ValidationError):
        validate_non_empty("   ", "Field")
