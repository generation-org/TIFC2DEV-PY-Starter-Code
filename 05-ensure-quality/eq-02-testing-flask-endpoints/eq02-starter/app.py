# app.py
# PY-EQ-02 | Social Media API — EQ-02 starter state
#
# BC-06a–BC-07 end state, built on top of BC-03a/b:
#   BC-06a — SQLAlchemy model definitions (User, Post) with primary key and FK
#   BC-06b — ORM-backed CRUD routes replacing in-memory list
#   BC-07  — JWT auth: signup/login, @jwt_required() on DELETE, ownership check
#
# Routes
#   POST   /login              — returns a JWT access token
#   GET    /posts              — returns all posts (open)
#   POST   /posts              — creates a post (open; username from body)
#   DELETE /posts/<id>         — deletes a post (JWT required; owner only)

from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, get_jwt_identity
)
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///posts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'dev-secret-key'

db = SQLAlchemy(app)
jwt = JWTManager(app)


# ── Models ────────────────────────────────────────────────────────────────────

class User(db.Model):
    id            = db.Column(db.Integer, primary_key=True)
    username      = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)


class Post(db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    content  = db.Column(db.String(280), nullable=False)
    username = db.Column(db.String(80), nullable=False)
    # user_id links to the User who created the post; None if posted without auth
    user_id  = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)


# ── Auth ──────────────────────────────────────────────────────────────────────

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json(silent=True)
    if not data:
        return {"error": "No JSON body received"}, 400
    if "username" not in data or "password" not in data:
        return {"error": "username and password are required"}, 400
    user = User.query.filter_by(username=data["username"]).first()
    if not user or not check_password_hash(user.password_hash, data["password"]):
        return {"error": "Invalid credentials"}, 401
    token = create_access_token(identity=str(user.id))
    return {"access_token": token}, 200


# ── Posts ─────────────────────────────────────────────────────────────────────

@app.route('/posts', methods=['GET'])
def get_posts():
    posts = Post.query.all()
    return [{"id": p.id, "content": p.content, "username": p.username}
            for p in posts], 200


@app.route('/posts', methods=['POST'])
def create_post():
    data = request.get_json(silent=True)
    if not data:
        return {"error": "No JSON body received"}, 400
    if "content" not in data:
        return {"error": "content is required"}, 400
    if "username" not in data:
        return {"error": "username is required"}, 400
    user = User.query.filter_by(username=data["username"]).first()
    post = Post(
        content=data["content"],
        username=data["username"],
        user_id=user.id if user else None,
    )
    db.session.add(post)
    db.session.commit()
    return {"id": post.id, "content": post.content, "username": post.username}, 201


@app.route('/posts/<int:post_id>', methods=['DELETE'])
@jwt_required()
def delete_post(post_id):
    current_user_id = int(get_jwt_identity())
    post = db.session.get(Post, post_id)
    if post is None:
        return {"error": "Post not found"}, 404
    if post.user_id != current_user_id:
        return {"error": "Forbidden"}, 403
    db.session.delete(post)
    db.session.commit()
    return {"message": f"Post {post_id} deleted"}, 200


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
