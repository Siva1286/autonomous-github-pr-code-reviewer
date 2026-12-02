<<<<<<< HEAD

from app.github.client import GitHubClient
from app.github.diff_parser import DiffParser
from app.agents.reviewer import AIReviewer


class ReviewService:

    def __init__(self):
        self.github = GitHubClient()
        self.diff_parser = DiffParser()
        self.ai_reviewer = AIReviewer()

    async def review_pull_request(
        self,
        owner: str,
        repo: str,
        pr_number: int
    ) -> dict:

        # Fetch Pull Request details
        pull_request = await self.github.get_pull_request(
            owner,
            repo,
            pr_number
        )

        # Fetch changed files
        files = await self.github.get_pull_request_files(
            owner,
            repo,
            pr_number
        )

        # Parse the file differences
        parsed_files = self.diff_parser.parse_pull_request_files(
            files
        )

        file_reviews = []
        all_issues = []

        # Review each changed file using AI
        for file_data in parsed_files:

            filename = file_data["filename"]
            patch = file_data["patch"]

            if not patch.strip():
                continue

            review = self.ai_reviewer.review_code(
                filename=filename,
                patch=patch
            )

            file_reviews.append({
                "filename": filename,
                "summary": review.get("summary", ""),
                "overall_status": review.get(
                    "overall_status",
                    "approved"
                ),
                "issues": review.get("issues", [])
            })

            all_issues.extend(review.get("issues", []))

        # Determine overall Pull Request status
        overall_status = (
            "changes_requested"
            if all_issues
            else "approved"
        )

        return {
            "repository": f"{owner}/{repo}",
            "pull_request_number": pr_number,
            "pull_request_title": pull_request.get("title", ""),
            "commit_id": pull_request.get("head", {}).get("sha", ""),
            "overall_status": overall_status,
            "total_files_reviewed": len(file_reviews),
            "total_issues_found": len(all_issues),
            "files": file_reviews,
            "issues": all_issues
        }
=======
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
>>>>>>> origin/main
