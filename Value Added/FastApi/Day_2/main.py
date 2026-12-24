from fastapi import FastAPI
from pymongo import MongoClient

app = FastAPI()



# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")

# Select Database
db = client["student_db"]

# Select Collection
students_collection = db["students"]

@app.get("/")
def home():
    return{
        "message": "Mongodb connection added"
    }

@app.get("/health")

def health():
    return {
        "result":"Server is Working fine"
    }