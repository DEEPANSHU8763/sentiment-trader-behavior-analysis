import streamlit as st
import pandas as pd

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(
    page_title="Sentiment vs Trader Behavior",
    layout="wide"
)

# -----------------------------
# Load data
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("Data/merged_data.csv")

df = load_data()

# -----------------------------
# Title
# -----------------------------
st.title("📊 Market Sentiment vs Trader Behavior on Hyperliquid")
st.write(
    "This dashboard allows interactive exploration of how trader behavior "
    "and performance vary across different market sentiment regimes "
    "(Fear vs Greed)."
)

# -----------------------------
# Sidebar filters
# -----------------------------
st.sidebar.header("Filters")

sentiment = st.sidebar.selectbox(
    "Select Market Sentiment",
    sorted(df["classification"].dropna().unique())
)

filtered = df[df["classification"] == sentiment]

# -----------------------------
# Key metrics
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric(
    "Average PnL",
    round(filtered["Closed PnL"].mean(), 2)
)

col2.metric(
    "Average Trade Size (USD)",
    round(filtered["Size USD"].mean(), 2)
)

col3.metric(
    "Win Rate",
    round((filtered["Closed PnL"] > 0).mean(), 3)
)

# -----------------------------
# Charts
# -----------------------------
st.subheader("Trading Activity")

trades_per_day = (
    filtered
    .groupby("date")
    .size()
    .reset_index(name="num_trades")
)

st.line_chart(
    trades_per_day.set_index("date")
)

# -----------------------------
# Directional bias
# -----------------------------
st.subheader("Long / Short Bias")

direction_counts = (
    filtered
    .groupby("Side")
    .size()
    .reset_index(name="count")
)

st.bar_chart(
    direction_counts.set_index("Side")
)

# -----------------------------
# PnL distribution
# -----------------------------
st.subheader("PnL Distribution")

st.bar_chart(
    filtered["Closed PnL"]
)

# -----------------------------
# Data preview (optional but useful)
# -----------------------------
with st.expander("Preview raw data"):
    st.dataframe(filtered.head(50))

# -----------------------------
# Footer
# -----------------------------
st.caption(
    "Note: This dashboard is exploratory and intended for behavioral analysis, "
    "not as a production trading system."
)
