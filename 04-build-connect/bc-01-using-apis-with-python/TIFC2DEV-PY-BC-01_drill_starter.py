# BC-01 Paired Drill: An Endpoint You Have Not Seen
# API documentation: https://jsonplaceholder.typicode.com/
#
# Scenario
# --------
# Your team needs a small script for the moderation dashboard.
# It must fetch the comments left on one specific post and print
# the email address and body of each comment.
# If the API is slow or answers with anything other than 200,
# the script must say so clearly instead of crashing.
#
# Task
# ----
# Find the correct endpoint and any required parameters from the
# documentation before writing any code.
#
# Reminder
# --------
# Check response.status_code before calling response.json().
# Never use a bare except — name your exception types.

import requests

url = ""  # fill this in from the documentation

# add your error handling here.
