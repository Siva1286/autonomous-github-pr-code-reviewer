
import httpx

from app.config import settings


class GitHubClient:
    def __init__(self):
        if not settings.GITHUB_TOKEN:
            raise ValueError("GITHUB_TOKEN is missing from .env")

        self.base_url = settings.GITHUB_API_URL

        self.headers = {
            "Authorization": f"Bearer {settings.GITHUB_TOKEN}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }

    async def _request(self, method: str, endpoint: str, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.request(
                method,
                url,
                headers=self.headers,
                **kwargs,
            )

        response.raise_for_status()
        return response.json()

    async def get_pull_request(self, owner: str, repo: str, pr_number: int):
        endpoint = f"repos/{owner}/{repo}/pulls/{pr_number}"
        return await self._request("GET", endpoint)

    async def get_pull_request_files(
        self,
        owner: str,
        repo: str,
        pr_number: int,
    ):
        endpoint = f"repos/{owner}/{repo}/pulls/{pr_number}"

        files = []
        page = 1

        while True:
            result = await self._request(
                "GET",
                f"{endpoint}/files",
                params={"per_page": 100, "page": page},
            )

            if not result:
                break

            files.extend(result)

            if len(result) < 100:
                break

            page += 1

        return files

    async def create_pull_request_review(
        self,
        owner: str,
        repo: str,
        pr_number: int,
        commit_id: str,
        comments: list,
    ):
        endpoint = f"repos/{owner}/{repo}/pulls/{pr_number}/reviews"

        payload = {
            "commit_id": commit_id,
            "event": "COMMENT",
            "comments": comments,
        }

        return await self._request(
            "POST",
            endpoint,
            json=payload,
        )
