# social_media.py
# All three functions meet their specification in social_media_spec.txt.


def format_username(username):
    """
    Format a username by stripping surrounding whitespace and converting
    to lowercase.

    Returns the formatted string.
    Raises ValueError if username is an empty string or contains only whitespace.
    """
    if not username or not username.strip():
        raise ValueError("username cannot be empty or whitespace-only")
    return username.strip().lower()


def count_likes(posts, username):
    """
    Return the total number of likes across all posts authored by username.

    posts:    list of dicts with keys 'author' (str) and 'likes' (int).
    username: the author's username (str).

    Returns 0 if the username has no posts in the list.
    Raises TypeError  if posts is not a list.
    Raises ValueError if username is an empty string.
    """
    if not isinstance(posts, list):
        raise TypeError("posts must be a list")
    if not username:
        raise ValueError("username cannot be empty")
    return sum(post.get("likes", 0) for post in posts if post.get("author") == username)


def filter_posts(posts, keyword):
    """
    Return all posts whose body contains keyword.
    Matching is case-insensitive.

    posts:   list of dicts with keys 'body' (str) and 'author' (str).
    keyword: the search term (str).

    Returns an empty list if no posts match.
    Raises ValueError if keyword is an empty string.
    Raises TypeError  if keyword is not a string.
    """
    if not isinstance(keyword, str):
        raise TypeError("keyword must be a string")
    if not keyword:
        raise ValueError("keyword cannot be empty")
    return [post for post in posts if keyword.lower() in post.get("body", "").lower()]
