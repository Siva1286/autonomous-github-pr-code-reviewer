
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
