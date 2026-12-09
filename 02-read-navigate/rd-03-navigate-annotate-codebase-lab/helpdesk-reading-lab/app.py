"""Entry point for the Helpdesk reading lab application."""

from pathlib import Path

from report_utils import build_queue_summary, format_queue_report
from ticket_service import filter_tickets, load_tickets, sort_tickets

DATA_FILE = Path(__file__).parent / "data" / "tickets.json"
TARGET_QUEUE = "Access"
TARGET_PRIORITY = "high"


def display_report(report: str) -> None:
    """Print a completed queue report to the terminal."""
    print(report)


def main() -> None:
    """Load ticket data and produce the requested Helpdesk queue report."""
    tickets = load_tickets(DATA_FILE)

    queue_tickets = filter_tickets(
        tickets,
        category=TARGET_QUEUE,
        priority=TARGET_PRIORITY,
        include_closed=False,
    )

    ordered_tickets = sort_tickets(queue_tickets)
    summary = build_queue_summary(
        ordered_tickets,
        queue_name=TARGET_QUEUE,
        requested_priority=TARGET_PRIORITY,
    )
    report = format_queue_report(summary)
    display_report(report)


if __name__ == "__main__":
    main()
