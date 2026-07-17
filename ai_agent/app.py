from fastapi import FastAPI
from routes.process import router

app = FastAPI(
    title="AI Asset Management Gateway",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "success": True,
        "service": "AI Asset Gateway",
        "status": "Running"
    }