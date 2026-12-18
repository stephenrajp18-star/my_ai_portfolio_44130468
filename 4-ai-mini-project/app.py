
import json
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from complaint_extractor import extract_complaints
from management_response import generate_management_response


# =====================================================
# 1. CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

DEFAULT_DATASET_FILE = (
    BASE_DIR / "data" / "hotel_reviews_ai22_dataset.csv"
)

COMPLAINT_FILE = (
    BASE_DIR / "data" / "complaint_extraction_results_v2.json"
)

REQUIRED_COLUMNS = [
    "review_id",
    "hotel_branch",
    "stay_month",
    "rating",
    "review_text"
]

DEPARTMENTS = [
    "Housekeeping",
    "Front Desk",
    "Food",
    "Maintenance",
    "Billing"
]

SEVERITIES = [
    "Low",
    "Medium",
    "High",
    "Critical"
]


# =====================================================
# 2. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="HotelIQ | Hotel Intelligence",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 3. CUSTOM CSS
# =====================================================

st.markdown("""
<div id="hoteliq-scroll-progress" aria-hidden="true"></div>
<style>

html {
    scroll-behavior: smooth;
}

.stApp {
    background-color: #F8F7F3;
    timeline-scope: --hoteliq-scroll;
}

[data-testid="stAppViewContainer"],
section[data-testid="stMain"] {
    scroll-timeline: --hoteliq-scroll block;
}

[data-testid="stSidebar"] {
    background-color: #EEECE4;
}

#hoteliq-scroll-progress {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 4px;
    background: linear-gradient(90deg, #244D3C 0%, #4B8B6B 55%, #C89B54 100%);
    transform-origin: 0 50%;
    transform: scaleX(0);
    z-index: 999999;
    pointer-events: none;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #244D3C;
    letter-spacing: -0.02em;
}

.subtitle {
    color: #77786F;
    font-size: 15px;
}

.section-title {
    color: #244D3C;
    font-size: 23px;
    font-weight: 700;
}

.metric-card {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E7E5DC;
    transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.25s ease;
}

.metric-label {
    color: #77786F;
    font-size: 14px;
}

.metric-value {
    color: #244D3C;
    font-size: 30px;
    font-weight: 800;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 16px;
    border-radius: 12px;
    border: 1px solid #E7E5DC;
    box-shadow: 0 2px 8px rgba(36, 77, 60, 0.04);
    transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.25s ease, border-color 0.25s ease;
}

div[data-testid="stMetric"]:hover,
.metric-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 24px rgba(36, 77, 60, 0.10);
    border-color: #C9D6CE;
}

.stButton button {
    background-color: #315B46;
    color: white;
    border-radius: 8px;
    border: none;
    transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), background-color 0.2s ease, box-shadow 0.2s ease;
}

.stButton button:hover {
    background-color: #244D3C;
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(36, 77, 60, 0.22);
}

.stButton button:active {
    transform: translateY(0) scale(0.98);
}

@media (prefers-reduced-motion: no-preference) {
    @keyframes hoteliq-hero-enter {
        from {
            opacity: 0;
            transform: translateY(14px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .main-title {
        animation: hoteliq-hero-enter 0.55s cubic-bezier(0.22, 1, 0.36, 1) both;
    }

    .subtitle {
        animation: hoteliq-hero-enter 0.65s 0.08s cubic-bezier(0.22, 1, 0.36, 1) both;
    }

    @supports (animation-timeline: scroll()) {
        @keyframes hoteliq-scroll-bar {
            from {
                transform: scaleX(0);
            }
            to {
                transform: scaleX(1);
            }
        }

        #hoteliq-scroll-progress {
            animation: hoteliq-scroll-bar auto linear both;
            animation-timeline: --hoteliq-scroll;
        }
    }

    @supports ((animation-timeline: view()) and (animation-range: entry)) {
        @keyframes hoteliq-scroll-reveal {
            entry 0% {
                opacity: 0;
                transform: translateY(28px) scale(0.97);
            }
            entry 75%,
            exit 15% {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
            exit 100% {
                opacity: 0.72;
                transform: translateY(-10px) scale(0.985);
            }
        }

        @keyframes hoteliq-chart-reveal {
            entry 0% {
                opacity: 0;
                transform: translateY(34px) scale(0.95);
            }
            entry 80%,
            exit 15% {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
            exit 100% {
                opacity: 0.78;
                transform: translateY(-12px) scale(0.98);
            }
        }

        section[data-testid="stMain"] div[data-testid="stMetric"],
        section[data-testid="stMain"] .section-title,
        section[data-testid="stMain"] [data-testid="stAlert"],
        section[data-testid="stMain"] [data-testid="stDataFrame"],
        section[data-testid="stMain"] [data-testid="stTextArea"] {
            animation: hoteliq-scroll-reveal auto linear both;
            animation-timeline: view();
        }

        section[data-testid="stMain"] [data-testid="stVegaLiteChart"],
        section[data-testid="stMain"] [data-testid="stArrowVegaLiteChart"] {
            animation: hoteliq-chart-reveal auto linear both;
            animation-timeline: view();
        }
    }

    /* Fallback class driven by IntersectionObserver when native CSS view() timeline is unsupported */
    .hoteliq-reveal-init {
        opacity: 0;
        transform: translateY(24px) scale(0.97);
        transition: opacity 0.55s cubic-bezier(0.22, 1, 0.36, 1), transform 0.55s cubic-bezier(0.22, 1, 0.36, 1);
    }

    .hoteliq-reveal-visible {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

</style>
""", unsafe_allow_html=True)

components.html("""
<script>
(function() {
  try {
    const doc = window.parent.document;
    const win = window.parent;
    if (!win.matchMedia('(prefers-reduced-motion: no-preference)').matches) return;

    const scroller = doc.querySelector('[data-testid="stAppViewContainer"]')
      || doc.querySelector('section[data-testid="stMain"]')
      || doc.documentElement;
    const progressEl = doc.getElementById('hoteliq-scroll-progress');

    if (progressEl && !CSS.supports('animation-timeline', 'scroll()')) {
      const updateProgress = () => {
        const scrollTop = scroller === doc.documentElement ? win.scrollY : scroller.scrollTop;
        const maxScroll = (scroller.scrollHeight - scroller.clientHeight) || 1;
        const ratio = Math.min(1, Math.max(0, scrollTop / maxScroll));
        progressEl.style.transform = 'scaleX(' + ratio + ')';
      };
      (scroller === doc.documentElement ? win : scroller).addEventListener('scroll', updateProgress, { passive: true });
      updateProgress();
    }

    if (!CSS.supports('(animation-timeline: view()) and (animation-range: entry)')) {
      const targets = doc.querySelectorAll(
        'section[data-testid="stMain"] [data-testid="stMetric"], ' +
        'section[data-testid="stMain"] [data-testid="stDataFrame"], ' +
        'section[data-testid="stMain"] [data-testid="stVegaLiteChart"], ' +
        'section[data-testid="stMain"] .section-title'
      );
      const observer = new IntersectionObserver((entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            entry.target.classList.add('hoteliq-reveal-visible');
            entry.target.classList.remove('hoteliq-reveal-init');
          }
        }
      }, { threshold: 0.12 });

      targets.forEach((el) => {
        if (!el.classList.contains('hoteliq-reveal-visible')) {
          el.classList.add('hoteliq-reveal-init');
          observer.observe(el);
        }
      });
    }
  } catch (e) {}
})();
</script>
""", height=0)


# =====================================================
# 4. HELPER FUNCTIONS
# =====================================================

def load_complaint_data():

    if not COMPLAINT_FILE.exists():
        return []

    try:
        with open(COMPLAINT_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Support either a list or a wrapped dictionary.
        if isinstance(data, dict):
            data = data.get(
                "results",
                data.get("reviews", [])
            )

        if not isinstance(data, list):
            return []

        return data

    except (json.JSONDecodeError, OSError) as error:
        st.error(f"Unable to load complaint data: {error}")
        return []


def flatten_complaints(records):

    rows = []

    for record in records:

        if not isinstance(record, dict):
            continue

        review_id = str(record.get("review_id", ""))

        complaints = record.get("complaints", [])

        if not isinstance(complaints, list):
            continue

        for complaint in complaints:

            if not isinstance(complaint, dict):
                continue

            rows.append({
                "review_id": review_id,
                "complaint": complaint.get("complaint", ""),
                "department": complaint.get("department", "Other"),
                "severity": complaint.get("severity", "Low"),
                "evidence": complaint.get("evidence", ""),
                "review_text": record.get("review_text", ""),
                "hotel_branch": record.get("hotel_branch", ""),
                "stay_month": record.get("stay_month", ""),
                "rating": record.get("rating", None)
            })

    return pd.DataFrame(rows)


def validate_reviews(df):

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    return missing


def display_metric(label, value):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# 5. HEADER
# =====================================================

st.markdown(
    '<div class="main-title">🏨 HotelIQ</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered Hotel Review Intelligence and Complaint Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# =====================================================
# 6. SIDEBAR
# =====================================================

st.sidebar.title("HotelIQ")
st.sidebar.caption("Hotel Intelligence Platform")

st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload Hotel Review Dataset",
    type=["csv"]
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Review Explorer",
        "Analytics",
        "AI Complaint Analysis",
        "Reports"
    ]
)

st.sidebar.divider()

st.sidebar.caption("HotelIQ | AI Review Intelligence")


# =====================================================
# 7. LOAD DATASET
# =====================================================

try:

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.sidebar.caption("Source: Uploaded CSV")
    elif DEFAULT_DATASET_FILE.exists():
        df = pd.read_csv(DEFAULT_DATASET_FILE)
        st.sidebar.caption("Source: Built-in sample dataset (100 reviews)")
    else:
        st.info("Please upload your hotel review CSV dataset.")
        st.stop()

except Exception as error:

    st.error(f"Unable to read CSV file: {error}")
    st.stop()


missing_columns = validate_reviews(df)

if missing_columns:

    st.error(
        "Missing required columns: "
        + ", ".join(missing_columns)
    )

    st.stop()


if df.empty:

    st.warning("The uploaded CSV contains no reviews.")
    st.stop()


# =====================================================
# 8. DATA CLEANING
# =====================================================

df["review_id"] = df["review_id"].astype(str)

df["hotel_branch"] = (
    df["hotel_branch"].fillna("Unknown").astype(str)
)

df["stay_month"] = (
    df["stay_month"].fillna("Unknown").astype(str)
)

df["review_text"] = (
    df["review_text"].fillna("").astype(str)
)

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

df = df.dropna(subset=["rating"])

if df.empty:

    st.error("No valid ratings were found in the uploaded dataset.")
    st.stop()


# =====================================================
# 9. FILTERS
# =====================================================

st.sidebar.subheader("Review Filters")

branch_options = sorted(df["hotel_branch"].unique())

month_options = sorted(df["stay_month"].unique())

rating_options = sorted(
    df["rating"].dropna().unique()
)

selected_branches = st.sidebar.multiselect(
    "Hotel Branch",
    branch_options,
    default=branch_options
)

selected_months = st.sidebar.multiselect(
    "Stay Month",
    month_options,
    default=month_options
)

selected_ratings = st.sidebar.multiselect(
    "Rating",
    rating_options,
    default=rating_options
)


filtered_df = df[
    df["hotel_branch"].isin(selected_branches)
    & df["stay_month"].isin(selected_months)
    & df["rating"].isin(selected_ratings)
].copy()


if filtered_df.empty:

    st.warning("No reviews match the selected filters.")
    st.stop()


# =====================================================
# 10. LOAD AI COMPLAINT RESULTS
# =====================================================

complaint_records = load_complaint_data()

complaints_df = flatten_complaints(complaint_records)

valid_review_ids = set(
    filtered_df["review_id"].astype(str)
)

if not complaints_df.empty:

    complaints_df["review_id"] = (
        complaints_df["review_id"].astype(str)
    )

    complaints_df = complaints_df[
        complaints_df["review_id"].isin(valid_review_ids)
    ].copy()


# =====================================================
# 11. OVERVIEW PAGE
# =====================================================

if page == "Overview":

    st.markdown(
        '<div class="section-title">Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    total_reviews = len(filtered_df)

    average_rating = filtered_df["rating"].mean()

    total_branches = filtered_df["hotel_branch"].nunique()

    total_complaints = len(complaints_df)

    complaints_count = (
        complaints_df["review_id"].nunique()
        if not complaints_df.empty else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Reviews", total_reviews)

    with col2:
        st.metric("Average Rating", f"{average_rating:.2f}/5")

    with col3:
        st.metric("Hotel Branches", total_branches)

    with col4:
        st.metric("AI Complaints", total_complaints)

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Rating Distribution")

        rating_counts = (
            filtered_df["rating"]
            .value_counts()
            .sort_index()
        )

        st.bar_chart(rating_counts)

    with right:

        st.subheader("Branch Performance")

        branch_performance = (
            filtered_df.groupby("hotel_branch")["rating"]
            .mean()
            .sort_values(ascending=False)
        )

        st.bar_chart(branch_performance)

    st.divider()

    st.subheader("Recent Customer Reviews")

    st.dataframe(
        filtered_df[
            [
                "review_id",
                "hotel_branch",
                "rating",
                "review_text"
            ]
        ].head(10),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Live AI Review Analyzer")

    st.caption(
        "Test live AI complaint extraction and management response generation on any customer review."
    )

    live_review_text = st.text_area(
        "Customer review text",
        value=(
            "The bathroom was dirty and the air conditioner was not working properly, "
            "and check-in took over 40 minutes."
        ),
        height=100,
        key="live_review_text_input"
    )

    if st.button("Analyze Review with AI", key="analyze_live_review"):
        if not live_review_text.strip():
            st.warning("Please enter a customer review to analyze.")
        else:
            with st.spinner("Analyzing review with AI..."):
                try:
                    live_result = extract_complaints(
                        review_id="LIVE_PREVIEW",
                        review_text=live_review_text
                    )
                    st.session_state["live_extraction_result"] = live_result
                except Exception as error:
                    st.error(f"AI complaint extraction failed: {error}")

    live_result = st.session_state.get("live_extraction_result")
    if live_result is not None:
        extracted_list = live_result.get("complaints", [])
        if not extracted_list:
            st.info("No genuine hotel complaints detected in this review.")
        else:
            st.success(f"Extracted {len(extracted_list)} complaint(s):")
            st.dataframe(
                pd.DataFrame(extracted_list),
                use_container_width=True,
                hide_index=True
            )

            first_item = extracted_list[0]
            if st.button(
                "Generate Management Response for Top Complaint",
                key="generate_live_management_response"
            ):
                with st.spinner("Generating management response..."):
                    try:
                        live_reply = generate_management_response(
                            review_text=live_review_text,
                            complaint=first_item["complaint"],
                            department=first_item["department"],
                            severity=first_item["severity"]
                        )
                        st.session_state["live_management_response"] = live_reply
                    except Exception as error:
                        st.error(f"Response generation failed: {error}")

            if "live_management_response" in st.session_state:
                st.text_area(
                    "AI Management Response",
                    value=st.session_state["live_management_response"],
                    height=140,
                    key="live_management_response_box"
                )


# =====================================================
# 12. REVIEW EXPLORER
# =====================================================

elif page == "Review Explorer":

    st.markdown(
        '<div class="section-title">Review Explorer</div>',
        unsafe_allow_html=True
    )

    search_text = st.text_input(
        "Search customer reviews",
        placeholder="Enter keywords..."
    )

    search_df = filtered_df.copy()

    if search_text:

        search_df = search_df[
            search_df["review_text"]
            .str.contains(
                search_text,
                case=False,
                na=False
            )
        ]

    st.write(f"Reviews found: {len(search_df)}")

    st.dataframe(
        search_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Filtered Reviews CSV",
        data=search_df.to_csv(index=False).encode("utf-8"),
        file_name="hotel_reviews.csv",
        mime="text/csv"
    )


# =====================================================
# 13. ANALYTICS PAGE
# =====================================================

elif page == "Analytics":

    st.markdown(
        '<div class="section-title">Hotel Analytics</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Average Rating by Branch")

        branch_rating = (
            filtered_df.groupby("hotel_branch")["rating"]
            .mean()
            .sort_values(ascending=False)
        )

        st.bar_chart(branch_rating)

    with col2:

        st.subheader("Average Rating by Month")

        month_rating = (
            filtered_df.groupby("stay_month")["rating"]
            .mean()
        )

        st.bar_chart(month_rating)

    st.divider()

    st.subheader("Branch Rating Summary")

    branch_summary = (
        filtered_df.groupby("hotel_branch")
        .agg(
            total_reviews=("review_id", "count"),
            average_rating=("rating", "mean")
        )
        .reset_index()
        .sort_values(
            "average_rating",
            ascending=False
        )
    )

    st.dataframe(
        branch_summary.round(2),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 14. AI COMPLAINT ANALYSIS
# =====================================================

elif page == "AI Complaint Analysis":

    st.markdown(
        '<div class="section-title">AI Complaint Analysis</div>',
        unsafe_allow_html=True
    )

    if complaints_df.empty:

        st.info(
            "No pre-extracted complaint records match the uploaded/filtered reviews. "
            "Select a review below to run live AI complaint extraction."
        )

        selected_row_id = st.selectbox(
            "Choose a review to analyze",
            filtered_df["review_id"].tolist(),
            key="empty_page_review_select"
        )
        chosen_row = filtered_df[filtered_df["review_id"] == selected_row_id].iloc[0]
        st.write("**Review:**", chosen_row["review_text"])

        if st.button("Extract Complaints with AI", key="extract_selected_review"):
            with st.spinner("Extracting complaints with AI..."):
                try:
                    extracted = extract_complaints(
                        review_id=str(chosen_row["review_id"]),
                        review_text=str(chosen_row["review_text"])
                    )
                    st.session_state["selected_review_ai_result"] = extracted
                except Exception as error:
                    st.error(f"AI complaint extraction failed: {error}")

        ai_res = st.session_state.get("selected_review_ai_result")
        if ai_res is not None:
            items = ai_res.get("complaints", [])
            if not items:
                st.success("No genuine complaints detected in this review.")
            else:
                st.dataframe(
                    pd.DataFrame(items),
                    use_container_width=True,
                    hide_index=True
                )

        st.stop()

    # -----------------------------------------------
    # COMPLAINT METRICS
    # -----------------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Complaints",
            len(complaints_df)
        )

    with col2:
        st.metric(
            "Affected Reviews",
            complaints_df["review_id"].nunique()
        )

    with col3:
        st.metric(
            "Departments",
            complaints_df["department"].nunique()
        )

    st.divider()

    # -----------------------------------------------
    # DEPARTMENT AND SEVERITY CHARTS
    # -----------------------------------------------

    left, right = st.columns(2)

    with left:

        st.subheader("Department-wise Complaints")

        department_counts = (
            complaints_df["department"]
            .value_counts()
        )

        st.bar_chart(department_counts)

    with right:

        st.subheader("Severity Distribution")

        severity_counts = (
            complaints_df["severity"]
            .value_counts()
            .reindex(SEVERITIES)
            .dropna()
        )

        st.bar_chart(severity_counts)

    st.divider()

    # -----------------------------------------------
    # BRANCH AND MONTH ANALYSIS
    # -----------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Branch-wise Complaints")

        if "hotel_branch" in complaints_df.columns:

            branch_counts = (
                complaints_df["hotel_branch"]
                .replace("", "Unknown")
                .value_counts()
            )

            st.bar_chart(branch_counts)

    with col2:

        st.subheader("Month-wise Complaints")

        if "stay_month" in complaints_df.columns:

            month_counts = (
                complaints_df["stay_month"]
                .replace("", "Unknown")
                .value_counts()
            )

            st.bar_chart(month_counts)

    st.divider()

    # -----------------------------------------------
    # COMPLAINT FILTERS
    # -----------------------------------------------

    st.subheader("Filter Complaints")

    col1, col2 = st.columns(2)

    with col1:

        selected_department = st.selectbox(
            "Select Department",
            ["All"] + DEPARTMENTS
        )

    with col2:

        selected_severity = st.selectbox(
            "Select Severity",
            ["All"] + SEVERITIES
        )

    filtered_complaints = complaints_df.copy()

    if selected_department != "All":

        filtered_complaints = filtered_complaints[
            filtered_complaints["department"]
            == selected_department
        ]

    if selected_severity != "All":

        filtered_complaints = filtered_complaints[
            filtered_complaints["severity"]
            == selected_severity
        ]

    st.write(
        f"Showing {len(filtered_complaints)} complaints"
    )

    st.dataframe(
        filtered_complaints[
            [
                "review_id",
                "complaint",
                "department",
                "severity",
                "evidence"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------------------------
    # SELECT COMPLAINT
    # -----------------------------------------------

    st.divider()

    st.subheader("Complaint Details")

    if filtered_complaints.empty:

        st.info("No complaints match your filters.")

    else:

        complaint_options = filtered_complaints.index.tolist()

        selected_index = st.selectbox(
            "Choose a complaint",
            complaint_options,
            format_func=lambda index: (
                f"{filtered_complaints.loc[index, 'review_id']} | "
                f"{filtered_complaints.loc[index, 'department']} | "
                f"{filtered_complaints.loc[index, 'complaint']}"
            )
        )

        selected_complaint = (
            filtered_complaints.loc[selected_index]
        )

        st.markdown("### Original Customer Review")

        matching_review = filtered_df[
            filtered_df["review_id"]
            == str(selected_complaint["review_id"])
        ]

        if not matching_review.empty:

            original_review = matching_review.iloc[0]["review_text"]

        else:

            original_review = selected_complaint["review_text"]

        st.info(original_review or "Original review unavailable.")

        st.markdown("### Extracted Complaint")

        st.write(selected_complaint["complaint"])

        col1, col2 = st.columns(2)

        with col1:
            st.write(
                "**Department:**",
                selected_complaint["department"]
            )

        with col2:
            st.write(
                "**Severity:**",
                selected_complaint["severity"]
            )

        st.markdown("### Supporting Evidence")

        st.success(
            selected_complaint["evidence"]
            or "No evidence available."
        )

        # -------------------------------------------
        # MANAGEMENT RESPONSE GENERATOR
        # -------------------------------------------

        st.divider()

        st.subheader("AI Management Response Generator")

        st.caption(
            "Generate a professional customer-facing response "
            "based on the selected complaint."
        )

        if st.button(
            "Generate Management Response",
            key="generate_management_response"
        ):

            if not original_review:

                st.error(
                    "Original review text is unavailable."
                )

            else:

                with st.spinner(
                    "Generating management response..."
                ):

                    try:

                        generated_response = (
                            generate_management_response(
                                review_text=original_review,
                                complaint=str(
                                    selected_complaint["complaint"]
                                ),
                                department=str(
                                    selected_complaint["department"]
                                ),
                                severity=str(
                                    selected_complaint["severity"]
                                )
                            )
                        )

                        st.session_state[
                            "management_response"
                        ] = generated_response

                        st.session_state[
                            "management_response_review"
                        ] = str(selected_complaint["review_id"])

                    except Exception as error:

                        st.error(
                            f"Response generation failed: {error}"
                        )

        if (
            "management_response" in st.session_state
            and st.session_state.get(
                "management_response_review"
            ) == str(selected_complaint["review_id"])
        ):

            st.markdown("### Generated Management Response")

            st.text_area(
                "Customer-facing response",
                value=st.session_state["management_response"],
                height=180
            )

            st.download_button(
                "Download Management Response",
                data=st.session_state[
                    "management_response"
                ],
                file_name="management_response.txt",
                mime="text/plain"
            )

    # -----------------------------------------------
    # COMPLAINT CSV EXPORT
    # -----------------------------------------------

    st.divider()

    st.download_button(
        "Download Complaint Analysis CSV",
        data=filtered_complaints.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="hotel_complaint_analysis.csv",
        mime="text/csv"
    )


# =====================================================
# 15. REPORTS PAGE
# =====================================================

elif page == "Reports":

    st.markdown(
        '<div class="section-title">Hotel Reports</div>',
        unsafe_allow_html=True
    )

    st.subheader("Review Report")

    st.write(
        f"Total filtered reviews: {len(filtered_df)}"
    )

    st.download_button(
        "Download Review Report",
        data=filtered_df.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="hotel_review_report.csv",
        mime="text/csv"
    )

    st.divider()

    st.subheader("AI Complaint Report")

    if complaints_df.empty:

        st.info("No complaint records available.")

    else:

        department_report = (
            complaints_df.groupby("department")
            .size()
            .reset_index(name="total_complaints")
            .sort_values(
                "total_complaints",
                ascending=False
            )
        )

        st.dataframe(
            department_report,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Department Report",
            data=department_report.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="department_complaint_report.csv",
            mime="text/csv"
        )

        st.download_button(
            "Download Complete Complaint Report",
            data=complaints_df.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="complete_complaint_report.csv",
            mime="text/csv"
        )


# =====================================================
# 16. FOOTER
# =====================================================

st.divider()

st.caption(
    "HotelIQ | AI-powered Hotel Review Intelligence"
)
