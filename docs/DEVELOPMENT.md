# Development Setup Guide

A step-by-step guide to setting up a local development environment.

## 1. Prerequisites

- **Python 3.9+** (`python --version`)
- **git**
- (Optional) **MySQL 8.0+** if you want to develop against the MySQL backend

## 2. Clone and create a virtual environment

```bash
git clone https://github.com/aashishbharti04/courier-service-system.git
cd courier-service-system

python -m venv .venv
# Activate it:
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows (PowerShell/cmd)
```

## 3. Install in editable mode with dev tools

```bash
pip install -e ".[dev]"
```

This installs the package (so `courier-service` works) plus `pytest`, `ruff`,
`black`, `mypy`, and `build`.

## 4. Run the app

```bash
courier-service                  # uses SQLite by default — zero config
courier-service --theme light
courier-service --init-db        # build schema + seed, then exit
```

To use MySQL locally:

```bash
cp .env.example .env             # then edit DB_BACKEND=mysql + credentials
pip install -e ".[mysql]"
```

## 5. Quality checks

Run these before committing — CI enforces the same:

```bash
ruff check .          # lint (add --fix to auto-fix)
black .               # format
mypy                  # type-check
pytest                # tests
pytest --cov=courier_service --cov-report=term-missing   # with coverage
```

## 6. Project conventions

- **Layering:** `cli → services → repositories → database`. Don't skip layers.
  - SQL only in `repositories/`.
  - Validation + business rules in `services/`.
  - Rendering + input only in `ui.py` / `cli.py`.
- **Security:** never build SQL by string concatenation — use `?` placeholders.
- **Types:** annotate new code; keep `mypy` green.
- **Tests:** add a test for every bug fix and feature. The `db` fixture
  (`tests/conftest.py`) gives you a fresh in-memory SQLite database.

## 7. Adding a feature (worked example)

To add an "order status" field you would, in order:

1. `database.py` — add the column to the `orders` DDL (+ update `schema.sql`).
2. `models.py` — add `status: str` to `CourierOrder`.
3. `repositories/orders.py` — include the column in INSERT/SELECT.
4. `services/orders.py` — validate/accept the new field.
5. `ui.py` — render it in `show_orders`.
6. `cli.py` — collect it in `_place_order`.
7. `tests/` — cover the new behavior.
8. `CHANGELOG.md` — note the change.

## 8. Troubleshooting

| Symptom | Fix |
| --- | --- |
| `courier-service: command not found` | Activate the venv, or use `python -m courier_service`. |
| Garbled characters on old Windows consoles | The app forces UTF-8; use Windows Terminal for best results. |
| `The MySQL backend requires 'mysql-connector-python'` | `pip install -e ".[mysql]"`. |
| Want a clean slate (SQLite) | Delete `courier_service.db` and re-run. |
