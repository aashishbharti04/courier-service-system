"""Shared pytest fixtures — an in-memory SQLite database per test."""

from __future__ import annotations

import sqlite3

import pytest

from courier_service.database import Database, initialize_schema


@pytest.fixture()
def db() -> Database:
    """A fresh, schema-initialized in-memory SQLite database."""
    conn = sqlite3.connect(":memory:")
    database = Database(conn, "sqlite")
    initialize_schema(database)
    return database
