"""Courier Service System — a secure, modern terminal courier manager.

This package is the production-ready successor to the original Class XII
console project. It keeps every original feature (account creation, login,
courier order placement, order lookup, billing rate listing, and courier-agent
lookup) while adding parameterized SQL, password hashing, a pluggable database
backend (MySQL or SQLite), and a premium themed terminal UI.
"""

from __future__ import annotations

__all__ = ["APP_NAME", "BRAND_NAME", "__version__"]

__version__ = "2.0.0"

#: Technical / package-facing name.
APP_NAME = "Courier Service System"

#: User-facing brand shown in the UI (preserved from the original project).
BRAND_NAME = "Batman Courier Service"
