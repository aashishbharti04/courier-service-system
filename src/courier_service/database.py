"""Database access layer.

A thin, safe wrapper over a DB-API 2.0 connection that:

* supports two backends — **SQLite** (zero-config, default) and **MySQL**
  (the original production backend) — selected via configuration;
* uses **parameterized queries everywhere** (``?`` placeholders), eliminating
  the SQL-injection holes in the original string-concatenated queries;
* manages connection lifecycle via a context manager so connections are always
  closed (the original code leaked them).

Repositories speak to this class only; they never import a DB driver directly.
"""

from __future__ import annotations

import contextlib
from collections.abc import Sequence
from typing import Any

from .config import Settings

Row = tuple[Any, ...]
Params = Sequence[Any]


class DatabaseError(RuntimeError):
    """Raised for any database connection or query failure."""


class Database:
    """A backend-agnostic database handle.

    Internally, queries are written with ``?`` placeholders. For MySQL (whose
    driver uses ``%s``) the placeholders are translated automatically.
    """

    def __init__(self, connection: Any, backend: str) -> None:
        self._conn = connection
        self._backend = backend

    # -- placeholder handling ------------------------------------------------
    def _prepare(self, sql: str) -> str:
        if self._backend == "mysql":
            return sql.replace("?", "%s")
        return sql

    # -- query helpers -------------------------------------------------------
    def execute(self, sql: str, params: Params = ()) -> int:
        """Run a statement and return the last inserted row id (or row id 0)."""
        cursor = self._conn.cursor()
        try:
            cursor.execute(self._prepare(sql), tuple(params))
            return cursor.lastrowid or 0
        except Exception as exc:  # pragma: no cover - driver-specific errors
            raise DatabaseError(str(exc)) from exc
        finally:
            cursor.close()

    def execute_many(self, sql: str, seq_of_params: Sequence[Params]) -> None:
        cursor = self._conn.cursor()
        try:
            cursor.executemany(self._prepare(sql), [tuple(p) for p in seq_of_params])
        except Exception as exc:  # pragma: no cover - driver-specific errors
            raise DatabaseError(str(exc)) from exc
        finally:
            cursor.close()

    def query_one(self, sql: str, params: Params = ()) -> Row | None:
        cursor = self._conn.cursor()
        try:
            cursor.execute(self._prepare(sql), tuple(params))
            return cursor.fetchone()
        except Exception as exc:  # pragma: no cover - driver-specific errors
            raise DatabaseError(str(exc)) from exc
        finally:
            cursor.close()

    def query_all(self, sql: str, params: Params = ()) -> list[Row]:
        cursor = self._conn.cursor()
        try:
            cursor.execute(self._prepare(sql), tuple(params))
            return list(cursor.fetchall())
        except Exception as exc:  # pragma: no cover - driver-specific errors
            raise DatabaseError(str(exc)) from exc
        finally:
            cursor.close()

    def commit(self) -> None:
        self._conn.commit()

    def close(self) -> None:
        with contextlib.suppress(Exception):  # pragma: no cover - best-effort cleanup
            self._conn.close()

    # -- context manager -----------------------------------------------------
    def __enter__(self) -> Database:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    @property
    def backend(self) -> str:
        return self._backend


def connect(settings: Settings) -> Database:
    """Open a connection for the configured backend."""
    if settings.backend == "sqlite":
        return _connect_sqlite(settings)
    return _connect_mysql(settings)


def _connect_sqlite(settings: Settings) -> Database:
    import sqlite3

    conn = sqlite3.connect(settings.sqlite_path)
    conn.execute("PRAGMA foreign_keys = ON")
    return Database(conn, "sqlite")


def _connect_mysql(settings: Settings) -> Database:
    try:
        import mysql.connector as mysql
    except ImportError as exc:  # pragma: no cover - depends on environment
        raise DatabaseError(
            "The MySQL backend requires 'mysql-connector-python'. "
            'Install it with:  pip install "courier-service-system[mysql]"'
        ) from exc

    cfg = settings.mysql
    try:
        # Ensure the database exists, then connect to it.
        bootstrap = mysql.connect(
            host=cfg.host, port=cfg.port, user=cfg.user, password=cfg.password
        )
        cur = bootstrap.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{cfg.database}`")
        cur.close()
        bootstrap.close()

        conn = mysql.connect(
            host=cfg.host,
            port=cfg.port,
            user=cfg.user,
            password=cfg.password,
            database=cfg.database,
        )
    except Exception as exc:
        raise DatabaseError(f"Could not connect to MySQL: {exc}") from exc

    return Database(conn, "mysql")


# ---------------------------------------------------------------------------
# Schema (backend-aware DDL). Mirrors src/courier_service/data/schema.sql.
# ---------------------------------------------------------------------------
def _schema_statements(backend: str) -> list[str]:
    if backend == "mysql":
        pk = "INT AUTO_INCREMENT PRIMARY KEY"
        cost = "DECIMAL(10,2)"
    else:
        pk = "INTEGER PRIMARY KEY AUTOINCREMENT"
        cost = "REAL"

    return [
        f"""
        CREATE TABLE IF NOT EXISTS users (
            id {pk},
            username VARCHAR(32) NOT NULL UNIQUE,
            password_hash VARCHAR(255) NOT NULL
        )
        """,
        f"""
        CREATE TABLE IF NOT EXISTS orders (
            id {pk},
            customer_name VARCHAR(120) NOT NULL,
            customer_mobile VARCHAR(20) NOT NULL,
            customer_address VARCHAR(255) NOT NULL,
            receiver_name VARCHAR(120) NOT NULL,
            receiver_mobile VARCHAR(20) NOT NULL,
            receiver_address VARCHAR(255) NOT NULL
        )
        """,
        f"""
        CREATE TABLE IF NOT EXISTS billing_rates (
            weight_kg INT NOT NULL UNIQUE,
            cost {cost} NOT NULL
        )
        """,
        f"""
        CREATE TABLE IF NOT EXISTS agents (
            id {pk},
            city VARCHAR(80) NOT NULL,
            name VARCHAR(120) NOT NULL,
            mobile VARCHAR(20) NOT NULL
        )
        """,
    ]


def initialize_schema(db: Database) -> None:
    """Create all tables if they do not already exist."""
    for statement in _schema_statements(db.backend):
        db.execute(statement)
    db.commit()
