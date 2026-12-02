from fastapi.testclient import TestClient

import app.main as main


def test_home_serves_built_frontend(tmp_path, monkeypatch):
    (tmp_path / "index.html").write_text(
        "<html><title>Dashboard</title></html>",
        encoding="utf-8",
    )
    monkeypatch.setattr(main, "FRONTEND_DIST", tmp_path)

    response = TestClient(main.app).get("/")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert "Dashboard" in response.text


def test_home_keeps_api_fallback_without_frontend_build(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "FRONTEND_DIST", tmp_path)

    response = TestClient(main.app).get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Autonomous GitHub PR Code Reviewer is running!"
    }
