"""File helpers for the Helpdesk Write and Modify lab."""

import json
from pathlib import Path

from models import Ticket


def load_tickets(file_path: Path) -> list[Ticket]:
    """Load ticket objects from a JSON file."""
    try:
        with file_path.open("r", encoding="utf-8") as ticket_file:
            payload = json.load(ticket_file)
    except FileNotFoundError:
        return []

    # This handling is incomplete. Read the failing test and traceback to find the problem.
    return [Ticket(**ticket_data) for ticket_data in payload["tickets"]]


def save_tickets(file_path: Path, tickets: list[Ticket]) -> None:
    """Save ticket objects to JSON using the standard library."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "tickets": [
            {
                "id": ticket.id,
                "title": ticket.title,
                "description": ticket.description,
                "priority": ticket.priority,
                "category": ticket.category,
                "status": ticket.status,
                "assigned_to": ticket.assigned_to,
                "labels": ticket.labels,
            }
            for ticket in tickets
        ]
    }
    with file_path.open("w", encoding="utf-8") as ticket_file:
        json.dump(payload, ticket_file, indent=2)
