# Architecture

This document explains how the Courier Service System is structured and why.

## Design goals

- **Preserve every original feature** while making the code secure, testable,
  and maintainable.
- **Separation of concerns** — UI, business logic, and data access are isolated.
- **Backend independence** — the same code runs on SQLite or MySQL.
- **Security by default** — parameterized SQL and hashed passwords.

## Layered design

The application is organized into strict layers. Each layer depends **only** on
the layer directly beneath it; dependencies never flow upward.

```
┌─────────────────────────────────────────────┐
│  cli.py  — presentation & orchestration       │  ← argparse, App loop
│  ui.py   — rendering & input (rich)            │
├─────────────────────────────────────────────┤
│  services/  — business logic + validation      │  auth, orders, billing, agents
├─────────────────────────────────────────────┤
│  repositories/  — SQL & table/column mapping   │  users, orders, billing, agents
├─────────────────────────────────────────────┤
│  database.py  — connections & parameterized    │  SQLite / MySQL backends
│                 queries (backend-agnostic)     │
├─────────────────────────────────────────────┤
│  config.py · models.py · validators.py ·       │  cross-cutting helpers
│  security.py · seed.py · branding.py           │
└─────────────────────────────────────────────┘
```

### Responsibilities

| Layer | Module(s) | Responsibility | May import |
| --- | --- | --- | --- |
| Presentation | `cli.py`, `ui.py` | Parse args, run the menu loop, render output, read input | services, models, ui, config |
| Service | `services/*` | Validate input, enforce business rules, coordinate repositories | repositories, validators, security, models, database |
| Repository | `repositories/*` | Execute SQL, map rows ↔ models | database, models |
| Data | `database.py` | Open connections, run parameterized queries, build schema | config |
| Support | `config.py`, `models.py`, `validators.py`, `security.py`, `seed.py`, `branding.py` | Configuration, types, validation, hashing, seed data, branding | stdlib / each other |

> **Rule of thumb:** SQL lives only in `repositories/`. Business decisions live
> only in `services/`. Anything the user sees lives only in `ui.py`/`cli.py`.

## Request flow (example: placing an order)

```
User → cli.App._place_order()
     → ui.ask(...) collects fields
     → services.orders.place_order()        # validates each field
        → repositories.orders.add_order()    # parameterized INSERT
           → database.Database.execute()      # ? → %s for MySQL, then bind
        ← returns new order id
     ← CourierOrder model
   → ui.success("Courier order #N placed")
```

## Key design decisions

### Pluggable database backend

`database.connect(settings)` returns a `Database` wrapper around either a
`sqlite3` or `mysql.connector` connection. Repositories write SQL with `?`
placeholders; the wrapper translates `?` → `%s` for MySQL. This lets the **exact
same repository code** run on both backends and makes tests fast (in-memory
SQLite) without sacrificing the original MySQL support.

### Security

- **Parameterized queries** — user input is always bound, never concatenated.
- **Password hashing** — `security.py` uses PBKDF2-HMAC-SHA256 (stdlib only),
  storing a self-describing `algo$iterations$salt$hash` string.
- **No secrets in code** — `config.py` reads everything from the environment.

### Typed models

`models.py` defines frozen dataclasses (`User`, `CourierOrder`, `BillingRate`,
`CourierAgent`) so data flows through the app as explicit, documented types
instead of anonymous tuples.

### Idempotent seeding

`seed.seed_if_empty()` populates reference data (billing tiers, sample agents)
only when the tables are empty, so it is safe to run on every startup.

## Testing strategy

Tests run against an in-memory SQLite database (`tests/conftest.py`), exercising
the real repository and service code end-to-end without external infrastructure.
Pure functions (hashing, validation, cost estimation) are unit-tested directly.

See [DATABASE.md](DATABASE.md) for the data model and [FOLDER_STRUCTURE.md](FOLDER_STRUCTURE.md)
for the file layout.
