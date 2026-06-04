<div align="center">

# 📦 Courier Service System

### _Batman Courier Service_ — a secure, modern terminal courier manager

[![CI](https://github.com/aashishbharti04/courier-service-system/actions/workflows/ci.yml/badge.svg)](https://github.com/aashishbharti04/courier-service-system/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Linter: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Create accounts, place courier orders, look up shipments, view billing rates,
and find delivery agents — all from a polished terminal UI with **dark/light
themes**, loading spinners, and graceful empty/error states.

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Configuration](#-configuration) • [Deployment](#-deployment) • [Contributing](#-contributing) • [FAQ](#-faq)

</div>

---

## 📖 Project Overview

The **Courier Service System** began life as a Class XII computer-science
project: a set of standalone Python scripts talking to MySQL with raw,
string-concatenated SQL. This repository is its **production-ready v2.0**
rewrite — same features, but rebuilt as a clean, installable, tested, and fully
documented open-source package.

What changed at a glance:

| Area | Before (v1) | After (v2) |
| --- | --- | --- |
| **SQL** | String concatenation (injectable) | Parameterized queries everywhere |
| **Passwords** | Stored in plain text | Salted PBKDF2-HMAC-SHA256 hashes |
| **Credentials** | Hardcoded in every file | Loaded from environment / `.env` |
| **Database** | MySQL only, manual setup | MySQL **or** zero-config SQLite, auto-init |
| **Architecture** | 8 copy-pasted scripts | Layered package (config → db → repo → service → cli) |
| **UI** | Bare `print()`/`input()` | Themed `rich` TUI (tables, panels, spinners) |
| **Tests** | None | 41 unit/integration tests |
| **Tooling** | None | ruff + black + mypy + pytest + CI |

> 💡 The original scripts are preserved untouched in [`legacy/`](legacy/) for
> reference and academic submission.

## ✨ Features

- 🔐 **Secure accounts** — register & log in with hashed passwords and input validation.
- 📦 **Place courier orders** — capture sender & receiver details with validation.
- 🔎 **Track shipments** — look up all orders by a customer's mobile number.
- 💰 **Billing rates** — view the full weight/cost tier table (prices preserved from v1).
- 🚴 **Find agents** — list delivery agents by city (case-insensitive).
- 🎨 **Premium terminal UI** — dark/light themes, tables, panels, and spinners.
- 🪶 **Loading / empty / error states** — clear feedback for every action.
- 🗄️ **Pluggable database** — SQLite (default, zero-config) or MySQL (production).
- 🧪 **Fully tested** — runs anywhere; CI verifies lint, types, tests, and build.

## 🖼️ Screenshots

> Rendered straight from the real terminal UI. Regenerate anytime with
> `python docs/generate_screenshots.py`.

<div align="center">

**Main menu** _(dark theme)_

<img src="docs/screenshots/menu.svg" alt="Batman Courier Service main menu in the terminal" width="660">

**Placing & viewing courier orders**

<img src="docs/screenshots/orders.svg" alt="Courier orders rendered as a rich table" width="780">

</div>

| Billing rates | Courier agents by city |
| :---: | :---: |
| <img src="docs/screenshots/billing.svg" alt="Billing rate table" width="300"> | <img src="docs/screenshots/agents.svg" alt="Courier agents in a city" width="380"> |

<div align="center">

**Footer shown on exit**

<img src="docs/screenshots/footer.svg" alt="Footer with contact and social links" width="660">

</div>

<details>
<summary>Plain-text example (billing rates)</summary>

```text
       Billing Rates
┌─────────────┬───────────┐
│ Weight (kg) │  Cost (₹) │
├─────────────┼───────────┤
│           1 │     50.00 │
│           5 │    150.00 │
│          50 │  1,275.00 │
│         500 │ 12,520.00 │
└─────────────┴───────────┘
```

</details>

## 🚀 Installation

### Prerequisites

- **Python 3.9+**
- (Optional) **MySQL 8.0+** — only if you want the MySQL backend.

### Quick start (SQLite — zero config)

```bash
# 1. Clone the repository
git clone https://github.com/aashishbharti04/courier-service-system.git
cd courier-service-system

# 2. (Recommended) create a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install the package
pip install -e .

# 4. Run it!
courier-service
```

That's it — on first run the app creates the SQLite database, builds the schema,
and seeds the billing rates and sample agents automatically.

### Install with extras

```bash
pip install -e ".[mysql]"   # add the MySQL driver
pip install -e ".[dev]"     # add dev tools (pytest, ruff, black, mypy)
```

## 📋 Usage

Run the interactive app:

```bash
courier-service             # installed entry point
python -m courier_service   # equivalent module form
```

Useful flags:

```bash
courier-service --help         # show all options
courier-service --version      # print the version
courier-service --theme light  # force the light theme
courier-service --init-db      # create schema + seed data, then exit
```

### Typical flow

1. **Get started** → choose _Create a new account_ and pick a username/password.
2. From the **Main Menu**:
   - **1 → Courier orders** → _A_ to place an order, _B_ to look one up by mobile.
   - **2 → Billing rates** → view the full weight/cost table.
   - **3 → Courier agents by city** → list available agents.
   - **4 → Exit**.

## ⚙️ Configuration

All configuration is via environment variables (or a local `.env` file — copy
[`.env.example`](.env.example) to `.env`). Nothing is hardcoded.

| Variable | Default | Description |
| --- | --- | --- |
| `DB_BACKEND` | `sqlite` | `sqlite` or `mysql` |
| `SQLITE_PATH` | `courier_service.db` | SQLite file path (`:memory:` for ephemeral) |
| `MYSQL_HOST` | `localhost` | MySQL host |
| `MYSQL_PORT` | `3306` | MySQL port |
| `MYSQL_USER` | `root` | MySQL user |
| `MYSQL_PASSWORD` | _(empty)_ | MySQL password |
| `MYSQL_DATABASE` | `courier_service_system` | MySQL database name |
| `COURIER_THEME` | `dark` | UI theme: `dark` or `light` |
| `COURIER_CURRENCY` | `₹` | Currency symbol in billing output |

### Using MySQL

```bash
cp .env.example .env
# edit .env: set DB_BACKEND=mysql and your MySQL credentials
pip install -e ".[mysql]"
courier-service --init-db   # creates the database, schema, and seed data
courier-service
```

The app will `CREATE DATABASE IF NOT EXISTS` and all tables for you. You can
also apply the SQL manually from
[`src/courier_service/data/schema.sql`](src/courier_service/data/schema.sql) and
[`seed.sql`](src/courier_service/data/seed.sql).

## ☁️ Deployment

This is a CLI tool, so "deployment" means distribution. See
[`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) for full details. In short:

```bash
# Build distributable artifacts (wheel + sdist)
pip install build
python -m build
# -> dist/courier_service_system-2.0.0-py3-none-any.whl

# Install anywhere
pip install dist/courier_service_system-2.0.0-py3-none-any.whl
```

For containerized or server use, point `DB_BACKEND=mysql` at a managed MySQL
instance and inject credentials via environment variables/secrets.

## 🧩 Architecture

A clean, layered design — each layer depends only on the one below it:

```
cli (UI / orchestration)
   └── services (business logic + validation)
         └── repositories (SQL, table/column names)
               └── database (connection, parameterized queries, backends)
```

Full write-up: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) ·
Folder map: [`docs/FOLDER_STRUCTURE.md`](docs/FOLDER_STRUCTURE.md) ·
Data model: [`docs/DATABASE.md`](docs/DATABASE.md).

## 🛠️ Development

```bash
pip install -e ".[dev]"

pytest                      # run the test suite
ruff check .                # lint
black .                     # format
mypy                        # type-check
```

See [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md) for the full setup guide.

## 🤝 Contributing

Contributions are welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and
our [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) first. Good first steps:

1. Fork the repo and create a feature branch.
2. Make your change with tests.
3. Ensure `ruff`, `black`, `mypy`, and `pytest` all pass.
4. Open a pull request using the PR template.

## ❓ FAQ

<details>
<summary><b>Do I need MySQL to try this?</b></summary>

No. The default `sqlite` backend needs zero setup — just `pip install -e .` and
`courier-service`.
</details>

<details>
<summary><b>Where did the original project files go?</b></summary>

They're preserved verbatim in [`legacy/`](legacy/) so the original academic
submission stays intact.
</details>

<details>
<summary><b>Are my passwords safe?</b></summary>

Passwords are never stored in plain text. They're hashed with salted
PBKDF2-HMAC-SHA256 (240k iterations) and compared in constant time.
</details>

<details>
<summary><b>Is the SQL injection-safe now?</b></summary>

Yes. Every query uses parameter binding; no user input is concatenated into SQL.
</details>

<details>
<summary><b>How do I reset the data?</b></summary>

For SQLite, delete the database file (default `courier_service.db`) and run the
app again — it re-creates and re-seeds automatically.
</details>

## 📄 License

This project is licensed under the **MIT License** — see [`LICENSE`](LICENSE).

---

<div align="center">

### 📬 Contact & Connect

**Email:** [aashish@marketdoctorsonline.com](mailto:aashish@marketdoctorsonline.com)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://in.linkedin.com/in/aashana1012)
[![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)](https://github.com/aashishbharti04)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@CodeWithAsur)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/asurwave1012?igsh=ZDBlY2NtczJ5cmMw)

_This project is open source and available for educational, learning, and community contributions._

© Courier Service System — All rights reserved.

</div>
