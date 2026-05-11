from datetime import datetime


def validate_course(course_id, courses):
    for course in courses:
        if course["course_id"] == course_id:
            return True

    return False


def validate_date(date_string):
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True

    except ValueError:
        return False