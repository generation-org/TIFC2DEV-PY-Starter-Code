# eq03_posts_debug.py
# Practice file for TIFC2DEV-PY-EQ-03 — Build your Debugging Skills.
#
# Requires sample_posts.py (from PY-EQ-01) in the same directory.
# Run:   python eq03_posts_debug.py
# Tests: pytest test_eq03.py -v

from sample_posts import POSTS


# ── Bug One ───────────────────────────────────────────────────────────────────

def summarise_author(posts, author):
    """
    Return a summary dict for a specific author.

    Keys returned:
      post_count  — number of posts by this author in the list
      total_likes — sum of likes across all their posts
      avg_likes   — average likes per post for this author

    posts  — list of dicts with keys 'author' (str) and 'likes' (int)
    author — the author's username to summarise (str)
    """
    author_posts = [p for p in posts if p["author"] == author]
    total_likes  = sum(p["likes"] for p in author_posts)
    avg_likes    = total_likes / len(posts)
    return {
        "post_count":  len(author_posts),
        "total_likes": total_likes,
        "avg_likes":   avg_likes,
    }


# ── Bug Two ───────────────────────────────────────────────────────────────────

def get_author_rank(posts, author):
    """
    Return the 1-indexed rank of an author when all authors are ordered
    by total likes, highest first.  Rank 1 = most likes.

    posts  — list of dicts with keys 'author' (str) and 'likes' (int)
    author — the author's username to rank (str)

    Returns None if the author has no posts in the list.
    """
    author_likes = {}
    for p in posts:
        author_likes[p["author"]] = author_likes.get(p["author"], 0) + p["likes"]

    sorted_authors = sorted(
        author_likes.items(),
        key=lambda x: x[1]
    )

    for rank, (name, _) in enumerate(sorted_authors, start=1):
        if name == author:
            return rank
    return None


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("-- summarise_author -----------------------------------------")
    result = summarise_author(POSTS, "diego")
    print(f"  post_count : {result['post_count']}")
    print(f"  total_likes: {result['total_likes']}")
    print(f"  avg_likes  : {result['avg_likes']}")
    assert result["avg_likes"] == 10.0, (
        f"Expected avg_likes to be 10.0, got {result['avg_likes']}"
    )

    print()
    print("-- get_author_rank  (rank 1 = most likes) -------------------")
    for name in ["diego", "priya", "sara"]:
        rank = get_author_rank(POSTS, name)
        print(f"  {name}: rank {rank}")
