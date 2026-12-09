"""Functions for loading, filtering, and ordering Helpdesk tickets."""

import json
from pathlib import Path
from typing import Any

PRIORITY_ORDER = {
    "high": 1,
    "medium": 2,
    "low": 3,
}


def load_tickets(file_path: Path) -> list[dict[str, Any]]:
    """Load ticket records from a JSON file."""
    try:
        with file_path.open("r", encoding="utf-8") as ticket_file:
            data = json.load(ticket_file)
    except FileNotFoundError:
        print(f"Ticket data file was not found: {file_path}")
        return []
    except json.JSONDecodeError:
        print(f"Ticket data file contains invalid JSON: {file_path}")
        return []

    return data["tickets"]


def filter_tickets(
    tickets: list[dict[str, Any]],
    **filters: Any,
) -> list[dict[str, Any]]:
    """Return tickets that match the requested queue filters."""
    category = filters.get("category")
    priority = filters.get("priority")
    include_closed = filters.get("include_closed", False)

    matching_tickets = [
        ticket
        for ticket in tickets
        if _matches_queue(
            ticket,
            category=category,
            priority=priority,
            include_closed=include_closed,
        )
    ]

    return matching_tickets


def _matches_queue(
    ticket: dict[str, Any],
    category: str | None,
    priority: str | None,
    include_closed: bool,
) -> bool:
    """Check whether one ticket belongs in the requested queue."""
    if not include_closed and ticket["status"] == "Closed":
        return False

    if category and ticket["category"].casefold() != category.casefold():
        return False

    if priority and ticket["priority"] != priority.title():
        return False

    return True


def sort_tickets(tickets: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sort tickets by priority and then by ticket ID."""
    return sorted(
        tickets,
        key=lambda ticket: (
            PRIORITY_ORDER.get(ticket["priority"], 99),
            ticket["id"],
        ),
    )


def get_ticket_owner(ticket: dict[str, Any]) -> str:
    """Return the assigned agent or a fallback label."""
    return ticket.get("assigned_to", "Unassigned")
