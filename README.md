# 📚 Course Enrollment & Revenue Processing Engine

A complete Python backend project with Streamlit dashboard for processing course enrollments, validating records, generating reports, analytics, and visual dashboards.

---

# 🚀 Features

## Backend Features

✅ Course validation  
✅ Enrollment date validation  
✅ Payment validation  
✅ Revenue calculation  
✅ Seat allocation logic  
✅ Waitlist handling  
✅ CSV report generation  
✅ JSON summary generation  
✅ Unit testing using unittest  

---

# 📊 Dashboard Features

✅ Interactive Streamlit dashboard  
✅ Sidebar filters  
✅ KPI metrics  
✅ Enrollment report table  
✅ Course summary table  
✅ Revenue analytics  
✅ Seat utilization charts  
✅ Enrollment status analytics  
✅ Download CSV & JSON reports  
✅ Smart insights section  
✅ Search functionality  

---

# 📁 Project Structure

course_enrollment_engine/
│
├── data/
│   ├── courses.csv
│   └── enrollments.csv
│
├── output/
│   ├── enrollment_report.csv
│   └── course_summary.json
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── dashboard.py
│   ├── course_service.py
│   ├── validator.py
│   ├── report_generator.py
│   └── utils.py
│
├── tests/
│   └── test_course_engine.py
│
├── README.md
└── requirements.txt

---

# ⚙️ Installation

## 1️⃣ Clone Project

git clone <repository_url>

OR download manually.

---

## 2️⃣ Navigate to Project Folder

cd course_enrollment_engine

---

## 3️⃣ Install Dependencies

pip install -r requirements.txt

---

# 📦 Required Libraries

streamlit
pandas
pytest

---

# ▶️ Run Backend Processing

Generate reports:

python src/main.py

Expected Output:

===================================
Reports generated successfully!
===================================
CSV File  : output/enrollment_report.csv
JSON File : output/course_summary.json

---

# 🧪 Run Unit Tests

python -m unittest discover -s tests -v

Expected:

Ran 6 tests

OK

---

# 📊 Run Streamlit Dashboard

streamlit run src/dashboard.py

Dashboard opens automatically in browser.

---

# 📈 Dashboard Modules

## 📋 Enrollment Report

- Complete enrollment table
- Student search
- Filtered data view

---

## 📘 Course Summary

- Capacity tracking
- Filled seats
- Remaining seats
- Revenue summary

---

## 📊 Analytics

- Approved enrollments
- Failed payments
- Invalid records
- Status count table

---

## 📈 Charts

- Revenue by course
- Seat utilization
- Status distribution

---

## 🎯 Smart Insights

- Highest revenue course
- Most popular course
- Failed payment percentage

---

## ⬇ Downloads

- Download CSV report
- Download JSON summary

---

# 📌 Business Rules Implemented

- Course must exist
- Enrollment date must be valid
- Only PAID enrollments contribute to revenue
- FAILED enrollments should not reserve seats
- If seats exceed capacity → WAITLISTED

---

# 🧪 Unit Tests Included

✅ test_invalid_course_rejected  
✅ test_invalid_date_rejected  
✅ test_failed_payment_not_counted  
✅ test_revenue_calculation  
✅ test_remaining_seats_calculation  
✅ test_waitlist_logic  

---

# 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- JSON
- CSV
- unittest

---

# 🎯 Future Improvements

You can later add:

✅ Login system  
✅ Database integration  
✅ Real-time enrollment form  
✅ Email notifications  
✅ Admin panel  
✅ Docker deployment  
✅ Cloud deployment  
✅ Authentication  
✅ REST API using Flask/FastAPI  
✅ Advanced analytics  

-----

# 👨‍💻 Author

Course Enrollment & Revenue Processing Engine Project

Built using Python & Streamlit.