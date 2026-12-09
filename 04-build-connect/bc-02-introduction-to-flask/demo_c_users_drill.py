# demo_c_users_drill.py
# PY-BC-02 | Practice: Build and Test User Routes
#
# Learner starter file — import and data fixture are provided.
# Learners add the two routes independently, following the posts pattern.
#
# Tasks:
#   1. Add a /users route that returns all users.
#   2. Add a /users/<int:user_id> route that returns a matching user by ID.
#   3. Return {"error": "User not found"}, 404 when no ID matches.
#
# Test with these three requests while Flask is running:
#   /users           → JSON array, status 200
#   /users/1         → {"id": 1, "username": "priya"}, status 200
#   /users/999       → {"error": "User not found"}, status 404
#
# Do NOT change the users list — IDs and usernames must stay as-is
# (the assessment task reuses this same fixture).

from flask import Flask

app = Flask(__name__)

users = [
    {"id": 1, "username": "priya"},
    {"id": 2, "username": "sam"},
]


# --- Add your routes below this line -----------------------------------------


app.run(debug=True)
