<<<<<<< HEAD

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import httpx
from pathlib import Path

from app.services.review_service import ReviewService


FRONTEND_DIST = Path(__file__).resolve().parent.parent / "frontend" / "dist"

app = FastAPI(
    title="Autonomous GitHub PR Code Reviewer",
    description="AI-powered GitHub Pull Request Code Review API",
    version="1.0.0"
)

if (FRONTEND_DIST / "assets").is_dir():
    app.mount(
        "/assets",
        StaticFiles(directory=FRONTEND_DIST / "assets"),
        name="frontend-assets",
    )


class ReviewRequest(BaseModel):
    owner: str = Field(min_length=1)
    repo: str = Field(min_length=1)
    pr_number: int = Field(gt=0)


@app.get("/")
async def home():
    index_file = FRONTEND_DIST / "index.html"
    if index_file.is_file():
        return FileResponse(index_file)

    return {
        "message": "Autonomous GitHub PR Code Reviewer is running!"
    }
=======
# app/main.py

from fastapi import FastAPI
from app.api.webhooks import router as webhook_router
from app.config import settings

app = FastAPI(title=settings.APP_NAME)
app.include_router(webhook_router)
>>>>>>> origin/main


@app.get("/health")
async def health_check():
<<<<<<< HEAD
    return {
        "status": "healthy",
        "service": "GitHub PR Code Reviewer"
    }


@app.post("/review")
async def review_pull_request(request: ReviewRequest):
    try:
        service = ReviewService()

        result = await service.review_pull_request(
            owner=request.owner,
            repo=request.repo,
            pr_number=request.pr_number
        )

        return result

    except ValueError as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    except httpx.HTTPStatusError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"GitHub API returned status {exc.response.status_code}"
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Pull Request review failed: {str(exc)}"
        )
=======
    return {"status": "ok", "app": settings.APP_NAME}
>>>>>>> origin/main
