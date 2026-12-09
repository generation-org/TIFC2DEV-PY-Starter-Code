# shortcuts_demo.py  --  Pythonic Shortcuts Demonstration
# Instructor guide:
#   f-strings      : run the concatenation line first, then uncomment the f-string lines
#   **kwargs       : walk through the function definition, then run both calls
#   *args          : run the log_events example, show events is a tuple
#   String methods : ask learners to predict each one before running
#   Multiline str  : run the section -- show output preserves newlines
#   Docstrings     : start with no-docstring version, uncomment one-line, then multi-line

# ── Section 1: f-strings ───────────────────────────────────────────────────────
name = "Write report"
status = "open"
names = ["Write report", "Fix bug", "Review PR"]

# Old style -- string concatenation (same pattern as record_viewer.py):
print(name + " - " + status)

# f-string versions -- uncomment to reveal:
# print(f"- {name}")
# print(f"Total: {len(names)} tasks")


# ── Section 2: **kwargs ────────────────────────────────────────────────────────
tasks = [
    {"name": "Write report",  "status": "open", "owner": "Alex"},
    {"name": "Fix login bug", "status": "done", "owner": "Sam"},
    {"name": "Write tests",   "status": "open", "owner": "Alex"},
]

def search_tasks(task_list, **filters):
    result = []
    for task in task_list:
        match = True
        for key, value in filters.items():
            if task.get(key) != value:
                match = False
        if match:
            result.append(task)
    return result

# One filter -- filters becomes {'status': 'open'} inside the function:
print(search_tasks(tasks, status="open"))

# Two filters -- filters becomes {'status': 'open', 'owner': 'Alex'}:
print(search_tasks(tasks, status="open", owner="Alex"))


# ── Section 2b: *args ──────────────────────────────────────────────────────────
def log_events(*events):
    for event in events:
        print("Event:", event)

# Any number of positional arguments -- events is a tuple inside the function:
log_events("login", "view_page", "logout")


# ── Section 3: String methods ──────────────────────────────────────────────────
# Predict the output before running each line.

print("  hello  ".strip())       # what does this do?
print("hello".upper())           # what does this do?
print("in progress".title())     # what does this do?
print("a, b, c".split(", "))     # what does this do?


# ── Section 4: Multiline strings ───────────────────────────────────────────
report = """
---- Task Report ----
All tasks loaded.
Check status before closing.
"""
print(report)


# ── Section 5: Docstrings ──────────────────────────────────────────────────
# No docstring -- what we have been writing:
def get_open_tasks(task_list):
    return [t for t in task_list if t["status"] == "open"]

# One-line docstring -- uncomment to reveal:
# def get_open_tasks(task_list):
#     """Return only tasks with status 'open'."""
#     return [t for t in task_list if t["status"] == "open"]

# Multi-line docstring -- uncomment to reveal:
# def get_open_tasks(task_list):
#     """
#     Return only tasks with status 'open'.
#
#     Args:
#         task_list (list): A list of task dicts.
#
#     Returns:
#         list: Tasks where status == 'open'.
#     """
#     return [t for t in task_list if t["status"] == "open"]
