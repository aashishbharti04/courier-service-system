"""Courier order service: placing and looking up shipments."""

from __future__ import annotations

from ..database import Database
from ..models import CourierOrder
from ..repositories import orders as orders_repo
from ..validators import validate_mobile, validate_non_empty


def place_order(
    db: Database,
    *,
    customer_name: str,
    customer_mobile: str,
    customer_address: str,
    receiver_name: str,
    receiver_mobile: str,
    receiver_address: str,
) -> CourierOrder:
    """Validate and persist a new courier order."""
    customer_name = validate_non_empty(customer_name, "Customer name")
    customer_mobile = validate_mobile(customer_mobile)
    customer_address = validate_non_empty(customer_address, "Customer address")
    receiver_name = validate_non_empty(receiver_name, "Receiver name")
    receiver_mobile = validate_mobile(receiver_mobile)
    receiver_address = validate_non_empty(receiver_address, "Receiver address")

    order_id = orders_repo.add_order(
        db,
        customer_name=customer_name,
        customer_mobile=customer_mobile,
        customer_address=customer_address,
        receiver_name=receiver_name,
        receiver_mobile=receiver_mobile,
        receiver_address=receiver_address,
    )
    return CourierOrder(
        id=order_id,
        customer_name=customer_name,
        customer_mobile=customer_mobile,
        customer_address=customer_address,
        receiver_name=receiver_name,
        receiver_mobile=receiver_mobile,
        receiver_address=receiver_address,
    )


def get_orders_for_mobile(db: Database, mobile: str) -> list[CourierOrder]:
    """Return all orders placed by a customer mobile number."""
    mobile = validate_mobile(mobile)
    return orders_repo.find_by_customer_mobile(db, mobile)
