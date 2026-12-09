# test_delete_post_no_token.py
# PY-EQ-02 | Diagnosis file  (eq02-bugged-posts branch)
#
# This test is designed to FAIL on the bugged branch.
#
# The defect on that branch: the @jwt_required() decorator and the ownership
# block have been removed from delete_post() in app.py, leaving the route
# wide open. DELETE /posts/<id> accepts requests with no Authorization header
# and returns 200 instead of 401.
#
# Your task in Practice 2:
#   1. Run pytest on the eq02-bugged-posts branch — you should see 1 failed.
#   2. Read the failure output: "assert 200 == 401".
#   3. Write down in one line: where is the defect, and why?
#   4. Do not edit the assertion. The test is correct; the route is missing its guard.
#
# Expected result on the bugged branch:  1 failed
# Expected result after the fix:         1 passed


def test_delete_post_no_token(client):
    # Create a post — POST is open, no token needed
    create_response = client.post(
        "/posts", json={"content": "Hello", "username": "usera"}
    )
    assert create_response.status_code == 201
    post_id = create_response.get_json()["id"]

    # Attempt to delete without an Authorization header — must be refused
    response = client.delete(f"/posts/{post_id}")
    assert response.status_code == 401
