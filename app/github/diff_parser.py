<<<<<<< HEAD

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
=======
from app.config import settings

def format_pr_files_for_review(files: list[dict], max_chars: int = settings.MAX_DIFF_CHARS) -> str:
    sections: list[str] = []
    current_len = 0

    for file_info in files:
        filename = file_info.get("filename", "unknown")
        patch = file_info.get("patch")
        if not patch:
            continue

        numbered_lines: list[str] = []
        new_line_num = 0

        for line in patch.splitlines():
            if line.startswith("@@"):
                # Parse new file starting line from "@@ -old,len +new,len @@"
                try:
                    plus_part = line.split("+")[1].split(" ")[0]
                    new_line_num = int(plus_part.split(",")[0])
                except (IndexError, ValueError):
                    new_line_num = 0
                numbered_lines.append(line)
            elif line.startswith("+") and not line.startswith("+++"):
                numbered_lines.append(f"{new_line_num:4d} | {line}")
                new_line_num += 1
            elif line.startswith("-") and not line.startswith("---"):
                numbered_lines.append(f"     | {line}")
            else:
                numbered_lines.append(f"{new_line_num:4d} | {line}")
                new_line_num += 1

        block = f"### File: {filename}\n" + "\n".join(numbered_lines)
        if current_len + len(block) > max_chars:
            sections.append("\n[Diff truncated due to MAX_DIFF_CHARS limit]")
            break

        sections.append(block)
        current_len += len(block)

    return "\n\n".join(sections)
>>>>>>> origin/main
