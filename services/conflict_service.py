from datetime import datetime

def check_conflict(existing_start,
                   existing_end,
                   new_start,
                   new_end):

    existing_start = datetime.strptime(
        existing_start,
        "%H:%M:%S"
    )

    existing_end = datetime.strptime(
        existing_end,
        "%H:%M:%S"
    )

    new_start = datetime.strptime(
        new_start,
        "%H:%M:%S"
    )

    new_end = datetime.strptime(
        new_end,
        "%H:%M:%S"
    )

    return (
        new_start < existing_end
        and
        new_end > existing_start
    )