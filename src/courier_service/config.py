"""Application configuration loaded from the environment.

All settings come from environment variables (optionally populated from a
``.env`` file). This removes the hardcoded credentials that lived in the
original scripts and keeps secrets out of source control.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Literal

Backend = Literal["sqlite", "mysql"]


def _load_dotenv() -> None:
    """Best-effort load of a local ``.env`` file.

    Uses ``python-dotenv`` when available but never hard-fails if it is not
    installed — real environment variables still work.
    """
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv()


@dataclass(frozen=True)
class MySQLConfig:
    """Connection settings for the MySQL backend."""

    host: str
    port: int
    user: str
    password: str
    database: str


@dataclass(frozen=True)
class Settings:
    """Resolved application settings."""

    backend: Backend
    sqlite_path: str
    mysql: MySQLConfig
    theme: str
    currency: str


def _get_backend(raw: str) -> Backend:
    value = raw.strip().lower()
    if value not in ("sqlite", "mysql"):
        raise ValueError(
            f"DB_BACKEND must be 'sqlite' or 'mysql', got {raw!r}. "
            "See .env.example for valid values."
        )
    return value  # type: ignore[return-value]


def load_settings() -> Settings:
    """Read configuration from the environment and return immutable settings."""
    _load_dotenv()

    backend = _get_backend(os.getenv("DB_BACKEND", "sqlite"))
    theme = os.getenv("COURIER_THEME", "dark").strip().lower()
    if theme not in ("dark", "light"):
        theme = "dark"

    mysql = MySQLConfig(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        database=os.getenv("MYSQL_DATABASE", "courier_service_system"),
    )

    return Settings(
        backend=backend,
        sqlite_path=os.getenv("SQLITE_PATH", "courier_service.db"),
        mysql=mysql,
        theme=theme,
        currency=os.getenv("COURIER_CURRENCY", "₹"),
    )
