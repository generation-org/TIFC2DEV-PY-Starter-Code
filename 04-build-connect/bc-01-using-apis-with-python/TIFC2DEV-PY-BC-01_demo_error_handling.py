import requests

# ── Demo 1: 404 ───────────────────────────────────────────────────────────────
# The server responds normally — no exception is raised.
# The status-code guard catches it before response.json() is called.

input("Press Enter to run Demo 1 — 404 (status-code guard, no exception raised)...")

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/99999",
        timeout=5
    )
    if response.status_code == 200:
        data = response.json()
        print("Fetched", len(data), "posts.")
    else:
        print("Server returned:", response.status_code, "— skipping parse.")
except requests.exceptions.Timeout:
    print("The server took too long to respond. Try again shortly.")
except requests.exceptions.RequestException as e:
    print("Could not reach the server:", e)


# ── Demo 2: Timeout ───────────────────────────────────────────────────────────
# timeout=0.001 forces the request to give up immediately.
# requests.exceptions.Timeout is raised — the first except branch catches it.

print()
input("Press Enter to run Demo 2 — Timeout (requests.exceptions.Timeout raised)...")

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        timeout=0.001
    )
    if response.status_code == 200:
        data = response.json()
        print("Fetched", len(data), "posts.")
    else:
        print("Server returned:", response.status_code, "— skipping parse.")
except requests.exceptions.Timeout:
    print("The server took too long to respond. Try again shortly.")
except requests.exceptions.RequestException as e:
    print("Could not reach the server:", e)


# ── Demo 3: Connection failure ────────────────────────────────────────────────
# The hostname cannot be resolved at all.
# requests.exceptions.ConnectionError is raised — a subclass of RequestException,
# so the second except branch catches it.

print()
input("Press Enter to run Demo 3 — Connection failure (ConnectionError raised)...")

try:
    response = requests.get(
        "http://doesnotexist.invalid/posts",
        timeout=5
    )
    if response.status_code == 200:
        data = response.json()
        print("Fetched", len(data), "posts.")
    else:
        print("Server returned:", response.status_code, "— skipping parse.")
except requests.exceptions.Timeout:
    print("The server took too long to respond. Try again shortly.")
except requests.exceptions.RequestException as e:
    print("Could not reach the server:", e)
