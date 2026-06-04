"""Courier order persistence."""

from __future__ import annotations

from ..database import Database
from ..models import CourierOrder


def add_order(
    db: Database,
    *,
    customer_name: str,
    customer_mobile: str,
    customer_address: str,
    receiver_name: str,
    receiver_mobile: str,
    receiver_address: str,
) -> int:
    """Insert a courier order and return its id."""
    order_id = db.execute(
        """
        INSERT INTO orders (
            customer_name, customer_mobile, customer_address,
            receiver_name, receiver_mobile, receiver_address
        ) VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            customer_name,
            customer_mobile,
            customer_address,
            receiver_name,
            receiver_mobile,
            receiver_address,
        ),
    )
    db.commit()
    return order_id


def find_by_customer_mobile(db: Database, mobile: str) -> list[CourierOrder]:
    rows = db.query_all(
        """
        SELECT id, customer_name, customer_mobile, customer_address,
               receiver_name, receiver_mobile, receiver_address
        FROM orders
        WHERE customer_mobile = ?
        ORDER BY id
        """,
        (mobile,),
    )
    return [
        CourierOrder(
            id=int(r[0]),
            customer_name=str(r[1]),
            customer_mobile=str(r[2]),
            customer_address=str(r[3]),
            receiver_name=str(r[4]),
            receiver_mobile=str(r[5]),
            receiver_address=str(r[6]),
        )
        for r in rows
    ]
