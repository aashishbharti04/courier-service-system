"""Command-line application — the orchestration / presentation entry point.

Preserves every feature of the original project:

* create account / log in (now with hashing + validation);
* place a courier order;
* view orders by customer mobile number;
* list billing rates;
* look up courier agents by city;
* exit.

Run it with ``courier-service`` (installed) or ``python -m courier_service``.
"""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .config import Settings, load_settings
from .database import Database, DatabaseError, connect, initialize_schema
from .models import User
from .seed import seed_if_empty
from .services import agents as agents_service
from .services import auth as auth_service
from .services import billing as billing_service
from .services import orders as orders_service
from .ui import UI
from .validators import ValidationError


class App:
    """Interactive application bound to a UI and a database."""

    def __init__(self, ui: UI, db: Database, settings: Settings) -> None:
        self.ui = ui
        self.db = db
        self.settings = settings

    # -- lifecycle -----------------------------------------------------------
    def run(self) -> int:
        self.ui.clear()
        self.ui.banner()
        try:
            user = self._auth_gate()
            if user is None:
                return 0
            self.ui.success(f"Logged in as {user.username}.")
            self._main_menu()
            return 0
        except (KeyboardInterrupt, EOFError):
            self.ui.console.print()
            self.ui.info("Goodbye!")
            return 0
        finally:
            self.ui.footer()

    # -- authentication ------------------------------------------------------
    def _auth_gate(self) -> User | None:
        while True:
            choice = self.ui.menu(
                "Get Started",
                [
                    ("1", "Create a new account"),
                    ("2", "Log in"),
                    ("3", "Exit"),
                ],
            ).strip()

            if choice == "1":
                user = self._register()
                if user is not None:
                    return user
            elif choice == "2":
                user = self._login()
                if user is not None:
                    return user
            elif choice in ("3", "exit", "quit"):
                return None
            else:
                self.ui.warning("Please choose 1, 2, or 3.")

    def _register(self) -> User | None:
        self.ui.rule("Create Account")
        username = self.ui.ask("Choose a username")
        password = self.ui.ask_password("Set a password")
        confirm = self.ui.ask_password("Confirm password")
        try:
            with self.ui.loading("Creating your account"):
                user = auth_service.register(self.db, username, password, confirm)
        except auth_service.AuthError as exc:
            self.ui.error(str(exc))
            return None
        except ValidationError as exc:
            self.ui.error(str(exc))
            return None
        self.ui.success("Account created. Welcome aboard!")
        return user

    def _login(self) -> User | None:
        self.ui.rule("Log In")
        username = self.ui.ask("Username")
        password = self.ui.ask_password("Password")
        try:
            with self.ui.loading("Verifying credentials"):
                user = auth_service.login(self.db, username, password)
        except auth_service.AuthError as exc:
            self.ui.error(str(exc))
            return None
        return user

    # -- main menu -----------------------------------------------------------
    def _main_menu(self) -> None:
        while True:
            choice = self.ui.menu(
                "Main Menu",
                [
                    ("1", "Courier orders & customer details"),
                    ("2", "Billing rates"),
                    ("3", "Courier agents by city"),
                    ("4", "Exit"),
                ],
            ).strip()

            if choice == "1":
                self._orders_menu()
            elif choice == "2":
                self._show_billing()
            elif choice == "3":
                self._show_agents()
            elif choice in ("4", "exit", "quit"):
                self.ui.info("Thank you for using the service!")
                return
            else:
                self.ui.warning("Please choose 1, 2, 3, or 4.")

    def _orders_menu(self) -> None:
        choice = (
            self.ui.menu(
                "Courier Orders",
                [
                    ("A", "Place a courier order"),
                    ("B", "View orders by customer mobile"),
                ],
            )
            .strip()
            .upper()
        )

        if choice == "A":
            self._place_order()
        elif choice == "B":
            self._view_orders()
        else:
            self.ui.warning("Please choose A or B.")

    def _place_order(self) -> None:
        self.ui.rule("Place Courier Order")
        try:
            order = orders_service.place_order(
                self.db,
                customer_name=self.ui.ask("Customer name"),
                customer_mobile=self.ui.ask("Customer mobile number"),
                customer_address=self.ui.ask("Customer address"),
                receiver_name=self.ui.ask("Receiver name"),
                receiver_mobile=self.ui.ask("Receiver mobile number"),
                receiver_address=self.ui.ask("Receiver address"),
            )
        except ValidationError as exc:
            self.ui.error(str(exc))
            return
        except DatabaseError as exc:
            self.ui.error(f"Could not save the order: {exc}")
            return
        self.ui.success(f"Courier order #{order.id} placed successfully.")

    def _view_orders(self) -> None:
        self.ui.rule("View Orders")
        mobile = self.ui.ask("Enter the customer mobile number")
        try:
            with self.ui.loading("Fetching orders"):
                orders = orders_service.get_orders_for_mobile(self.db, mobile)
        except ValidationError as exc:
            self.ui.error(str(exc))
            return
        self.ui.show_orders(orders)

    def _show_billing(self) -> None:
        self.ui.rule("Billing Rates")
        with self.ui.loading("Loading billing rates"):
            rates = billing_service.get_rates(self.db)
        self.ui.show_billing(rates)

    def _show_agents(self) -> None:
        self.ui.rule("Courier Agents")
        cities = agents_service.available_cities(self.db)
        if cities:
            self.ui.info("Available cities: " + ", ".join(cities))
        city = self.ui.ask("Enter your city name")
        try:
            with self.ui.loading("Searching for agents"):
                agents = agents_service.find_agents(self.db, city)
        except ValidationError as exc:
            self.ui.error(str(exc))
            return
        self.ui.show_agents(agents, city.strip())


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="courier-service",
        description="Batman Courier Service — a secure terminal courier manager.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--theme",
        choices=["dark", "light"],
        help="Override the UI theme (default comes from COURIER_THEME).",
    )
    parser.add_argument(
        "--init-db",
        action="store_true",
        help="Create the schema, seed reference data, and exit.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    settings = load_settings()
    theme = args.theme or settings.theme
    ui = UI(theme=theme, currency=settings.currency)

    try:
        db = connect(settings)
    except DatabaseError as exc:
        ui.error(str(exc))
        return 1

    try:
        with db:
            initialize_schema(db)
            summary = seed_if_empty(db)
            if args.init_db:
                ui.success(
                    "Database ready. "
                    f"Seeded {summary['billing_rates']} billing rates and "
                    f"{summary['agents']} agents."
                )
                return 0
            return App(ui, db, settings).run()
    except DatabaseError as exc:
        ui.error(str(exc))
        return 1


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
