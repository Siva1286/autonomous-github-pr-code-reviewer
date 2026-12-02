<<<<<<< HEAD

import json
import re

from litellm import completion

from app.config import settings
from app.agents.prompts import SYSTEM_PROMPT, build_review_prompt


class AIReviewer:

    def __init__(self):
        self.model = settings.LITELLM_MODEL
        self.api_base = settings.LITELLM_API_BASE

    @staticmethod
    def _extract_json(response_text: str) -> dict:

        cleaned = response_text.strip()

        # Remove Markdown code fences if returned by the model.
        cleaned = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            cleaned,
            flags=re.IGNORECASE
        ).strip()

        try:
            result = json.loads(cleaned)
        except json.JSONDecodeError as exc:
            raise ValueError(
                "AI returned an invalid JSON response."
            ) from exc

        if not isinstance(result, dict):
            raise ValueError("AI response must be a JSON object.")

        if not isinstance(result.get("issues", []), list):
            raise ValueError("AI response issues must be a list.")

        return result

    def review_code(
        self,
        filename: str,
        patch: str
    ) -> dict:

        if not patch or not patch.strip():
            return {
                "summary": "No code changes available for review.",
                "overall_status": "approved",
                "issues": []
            }

        prompt = build_review_prompt(
            filename=filename,
            patch=patch
        )

        try:
            response = completion(
                model=self.model,
                api_base=self.api_base,
                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.1,
                timeout=120
            )

            response_text = response.choices[0].message.content

            if not response_text:
                raise ValueError("AI returned an empty response.")

            return self._extract_json(response_text)

        except Exception as exc:
            raise RuntimeError(
                f"AI code review failed: {exc}"
            ) from exc
=======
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
>>>>>>> origin/main
