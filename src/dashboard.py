import streamlit as st
import pandas as pd
import json


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Course Enrollment Dashboard",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main App */
.stApp {
    background-color: #0E1117;
    color: white;
}

/* Main Title */
.main-title {
    font-size: 48px;
    font-weight: 700;
    color: #4DA3FF;
    margin-bottom: 10px;
}

/* Section Titles */
.section-title {
    font-size: 28px;
    font-weight: bold;
    margin-top: 10px;
    color: white;
}

/* Metric Cards */
.metric-card {
    background: linear-gradient(
        135deg,
        #1E293B,
        #0F172A
    );
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #334155;
    text-align: center;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.4);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1A1C24;
}

/* Tabs */
button[data-baseweb="tab"] {
    font-size: 16px;
    font-weight: 600;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 15px;
    overflow: hidden;
}

/* Footer */
.footer {
    text-align: center;
    padding: 15px;
    color: gray;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_enrollment_data():
    return pd.read_csv(
        "output/enrollment_report.csv"
    )


@st.cache_data
def load_summary_data():

    with open(
        "output/course_summary.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


try:

    enrollment_df = load_enrollment_data()
    summary_data = load_summary_data()

except FileNotFoundError:

    st.error(
        "Output files not found. Run main.py first."
    )

    st.stop()


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown("## 🔍 Dashboard Filters")

status_filter = st.sidebar.multiselect(
    "Enrollment Status",
    options=enrollment_df["status"].unique(),
    default=enrollment_df["status"].unique()
)

course_filter = st.sidebar.multiselect(
    "Course ID",
    options=enrollment_df["course_id"].unique(),
    default=enrollment_df["course_id"].unique()
)

filtered_df = enrollment_df[
    (enrollment_df["status"].isin(status_filter)) &
    (enrollment_df["course_id"].isin(course_filter))
]


# =====================================================
# TITLE
# =====================================================

st.markdown(
    '<div class="main-title">📚 Course Enrollment & Revenue Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown("---")


# =====================================================
# KPI METRICS
# =====================================================

total_enrollments = len(filtered_df)

approved_count = len(
    filtered_df[
        filtered_df["status"] == "APPROVED"
    ]
)

failed_count = len(
    filtered_df[
        filtered_df["status"] == "PAYMENT_FAILED"
    ]
)

invalid_count = len(
    filtered_df[
        filtered_df["status"].isin([
            "INVALID_COURSE",
            "INVALID_DATE"
        ])
    ]
)

total_revenue = 0

for course_id, details in summary_data.items():
    total_revenue += details["revenue"]


col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "📚 Total Enrollments",
        total_enrollments
    )

with col2:
    st.metric(
        "✅ Approved",
        approved_count
    )

with col3:
    st.metric(
        "❌ Failed",
        failed_count
    )

with col4:
    st.metric(
        "⚠ Invalid",
        invalid_count
    )

with col5:
    st.metric(
        "💰 Revenue",
        f"₹{total_revenue:,.0f}"
    )


st.markdown("---")


# =====================================================
# COURSE SUMMARY DATAFRAME
# =====================================================

summary_list = []

for course_id, details in summary_data.items():

    summary_list.append({
        "Course ID": course_id,
        "Course Name": details["course_name"],
        "Capacity": details["capacity"],
        "Filled Seats": details["filled_seats"],
        "Remaining Seats": details["remaining_seats"],
        "Revenue": details["revenue"]
    })

summary_df = pd.DataFrame(summary_list)


# =====================================================
# TABS
# =====================================================

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📋 Enrollment Report",
    "📘 Course Summary",
    "📊 Analytics",
    "📈 Charts",
    "🎯 Insights",
    "⬇ Downloads"
])


# =====================================================
# TAB 1
# =====================================================

with tab1:

    st.markdown(
        '<div class="section-title">📋 Enrollment Report</div>',
        unsafe_allow_html=True
    )

    search_student = st.text_input(
        "🔍 Search Student ID"
    )

    temp_df = filtered_df.copy()

    if search_student:

        temp_df = temp_df[
            temp_df["student_id"].str.contains(
                search_student,
                case=False
            )
        ]

    st.dataframe(
        temp_df,
        use_container_width=True,
        height=500
    )


# =====================================================
# TAB 2
# =====================================================

with tab2:

    st.markdown(
        '<div class="section-title">📘 Course Summary</div>',
        unsafe_allow_html=True
    )

    st.dataframe(
        summary_df,
        use_container_width=True,
        height=450
    )


# =====================================================
# TAB 3
# =====================================================

with tab3:

    st.markdown(
        '<div class="section-title">📊 Analytics Dashboard</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.success(
            f"Approved Enrollments : {approved_count}"
        )

        st.error(
            f"Failed Payments : {failed_count}"
        )

    with col2:

        st.warning(
            f"Invalid Records : {invalid_count}"
        )

        st.info(
            f"Total Enrollments : {total_enrollments}"
        )

    st.markdown("---")

    st.subheader("📌 Enrollment Status Counts")

    status_counts = filtered_df[
        "status"
    ].value_counts()

    status_df = pd.DataFrame({
        "Status": status_counts.index,
        "Count": status_counts.values
    })

    st.dataframe(
        status_df,
        use_container_width=True
    )


# =====================================================
# TAB 4
# =====================================================

with tab4:

    st.markdown(
        '<div class="section-title">📈 Visual Charts</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("💰 Revenue by Course")

        revenue_chart_data = summary_df[
            ["Course Name", "Revenue"]
        ].set_index("Course Name")

        st.bar_chart(revenue_chart_data)

    with col2:

        st.subheader("🪑 Seat Utilization")

        seat_chart_data = summary_df[
            ["Course Name", "Filled Seats"]
        ].set_index("Course Name")

        st.bar_chart(seat_chart_data)

    st.markdown("---")

    st.subheader("📌 Status Distribution")

    st.bar_chart(status_counts)


# =====================================================
# TAB 5
# =====================================================

with tab5:

    st.markdown(
        '<div class="section-title">🎯 Smart Insights</div>',
        unsafe_allow_html=True
    )

    top_revenue_course = summary_df.loc[
        summary_df["Revenue"].idxmax()
    ]

    st.success(
        f"Highest Revenue Course : "
        f"{top_revenue_course['Course Name']} "
        f"(₹{top_revenue_course['Revenue']:,.0f})"
    )

    highest_seat_course = summary_df.loc[
        summary_df["Filled Seats"].idxmax()
    ]

    st.info(
        f"Most Popular Course : "
        f"{highest_seat_course['Course Name']}"
    )

    failed_percentage = (
        failed_count / total_enrollments
    ) * 100

    st.warning(
        f"Failed Payment Percentage : "
        f"{failed_percentage:.2f}%"
    )


# =====================================================
# TAB 6
# =====================================================

with tab6:

    st.markdown(
        '<div class="section-title">⬇ Download Reports</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        csv_data = filtered_df.to_csv(
            index=False
        )

        st.download_button(
            label="⬇ Download CSV Report",
            data=csv_data,
            file_name="enrollment_report.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:

        json_data = json.dumps(
            summary_data,
            indent=4
        )

        st.download_button(
            label="⬇ Download JSON Summary",
            data=json_data,
            file_name="course_summary.json",
            mime="application/json",
            use_container_width=True
        )


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
    <div class="footer">
        🚀 Built with Streamlit | 
        Course Enrollment & Revenue Processing Engine
    </div>
    """,
    unsafe_allow_html=True
)