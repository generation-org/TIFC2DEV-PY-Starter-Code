import sqlite3

# Connect to the existing SQLite database
conn = sqlite3.connect("social_media.db")

# Create a cursor to execute SQL queries
cursor = conn.cursor()

# Add a new post using placeholders for the values
cursor.execute(
    "INSERT INTO posts (author, content) VALUES (?, ?)",
    ("priya", "Just joined!")
)

# Save the new post to the database
conn.commit()

# Retrieve all posts from the database
cursor.execute("SELECT * FROM posts")

# Fetch the results and display them
print(cursor.fetchall())

# Retrieve only posts written by Priya
cursor.execute(
    "SELECT * FROM posts WHERE author = ?",
    ("priya",)
)

# Fetch and display the filtered results
print(cursor.fetchall())

# Close the database connection
conn.close()