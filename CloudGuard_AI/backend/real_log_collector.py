from pymongo import MongoClient
from datetime import datetime

MONGO_URI = "mongodb+srv://aishwaryatompe23_db_user:AthiSweetu@cluster0.gfouanl.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(MONGO_URI)

db = client["cloudguard_db"]

collection = db["real_logs"]

sample_real_log = {
    "ip": "195.184.76.107",
    "method": "GET",
    "endpoint": "/",
    "status": 200,
    "timestamp": datetime.now()
}

collection.insert_one(sample_real_log)

print("Real log inserted successfully!")