# posts.py
# Blueprints: post routes module
#
# This file is one half of the pre-split starter project.
# Drop it into the chat alongside TIFC2DEV-PY-BC-03B_app_blueprint.py as the
# fallback if a learner's Blueprint refactor breaks their server.
#
# All four CRUD routes for /posts live here behind posts_bp.
# This file does NOT import the app object. That is what prevents the
# circular import error. The Blueprint is registered by TIFC2DEV-PY-BC-03B_app_blueprint.py.
# The posts list lives here too: it moves with the routes that use it.
#
# To run: use TIFC2DEV-PY-BC-03B_app_blueprint.py, not this file directly.

from flask import Blueprint, request

posts_bp = Blueprint('posts', __name__)

posts = [
    {"id": 1, "username": "priya", "content": "Learning Flask"},
    {"id": 2, "username": "sam",   "content": "Building an API"},
]


@posts_bp.route('/posts')
def get_posts():
    return posts


@posts_bp.route('/posts/<int:post_id>')
def get_post(post_id):
    post = None
    for candidate in posts:
        if candidate["id"] == post_id:
            post = candidate
            break
    if post is None:
        return {"error": "Post not found"}, 404
    return post


@posts_bp.route('/posts', methods=['POST'])
def create_post():
    data = request.get_json(silent=True)
    if not data:
        return {"error": "No JSON body received"}, 400
    if "content" not in data:
        return {"error": "content is required"}, 400
    if "username" not in data:
        return {"error": "username is required"}, 400
    new_post = {
        "id": len(posts) + 1,
        "content": data["content"],
        "username":  data["username"],
    }
    posts.append(new_post)
    return new_post, 201


@posts_bp.route('/posts/<int:post_id>', methods=['PUT', 'PATCH'])
def update_post(post_id):
    data = request.get_json(silent=True)
    if not data:
        return {"error": "No JSON body received"}, 400
    post = None
    for candidate in posts:
        if candidate["id"] == post_id:
            post = candidate
            break
    if post is None:
        return {"error": "Post not found"}, 404
    post["content"] = data.get("content", post["content"])
    post["username"]  = data.get("username",  post["username"])
    return post, 200


@posts_bp.route('/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    post = None
    for candidate in posts:
        if candidate["id"] == post_id:
            post = candidate
            break
    if post is None:
        return {"error": "Post not found"}, 404
    posts.remove(post)
    return {"message": f"Post {post_id} deleted"}, 200
