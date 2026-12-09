# Add these imports when you begin writing database-state assertions:
# from app.extensions import db
# from app.models.ticket import Ticket


def test_list_tickets_returns_seeded_ticket(client):
    """Reference test: demonstrates Arrange, Act, Assert for a read endpoint."""
    # Arrange is completed by the client fixture and seeded database.

    # Act
    response = client.get("/api/tickets")

    # Assert
    assert response.status_code == 200
    body = response.get_json()
    assert len(body) == 1
    assert body[0]["title"] == "VPN access request"
    assert body[0]["status"] == "New"


# TODO 1: Write the happy-path update test.
# TODO 2: Write the invalid-status test and verify saved database state.
# TODO 3: Write the missing-ticket error-path test.
# TODO 4: Write the missing-token security test and verify saved database state.
# TODO 5: Add the missing-ticket regression test with an empty JSON body.
