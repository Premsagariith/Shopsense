
from fastapi import FastAPI

app = FastAPI(
    title="ShopSense API",
    description="Agentic AI Customer Support and Order Operations Platform",
    version="1.0.0"
)


@app.get("/")
async def home():
    return {
        "message": "Welcome to ShopSense!",
        "status": "running",
        "project": "Agentic AI Customer Support"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "ShopSense API"
    }
