
import pytest

from app.agents.reviewer import AIReviewer


def test_extract_valid_json():
    response = """
    {
        "summary": "Found one bug",
        "overall_status": "changes_requested",
        "issues": [
            {
                "severity": "high",
                "category": "bug",
                "file": "app.py",
                "line": 5,
                "title": "Missing validation",
                "description": "Input is not validated.",
                "suggestion": "Validate the input."
            }
        ]
    }
    """

    result = AIReviewer._extract_json(response)

    assert result["overall_status"] == "changes_requested"
    assert len(result["issues"]) == 1


def test_extract_json_with_markdown():
    response = """```json
    {
        "summary": "No issues",
        "overall_status": "approved",
        "issues": []
    }
    ```"""

    result = AIReviewer._extract_json(response)

    assert result["overall_status"] == "approved"
    assert result["issues"] == []


def test_invalid_json():
    with pytest.raises(ValueError):
        AIReviewer._extract_json("This is not JSON")


def test_invalid_issues_type():
    response = '{"summary": "Test", "issues": "invalid"}'

    with pytest.raises(ValueError):
        AIReviewer._extract_json(response)


def test_empty_patch():
    reviewer = AIReviewer()

    result = reviewer.review_code(
        filename="app.py",
        patch=""
    )

    assert result["issues"] == []
