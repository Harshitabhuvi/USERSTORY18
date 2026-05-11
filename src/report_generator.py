from src.utils import write_csv, write_json


def generate_reports(report_data, summary_data):

    csv_file = "output/enrollment_report.csv"
    json_file = "output/course_summary.json"

    report_headers = report_data[0].keys()

    write_csv(
        csv_file,
        report_data,
        report_headers
    )

    write_json(
        json_file,
        summary_data
    )

    print("\n===================================")
    print("Reports generated successfully!")
    print("===================================")
    print(f"CSV File  : {csv_file}")
    print(f"JSON File : {json_file}")