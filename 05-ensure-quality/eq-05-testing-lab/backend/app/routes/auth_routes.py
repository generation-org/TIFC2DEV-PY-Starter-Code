from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token

from app.models.user import User

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    user = User.query.filter_by(username=data.get("username")).first()
    if user is None or not user.check_password(data.get("password", "")):
        return jsonify({"error": "Invalid username or password."}), 401
    return jsonify({"access_token": create_access_token(identity=str(user.id))}), 200
