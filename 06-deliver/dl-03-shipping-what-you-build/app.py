import os

from dotenv import load_dotenv
from flask import Flask, jsonify

load_dotenv()

app = Flask(__name__)

app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
POSTS = [
    {"id": 1, "username": "amara", "content": "Hello from the live app", "likes": 12},
    {"id": 2, "username": "tomas", "content": "Deployed my first Flask app", "likes": 8},
    {"id": 3, "username": "hana", "content": "A slow first load is not a bug", "likes": 5},
]

@app.route("/posts")
def get_posts():
    return jsonify(POSTS)

@app.route("/")
def home():
    return jsonify({
        "message": "Social feed API is running!"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "ok"
    })


@app.route("/config-check")
def config_check():
    secret_key = app.config.get("JWT_SECRET_KEY")

    if not secret_key:
        raise RuntimeError("JWT_SECRET_KEY is not configured")

    return jsonify({
        "status": "ok",
        "message": "Environment variable is configured"
    })

if __name__ == "__main__":
    app.run(debug=True)