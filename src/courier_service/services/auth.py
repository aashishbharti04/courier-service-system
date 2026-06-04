"""Authentication service: registration and login.

Fixes two critical flaws from the original code:

* passwords are hashed (PBKDF2), never stored or compared in plain text;
* the username uniqueness check prevents duplicate / corrupt accounts.
"""

from __future__ import annotations

from .. import security
from ..database import Database
from ..models import User
from ..repositories import users
from ..validators import validate_password, validate_username


class AuthError(Exception):
    """Raised when registration or login fails."""


def register(db: Database, username: str, password: str, confirm_password: str) -> User:
    """Create a new account and return the resulting user."""
    username = validate_username(username)
    password = validate_password(password)

    if password != confirm_password:
        raise AuthError("Passwords do not match.")

    if users.username_exists(db, username):
        raise AuthError(f"The username {username!r} is already taken.")

    password_hash = security.hash_password(password)
    user_id = users.create_user(db, username, password_hash)
    return User(id=user_id, username=username)


def login(db: Database, username: str, password: str) -> User:
    """Authenticate a user, returning them on success."""
    username = username.strip()
    creds = users.get_credentials(db, username)

    # Always run a verify to keep timing roughly constant whether or not the
    # account exists, then fail with one generic message (avoids user enumeration).
    if creds is None:
        security.verify_password(password, "pbkdf2_sha256$1$00$00")
        raise AuthError("Invalid username or password.")

    if not security.verify_password(password, creds.password_hash):
        raise AuthError("Invalid username or password.")

    return User(id=creds.id, username=creds.username)
