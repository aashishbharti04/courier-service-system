"""Billing service: rate listing and cost estimation."""

from __future__ import annotations

from collections.abc import Sequence

from ..database import Database
from ..models import BillingRate
from ..repositories import billing as billing_repo


def get_rates(db: Database) -> list[BillingRate]:
    """Return all billing tiers ordered by weight."""
    return billing_repo.list_rates(db)


def estimate_cost(weight_kg: float, rates: Sequence[BillingRate]) -> float | None:
    """Estimate shipping cost for ``weight_kg`` using the tier table.

    Returns the cost of the smallest tier whose weight is >= the requested
    weight, or ``None`` if the weight exceeds every tier. This is a pure,
    additive helper (the original project only listed rates); it is fully
    covered by unit tests.
    """
    if weight_kg <= 0:
        raise ValueError("weight must be greater than zero")

    for rate in sorted(rates, key=lambda r: r.weight_kg):
        if weight_kg <= rate.weight_kg:
            return rate.cost
    return None
