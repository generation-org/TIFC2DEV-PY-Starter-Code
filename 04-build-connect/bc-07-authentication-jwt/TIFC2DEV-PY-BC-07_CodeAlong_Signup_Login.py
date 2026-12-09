import os

from dotenv import load_dotenv
from flask import Flask, request
from flask_jwt_extended import JWTManager, create_access_token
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
    # Read the JSON request body safely.
    data = request.get_json(silent=True)

    # TODO 1: Validate that username and password were provided.
    # Return the error message from the instructor version with status 400.

    username = data["username"]
    password = data["password"]

    # Check whether the username is already registered.
    existing_user = User.query.filter_by(username=username).first()

    if existing_user:
        return {"error": "username already exists"}, 409

    # TODO 2: Hash the password before storing it.
    # The raw password should never be saved to the database.

    # TODO 3: Create a User using the username and hashed password.

    # TODO 4: Save the new user using the SQLAlchemy session.

    # TODO 5: Return the new user's public information with status 201.

    pass
@app.route("/login", methods=["POST"])
def login():
    # TODO 6: Read the JSON request body safely.

    # TODO 7: Validate that username and password were provided.
    # Return {"error": "invalid credentials"} with status 401 if validation fails.

    # TODO 8: Find the user by username.

    # TODO 9: Check the supplied password against the stored password hash.
    # Return the same generic error with status 401 if the check fails.

    # TODO 10: Create an access token containing the user's ID.

    # TODO 11: Return the access token with status 200.

    pass
@app.route("/posts", methods=["GET"])
def get_posts():
    posts = Post.query.all()
    return {"posts": [post.to_dict() for post in posts]}, 200


@app.route("/posts/<int:post_id>", methods=["GET"])
def get_post(post_id):
    post = db.get_or_404(Post, post_id)
    return post.to_dict(), 200


@app.route("/posts/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    post = db.get_or_404(Post, post_id)

    db.session.delete(post)
    db.session.commit()

    return {"message": "Post deleted"}, 200


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)