from flask import Flask, request
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    get_jwt_identity,
    jwt_required,
)
from flask_cors import CORS
from werkzeug.security import check_password_hash
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")

jwt = JWTManager(app)

# Demo account. The hash below is for the password "password123".
users = [
    {
        "id": 1,
        "username": "amara",
        "password_hash": "scrypt:32768:8:1$1f6kQwd0OxsVVcH6$409aa7ca259cb76849745e1eb59e372d7a86b20893959dbc348c582b4c1fa5d7491c202b517d6fde5cb716864dfd3fae0cde242ca5c21ff04554738ebd56967d",
    }
]

posts = [
    {"id": 1, "author": "tomas", "content": "First day on the platform!"},
    {"id": 2, "author": "leilani", "content": "Anyone up for a study group?"},
]


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    if not data or not data.get("username") or not data.get("password"):
        return {"error": "invalid credentials"}, 401

    user = next((u for u in users if u["username"] == data["username"]), None)

    if not user or not check_password_hash(user["password_hash"], data["password"]):
        return {"error": "invalid credentials"}, 401

    access_token = create_access_token(identity=user["username"])
    return {"access_token": access_token}, 200


@app.route("/posts", methods=["GET"])
def get_posts():
    # Public: anyone can read.
    return {"posts": posts}, 200


@app.route("/posts", methods=["POST"])
@jwt_required()
def create_post():
    # Protected: only logged-in users can write.
    data = request.get_json(silent=True)

    if not data or not data.get("content"):
        return {"error": "content is required"}, 400

    new_post = {
        "id": len(posts) + 1,
        "author": get_jwt_identity(),
        "content": data["content"],
    }
    posts.append(new_post)
    return new_post, 201


if __name__ == "__main__":
    app.run(port=5000, debug=True)
