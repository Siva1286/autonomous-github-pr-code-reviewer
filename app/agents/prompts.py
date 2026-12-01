# app/agents/prompts.py
from typing import Optional

SYSTEM_PROMPT = """You are a helpful, thorough code reviewer for GitHub Pull Requests.
Focus on bugs, security issues, edge cases, and clear improvements.
Return ONLY valid JSON with this exact schema:
{
  "summary": "short overall summary",
  "comments": [
    {
      "path": "relative/file/path.py",
      "line": 12,
      "body": "concise, actionable comment"
    }
  ]
}
If there are no issues, return {"summary": "Looks good overall.", "comments": []}.
"""


def build_user_prompt(pr_title: str, pr_body: Optional[str], formatted_diff: str) -> str:
    return (
        f"PR Title: {pr_title}\n"
        f"PR Description: {pr_body or 'None'}\n\n"
        f"Changed Files & Line Numbers:\n{formatted_diff}"
    )

