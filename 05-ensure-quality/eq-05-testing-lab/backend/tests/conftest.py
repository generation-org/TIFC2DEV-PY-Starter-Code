import pytest
from flask_jwt_extended import create_access_token

from app import create_app
from app.extensions import db
from app.models.ticket import Ticket
from app.models.user import User


@pytest.fixture()
def app():
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "JWT_SECRET_KEY": "eq05-test-secret-key-0123456789abcdef",
        }
    )

    with app.app_context():
        db.drop_all()
        db.create_all()

        user = User(username="agent1", password_hash="placeholder")
        user.set_password("Password123!")
        db.session.add(user)
        db.session.flush()

        ticket = Ticket(title="VPN access request", status="New", created_by_id=user.id)
        db.session.add(ticket)
        db.session.commit()

    yield app

    with app.app_context():
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def ticket_id(app):
    with app.app_context():
        return Ticket.query.one().id


@pytest.fixture()
def auth_headers(app):
    with app.app_context():
        user = User.query.filter_by(username="agent1").one()
        token = create_access_token(identity=str(user.id))
    return {"Authorization": f"Bearer {token}"}
