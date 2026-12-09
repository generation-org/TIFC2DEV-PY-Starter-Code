# comprehensions.py  --  List Comprehension Examples
# Instructor: for each example, show the loop version first and ask learners
# to predict the comprehension. Then uncomment the comprehension lines and
# run the file to reveal.

# ── Example 1 ──────────────────────────────────────────────────────────────────
scores = [55, 82, 47, 91, 63]

# Loop version:
passing = []
for score in scores:
    if score >= 60:
        passing.append(score)
print(passing)

# Comprehension -- uncomment to reveal:
# passing = [score for score in scores if score >= 60]
# print(passing)


# ── Example 2 ──────────────────────────────────────────────────────────────────
names = ["alice", "bob", "carol"]

# Loop version:
upper_names = []
for name in names:
    upper_names.append(name.upper())
print(upper_names)

# Comprehension -- uncomment to reveal:
# upper_names = [name.upper() for name in names]
# print(upper_names)


# ── Example 3 ──────────────────────────────────────────────────────────────────
tasks = [
    {"name": "Write tests", "status": "open"},
    {"name": "Fix bug",     "status": "done"},
    {"name": "Review PR",   "status": "open"},
]

# Loop version:
open_names = []
for task in tasks:
    if task["status"] == "open":
        open_names.append(task["name"])
print(open_names)

# Comprehension -- uncomment to reveal:
# open_names = [task["name"] for task in tasks if task["status"] == "open"]
# print(open_names)
