SUPPORTED_STATUSES = {"New", "Triaged", "In Progress", "Resolved", "Closed"}


def validate_status(status):
    if status not in SUPPORTED_STATUSES:
        return "Unsupported ticket status."
    return None
