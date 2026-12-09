# conftest.py
# Shared pytest fixtures for EQ-02.
#
# Fixtures
#   app         — Flask app in test mode with a fresh in-memory SQLite database,
#                 seeded with two users: usera / test-pass and userb / test-pass.
#   client      — unauthenticated test client (no Authorization header).
#   auth_client — test client logged in as usera; every request carries usera's
#                 JWT token automatically.
#
# Both client and auth_client are independent instances so a test that takes
# both can use client to act as userb (by passing explicit headers) while
# auth_client acts as usera throughout.

import pytest
from werkzeug.security import generate_password_hash
from app import app as flask_app, db, User


@pytest.fixture
def app():
    flask_app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "JWT_SECRET_KEY": "test-secret",
    })
    with flask_app.app_context():
        db.create_all()
        usera = User(
            username="usera",
            password_hash=generate_password_hash("test-pass"),
        )
        userb = User(
            username="userb",
            password_hash=generate_password_hash("test-pass"),
        )
        db.session.add_all([usera, userb])
        db.session.commit()
        yield flask_app
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def auth_client(app):
    c = app.test_client()
    response = c.post("/login", json={"username": "usera", "password": "test-pass"})
    token = response.get_json()["access_token"]
    c.environ_base["HTTP_AUTHORIZATION"] = f"Bearer {token}"
    return c
