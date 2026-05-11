import unittest

from src.course_service import process_enrollments
from src.validator import validate_date


class TestCourseEngine(unittest.TestCase):

    def setUp(self):

        self.courses = [
            {
                "course_id": "C101",
                "course_name": "Python",
                "available_seats": "1",
                "course_fee": "1000"
            }
        ]

    def test_invalid_course_rejected(self):

        enrollments = [
            {
                "course_id": "INVALID",
                "enrollment_date": "2026-01-01",
                "payment_status": "PAID"
            }
        ]

        report, _ = process_enrollments(
            self.courses,
            enrollments
        )

        self.assertEqual(
            report[0]["status"],
            "INVALID_COURSE"
        )

    def test_invalid_date_rejected(self):

        self.assertFalse(
            validate_date("2026-99-99")
        )

    def test_failed_payment_not_counted(self):

        enrollments = [
            {
                "course_id": "C101",
                "enrollment_date": "2026-01-01",
                "payment_status": "FAILED"
            }
        ]

        _, summary = process_enrollments(
            self.courses,
            enrollments
        )

        self.assertEqual(
            summary["C101"]["filled_seats"],
            0
        )

    def test_revenue_calculation(self):

        enrollments = [
            {
                "course_id": "C101",
                "enrollment_date": "2026-01-01",
                "payment_status": "PAID"
            }
        ]

        _, summary = process_enrollments(
            self.courses,
            enrollments
        )

        self.assertEqual(
            summary["C101"]["revenue"],
            1000.0
        )

    def test_remaining_seats_calculation(self):

        enrollments = [
            {
                "course_id": "C101",
                "enrollment_date": "2026-01-01",
                "payment_status": "PAID"
            }
        ]

        _, summary = process_enrollments(
            self.courses,
            enrollments
        )

        self.assertEqual(
            summary["C101"]["remaining_seats"],
            0
        )

    def test_waitlist_logic(self):

        enrollments = [
            {
                "course_id": "C101",
                "enrollment_date": "2026-01-01",
                "payment_status": "PAID"
            },
            {
                "course_id": "C101",
                "enrollment_date": "2026-01-02",
                "payment_status": "PAID"
            }
        ]

        report, _ = process_enrollments(
            self.courses,
            enrollments
        )

        self.assertEqual(
            report[1]["status"],
            "WAITLISTED"
        )


if __name__ == "__main__":
    unittest.main()