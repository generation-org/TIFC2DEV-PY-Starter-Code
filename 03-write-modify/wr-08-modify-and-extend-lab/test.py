"""Marking tests for the Helpdesk Write and Modify lab."""

import pytest

from models import EmptyLabelError, Ticket
from services.ticket_service import InvalidStatusTransitionError, move_ticket_status
from ticket_utils import load_tickets


def make_ticket(**changes):
    values = {
        "id": 201,
        "title": "Cannot access payroll portal",
        "description": "The user sees an access denied message.",
        "priority": "high",
        "category": "Access",
        "status": "New",
        "assigned_to": "Unassigned",
        "labels": [],
    }
    values.update(changes)
    return Ticket(**values)


def test_add_label_cleans_and_avoids_duplicates():
    ticket = make_ticket()

    assert ticket.add_label("  Urgent  ") is True
    assert ticket.add_label("urgent") is False
    assert ticket.labels == ["urgent"]


def test_add_label_rejects_empty_text():
    ticket = make_ticket()

    with pytest.raises(EmptyLabelError):
        ticket.add_label("   ")


def test_move_ticket_status_rejects_invalid_workflow_jump():
    ticket = make_ticket(status="New")

    with pytest.raises(InvalidStatusTransitionError):
        move_ticket_status(ticket, "Closed")

    assert ticket.status == "New"


def test_load_tickets_handles_malformed_json(tmp_path):
    broken_file = tmp_path / "tickets.json"
    broken_file.write_text('{"tickets": [', encoding="utf-8")

    assert load_tickets(broken_file) == []


def test_move_ticket_status_allows_valid_transition():
    ticket = make_ticket(status="New")

    result = move_ticket_status(ticket, "Triaged")

    assert result.status == "Triaged"
    assert ticket.status == "Triaged"


def test_load_tickets_reads_valid_file(tmp_path):
    good_file = tmp_path / "tickets.json"
    good_file.write_text(
        '{"tickets": [{"id": 1, "title": "T", "description": "D",'
        ' "priority": "high", "category": "Access"}]}',
        encoding="utf-8",
    )

    tickets = load_tickets(good_file)

    assert len(tickets) == 1
    assert tickets[0].id == 1
    assert tickets[0].status == "New"
