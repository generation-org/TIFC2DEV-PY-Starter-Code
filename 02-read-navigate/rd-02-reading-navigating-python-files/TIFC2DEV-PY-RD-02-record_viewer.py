import csv
import os

DEFAULT_STATUS = "open"
MAX_RESULTS = 10


def load_records(filepath):
    if not os.path.exists(filepath):
        return []
    records = []
    with open(filepath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
    return records


def filter_records(record_list, status):
    result = []
    for record in record_list:
        if record["status"] == status:
            result.append(record)
    return result


def count_by_owner(record_list):
    counts = {}
    for record in record_list:
        owner = record["owner"]
        if owner in counts:
            counts[owner] = counts[owner] + 1
        else:
            counts[owner] = 1
    return counts


def display_summary(record_list):
    shown = record_list[:MAX_RESULTS]
    for record in shown:
        print(record["name"] + " - " + record["status"])


if __name__ == "__main__":
    records = load_records("tasks.csv")
    open_records = filter_records(records, DEFAULT_STATUS)
    display_summary(open_records)
