"""Tests for the orders and agents services (against in-memory SQLite)."""

from __future__ import annotations

import pytest

from courier_service.database import Database
from courier_service.seed import seed_if_empty
from courier_service.services import agents as agents_service
from courier_service.services import orders as orders_service
from courier_service.validators import ValidationError


def _place(db: Database, customer_mobile: str = "9876543210"):
    return orders_service.place_order(
        db,
        customer_name="Alice",
        customer_mobile=customer_mobile,
        customer_address="1 Main St",
        receiver_name="Bob",
        receiver_mobile="9123456780",
        receiver_address="2 Side St",
    )


def test_place_and_lookup_order(db: Database) -> None:
    order = _place(db)
    assert order.id > 0

    found = orders_service.get_orders_for_mobile(db, "9876543210")
    assert len(found) == 1
    assert found[0].customer_name == "Alice"
    assert found[0].receiver_name == "Bob"


def test_lookup_unknown_mobile_returns_empty(db: Database) -> None:
    assert orders_service.get_orders_for_mobile(db, "9000000000") == []


def test_place_order_validates_input(db: Database) -> None:
    with pytest.raises(ValidationError):
        orders_service.place_order(
            db,
            customer_name="",  # invalid
            customer_mobile="9876543210",
            customer_address="addr",
            receiver_name="Bob",
            receiver_mobile="9123456780",
            receiver_address="addr",
        )


def test_find_agents_by_city_case_insensitive(db: Database) -> None:
    seed_if_empty(db)
    agents = agents_service.find_agents(db, "mumbai")
    assert len(agents) >= 1
    assert all(a.city == "Mumbai" for a in agents)


def test_find_agents_unknown_city_empty(db: Database) -> None:
    seed_if_empty(db)
    assert agents_service.find_agents(db, "Atlantis") == []
