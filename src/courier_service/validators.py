"""Input validation helpers.

The original code called ``int(input(...))`` directly, which crashes on any
non-numeric input, and accepted empty / malformed values everywhere. These
validators centralize the rules and raise a single, catchable error type.
"""

from __future__ import annotations

import re

# A pragmatic mobile-number rule: 7–15 digits, optional leading "+".
_MOBILE_RE = re.compile(r"^\+?\d{7,15}$")

# Usernames: letters, digits, underscore, dot, hyphen; 3-32 chars.
_USERNAME_RE = re.compile(r"^[A-Za-z0-9_.-]{3,32}$")

MIN_PASSWORD_LENGTH = 6


class ValidationError(ValueError):
    """Raised when user-supplied input fails a validation rule."""


def validate_non_empty(value: str, field: str) -> str:
    """Trim ``value`` and ensure it is not blank."""
    cleaned = value.strip()
    if not cleaned:
        raise ValidationError(f"{field} must not be empty.")
    return cleaned


def validate_username(value: str) -> str:
    cleaned = value.strip()
    if not _USERNAME_RE.match(cleaned):
        raise ValidationError(
            "Username must be 3-32 characters using letters, digits, '.', '_' or '-'."
        )
    return cleaned


def validate_password(value: str) -> str:
    if len(value) < MIN_PASSWORD_LENGTH:
        raise ValidationError(f"Password must be at least {MIN_PASSWORD_LENGTH} characters long.")
    return value


def validate_mobile(value: str) -> str:
    """Normalize and validate a mobile number, returning it as a string.

    Stored as text (not ``int``) so that leading zeros and a leading '+' are
    preserved — fixing a real bug in the original ``int(input())`` approach.
    """
    cleaned = value.strip().replace(" ", "")
    if not _MOBILE_RE.match(cleaned):
        raise ValidationError("Mobile number must be 7-15 digits (an optional leading '+').")
    return cleaned


def validate_city(value: str) -> str:
    return validate_non_empty(value, "City")
