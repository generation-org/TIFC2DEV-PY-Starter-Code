# TIFC2DEV-PY-BC-03B_naive_put.py
# Code-along: the partial-update trap (demonstration file)
#
# Show this file BEFORE TIFC2DEV-PY-BC-03B_put_delete.py to demonstrate the two broken
# patterns. Narrate the steps below, then replace with the safe version.
#
# Step 1 — Run Version A. Send this PUT body to /posts/1:
#   {"content": "Updated post"}   (username field deliberately omitted)
#   Result: KeyError, so Flask returns 500 Internal Server Error.
#   Ask learners: "What happened to username?"
#
# Step 2 — Comment out Version A, uncomment Version B. Restart. Same request.
#   Result: 200 returned, but the response body shows "username": null.
#   The field was wiped silently: no crash, no error, wrong data.
#   Ask learners: "Which bug is harder to catch?"
#
# Step 3 — Open TIFC2DEV-PY-BC-03B_put_delete.py and show the safe pattern:
#   data.get("username", post["username"])   uses the existing value as the default.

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


# --- VERSION A: bracket access: loud KeyError crash -------------------------
# Send {"content": "Updated post"} (no username).
# Flask returns 500 because data["username"] raises KeyError.
# Obvious, but only because Python shouted.

@app.route('/posts/<int:post_id>', methods=['PUT'])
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
    post["content"] = data["content"]   # KeyError if 'content' missing from request
    post["username"]  = data["username"]    # KeyError if 'username' missing from request
    return post, 200


# --- VERSION B: .get() without default: silent None wipe --------------------
# Comment out Version A above and uncomment this block. Same request body.
# Flask returns 200 with no error. But the response shows "username": null.
# The existing value was wiped with no warning. This is the dangerous one.
#
# @app.route('/posts/<int:post_id>', methods=['PUT'])
# def update_post(post_id):
#     data = request.get_json(silent=True)
#     if not data:
#         return {"error": "No JSON body received"}, 400
#     post = None
#     for candidate in posts:
#         if candidate["id"] == post_id:
#             post = candidate
#             break
#     if post is None:
#         return {"error": "Post not found"}, 404
#     post["content"] = data.get("content")   # None if key missing, no crash
#     post["username"]  = data.get("username")    # None if key missing, no crash
#     return post, 200                        # 200 returned, data already corrupted


app.run(debug=True)
