from pymongo import MongoClient
from config import MONGODB_URI,DB_NAME,COLLECTION_NAME

client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

def get_alunos_collection():
    return db["alunos"]