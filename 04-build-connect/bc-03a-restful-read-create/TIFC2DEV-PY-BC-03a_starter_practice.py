# starter_practice.py
# PY-BC-03a | Practice: Build It, Then Break It — Starter File
#
# The GET /messages route is already written.
# Fill in the POST /messages route following the four steps from the code-along:
#
#   Step 1 — Read the body:       data = request.get_json(silent=True)
#   Step 2 — Guard (no body):     if not data → return 400
#   Step 3 — Field validation:    check 'content' and 'username' by name
#                                  return 400 naming the missing field
#   Step 4 — Build and return:    append to messages, return new_message, 201
#
# Test sequence in Postman once your route is written:
#   POST {"content": "Hello!", "username": "priya"}  → 201, new message in body
#   POST with no JSON body                         → 400
#   POST with content field removed                → 400 naming the field
#   GET /messages after the failed POST            → still only two messages

from flask import Flask, request

app = Flask(__name__)

messages = [
    {"id": 1, "username": "priya", "content": "Welcome to the channel"},
    {"id": 2, "username": "sam",   "content": "Thanks, glad to be here"},
]


@app.route('/messages')
def get_messages():
    return messages


@app.route('/messages', methods=['POST'])
def create_message():
    pass  # Replace this with your implementation


app.run(debug=True)
