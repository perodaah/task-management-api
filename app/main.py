from fastapi import FastAPI, Depends
from app.config import get_settings, Settings 

settings = get_settings()

app = FastAPI(
    title="Task Management API",
    version="1.0.0",
    docs_url="/docs" if get_settings().APP_ENV == "development" else None,
)

@app.get("/health")
async def health_check(settings: Settings = Depends(get_settings)):
    return {
        "status": "ok",
        "env": settings.APP_ENV,
        "service": "task-management-api",
        "version": "1.0.0"
    }