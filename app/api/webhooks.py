import hashlib
import hmac
import logging
import re
from typing import Optional

from fastapi import APIRouter, BackgroundTasks, Header, HTTPException, Request

from app.config import settings
from app.services.review_service import ReviewService

router = APIRouter()
logger = logging.getLogger(__name__)
TRIGGER_PATTERN = re.compile(r"(?<!\w)@askserge\b", re.IGNORECASE)


def verify_github_signature(payload_body: bytes, signature_header: Optional[str], secret: str) -> bool:
    if not secret:
        return False
    if not signature_header or not signature_header.startswith("sha256="):
        return False
    expected = "sha256=" + hmac.new(
        secret.encode("utf-8"),
        payload_body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, signature_header)


async def _trigger_review(owner: str, repo: str, pr_number: int) -> None:
    try:
        service = ReviewService()
        await service.run_pr_review(owner, repo, pr_number)
    except Exception:
        logger.exception("Failed to run PR review for %s/%s#%s", owner, repo, pr_number)


@router.post("/webhook")
async def github_webhook(
    request: Request,
    background_tasks: BackgroundTasks,
    x_github_event: str = Header(default=""),
    x_hub_signature_256: Optional[str] = Header(default=None),
):
    raw_body = await request.body()
    if not verify_github_signature(raw_body, x_hub_signature_256, settings.GITHUB_WEBHOOK_SECRET):
        raise HTTPException(status_code=401, detail="Invalid webhook signature")

    payload = await request.json()
    repo_info = payload.get("repository", {})
    full_name = repo_info.get("full_name", "")
    if "/" not in full_name:
        return {"status": "ignored", "reason": "missing repository full_name"}

    owner, repo = full_name.split("/", 1)

    if x_github_event == "issue_comment" and payload.get("action") == "created":
        issue = payload.get("issue", {})
        comment_body = payload.get("comment", {}).get("body", "")
        if "pull_request" in issue and TRIGGER_PATTERN.search(comment_body):
            pr_number = issue["number"]
            background_tasks.add_task(_trigger_review, owner, repo, pr_number)
            return {"status": "queued", "pr_number": pr_number}

    return {"status": "ignored", "event": x_github_event}