from src.utils import read_csv
from src.course_service import process_enrollments
from src.report_generator import generate_reports


def main():

    print("Program started...")

    # Read CSV files
    courses = read_csv("data/courses.csv")
    enrollments = read_csv("data/enrollments.csv")

    # Process enrollments
    report_data, summary_data = process_enrollments(
        courses,
        enrollments
    )

    # Generate reports
    generate_reports(report_data, summary_data)

    print("Program finished.")


if __name__ == "__main__":
    main()