import sqlite3

# Connect to the practice database.
# The seed script resets this practice database so every new attempt
# starts with the same sample data.
conn = sqlite3.connect("practice.db")

# Enable foreign-key enforcement for this connection.
conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

# Reset the practice database so each new attempt starts with the same
# clean set of posts and comments.
cursor.execute("DROP TABLE IF EXISTS comments")
cursor.execute("DROP TABLE IF EXISTS posts")

# Create the posts table.
cursor.execute("""
    CREATE TABLE posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        author TEXT NOT NULL,
        content TEXT NOT NULL,
        likes INTEGER DEFAULT 0
    )
""")

# Create the comments table.
# post_id must refer to an existing post.
cursor.execute("""
    CREATE TABLE comments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        post_id INTEGER NOT NULL,
        body TEXT NOT NULL,
        FOREIGN KEY (post_id) REFERENCES posts(id)
    )
""")

# Add five posts from three different authors.
posts = [
    ("priya", "Just joined!", 5),
    ("priya", "Learning SQL today.", 12),
    ("priya", "Database practice is fun.", 8),
    ("alex", "Hello everyone!", 3),
    ("sam", "Working on my first app.", 7),
]

cursor.executemany(
    """
    INSERT INTO posts (author, content, likes)
    VALUES (?, ?, ?)
    """,
    posts
)

# The comments table starts empty. Learners use it in the last step,
# when they insert a comment with a post_id that does not exist.
# With no comments, every post can be deleted in the earlier steps.

conn.commit()

# Confirm that the practice database was seeded.
cursor.execute("SELECT * FROM posts")
print("Seeded posts:")
for post in cursor.fetchall():
    print(post)

cursor.execute("SELECT * FROM comments")
print("\nSeeded comments:")
for comment in cursor.fetchall():
    print(comment)

conn.close()

print("\npractice.db is ready for the practice activity.")
