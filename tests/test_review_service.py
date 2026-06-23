from app.models import CodeReviewRequest, ReviewCategory, ReviewSeverity
from app.services import ReviewService


class FakeReviewClient:
    def __init__(self):
        self.request = None

    def generate_review(self, request):
        self.request = request
        return ReviewService().review_code(request)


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
    service = ReviewService(review_client=review_client)
    request = CodeReviewRequest(code="fun Greeting() {}")

    result = service.review_code(request)

    assert review_client.request == request
    assert result.summary == "Mock review completed for the submitted code."
