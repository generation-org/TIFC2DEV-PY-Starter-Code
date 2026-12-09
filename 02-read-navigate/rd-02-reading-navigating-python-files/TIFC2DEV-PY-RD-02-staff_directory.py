import csv

STATUS_ACTIVE = "active"
MAX_DISPLAY = 5


def load_staff(filepath):
    staff = []
    with open(filepath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            staff.append(row)
    return staff


def get_active(staff_list):
    return [s for s in staff_list if s["status"] == STATUS_ACTIVE]


def find_staff(staff_list, **criteria):
    result = []
    for s in staff_list:
        match = True
        for key, value in criteria.items():
            if s.get(key) != value:
                match = False
        if match:
            result.append(s)
    return result


def print_summary(staff_list):
    shown = staff_list[:MAX_DISPLAY]
    for s in shown:
        dept = s["department"].upper()
        print(f"{s['name']} | {dept}")
    print(f"{len(shown)} of {len(staff_list)} shown")


if __name__ == "__main__":
    staff = load_staff("staff.csv")
    active_staff = get_active(staff)
    print_summary(active_staff)
