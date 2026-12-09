from pathlib import Path

from flask import Flask

from app.extensions import db, jwt


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    default_db = Path(app.instance_path) / "helpdesk.db"
    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{default_db}",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        JWT_SECRET_KEY="development-only-secret-key-0123456789",
    )
    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    jwt.init_app(app)

    from app.routes.auth_routes import auth_bp
    from app.routes.ticket_routes import ticket_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(ticket_bp)

    with app.app_context():
        db.create_all()

    return app
