from pymongo import MongoClient

MONGO_URI = "mongodb+srv://aishwaryatompe23_db_user:AthiSweetu@cluster0.gfouanl.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(MONGO_URI)

db = client["cloudguard_db"]

collection = db["test_collection"]

collection.insert_one({
    "message": "MongoDB Connected Successfully"
})

print("MongoDB connection successful!")