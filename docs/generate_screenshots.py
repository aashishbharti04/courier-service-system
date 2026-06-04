"""Generate documentation screenshots from the real terminal UI.

Renders the application's actual `rich` components to self-contained SVG files
in ``docs/screenshots/`` (crisp, true-color, and embeddable in the README).

Usage::

    python docs/generate_screenshots.py
"""

from __future__ import annotations

from pathlib import Path

from rich.console import Console

from courier_service.models import CourierOrder
from courier_service.seed import DEFAULT_AGENTS, DEFAULT_BILLING_RATES
from courier_service.ui import _THEMES, UI

OUTPUT_DIR = Path(__file__).parent / "screenshots"

SAMPLE_ORDERS = [
    CourierOrder(
        1,
        "Alice Sharma",
        "9810012345",
        "12 MG Road, Mumbai",
        "Bob Verma",
        "9820067890",
        "44 Park St, Delhi",
    ),
    CourierOrder(
        2,
        "Alice Sharma",
        "9810012345",
        "12 MG Road, Mumbai",
        "Carol Nair",
        "9844011223",
        "9 Lake View, Pune",
    ),
]


def _recording_ui(width: int = 92) -> UI:
    """A UI whose console records output for SVG export."""
    ui = UI(theme="dark")
    ui.console = Console(
        theme=_THEMES["dark"],
        record=True,
        width=width,
        force_terminal=True,
        color_system="truecolor",
    )
    return ui


def _save(ui: UI, name: str, title: str) -> None:
    path = OUTPUT_DIR / f"{name}.svg"
    ui.console.save_svg(str(path), title=title)
    print(f"  wrote {path.relative_to(Path.cwd())}")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print("Generating screenshots...")

    # 1. Hero: banner + main menu
    ui = _recording_ui()
    ui.banner()
    ui.render_menu(
        "Main Menu",
        [
            ("1", "Courier orders & customer details"),
            ("2", "Billing rates"),
            ("3", "Courier agents by city"),
            ("4", "Exit"),
        ],
    )
    _save(ui, "menu", "Batman Courier Service — Main Menu")

    # 2. Orders table
    ui = _recording_ui(width=104)
    ui.success("Courier order #2 placed successfully.")
    ui.show_orders(SAMPLE_ORDERS)
    _save(ui, "orders", "Courier Orders")

    # 3. Billing rates
    ui = _recording_ui(width=46)
    ui.show_billing(DEFAULT_BILLING_RATES)
    _save(ui, "billing", "Billing Rates")

    # 4. Agents by city
    ui = _recording_ui(width=60)
    mumbai = [a for a in DEFAULT_AGENTS if a.city == "Mumbai"]
    ui.show_agents(mumbai, "Mumbai")
    _save(ui, "agents", "Courier Agents")

    # 5. Footer
    ui = _recording_ui()
    ui.footer()
    _save(ui, "footer", "Connect")

    print("Done.")


if __name__ == "__main__":
    main()
