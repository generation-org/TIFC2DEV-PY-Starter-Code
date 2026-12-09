# app.py
# PY-BC-02 | Learner working file
#
# This file reflects the end state of both code-alongs:
#   Content: Set Up          → /hello route
#   Content: Post Routes     → posts fixture + /posts and /posts/<id> routes
#
# If you have been following the code-along your own file should look like this.
# Use this as a catch-up starter if you fell behind.
#
# Next steps (Practice: Build and Test User Routes):
#   1. Add the users list provided by the instructor above app.run(debug=True).
#   2. Add /users and /users/<int:user_id> routes following the posts pattern.
#   3. Test all three: /users  |  /users/1  |  /users/999
#
# Assessment:
#   Add a /profiles/<int:profile_id> route that returns the matching user or 404.

from flask import Flask

app = Flask(__name__)


@app.route('/hello')
def hello():
    return {"message": "Hello"}


posts = [
    {"id": 1, "username": "priya", "content": "Learning Flask"},
    {"id": 2, "username": "sam", "content": "Building an API"},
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


# --- Add users list and routes below this line --------------------------------


app.run(debug=True)
