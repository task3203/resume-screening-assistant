from fastapi import FastAPI

app = FastAPI(
    title="Resume Screening Assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Resume Screening Assistant API is running!"
    }