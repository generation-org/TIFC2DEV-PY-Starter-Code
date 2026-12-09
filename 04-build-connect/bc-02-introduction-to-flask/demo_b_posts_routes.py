# demo_b_posts_routes.py
# PY-BC-02 | Content: Add Post Routes and Test Responses
#
# Built in two increments during the code-along:
#   Increment 1 — /posts        (collection route, returns all posts)
#   Increment 2 — /posts/<id>   (parameterised route, returns one post or 404)
#
# After each increment, open the route in the browser before adding the next.
# For /posts/999: the lookup leaves `post` as None → 404 response.
#
# curl demos (keep under 5 minutes total):
#   curl -i http://localhost:5000/posts/1     → 200 + JSON object
#   curl -i http://localhost:5000/posts/999   → 404 + error dict

from flask import Flask

app = Flask(__name__)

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


app.run(debug=True)
