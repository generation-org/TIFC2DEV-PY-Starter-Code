import json


def load_posts(path="data/posts.json"):
    """Load and return post records from a JSON file."""
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def calculate_totals(posts):
    """Return total posts, likes, comments, and shares."""
    return {
        "posts": len(posts),
        "likes": sum(post["likes"] for post in posts),
        "comments": sum(post["comments"] for post in posts),
        "shares": sum(post["shares"] for post in posts),
    }
