from fastapi.testclient import TestClient

from app.api.review import get_review_service
from app.main import app
from app.models import (
    CodeReviewRequest,
    CodeReviewResult,
    ReviewCategory,
    ReviewFinding,
    ReviewSeverity,
)
from app.services import MissingOpenAIAPIKeyError


class FakeReviewService:
    def review_code(self, request: CodeReviewRequest) -> CodeReviewResult:
        return CodeReviewResult(
            summary="Fake review completed for the submitted code.",
            overall_score=85,
            findings=[
                ReviewFinding(
                    category=ReviewCategory.READABILITY,
                    severity=ReviewSeverity.LOW,
                    line_reference=None,
                    problem="This is a placeholder finding for the test API flow.",
                    suggestion="Replace this fake with AI-generated review findings.",
                    example_fix=None,
                    confidence=0.5,
                )
            ],
        )


class MissingAPIKeyReviewService:
    def review_code(self, request: CodeReviewRequest) -> CodeReviewResult:
        raise MissingOpenAIAPIKeyError("Missing API key")


def create_test_client() -> TestClient:
    app.dependency_overrides[get_review_service] = lambda: FakeReviewService()
    return TestClient(app)


def create_missing_api_key_test_client() -> TestClient:
    app.dependency_overrides[get_review_service] = lambda: MissingAPIKeyReviewService()
    return TestClient(app)


def test_review_code_returns_mock_review_result() -> None:
    client = create_test_client()

    response = client.post(
        "/review/code",
        json={"code": "fun Greeting() {}", "context": "Simple Compose function"},
    )

    assert response.status_code == 200

    body = response.json()
    assert body["summary"] == "Fake review completed for the submitted code."
    assert body["overall_score"] == 85
    assert len(body["findings"]) == 1
    assert body["findings"][0]["category"] == "readability"
    assert body["findings"][0]["severity"] == "low"
    assert body["findings"][0]["confidence"] == 0.5


def test_review_code_rejects_empty_code() -> None:
    client = create_test_client()

    response = client.post("/review/code", json={"code": ""})

    assert response.status_code == 422


def test_review_code_returns_service_unavailable_when_api_key_is_missing() -> None:
    client = create_missing_api_key_test_client()

    response = client.post("/review/code", json={"code": "fun Greeting() {}"})

    assert response.status_code == 503
    assert response.json() == {"detail": "OpenAI API key is not configured."}
