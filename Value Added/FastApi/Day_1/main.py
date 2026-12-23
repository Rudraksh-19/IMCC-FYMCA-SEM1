from fastapi import FastAPI, HTTPException
import mysql.connector
from pydantic import BaseModel

app = FastAPI()

@app.get("/")

def home():
    return{
        "message": "Welcome to IMCC"
    }

@app.get("/health")

def health():
    try:
        connection = get_db_connection()

        if connection.is_connected():
            connection.close()

            return{
                "status":"success",
                "message":"MySQL connected successfully"
            }

    except mysql.connector.Error as error:
        return{
            "status":"error",
            "message": str(error)
        }

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user = "root",
        password = "india12345",
        database="student_db"
    )
    return connection 
