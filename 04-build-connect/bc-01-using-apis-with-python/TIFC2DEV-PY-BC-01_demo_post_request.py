# Scenario: Priya has typed a new post into the app — "First week of the bootcamp done."
# This script sends that post to the platform's API and confirms it was created.
#
# JSONPlaceholder accepts POST requests but does not persist data.
# The server always echoes back the submitted fields and assigns id 101.

import requests

url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "title": "Week 1 update",
    "body": "First week of the bootcamp done.",
    "userId": 5
}

response = requests.post(url, json=new_post)

print(response.status_code)

if response.status_code == 201:
    created = response.json()
    print("Post created.")
    print("Server-assigned id:", created["id"])
    print("Body:", created["body"])
else:
    print("Something went wrong:", response.status_code)
