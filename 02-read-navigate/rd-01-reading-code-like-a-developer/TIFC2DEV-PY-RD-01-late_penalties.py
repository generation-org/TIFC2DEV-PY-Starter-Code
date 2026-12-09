MAX_LATE_DAYS = 5
PENALTY_PER_DAY = 10

submissions = [
    {"name": "Ali Hassan",  "days_late": 2, "score": 85},
    {"name": "Priya Singh", "days_late": 0, "score": 90},
    {"name": "Tom Lee",     "days_late": 7, "score": 70},
    {"name": "Sara Kim",    "days_late": 4, "score": 78},
]

def is_late(submission):
    return submission["days_late"] > 0

def calculate_penalty(submission):
    days = submission["days_late"]
    if days > MAX_LATE_DAYS:
        days = MAX_LATE_DAYS
    return days * PENALTY_PER_DAY

def get_late_submissions(submission_list):
    result = []
    for s in submission_list:
        if is_late(s):
            result.append(s)
    return result

def process_batch(submission_list):
    late = get_late_submissions(submission_list)
    for s in late:
        penalty = calculate_penalty(s)
        final_score = s["score"] - penalty
        print(s["name"] + " | Penalty: " + str(penalty) + " | Final: " + str(final_score))

process_batch(submissions)
