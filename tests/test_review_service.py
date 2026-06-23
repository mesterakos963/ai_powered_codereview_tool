import pytest

from app.guardrails import ReviewGuardrailError
from app.knowledge import KnowledgeDocument
from app.models import (
    CodeReviewRequest,
    CodeReviewResult,
    ReviewCategory,
    ReviewFinding,
    ReviewSeverity,
)
from app.services import ReviewService


class FakeReviewClient:
    def __init__(self, result=None):
        self.request = None
        self.result = result
        self.knowledge_context = None

    def generate_review(self, request, knowledge_context=None):
        self.request = request
        self.knowledge_context = knowledge_context
        return self.result or ReviewService().review_code(request)


class FakeKnowledgeRetriever:
    def __init__(self, documents=None):
        self.query = None
        self.documents = documents or []

    def retrieve(self, query):
        self.query = query
        return self.documents


def test_review_service_returns_mock_review_result() -> None:
    service = ReviewService()
    request = CodeReviewRequest(code="fun Greeting() {}")

    result = service.review_code(request)

    assert result.summary == "Mock review completed for the submitted code."
    assert result.overall_score == 85
    assert len(result.findings) == 1
    assert result.findings[0].category == ReviewCategory.READABILITY
    assert result.findings[0].severity == ReviewSeverity.LOW
    assert result.findings[0].confidence == 0.5


def test_review_service_delegates_to_review_client() -> None:
    review_client = FakeReviewClient()
    service = ReviewService(
        review_client=review_client,
        knowledge_retriever=FakeKnowledgeRetriever(),
    )
    request = CodeReviewRequest(code="fun Greeting() {}")

    result = service.review_code(request)

    assert review_client.request == request
    assert result.summary == "Mock review completed for the submitted code."


def test_review_service_passes_retrieved_knowledge_to_review_client() -> None:
    knowledge_context = [
        KnowledgeDocument(
            source="knowledge_base/jetpack_compose.md",
            title="State and recomposition",
            content="Use remember for local UI state.",
        )
    ]
    review_client = FakeReviewClient()
    knowledge_retriever = FakeKnowledgeRetriever(documents=knowledge_context)
    service = ReviewService(
        review_client=review_client,
        knowledge_retriever=knowledge_retriever,
    )
    request = CodeReviewRequest(code="remember state")

    service.review_code(request)

    assert knowledge_retriever.query == "remember state"
    assert review_client.knowledge_context == knowledge_context


def test_review_service_validates_review_client_result() -> None:
    invalid_result = CodeReviewResult(
        summary="Summary",
        overall_score=80,
        findings=[
            ReviewFinding(
                category=ReviewCategory.SECURITY,
                severity=ReviewSeverity.CRITICAL,
                problem="Problem",
                suggestion="Suggestion",
                confidence=0.4,
            )
        ],
    )
    review_client = FakeReviewClient(result=invalid_result)
    service = ReviewService(
        review_client=review_client,
        knowledge_retriever=FakeKnowledgeRetriever(),
    )

    with pytest.raises(ReviewGuardrailError):
        service.review_code(CodeReviewRequest(code="fun Greeting() {}"))
