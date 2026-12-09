import sqlite3

# Connect to the SQLite database file
conn = sqlite3.connect("social_media.db")

# Create a cursor to execute SQL queries
cursor = conn.cursor()

# Create the posts table if it does not already exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        author TEXT NOT NULL,
        content TEXT NOT NULL,
        likes INTEGER DEFAULT 0
    )
""")

# Save the changes to the database
conn.commit()

# Close the database connection
conn.close()