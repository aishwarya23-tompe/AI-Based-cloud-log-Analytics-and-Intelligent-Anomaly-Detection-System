from pymongo import MongoClient
from datetime import datetime

MONGO_URI = "mongodb+srv://aishwaryatompe23_db_user:AthiSweetu@cluster0.gfouanl.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(MONGO_URI)

db = client["cloudguard_db"]

collection = db["logs"]

sample_logs = [
    {
        "ip":"192.168.1.1",
        "status":200,
        "requests":10,
        "timestamp":datetime.now()
    },
    {
        "ip":"192.168.1.2",
        "status":500,
        "requests":200,
        "timestamp":datetime.now()
    }
]

collection.insert_many(sample_logs)

print("Logs inserted successfully!")