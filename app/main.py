import time
from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Service Health API", version= "1.0.0")
start_time = time.time()
request_count = 0


@app.middleware("http")
async def count_requests(request, call_next):
    global request_count
    request_count += 1
    return await call_next(request)

@app.get("/health")
def health_check():
    uptime_seconds = round(time.time() - start_time, 2)
    return{
        "status": "healthy",
        "uptime_seconds": uptime_seconds,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

@app.get("/metrics")
def get_metrics():
    return {
        "total_requests": request_count,
        "uptime_seconds": round(time.time() - start_time, 2),
    }

@app.post("/validate target")
def validate_target(paylaod: dict):
    url = payload.get("url","")
    if not url.startswith("http://", "https://"):
        raise HTTPException(status_code=400, detail="URL must start with http:// or https://")
    return {"valid": True, "target": url}
