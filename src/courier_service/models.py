"""Typed domain models.

Replaces the original anonymous tuples (``a, b, c, d, e, f``) with explicit,
self-documenting dataclasses.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    """An account that can log in to the system."""

    id: int
    username: str


@dataclass(frozen=True)
class CourierOrder:
    """A single courier shipment: who sends it and who receives it."""

    id: int
    customer_name: str
    customer_mobile: str
    customer_address: str
    receiver_name: str
    receiver_mobile: str
    receiver_address: str


@dataclass(frozen=True)
class BillingRate:
    """A weight tier and its shipping cost."""

    weight_kg: int
    cost: float


@dataclass(frozen=True)
class CourierAgent:
    """A delivery agent ("courier boy") available in a given city."""

    id: int
    city: str
    name: str
    mobile: str
