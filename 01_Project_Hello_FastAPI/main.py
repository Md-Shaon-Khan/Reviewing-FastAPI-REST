from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello  FastAPI!"}

@app.get("/about")
def about():
    return {
        "name": "Shaon",
        "profession": "Student",
        "field": "AI/ML"
    }

@app.get("/health")
def health():
    return {
        "status": "Running",
        "message": "API is working properly"
    }

