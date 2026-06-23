from fastapi.testclient import TestClient

from app.main import app


def test_review_code_returns_mock_review_result() -> None:
    client = TestClient(app)

    response = client.post(
        "/review/code",
        json={"code": "fun Greeting() {}", "context": "Simple Compose function"},
    )

    assert response.status_code == 200

    body = response.json()
    assert body["summary"] == "Mock review completed for the submitted code."
    assert body["overall_score"] == 85
    assert len(body["findings"]) == 1
    assert body["findings"][0]["category"] == "readability"
    assert body["findings"][0]["severity"] == "low"
    assert body["findings"][0]["confidence"] == 0.5


def test_review_code_rejects_empty_code() -> None:
    client = TestClient(app)

    response = client.post("/review/code", json={"code": ""})

    assert response.status_code == 422
