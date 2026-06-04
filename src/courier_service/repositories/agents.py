"""Courier-agent ("courier boy") persistence."""

from __future__ import annotations

from collections.abc import Iterable

from ..database import Database
from ..models import CourierAgent


def count(db: Database) -> int:
    row = db.query_one("SELECT COUNT(*) FROM agents")
    return int(row[0]) if row else 0


def find_by_city(db: Database, city: str) -> list[CourierAgent]:
    rows = db.query_all(
        "SELECT id, city, name, mobile FROM agents WHERE city = ? ORDER BY name",
        (city,),
    )
    return [
        CourierAgent(id=int(r[0]), city=str(r[1]), name=str(r[2]), mobile=str(r[3])) for r in rows
    ]


def list_cities(db: Database) -> list[str]:
    rows = db.query_all("SELECT DISTINCT city FROM agents ORDER BY city")
    return [str(r[0]) for r in rows]


def bulk_insert(db: Database, agents: Iterable[CourierAgent]) -> None:
    params = [(a.city, a.name, a.mobile) for a in agents]
    if not params:
        return
    db.execute_many(
        "INSERT INTO agents (city, name, mobile) VALUES (?, ?, ?)",
        params,
    )
    db.commit()
