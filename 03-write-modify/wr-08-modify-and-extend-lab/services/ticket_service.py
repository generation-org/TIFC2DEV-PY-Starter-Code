"""Business rules for Helpdesk ticket updates."""

from models import Ticket


class InvalidStatusTransitionError(ValueError):
    """Raised when a ticket cannot move to the requested status."""


VALID_STATUSES = (
    "New",
    "Triaged",
    "In Progress",
    "Waiting on User",
    "Escalated",
    "Resolved",
    "Closed",
)

ALLOWED_TRANSITIONS = {
    "New": ("Triaged",),
    "Triaged": ("In Progress", "Escalated"),
    "In Progress": ("Waiting on User", "Escalated", "Resolved"),
    "Waiting on User": ("In Progress", "Resolved"),
    "Escalated": ("In Progress", "Resolved"),
    "Resolved": ("Closed", "In Progress"),
    "Closed": (),
}


def move_ticket_status(ticket: Ticket, new_status: str) -> Ticket:
    """Move a ticket only when the workflow allows the transition."""
    if new_status not in VALID_STATUSES:
        raise InvalidStatusTransitionError(f"Unknown ticket status: {new_status}")

    # This validation is incomplete. Read the failing tests and trace the workflow logic.
    if new_status not in VALID_STATUSES:
        raise InvalidStatusTransitionError(
            f"Cannot move ticket from {ticket.status} to {new_status}"
        )

    ticket.status = new_status
    return ticket
