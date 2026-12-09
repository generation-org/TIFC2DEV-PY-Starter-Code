from flask import Flask

app = Flask(__name__)


posts = [
    {
        "id": 1,
        "author": "Priya",
        "content": "Learning Flask authentication!",
        "likes": 5,
    },
    {
        "id": 2,
        "author": "Alex",
        "content": "Building my first API.",
        "likes": 3,
    },
]


@app.route("/posts", methods=["GET"])
def get_posts():
    return {"posts": posts}, 200


@app.route("/posts/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    post = next((post for post in posts if post["id"] == post_id), None)

    if not post:
        return {"error": "Post not found"}, 404

    posts.remove(post)
    return {"message": "Post deleted"}, 200


if __name__ == "__main__":
    app.run(debug=True)