import hashlib
import hmac
import json
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def _sign(body: bytes, secret: str) -> str:
    return "sha256=" + hmac.new(secret.encode("utf-8"), body, hashlib.sha256).hexdigest()


def test_health_endpoint():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_webhook_ignores_non_trigger_comment(monkeypatch):
    from app.config import settings

    monkeypatch.setattr(settings, "GITHUB_WEBHOOK_SECRET", "test-secret")
    payload = {
        "action": "created",
        "repository": {"full_name": "Siva1286/test-repo"},
        "issue": {"number": 1, "pull_request": {"url": "[https://api.github.com/repos/Siva1286/test-repo/pulls/1](https://api.github.com/repos/Siva1286/test-repo/pulls/1)"}},
        "comment": {"body": "looks good to me"},
    }
    raw = json.dumps(payload).encode("utf-8")
    headers = {
        "X-GitHub-Event": "issue_comment",
        "X-Hub-Signature-256": _sign(raw, "test-secret"),
    }
    res = client.post("/webhook", content=raw, headers=headers)
    assert res.status_code == 200
    assert res.json()["status"] == "ignored"