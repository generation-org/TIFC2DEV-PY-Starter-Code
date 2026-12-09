# dict-to-class-refactor.py
# PY-WR-01B | Segment 3 — Dict-to-Class Refactor
#
# Instructor: do NOT delete the dict or functions below during the demo.
# Add the class underneath so both versions remain visible for comparison.


# --- dict version (keeping for comparison) ---

channel = {
    "name": "general",
    "members": [],
    "pinned": "",
}


def describe(channel):
    return channel["name"] + " — " + str(len(channel["members"])) + " members"


def add_member(channel, username):
    channel["members"].append(username)
