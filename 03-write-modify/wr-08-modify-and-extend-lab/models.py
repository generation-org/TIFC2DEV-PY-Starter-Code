"""Ticket model for the Helpdesk Write and Modify lab."""

from dataclasses import dataclass, field


class EmptyLabelError(ValueError):
    """Raised when a ticket label is empty."""


@dataclass
class Ticket:
    """Represent one Helpdesk ticket."""

    id: int
    title: str
    description: str
    priority: str
    category: str
    status: str = "New"
    assigned_to: str = "Unassigned"
    labels: list[str] = field(default_factory=list)

    def add_label(self, label: str) -> bool:
        """Add one clean, unique label and report whether it was added.

        Written specification:
        - Remove spaces before and after the label.
        - Store the label in lowercase.
        - Raise EmptyLabelError if the cleaned label is empty.
        - Do not add a duplicate label.
        - Return True when a label is added.
        - Return False when the label already exists.
        """
        # TODO: Implement this method from the written specification.
        raise NotImplementedError("Complete Ticket.add_label()")
