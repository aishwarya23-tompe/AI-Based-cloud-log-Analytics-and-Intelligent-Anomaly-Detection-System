import streamlit as st
from pymongo import MongoClient
import pandas as pd
import plotly.express as px
from datetime import datetime
import time

# ========================
# MongoDB Connection
# ========================

MONGO_URI = "mongodb+srv://aishwaryatompe23_db_user:AthiSweetu@cluster0.gfouanl.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(MONGO_URI)

db = client["cloudguard_db"]

logs_collection = db["real_nginx_logs"]

# ========================
# Page Config
# ========================

st.set_page_config(
    page_title="CloudGuard SOC Center",
    page_icon="🚀",
    layout="wide"
)

# ========================
# Load Data
# ========================

data = list(logs_collection.find())

df = pd.DataFrame(data)

if df.empty:
    st.warning("No logs found in MongoDB")
    st.stop()

# ========================
# Fix MongoDB ObjectId
# ========================

if "_id" in df.columns:
    df["_id"] = df["_id"].astype(str)

# ========================
# Ensure Columns Exist
# ========================

if "severity" not in df.columns:
    df["severity"] = "NORMAL"

if "anomaly" not in df.columns:
    df["anomaly"] = 1

# ========================
# Metrics
# ========================

total_logs = len(df)

error_logs = len(
    df[df["status"] >= 400]
)

unique_ips = df["ip"].nunique()

security_score = max(
    0,
    100 - int(
        (error_logs / total_logs) * 100
    )
)

normal_count = len(
    df[df["severity"] == "NORMAL"]
)

medium_count = len(
    df[df["severity"] == "MEDIUM"]
)

high_count = len(
    df[df["severity"] == "HIGH"]
)

critical_count = len(
    df[df["severity"] == "CRITICAL"]
)

# ========================
# Header
# ========================

st.title("🚀 CloudGuard AI Security Center")

st.caption(
    f"Last Updated : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)

st.markdown("---")

st.success(
    f"Live MongoDB Count : {len(df)}"
)

# ========================
# KPI Cards
# ========================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "📋 Total Logs",
    total_logs
)

col2.metric(
    "⚠ Error Logs",
    error_logs
)

col3.metric(
    "🌍 Unique IPs",
    unique_ips
)

col4.metric(
    "🛡 Security Score",
    f"{security_score}%"
)

# ========================
# Severity Cards
# ========================

st.markdown("---")

s1, s2, s3, s4 = st.columns(4)

s1.metric(
    "🟢 Normal",
    normal_count
)

s2.metric(
    "🟡 Medium",
    medium_count
)

s3.metric(
    "🟠 High",
    high_count
)

s4.metric(
    "🔴 Critical",
    critical_count
)

# ========================
# Charts
# ========================

st.markdown("---")

left, right = st.columns(2)

with left:

    st.subheader(
        "📊 Status Code Distribution"
    )

    status_counts = (
        df["status"]
        .value_counts()
        .reset_index()
    )

    status_counts.columns = [
        "Status",
        "Count"
    ]

    fig1 = px.pie(
        status_counts,
        values="Count",
        names="Status",
        hole=0.55,
        template="plotly_dark"
    )

    st.plotly_chart(
        fig1,
        width="stretch"
    )

with right:

    st.subheader(
        "🌍 Top Source IPs"
    )

    ip_counts = (
        df["ip"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    ip_counts.columns = [
        "IP",
        "Count"
    ]

    fig2 = px.bar(
        ip_counts,
        x="IP",
        y="Count",
        color="Count",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig2,
        width="stretch"
    )

# ========================
# Threat Feed
# ========================

st.markdown("---")

st.subheader(
    "🚨 Live Threat Feed"
)

threat_feed = df[
    df["severity"] != "NORMAL"
]

if not threat_feed.empty:

    display_cols = [
        col for col in [
            "ip",
            "status",
            "severity",
            "raw_log"
        ]
        if col in threat_feed.columns
    ]

    st.dataframe(
        threat_feed[
            display_cols
        ],
        width="stretch"
    )

else:

    st.success(
        "✅ No Active Threats"
    )

# ========================
# AI Insights
# ========================

st.markdown("---")

st.subheader(
    "🧠 AI Security Insights"
)

if critical_count > 0:

    st.error(
        "Critical anomalies detected. Immediate action required."
    )

elif high_count > 0:

    st.warning(
        "High severity suspicious activity detected."
    )

elif medium_count > 0:

    st.info(
        "Medium severity anomalies detected."
    )

else:

    st.success(
        "System operating normally."
    )

# ========================
# Full Logs
# ========================

st.markdown("---")

st.subheader(
    "📄 Complete Log Records"
)

st.dataframe(
    df,
    width="stretch"
)

# ========================
# Auto Refresh
# ========================

time.sleep(10)

st.rerun()