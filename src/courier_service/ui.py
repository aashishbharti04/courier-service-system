"""Premium terminal UI built on `rich`.

This is the CLI counterpart to the requested web UI/UX improvements:

* **Dark / light themes** (``COURIER_THEME``) — a proper color hierarchy.
* **Loading states** — animated spinners while the DB works.
* **Empty states** — friendly messages when there is nothing to show.
* **Error states** — consistent, clearly styled error panels.
* **Typography & spacing** — tables, panels, and rules instead of raw prints.
* A consistent **footer** with contact details, social links, and the
  open-source notice.

The UI layer holds no business logic; it only renders and reads input.
"""

from __future__ import annotations

import sys
from collections.abc import Iterator, Sequence
from contextlib import contextmanager, suppress

from rich.align import Align
from rich.console import Console, Group
from rich.panel import Panel
from rich.prompt import Confirm, Prompt
from rich.table import Table
from rich.text import Text
from rich.theme import Theme

from . import BRAND_NAME, __version__
from .branding import CONTACT_EMAIL, COPYRIGHT, OPEN_SOURCE_NOTICE, SOCIAL_LINKS
from .models import BillingRate, CourierAgent, CourierOrder

_THEMES: dict[str, Theme] = {
    "dark": Theme(
        {
            "brand": "bold cyan",
            "title": "bold white",
            "accent": "bold magenta",
            "success": "bold green",
            "error": "bold red",
            "warning": "yellow",
            "info": "cyan",
            "muted": "grey62",
            "prompt": "bold cyan",
            "key": "bold yellow",
            "link": "underline bright_blue",
        }
    ),
    "light": Theme(
        {
            "brand": "bold blue",
            "title": "bold black",
            "accent": "bold magenta",
            "success": "bold green4",
            "error": "bold red",
            "warning": "dark_orange3",
            "info": "blue",
            "muted": "grey42",
            "prompt": "bold blue",
            "key": "bold dark_orange3",
            "link": "underline blue",
        }
    ),
}


def _enable_utf8_output() -> None:
    """Ensure stdout/stderr use UTF-8 so box-drawing and symbols never crash.

    The legacy Windows console defaults to cp1252, which cannot encode the
    Unicode glyphs `rich` uses. Reconfiguring to UTF-8 (with a safe fallback)
    fixes this in both interactive and piped contexts.
    """
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is None:
            continue
        with suppress(Exception):  # pragma: no cover - best effort
            reconfigure(encoding="utf-8", errors="replace")


class UI:
    """A thin, themed facade over a `rich` Console."""

    def __init__(self, theme: str = "dark", currency: str = "₹") -> None:
        _enable_utf8_output()
        self.theme_name = theme if theme in _THEMES else "dark"
        self.currency = currency
        self.console = Console(theme=_THEMES[self.theme_name])

    # -- layout --------------------------------------------------------------
    def clear(self) -> None:
        self.console.clear()

    def banner(self) -> None:
        """Render the application header."""
        title = Text(BRAND_NAME.upper(), style="brand", justify="center")
        subtitle = Text(
            f"Courier Service System  •  v{__version__}",
            style="muted",
            justify="center",
        )
        self.console.print(
            Panel(
                Group(title, subtitle),
                border_style="accent",
                padding=(1, 2),
            )
        )

    def rule(self, label: str = "") -> None:
        self.console.rule(f"[accent]{label}[/]" if label else "", style="muted")

    def footer(self) -> None:
        """Render the project footer with contact + social links."""
        socials = "   ".join(
            f"[key]{name}[/]: [link]{url}[/]" for name, url in SOCIAL_LINKS.items()
        )
        body = Group(
            Text.from_markup(f"[title]Contact[/]  [link]{CONTACT_EMAIL}[/]"),
            Text.from_markup(socials),
            Text(""),
            Text.from_markup(f"[muted]{OPEN_SOURCE_NOTICE}[/]"),
            Text.from_markup(f"[muted]{COPYRIGHT}[/]"),
        )
        self.console.print(
            Panel(body, title="[accent]Connect[/]", border_style="muted", padding=(1, 2))
        )

    # -- messages ------------------------------------------------------------
    def success(self, message: str) -> None:
        self.console.print(f"[success]✓[/] {message}")

    def error(self, message: str) -> None:
        self.console.print(
            Panel(f"[error]{message}[/]", border_style="error", title="[error]Error[/]")
        )

    def warning(self, message: str) -> None:
        self.console.print(f"[warning]![/] {message}")

    def info(self, message: str) -> None:
        self.console.print(f"[info]ℹ[/] {message}")

    def empty_state(self, message: str, hint: str | None = None) -> None:
        """Render a friendly empty state (nothing to display)."""
        body: list[Text] = [Text(message, style="muted", justify="center")]
        if hint:
            body.append(Text(hint, style="muted", justify="center"))
        self.console.print(Panel(Align.center(Group(*body)), border_style="muted", padding=(1, 2)))

    @contextmanager
    def loading(self, message: str) -> Iterator[None]:
        """Context manager showing an animated spinner (a CLI 'loading state')."""
        with self.console.status(f"[info]{message}[/]", spinner="dots"):
            yield

    # -- input ---------------------------------------------------------------
    def ask(self, label: str, *, default: str | None = None) -> str:
        prompt = f"[prompt]{label}[/]"
        if default is None:
            return Prompt.ask(prompt, console=self.console)
        return Prompt.ask(prompt, console=self.console, default=default)

    def ask_password(self, label: str) -> str:
        # Hidden input requires a real terminal. When stdin is piped (tests,
        # automation), getpass would block on Windows, so read a normal line.
        if not sys.stdin.isatty():
            return self.console.input(f"[prompt]{label}[/]: ")
        return Prompt.ask(f"[prompt]{label}[/]", console=self.console, password=True)

    def confirm(self, label: str, *, default: bool = False) -> bool:
        return Confirm.ask(f"[prompt]{label}[/]", console=self.console, default=default)

    def render_menu(self, title: str, options: Sequence[tuple[str, str]]) -> None:
        """Render a numbered menu panel (no input)."""
        table = Table(show_header=False, box=None, padding=(0, 2))
        table.add_column(justify="right", style="key", no_wrap=True)
        table.add_column(style="title")
        for key, label in options:
            table.add_row(key, label)
        self.console.print(Panel(table, title=f"[accent]{title}[/]", border_style="accent"))

    def menu(self, title: str, options: Sequence[tuple[str, str]]) -> str:
        """Render a numbered menu and return the user's raw choice."""
        self.render_menu(title, options)
        return self.ask("Choose an option")

    # -- domain tables -------------------------------------------------------
    def show_orders(self, orders: Sequence[CourierOrder]) -> None:
        if not orders:
            self.empty_state(
                "No courier orders found for that mobile number.",
                "Place an order first, then look it up here.",
            )
            return
        table = Table(title="Courier Orders", border_style="accent", header_style="accent")
        table.add_column("#", style="muted", justify="right")
        table.add_column("Customer", style="title")
        table.add_column("Cust. Mobile")
        table.add_column("From", style="muted")
        table.add_column("Receiver", style="title")
        table.add_column("Recv. Mobile")
        table.add_column("To", style="muted")
        for o in orders:
            table.add_row(
                str(o.id),
                o.customer_name,
                o.customer_mobile,
                o.customer_address,
                o.receiver_name,
                o.receiver_mobile,
                o.receiver_address,
            )
        self.console.print(table)

    def show_billing(self, rates: Sequence[BillingRate]) -> None:
        if not rates:
            self.empty_state("No billing rates configured.")
            return
        table = Table(title="Billing Rates", border_style="accent", header_style="accent")
        table.add_column("Weight (kg)", justify="right", style="title")
        table.add_column(f"Cost ({self.currency})", justify="right", style="success")
        for r in rates:
            table.add_row(str(r.weight_kg), f"{r.cost:,.2f}")
        self.console.print(table)

    def show_agents(self, agents: Sequence[CourierAgent], city: str) -> None:
        if not agents:
            self.empty_state(
                f"No courier agents found in '{city}'.",
                "Try another city, or check the spelling.",
            )
            return
        table = Table(
            title=f"Courier Agents in {city}", border_style="accent", header_style="accent"
        )
        table.add_column("City", style="muted")
        table.add_column("Agent", style="title")
        table.add_column("Mobile")
        for a in agents:
            table.add_row(a.city, a.name, a.mobile)
        self.console.print(table)
