from app.guardrails import validate_review_result
from app.models import (
    CodeReviewRequest,
    CodeReviewResult,
    ReviewCategory,
    ReviewFinding,
    ReviewSeverity,
)
from app.services.openai_review_client import OpenAIReviewClient


class ReviewService:
    def __init__(self, review_client: OpenAIReviewClient | None = None):
        self.review_client = review_client

    def review_code(self, request: CodeReviewRequest) -> CodeReviewResult:
        if self.review_client is not None:
            return validate_review_result(self.review_client.generate_review(request))

        result = CodeReviewResult(
            summary="Mock review completed for the submitted code.",
            overall_score=85,
            findings=[
                ReviewFinding(
                    category=ReviewCategory.READABILITY,
                    severity=ReviewSeverity.LOW,
                    line_reference=None,
                    problem="This is a placeholder finding for the initial API flow.",
                    suggestion="Replace this mock with AI-generated review findings.",
                    example_fix=None,
                    confidence=0.5,
                )
            ],
        )

        return validate_review_result(result)
