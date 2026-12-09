# test_posts_starter.py
# PY-EQ-02 | Practice 1 starter file  (eq02-starter branch)
#
# Three tests are provided. Your job in Practice 1:
#   1. Read each test and predict: what status code will it return?
#      What will be in the response body?
#   2. Post your prediction for test_create_post_missing_content in the chat.
#   3. Run pytest and compare each result with your prediction.
#   4. Add one assertion to test_create_post that checks the created post
#      comes back in the body — not just the status code.
#
# Expected results when you run pytest on this branch:
#   3 passed


def test_get_posts_empty(client):
    response = client.get("/posts")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_post(client):
    response = client.post("/posts", json={"content": "Hello", "username": "amara"})
    assert response.status_code == 201
    # TODO Practice 1 — add one assertion here that checks the response body


def test_create_post_missing_content(client):
    response = client.post("/posts", json={"username": "amara"})
    assert response.status_code == 400
