from app.github.diff_parser import DiffParser


def test_parse_file_diff():
    file_data = {
        "filename": "app.py",
        "status": "modified",
        "patch": (
            "@@ -1,2 +1,2 @@\n"
            "-print('Hello')\n"
            "+print('Hello World')"
        )
    }

    result = DiffParser.parse_file_diff(file_data)

    assert result["filename"] == "app.py"
    assert "print('Hello World')" in result["additions"]
    assert "print('Hello')" in result["deletions"]


def test_parse_empty_patch():
    file_data = {
        "filename": "image.png",
        "status": "added"
    }

    result = DiffParser.parse_file_diff(file_data)

    assert result["filename"] == "image.png"
    assert result["additions"] == []