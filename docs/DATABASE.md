# Database & API Reference

This project is a CLI (not a web service), so the "API" is the set of public
Python functions each layer exposes, plus the database schema. Both are
documented here.

## Data model

```
┌──────────────┐      ┌──────────────────────┐
│    users     │      │        orders        │
├──────────────┤      ├──────────────────────┤
│ id (PK)      │      │ id (PK)              │
│ username (U) │      │ customer_name        │
│ password_hash│      │ customer_mobile      │
└──────────────┘      │ customer_address     │
                      │ receiver_name        │
┌──────────────┐      │ receiver_mobile      │
│ billing_rates│      │ receiver_address     │
├──────────────┤      └──────────────────────┘
│ weight_kg (U)│
│ cost         │      ┌──────────────────────┐
└──────────────┘      │        agents        │
                      ├──────────────────────┤
                      │ id (PK)              │
                      │ city                 │
                      │ name                 │
                      │ mobile               │
                      └──────────────────────┘
```

`(PK)` = primary key, `(U)` = unique. The tables are independent (no foreign
keys), mirroring the original project's logical model while using clean names.

### Tables

| Table | Replaces (v1) | Columns |
| --- | --- | --- |
| `users` | `login` | `id`, `username` (unique), `password_hash` |
| `orders` | `couriers` | `id`, `customer_*` (name/mobile/address), `receiver_*` |
| `billing_rates` | `couriers2` | `weight_kg` (unique), `cost` |
| `agents` | `couriers3` | `id`, `city`, `name`, `mobile` |

Full DDL: [`src/courier_service/data/schema.sql`](../src/courier_service/data/schema.sql).
Seed data: [`src/courier_service/data/seed.sql`](../src/courier_service/data/seed.sql).

> **Backend note:** the app builds the schema in code (`database.initialize_schema`)
> with backend-appropriate types — `INT AUTO_INCREMENT` / `DECIMAL` for MySQL,
> `INTEGER ... AUTOINCREMENT` / `REAL` for SQLite. The `.sql` files document the
> MySQL form.

## Public function reference

### `services.auth`

| Function | Signature | Description |
| --- | --- | --- |
| `register` | `(db, username, password, confirm_password) -> User` | Validate, hash, and create an account. Raises `AuthError` / `ValidationError`. |
| `login` | `(db, username, password) -> User` | Authenticate. Raises `AuthError` on failure (generic message). |

### `services.orders`

| Function | Signature | Description |
| --- | --- | --- |
| `place_order` | `(db, *, customer_name, customer_mobile, customer_address, receiver_name, receiver_mobile, receiver_address) -> CourierOrder` | Validate and persist an order. |
| `get_orders_for_mobile` | `(db, mobile) -> list[CourierOrder]` | All orders for a customer mobile. |

### `services.billing`

| Function | Signature | Description |
| --- | --- | --- |
| `get_rates` | `(db) -> list[BillingRate]` | All weight/cost tiers, ascending. |
| `estimate_cost` | `(weight_kg, rates) -> float | None` | Cost of the smallest tier ≥ weight (pure function). |

### `services.agents`

| Function | Signature | Description |
| --- | --- | --- |
| `find_agents` | `(db, city) -> list[CourierAgent]` | Agents in a city (case-insensitive). |
| `available_cities` | `(db) -> list[str]` | Distinct cities with agents. |

### `database.Database`

| Method | Description |
| --- | --- |
| `execute(sql, params)` | Run a write; returns last inserted id. |
| `execute_many(sql, seq)` | Batch write (used for seeding). |
| `query_one(sql, params)` | Fetch a single row or `None`. |
| `query_all(sql, params)` | Fetch all rows as a list. |
| `commit()` / `close()` | Transaction + lifecycle control (context-manager aware). |

### `security`

| Function | Description |
| --- | --- |
| `hash_password(password)` | Returns `pbkdf2_sha256$iterations$salt$hash`. |
| `verify_password(password, stored)` | Constant-time check; `False` on malformed input. |

## Models (`models.py`)

```python
@dataclass(frozen=True)
class User:          id: int; username: str
class CourierOrder:  id: int; customer_name/mobile/address; receiver_name/mobile/address: str
class BillingRate:   weight_kg: int; cost: float
class CourierAgent:  id: int; city: str; name: str; mobile: str
```
