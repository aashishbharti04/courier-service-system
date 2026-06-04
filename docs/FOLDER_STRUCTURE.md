# Folder Structure

```
courier-service-system/
├── .github/                      # GitHub configuration
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── config.yml
│   ├── workflows/
│   │   └── ci.yml                # Lint, type-check, test (matrix), build
│   └── PULL_REQUEST_TEMPLATE.md
│
├── docs/                         # Project documentation
│   ├── ARCHITECTURE.md
│   ├── FOLDER_STRUCTURE.md       # (this file)
│   ├── DATABASE.md               # Data model + "API" (public functions)
│   ├── DEPLOYMENT.md
│   ├── DEVELOPMENT.md
│   ├── generate_screenshots.py   # Renders the UI to docs/screenshots/*.svg
│   └── screenshots/              # Generated UI screenshots (SVG)
│
├── legacy/                       # Original Class XII scripts (preserved as-is)
│   ├── A_COURIER_SERVICE_SYSTEM.py
│   ├── B_COURIER_MENU.py
│   ├── BILLING PROCEDURE.py
│   ├── COURIER SERVICE BOYS.py
│   ├── CREATE TABLE COURIER*.py
│   ├── INSTALLATION PROCEDURE.txt
│   └── README.md                 # Why these are kept + their issues
│
├── src/
│   └── courier_service/          # The installable package
│       ├── __init__.py           # Version + brand constants
│       ├── __main__.py           # Enables `python -m courier_service`
│       ├── cli.py                # App loop + argparse entry point
│       ├── ui.py                 # Themed rich UI (tables, panels, spinners)
│       ├── config.py             # Env-based settings (+ .env loading)
│       ├── database.py           # Connection mgmt + parameterized queries
│       ├── security.py           # PBKDF2 password hashing
│       ├── models.py             # Typed dataclasses
│       ├── validators.py         # Input validation
│       ├── seed.py               # Default reference data + idempotent seeding
│       ├── branding.py           # Contact/social links (footer source of truth)
│       ├── repositories/         # Data access (SQL only)
│       │   ├── users.py
│       │   ├── orders.py
│       │   ├── billing.py
│       │   └── agents.py
│       ├── services/             # Business logic + validation
│       │   ├── auth.py
│       │   ├── orders.py
│       │   ├── billing.py
│       │   └── agents.py
│       └── data/                 # SQL reference files (packaged)
│           ├── schema.sql
│           └── seed.sql
│
├── tests/                        # Pytest suite (in-memory SQLite)
│   ├── conftest.py               # `db` fixture
│   ├── test_security.py
│   ├── test_validators.py
│   ├── test_auth.py
│   ├── test_billing.py
│   └── test_orders_and_agents.py
│
├── .env.example                  # Template for local configuration
├── .gitignore
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE                       # MIT
├── README.md
├── SECURITY.md
├── pyproject.toml                # Packaging + tool config (ruff/black/mypy/pytest)
├── requirements.txt
└── Courier_service_system__PROJECT.docx   # Original academic report
```

## Why `src/` layout?

Using a `src/` layout means the installed package is imported from site-packages
during tests (not accidentally from the working directory), catching packaging
mistakes early. This is a widely recommended Python best practice.

## Naming conventions

- **Modules / packages:** lowercase, no spaces (`courier_service`, `billing.py`).
- **Classes:** `PascalCase` (`CourierOrder`, `Database`).
- **Functions / variables:** `snake_case` (`place_order`, `customer_mobile`).
- **Constants:** `UPPER_SNAKE_CASE` (`DEFAULT_BILLING_RATES`).
