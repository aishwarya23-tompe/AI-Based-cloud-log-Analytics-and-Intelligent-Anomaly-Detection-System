from pymongo import MongoClient
import pandas as pd
from sklearn.ensemble import IsolationForest

# MongoDB Connection
MONGO_URI = "mongodb+srv://aishwaryatompe23_db_user:AthiSweetu@cluster0.gfouanl.mongodb.net/?retryWrites=true&w=majority"


client = MongoClient(MONGO_URI)

db = client["cloudguard_db"]

collection = db["real_nginx_logs"]

# Load Logs
data = list(collection.find())

if len(data) < 10:
    print("Not enough logs for anomaly detection")
    exit()python backend/anomaly_detector.py

df = pd.DataFrame(data)

# Features
df["is_error"] = df["status"].apply(
    lambda x: 1 if x >= 400 else 0
)

# Request frequency per IP
ip_counts = (
    df["ip"]
    .value_counts()
    .to_dict()
)

df["request_count"] = df["ip"].map(ip_counts)

# AI Model
features = df[
    [
        "status",
        "is_error",
        "request_count"
    ]
]

model = IsolationForest(
    contamination=0.1,
    random_state=42
)

df["anomaly"] = model.fit_predict(features)

# Severity Logic
def get_severity(row):

    if row["anomaly"] == -1:

        if row["status"] >= 500:
            return "CRITICAL"

        if row["status"] >= 400:
            return "HIGH"

        return "MEDIUM"

    return "NORMAL"


df["severity"] = df.apply(
    get_severity,
    axis=1
)

# Update MongoDB
for _, row in df.iterrows():

    collection.update_one(
        {"_id": row["_id"]},
        {
            "$set": {
                "anomaly": int(row["anomaly"]),
                "severity": row["severity"]
            }
        }
    )

print("✅ Anomaly Detection Complete")

print(
    df[
        [
            "ip",
            "status",
            "request_count",
            "anomaly",
            "severity"
        ]
    ]
)