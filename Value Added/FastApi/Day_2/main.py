from fastapi import FastAPI


app = FastAPI()

@app.get("/")

def home():
    return{
        "message": "Welcome to IMCC"
    }

@app.get("/health")

def health():
    return {
        "result":"Server is Working fine"
    }