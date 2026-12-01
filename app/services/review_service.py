from typing import Optional

from app.agents.reviewer import CodeReviewerAgent
from app.github.client import GitHubClient
from app.github.diff_parser import format_pr_files_for_review


class ReviewService:
    def __init__(
        self,
        github_client: Optional[GitHubClient] = None,
        reviewer: Optional[CodeReviewerAgent] = None,
    ):
        self.github = github_client or GitHubClient()
        self.reviewer = reviewer or CodeReviewerAgent()

    async def run_pr_review(self, owner: str, repo: str, pr_number: int) -> dict:
        pr_data = await self.github.get_pull_request(owner, repo, pr_number)
        pr_files = await self.github.get_pull_request_files(owner, repo, pr_number)

        commit_id = pr_data["head"]["sha"]
        formatted_diff = format_pr_files_for_review(pr_files)

        review_result = await self.reviewer.review_pr(
            pr_title=pr_data.get("title", ""),
            pr_body=pr_data.get("body"),
            formatted_diff=formatted_diff,
        )

        posted = await self.github.create_pull_request_review(
            owner=owner,
            repo=repo,
            pr_number=pr_number,
            commit_id=commit_id,
            comments=review_result["comments"],
        )

        return {
            "summary": review_result["summary"],
            "comments_count": len(review_result["comments"]),
            "github_review_id": posted.get("id"),
        }