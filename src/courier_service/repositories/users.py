"""User account persistence."""

from __future__ import annotations

from typing import NamedTuple

from ..database import Database


class Credentials(NamedTuple):
    """A user's stored credentials (id, username, password hash)."""

    id: int
    username: str
    password_hash: str


def username_exists(db: Database, username: str) -> bool:
    row = db.query_one("SELECT 1 FROM users WHERE username = ?", (username,))
    return row is not None


def create_user(db: Database, username: str, password_hash: str) -> int:
    """Insert a new user and return its id."""
    user_id = db.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash),
    )
    db.commit()
    return user_id


def get_credentials(db: Database, username: str) -> Credentials | None:
    row = db.query_one(
        "SELECT id, username, password_hash FROM users WHERE username = ?",
        (username,),
    )
    if row is None:
        return None
    return Credentials(int(row[0]), str(row[1]), str(row[2]))
