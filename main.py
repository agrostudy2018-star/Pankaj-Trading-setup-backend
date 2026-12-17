
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="PANKAJ TRADING APP API",
    description="Market analysis and trading signals backend",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "app": "PANKAJ TRADING APP",
        "status": "running",
        "message": "Backend API is ready"
    }

@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/api/data-health")
def data_health():
    return {
        "market_data": "UNAVAILABLE",
        "message": "No market data source connected yet",
        "live_data": False
    }
