import json
from typing import Optional

from litellm import acompletion

from app.agents.prompts import SYSTEM_PROMPT, build_user_prompt
from app.config import settings


class CodeReviewerAgent:
    def __init__(self, model: Optional[str] = None, api_base: Optional[str] = None):
        self.model = model or settings.LITELLM_MODEL
        self.api_base = api_base or settings.LITELLM_API_BASE

    async def review_pr(self, pr_title: str, pr_body: Optional[str], formatted_diff: str) -> dict:
        if not formatted_diff.strip():
            return {"summary": "No code diff to review.", "comments": []}

        response = await acompletion(
            model=self.model,
            api_base=self.api_base,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": build_user_prompt(pr_title, pr_body, formatted_diff)},
            ],
            temperature=0.2,
        )

        content = response.choices[0].message.content or "{}"
        cleaned = content.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.strip("`")
            if cleaned.startswith("json"):
                cleaned = cleaned[4:].strip()

        try:
            parsed = json.loads(cleaned)
            comments = parsed.get("comments", [])
            valid_comments = [
                {
                    "path": c["path"],
                    "line": int(c["line"]),
                    "body": str(c["body"]),
                }
                for c in comments
                if isinstance(c, dict) and c.get("path") and c.get("line") and c.get("body")
            ]
            return {
                "summary": str(parsed.get("summary", "Review completed.")),
                "comments": valid_comments,
            }
        except (json.JSONDecodeError, ValueError, TypeError):
            return {
                "summary": cleaned[:1000],
                "comments": [],
            }