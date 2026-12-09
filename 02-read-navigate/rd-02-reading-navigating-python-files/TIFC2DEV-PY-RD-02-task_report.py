import csv

DEFAULT_LABEL = "open"
SEPARATOR = "-" * 45


def load_tasks(filepath):
    tasks = []
    with open(filepath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            tasks.append(row)
    return tasks


def get_names(task_list):
    return [task["name"].strip() for task in task_list]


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


def print_report(task_list):
    names = get_names(task_list)
    print(SEPARATOR)
    for name in names:
        print(f"- {name}")
    print(f"Total: {len(names)} tasks")
    print(SEPARATOR)


if __name__ == "__main__":
    tasks = load_tasks("tasks.csv")
    open_tasks = search_tasks(tasks, status="open")
    print_report(open_tasks)
