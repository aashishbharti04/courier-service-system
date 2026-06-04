"""Default reference data + idempotent seeding.

Replaces the original ``BILLING PROCEDURE.py`` (billing rates) and the broken
``COURIER SERVICE BOYS.py`` (which ran ``INSERT ... VALUES()`` with no values).
The billing tiers preserve the exact prices from the original project.
"""

from __future__ import annotations

from .database import Database
from .models import BillingRate, CourierAgent
from .repositories import agents as agents_repo
from .repositories import billing as billing_repo

# Billing tiers — identical prices to the original BILLING PROCEDURE.py.
DEFAULT_BILLING_RATES: list[BillingRate] = [
    BillingRate(1, 50.0),
    BillingRate(2, 75.0),
    BillingRate(3, 100.0),
    BillingRate(4, 125.0),
    BillingRate(5, 150.0),
    BillingRate(10, 275.0),
    BillingRate(20, 525.0),
    BillingRate(30, 775.0),
    BillingRate(40, 1025.0),
    BillingRate(50, 1275.0),
    BillingRate(100, 2520.0),
    BillingRate(150, 3770.0),
    BillingRate(200, 5020.0),
    BillingRate(250, 6270.0),
    BillingRate(300, 7520.0),
    BillingRate(350, 8770.0),
    BillingRate(400, 10020.0),
    BillingRate(450, 11270.0),
    BillingRate(500, 12520.0),
]

# Sample courier agents. The original seed file was non-functional (empty rows),
# so this provides realistic starter data across several cities.
DEFAULT_AGENTS: list[CourierAgent] = [
    CourierAgent(0, "Mumbai", "Arjun Mehta", "9810000001"),
    CourierAgent(0, "Mumbai", "Sana Khan", "9810000002"),
    CourierAgent(0, "Mumbai", "Rohit Sharma", "9810000003"),
    CourierAgent(0, "Delhi", "Vikram Singh", "9810000004"),
    CourierAgent(0, "Delhi", "Neha Gupta", "9810000005"),
    CourierAgent(0, "Delhi", "Imran Ali", "9810000006"),
    CourierAgent(0, "Bengaluru", "Kavya Rao", "9810000007"),
    CourierAgent(0, "Bengaluru", "Suresh Nair", "9810000008"),
    CourierAgent(0, "Chennai", "Lakshmi Iyer", "9810000009"),
    CourierAgent(0, "Chennai", "Karthik Raj", "9810000010"),
    CourierAgent(0, "Kolkata", "Ananya Das", "9810000011"),
    CourierAgent(0, "Kolkata", "Sourav Ghosh", "9810000012"),
    CourierAgent(0, "Hyderabad", "Fatima Begum", "9810000013"),
    CourierAgent(0, "Hyderabad", "Ravi Teja", "9810000014"),
    CourierAgent(0, "Pune", "Priya Joshi", "9810000015"),
    CourierAgent(0, "Pune", "Amit Patil", "9810000016"),
    CourierAgent(0, "Jaipur", "Mohit Saini", "9810000017"),
    CourierAgent(0, "Jaipur", "Ritika Agarwal", "9810000018"),
]


def seed_if_empty(db: Database) -> dict[str, int]:
    """Populate reference tables only when they are empty (idempotent).

    Returns a summary of how many rows were inserted per table.
    """
    summary = {"billing_rates": 0, "agents": 0}

    if billing_repo.count(db) == 0:
        billing_repo.bulk_insert(db, DEFAULT_BILLING_RATES)
        summary["billing_rates"] = len(DEFAULT_BILLING_RATES)

    if agents_repo.count(db) == 0:
        agents_repo.bulk_insert(db, DEFAULT_AGENTS)
        summary["agents"] = len(DEFAULT_AGENTS)

    return summary
