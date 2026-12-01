# app/main.py

from fastapi import FastAPI
from app.api.webhooks import router as webhook_router
from app.config import settings

app = FastAPI(title=settings.APP_NAME)
app.include_router(webhook_router)


@app.get("/health")
async def health_check():
    return {"status": "ok", "app": settings.APP_NAME}