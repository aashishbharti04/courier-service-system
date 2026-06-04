"""Password hashing utilities.

The original project stored and compared passwords in plain text. This module
replaces that with salted PBKDF2-HMAC-SHA256 hashing from the standard library
(no third-party dependency, no native build step required).

Stored format (single string, safe to keep in a TEXT/VARCHAR column)::

    pbkdf2_sha256$<iterations>$<salt_hex>$<hash_hex>
"""

from __future__ import annotations

import hashlib
import hmac
import secrets

_ALGORITHM = "pbkdf2_sha256"
_ITERATIONS = 240_000
_SALT_BYTES = 16


def hash_password(password: str, *, iterations: int = _ITERATIONS) -> str:
    """Return a self-describing hash for ``password``.

    A fresh random salt is generated for every call, so identical passwords
    produce different hashes.
    """
    if not password:
        raise ValueError("password must not be empty")

    salt = secrets.token_bytes(_SALT_BYTES)
    derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return f"{_ALGORITHM}${iterations}${salt.hex()}${derived.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Return ``True`` if ``password`` matches the ``stored`` hash.

    Uses a constant-time comparison to avoid timing side channels. Returns
    ``False`` (instead of raising) on malformed input so callers can treat any
    failure as an authentication failure.
    """
    try:
        algorithm, iterations_raw, salt_hex, hash_hex = stored.split("$")
        if algorithm != _ALGORITHM:
            return False
        iterations = int(iterations_raw)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(hash_hex)
    except (ValueError, AttributeError):
        return False

    derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return hmac.compare_digest(derived, expected)
