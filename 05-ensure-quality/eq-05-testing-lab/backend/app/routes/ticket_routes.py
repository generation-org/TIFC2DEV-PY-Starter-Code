from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.extensions import db
from app.models.ticket import Ticket
from app.services.ticket_service import validate_status

ticket_bp = Blueprint("tickets", __name__, url_prefix="/api/tickets")


@ticket_bp.get("")
def list_tickets():
    return jsonify([ticket.to_dict() for ticket in Ticket.query.order_by(Ticket.id).all()]), 200


@ticket_bp.patch("/<int:ticket_id>")
@jwt_required()
def update_ticket(ticket_id):
    ticket = db.session.get(Ticket, ticket_id)
    data = request.get_json(silent=True) or {}

    if "status" in data:
        ticket.status = data["status"]
        db.session.commit()

        error = validate_status(data["status"])
        if error:
            return jsonify({"error": error}), 400

    return jsonify(ticket.to_dict()), 200
