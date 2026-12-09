LIMIT = 12
tasks = [
    {"name": "Write report", "hours": 8},
    {"name": "Team meeting", "hours": 14},
    {"name": "Update docs",  "hours": 2},
]

def filter_short(task_list):
    result = []
    for task in task_list:
        if task["hours"] < LIMIT:
            result.append(task["name"])
    return result

def display(names):
    for name in names:
        print(name)

display(filter_short(tasks))
