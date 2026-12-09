from flask import Flask, jsonify
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

DATABASE_URI = os.getenv("DATABASE_URI")
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

posts = [
    {"id": 1, "author": "tomas", "content": "First day on the platform!"},
    {"id": 2, "author": "leilani", "content": "Anyone up for a study group?"},
    {"id": 3, "author": "kenji", "content": "Just shipped my first API"},
]


@app.route("/posts", methods=["GET"])
def get_posts():
    return jsonify({"posts": posts}), 200


if __name__ == "__main__":
    app.run(port=5000, debug=True)
