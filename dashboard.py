import streamlit as st
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Feedback Intelligence Dashboard",
    layout="wide"
)

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("analyzed_reviews.csv")

# Handle mixed date formats
df["date"] = pd.to_datetime(
    df["date"],
    format="mixed",
    errors="coerce"
)

# Remove invalid dates
df = df.dropna(subset=["date"])

# -----------------------------
# Dashboard Title
# -----------------------------
st.title("📊 Multi-Source Feedback Intelligence System")

st.markdown("""
Analyze customer feedback collected from multiple sources,
track sentiment trends, and identify customer issues.
""")

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("Filters")

start_date = st.sidebar.date_input(
    "Start Date",
    df["date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["date"].max().date()
)

source_filter = st.sidebar.selectbox(
    "Select Source",
    ["All"] + list(df["source"].unique())
)

# -----------------------------
# Apply Filters
# -----------------------------
filtered_df = df[
    (df["date"].dt.date >= start_date) &
    (df["date"].dt.date <= end_date)
]

if source_filter != "All":
    filtered_df = filtered_df[
        filtered_df["source"] == source_filter
    ]

# -----------------------------
# KPI Metrics
# -----------------------------
total_reviews = len(filtered_df)

positive_reviews = len(
    filtered_df[
        filtered_df["sentiment"] == "Positive"
    ]
)

negative_reviews = len(
    filtered_df[
        filtered_df["sentiment"] == "Negative"
    ]
)

neutral_reviews = len(
    filtered_df[
        filtered_df["sentiment"] == "Neutral"
    ]
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Reviews", total_reviews)

with col2:
    st.metric("Positive Reviews", positive_reviews)

with col3:
    st.metric("Negative Reviews", negative_reviews)

with col4:
    st.metric("Neutral Reviews", neutral_reviews)

st.divider()

# -----------------------------
# Sentiment Distribution
# -----------------------------
st.subheader("😊 Sentiment Distribution")

sentiment_counts = filtered_df[
    "sentiment"
].value_counts()

st.bar_chart(sentiment_counts)

# -----------------------------
# Source Distribution
# -----------------------------
st.subheader("📂 Feedback Sources")

source_counts = filtered_df[
    "source"
].value_counts()

st.bar_chart(source_counts)

# -----------------------------
# Trend Analysis
# -----------------------------
st.subheader("📈 Sentiment Trend Analysis")

trend_data = filtered_df.groupby(
    filtered_df["date"].dt.date
)["confidence"].mean()

st.line_chart(trend_data)

# -----------------------------
# Recent Reviews
# -----------------------------
st.subheader("📝 Reviews")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# -----------------------------
# Download CSV
# -----------------------------
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="⬇ Download Filtered Data",
    data=csv,
    file_name="filtered_reviews.csv",
    mime="text/csv"
)
