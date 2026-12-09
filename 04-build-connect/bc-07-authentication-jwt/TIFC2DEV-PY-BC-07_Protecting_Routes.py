import os

from dotenv import load_dotenv
from flask import Flask, request
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    # TODO 1: Import the decorator used to require a valid JWT.
    # This will let us protect routes that should only accept
    # authenticated requests.
    #
    # TODO 2: Import the function used to get the identity
    # stored inside the JWT.
)
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

load_dotenv()

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///social_media.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")

db = SQLAlchemy(app)
jwt = JWTManager(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    posts = db.relationship("Post", back_populates="user")

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
        }


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    likes = db.Column(db.Integer, default=0)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    user = db.relationship("User", back_populates="posts")

    def to_dict(self):
        return {
            "id": self.id,
            "content": self.content,
            "likes": self.likes,
            "user_id": self.user_id,
        }


@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True)

    if not data or not data.get("username") or not data.get("password"):
        return {"error": "username and password required"}, 400

    username = data["username"]
    password = data["password"]

    existing_user = User.query.filter_by(username=username).first()

    if existing_user:
        return {"error": "username already exists"}, 409

    hashed = generate_password_hash(password)

    user = User(
        username=username,
        password_hash=hashed,
    )

    db.session.add(user)
    db.session.commit()

    return user.to_dict(), 201


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    if not data or not data.get("username") or not data.get("password"):
        return {"error": "invalid credentials"}, 401

    user = User.query.filter_by(username=data["username"]).first()

    if not user or not check_password_hash(
        user.password_hash,
        data["password"],
    ):
        return {"error": "invalid credentials"}, 401

    access_token = create_access_token(identity=str(user.id))

    return {"access_token": access_token}, 200


@app.route("/posts", methods=["GET"])
def get_posts():
    posts = Post.query.all()
    return {"posts": [post.to_dict() for post in posts]}, 200


@app.route("/posts/<int:post_id>", methods=["GET"])
def get_post(post_id):
    post = db.get_or_404(Post, post_id)
    return post.to_dict(), 200


@app.route("/posts/<int:post_id>", methods=["DELETE"])
# TODO 3: Protect this route so that only requests with
# a valid JWT can reach the function.
#
# Remember: GET requests remain open in this lesson.
def delete_post(post_id):
    post = db.get_or_404(Post, post_id)

    # TODO 4: Get the authenticated user's ID from the JWT.
    #
    # The login endpoint stored the user's ID as the token identity.
    # get_jwt_identity() returns that value.
    #
    # TODO 5: Convert the identity to an integer so it can be
    # compared with post.user_id.
    #
    # Example variable name:
    # current_user_id = ...

    # TODO 6: Check whether the authenticated user owns this post.
    #
    # If the post belongs to a different user, return:
    # {"error": "You do not own this post"}, 403
    #
    # This is the authorisation check.
    # Authentication tells us who the user is.
    # Authorisation checks whether they can perform this action.

    db.session.delete(post)
    db.session.commit()

    return {"message": "Post deleted"}, 200


@app.route("/posts/<int:post_id>", methods=["PUT"])
# TODO 7: Protect this route with the same JWT requirement
# used for DELETE.
def update_post(post_id):
    post = db.get_or_404(Post, post_id)

    # TODO 8: Get the authenticated user's ID from the JWT
    # and convert it to an integer.

    # TODO 9: Check whether the authenticated user owns
    # this post.
    #
    # If they do not own it, return the same 403 response
    # used in DELETE.

    data = request.get_json(silent=True)

    if not data or "content" not in data:
        return {"error": "content required"}, 400

    post.content = data["content"]

    if "likes" in data:
        post.likes = data["likes"]

    db.session.commit()

    return post.to_dict(), 200


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)