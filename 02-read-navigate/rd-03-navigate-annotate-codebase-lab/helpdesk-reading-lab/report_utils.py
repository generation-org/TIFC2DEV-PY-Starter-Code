"""Functions for summarising and formatting Helpdesk queue data."""

from typing import Any

from ticket_service import get_ticket_owner


def build_queue_summary(
    tickets: list[dict[str, Any]],
    **context: Any,
) -> dict[str, Any]:
    """Build summary data for a filtered Helpdesk queue."""
    queue_name = context.get("queue_name", "All")
    requested_priority = context.get("requested_priority", "all")

    ticket_lines: list[str] = []
    assigned_count = 0

    for ticket in tickets:
        owner = get_ticket_owner(ticket)
        if owner != "Unassigned":
            assigned_count += 1

        ticket_lines.append(
            _format_ticket_line(
                ticket,
                owner=owner,
            )
        )

    return {
        "queue_name": queue_name,
        "requested_priority": requested_priority,
        "ticket_count": len(tickets),
        "assigned_count": assigned_count,
        "unassigned_count": len(tickets) - assigned_count,
        "ticket_lines": ticket_lines,
    }


def _format_ticket_line(
    ticket: dict[str, Any],
    **display_options: Any,
) -> str:
    """Format one ticket for the terminal report."""
    owner = display_options.get("owner", "Unassigned")
    labels = ", ".join(ticket.get("labels", [])) or "none"

    return (
        f"#{ticket['id']} | {ticket['title']} | "
        f"{ticket['priority']} | {ticket['status']} | "
        f"Owner: {owner} | Labels: {labels}"
    )


def format_queue_report(summary: dict[str, Any]) -> str:
    """Convert queue summary data into a readable report."""
    heading = (
        f"HELPDESK QUEUE: {summary['queue_name']} "
        f"({summary['requested_priority']} priority)"
    )
    divider = "=" * len(heading)

    lines = [
        heading,
        divider,
        f"Tickets found: {summary['ticket_count']}",
        f"Assigned: {summary['assigned_count']}",
        f"Unassigned: {summary['unassigned_count']}",
        "",
    ]

    if summary["ticket_lines"]:
        lines.extend(summary["ticket_lines"])
    else:
        lines.append("No tickets matched the requested queue.")

    return "\n".join(lines)
