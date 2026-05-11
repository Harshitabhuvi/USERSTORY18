from src.validator import validate_course, validate_date


def process_enrollments(courses, enrollments):

    report = []

    summary = {}

    course_lookup = {}

    # Build course lookup
    for course in courses:

        course_lookup[course["course_id"]] = {
            "name": course["course_name"],
            "capacity": int(course["available_seats"]),
            "price": float(course["course_fee"]),
            "successful_enrollments": 0,
            "revenue": 0
        }

    # Process enrollments
    for enrollment in enrollments:

        course_id = enrollment["course_id"]
        date = enrollment["enrollment_date"]
        payment_status = enrollment["payment_status"]

        status = "APPROVED"

        # Check valid course
        if not validate_course(course_id, courses):
            status = "INVALID_COURSE"

        # Check valid date
        elif not validate_date(date):
            status = "INVALID_DATE"

        else:

            course_data = course_lookup[course_id]

            # Failed payment
            if payment_status == "FAILED":
                status = "PAYMENT_FAILED"

            else:

                # Check seat availability
                if course_data["successful_enrollments"] >= course_data["capacity"]:
                    status = "WAITLISTED"

                else:
                    course_data["successful_enrollments"] += 1
                    course_data["revenue"] += course_data["price"]

        enrollment["status"] = status

        report.append(enrollment)

    # Build summary
    for course_id, data in course_lookup.items():

        remaining = data["capacity"] - data["successful_enrollments"]

        summary[course_id] = {
            "course_name": data["name"],
            "capacity": data["capacity"],
            "filled_seats": data["successful_enrollments"],
            "remaining_seats": remaining,
            "revenue": data["revenue"]
        }

    return report, summary