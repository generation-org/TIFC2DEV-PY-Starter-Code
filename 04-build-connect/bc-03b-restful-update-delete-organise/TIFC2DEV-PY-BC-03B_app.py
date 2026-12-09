# TIFC2DEV-PY-BC-03B_app.py
# Learner working file: Read and Create end state
#
# This file reflects the end state of Read and Create:
#   GET  /posts                : returns all posts
#   GET  /posts/<int:post_id>  : returns one post or 404
#   POST /posts                : validates body, creates post, returns 201
#
# If you followed along in Read and Create, your own app.py should match this.
# Use this as a catch-up starter if you fell behind.
#
# What this session adds:
#   PUT    /posts/<int:post_id> : partial update using data.get(field, existing)
#   DELETE /posts/<int:post_id> : removes post, returns confirmation + 200

from flask import Flask, request

app = Flask(__name__)

posts = [
    {"id": 1, "username": "priya", "content": "Learning Flask"},
    {"id": 2, "username": "sam",   "content": "Building an API"},
]


@app.route('/posts')
def get_posts():
    return posts


@app.route('/posts/<int:post_id>')
def get_post(post_id):
    post = None
    for candidate in posts:
        if candidate["id"] == post_id:
            post = candidate
            break
    if post is None:
        return {"error": "Post not found"}, 404
    return post


@app.route('/posts', methods=['POST'])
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


# --- Add PUT and DELETE routes below this line --------------------------------


app.run(debug=True)
