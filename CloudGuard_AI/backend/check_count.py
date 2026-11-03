from pymongo import MongoClient

MONGO_URI = "mongodb+srv://aishwaryatompe23_db_user:AthiSweetu@cluster0.gfouanl.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(MONGO_URI)

db = client["cloudguard_db"]

collection = db["real_nginx_logs"]

print(collection.count_documents({}))