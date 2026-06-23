from fastapi import APIRouter

from app.models import (
    CodeReviewRequest,
    CodeReviewResult,
    ReviewCategory,
    ReviewFinding,
    ReviewSeverity,
)

router = APIRouter(prefix="/review", tags=["review"])


@router.post("/code", response_model=CodeReviewResult)
def review_code(request: CodeReviewRequest) -> CodeReviewResult:
    return CodeReviewResult(
        summary="Mock review completed for the submitted code.",
        overall_score=85,
        findings=[
            ReviewFinding(
                category=ReviewCategory.READABILITY,
                severity=ReviewSeverity.LOW,
                line_reference=None,
                problem="This is a placeholder finding for the initial API flow.",
                suggestion=(
                    "Replace the mock implementation with AI-generated review findings."
                ),
                example_fix=None,
                confidence=0.5,
            )
        ],
    )
