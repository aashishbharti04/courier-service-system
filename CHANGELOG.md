# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-06-04

The first production-ready, open-source release. A complete re-architecture of
the original Class XII project that **preserves every feature** while fixing all
critical security and reliability issues.

### Added
- Layered, installable Python package (`courier_service`) with a
  `courier-service` console entry point and `python -m courier_service` support.
- Pluggable database backend: **SQLite** (zero-config default) and **MySQL**.
- Automatic schema creation and idempotent seeding on first run.
- `--init-db`, `--theme`, and `--version` CLI flags.
- Premium terminal UI (`rich`): dark/light themes, tables, panels, spinners
  (loading states), and styled empty/error states.
- Salted **PBKDF2-HMAC-SHA256** password hashing with constant-time verification.
- Centralized input validation (usernames, passwords, mobile numbers, cities).
- Typed domain models (dataclasses) and full type hints.
- 41 unit/integration tests (`pytest`) running against in-memory SQLite.
- Tooling: `ruff`, `black`, `mypy`, and a GitHub Actions CI pipeline.
- Full documentation set: README, architecture, folder structure, database/API,
  deployment, and development guides.
- Open-source scaffolding: LICENSE (MIT), CONTRIBUTING, CODE_OF_CONDUCT,
  SECURITY, issue/PR templates, `.env.example`, and `.gitignore`.

### Changed
- **Security:** all SQL queries are now parameterized (eliminating SQL injection).
- **Security:** database credentials moved from hardcoded values to environment
  variables / `.env`.
- Mobile numbers are stored as text (preserving leading zeros and `+` prefixes),
  fixing data loss from the original `int(input())` approach.
- Replaced module-import-based control flow with a clean application loop.

### Fixed
- Login/registration column mismatch and stray-whitespace bugs in stored values.
- Broken courier-agent seeding (`INSERT ... VALUES()` with no values).
- Unhandled crashes on non-numeric input and on database errors.
- Leaked database connections (now always closed via a context manager).

### Preserved
- The original scripts are kept verbatim in [`legacy/`](legacy/).
- Billing prices are identical to the original project.

[2.0.0]: https://github.com/aashishbharti04/courier-service-system/releases/tag/v2.0.0
