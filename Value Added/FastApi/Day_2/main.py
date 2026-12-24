from fastapi import FastAPI
from pymongo import MongoClient
from pydantic import BaseModel
from bson import ObjectId

app = FastAPI()

class Student(BaseModel):
    name: str
    email: str
    course: str


class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None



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
def database_check():

    try:
        client.admin.command("ping")

        return {
            "message": "MongoDB connected successfully"
        }

    except Exception as e:
        return {
            "message": "MongoDB connection failed",
            "error": str(e)
        }

