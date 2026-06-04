"""Tests for billing rates and cost estimation."""

from __future__ import annotations

import pytest

from courier_service.database import Database
from courier_service.seed import DEFAULT_BILLING_RATES, seed_if_empty
from courier_service.services import billing as billing_service


def test_estimate_cost_picks_matching_tier() -> None:
    assert billing_service.estimate_cost(1, DEFAULT_BILLING_RATES) == 50.0
    assert billing_service.estimate_cost(5, DEFAULT_BILLING_RATES) == 150.0


def test_estimate_cost_rounds_up_to_next_tier() -> None:
    # 7kg falls between the 5kg and 10kg tiers -> charged at 10kg.
    assert billing_service.estimate_cost(7, DEFAULT_BILLING_RATES) == 275.0


def test_estimate_cost_over_max_returns_none() -> None:
    assert billing_service.estimate_cost(10_000, DEFAULT_BILLING_RATES) is None


def test_estimate_cost_rejects_non_positive() -> None:
    with pytest.raises(ValueError):
        billing_service.estimate_cost(0, DEFAULT_BILLING_RATES)


def test_get_rates_after_seed(db: Database) -> None:
    seed_if_empty(db)
    rates = billing_service.get_rates(db)
    assert len(rates) == len(DEFAULT_BILLING_RATES)
    assert rates[0].weight_kg == 1
    assert rates[0].cost == 50.0


def test_seed_is_idempotent(db: Database) -> None:
    first = seed_if_empty(db)
    second = seed_if_empty(db)
    assert first["billing_rates"] == len(DEFAULT_BILLING_RATES)
    assert second["billing_rates"] == 0  # nothing re-inserted
