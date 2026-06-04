# Legacy (v1) — Original Project

These are the **original Class XII project files**, preserved verbatim for
reference and academic submission. **They are not used by the v2 application**
and are excluded from linting, type checking, and tests.

> ⚠️ Do not run these scripts against a real/production database. They are kept
> only to document the project's origin. Use the modern app instead:
> `courier-service` (see the root [README](../README.md)).

## Files

| File | Purpose (original) |
| --- | --- |
| `A_COURIER_SERVICE_SYSTEM.py` | Entry point — account creation / login |
| `B_COURIER_MENU.py` | Main menu — orders, billing, agents |
| `BILLING PROCEDURE.py` | Seed billing rates |
| `COURIER SERVICE BOYS.py` | Seed courier agents |
| `CREATE TABLE COURIER.py` | Create the courier table |
| `CREATE TABLE COURIERS2.py` | Create the couriers2 table |
| `CREATE TABLE COURIERS3.py` | Create the couriers3 table |
| `INSTALLATION PROCEDURE.txt` | Original manual setup steps |

## Why they were rewritten

The originals had several critical issues that v2 fixes (see the root
[CHANGELOG](../CHANGELOG.md) for the full list):

- **SQL injection** — queries were built by concatenating raw user input.
- **Plain-text passwords** — stored and compared without hashing.
- **Hardcoded credentials** — the DB password lived in every file.
- **Schema/logic bugs** — e.g. `INSERT INTO couriers3 VALUES()` (no values),
  login column mismatches, and values stored with stray spaces.
- **No validation, error handling, tests, packaging, or docs.**

Every original **feature** is preserved in v2 — just implemented securely and
cleanly. The billing prices are carried over unchanged.
