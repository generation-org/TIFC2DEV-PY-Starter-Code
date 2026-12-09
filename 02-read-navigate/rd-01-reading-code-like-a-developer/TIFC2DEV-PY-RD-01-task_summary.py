VALID_STATUSES = ("open", "in_progress")

tasks = [
    {"name": "Update website",    "status": "open",        "owner": "Alex"},
    {"name": "Fix login bug",     "status": "done",        "owner": "Sam"},
    {"name": "Write test cases",  "status": "in_progress", "owner": "Alex"},
    {"name": "Deploy to staging", "status": "open",        "owner": "Jordan"},
]

def is_valid(task):
    return task["status"] in VALID_STATUSES

def get_open_tasks(task_list, owner):
    result = []
    for task in task_list:
        if is_valid(task) and task["owner"] == owner:
            result.append(task["name"])
    return result

def print_summary(task_list, owner):
    open_tasks = get_open_tasks(task_list, owner)
    print("Tasks for " + owner + ":")
    for task in open_tasks:
        print("- " + task)

print_summary(tasks, "Alex")
