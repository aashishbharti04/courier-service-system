"""Billing-rate persistence."""

from __future__ import annotations

from collections.abc import Iterable

from ..database import Database
from ..models import BillingRate


def count(db: Database) -> int:
    row = db.query_one("SELECT COUNT(*) FROM billing_rates")
    return int(row[0]) if row else 0


def list_rates(db: Database) -> list[BillingRate]:
    rows = db.query_all("SELECT weight_kg, cost FROM billing_rates ORDER BY weight_kg")
    return [BillingRate(weight_kg=int(r[0]), cost=float(r[1])) for r in rows]


def bulk_insert(db: Database, rates: Iterable[BillingRate]) -> None:
    params = [(r.weight_kg, r.cost) for r in rates]
    if not params:
        return
    db.execute_many(
        "INSERT INTO billing_rates (weight_kg, cost) VALUES (?, ?)",
        params,
    )
    db.commit()
