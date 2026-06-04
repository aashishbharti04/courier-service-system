"""Courier-agent service: city lookups."""

from __future__ import annotations

from ..database import Database
from ..models import CourierAgent
from ..repositories import agents as agents_repo
from ..validators import validate_city


def find_agents(db: Database, city: str) -> list[CourierAgent]:
    """Return all courier agents serving ``city`` (case-insensitive match)."""
    city = validate_city(city)
    # Match the user's input against stored cities case-insensitively.
    for known in agents_repo.list_cities(db):
        if known.lower() == city.lower():
            return agents_repo.find_by_city(db, known)
    return []


def available_cities(db: Database) -> list[str]:
    return agents_repo.list_cities(db)
