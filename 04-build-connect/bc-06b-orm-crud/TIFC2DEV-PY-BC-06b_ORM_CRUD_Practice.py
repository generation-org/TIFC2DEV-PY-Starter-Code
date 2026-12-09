from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///social_media.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(80), nullable=False)
    content = db.Column(db.Text, nullable=False)
    likes = db.Column(db.Integer, default=0)

    # TODO: Add a to_dict() method that returns the post data as a dictionary


# Starter data is intentionally kept in a Python list.
# Learners will replace this storage with SQLAlchemy ORM operations.
posts = [
    {"id": 1, "author": "priya", "content": "Just joined!", "likes": 0},
    {"id": 2, "author": "sam", "content": "Learning SQLAlchemy.", "likes": 3},
    {"id": 3, "author": "maya", "content": "Building my first API.", "likes": 5},
]


@app.route("/posts", methods=["GET"])
def get_posts():
    # TODO: Replace the list with Post.query.all()
    # TODO: Convert each Post object with to_dict()
    return {"posts": posts}, 200


@app.route("/posts/<int:post_id>", methods=["GET"])
def get_post(post_id):
    # TODO: Replace the list lookup with Post.query.get(post_id)
    # TODO: Return {"error": "Post not found"}, 404 when no post exists
    # TODO: Return post.to_dict(), 200 when the post exists
    for post in posts:
        if post["id"] == post_id:
            return post, 200

    return {"error": "Post not found"}, 404


@app.route("/posts", methods=["POST"])
def create_post():
    data = request.get_json(silent=True)

    if not data or "content" not in data or "author" not in data:
        return {"error": "content and author are required"}, 400

    # TODO: Build a Post with keyword arguments
    # TODO: Add it to db.session
    # TODO: Commit inside a try block
    # TODO: Roll back and return an error response if the database write fails
    return {"message": "TODO: convert this route"}, 501


@app.route("/posts/<int:post_id>", methods=["PUT"])
def update_post(post_id):
    # TODO: Query the Post with get_or_404()
    # TODO: Get the request JSON
    # TODO: Update content and author with data.get() defaults
    # TODO: Commit inside a try block and roll back if the database write fails
    # TODO: Return post.to_dict(), 200
    return {"message": "TODO: convert this route"}, 501


@app.route("/posts/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    # TODO: Query the Post with get_or_404()
    # TODO: Delete the object from db.session
    # TODO: Commit inside a try block and roll back if the database write fails
    # TODO: Return the confirmation message with 200
    return {"message": "TODO: convert this route"}, 501


if __name__ == "__main__":
    app.run(debug=True)