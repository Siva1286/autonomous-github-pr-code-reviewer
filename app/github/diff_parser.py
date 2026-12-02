
from typing import Any


class DiffParser:

    @staticmethod
    def parse_file_diff(file_data: dict[str, Any]) -> dict[str, Any]:

        filename = file_data.get("filename", "unknown")
        status = file_data.get("status", "modified")
        patch = file_data.get("patch", "")

        additions = []
        deletions = []

        if not patch:
            return {
                "filename": filename,
                "status": status,
                "additions": additions,
                "deletions": deletions,
                "patch": ""
            }

        for line in patch.splitlines():

            if line.startswith("+++"):
                continue

            if line.startswith("---"):
                continue

            if line.startswith("+"):
                additions.append(line[1:])

            elif line.startswith("-"):
                deletions.append(line[1:])

        return {
            "filename": filename,
            "status": status,
            "additions": additions,
            "deletions": deletions,
            "patch": patch
        }

    @classmethod
    def parse_pull_request_files(
        cls,
        files: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:

        return [
            cls.parse_file_diff(file_data)
            for file_data in files
        ]
