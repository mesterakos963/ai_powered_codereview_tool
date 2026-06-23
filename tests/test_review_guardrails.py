import pytest

from app.guardrails import ReviewGuardrailError, validate_review_result
from app.models import (
    CodeReviewResult,
    ReviewCategory,
    ReviewFinding,
    ReviewSeverity,
)


def create_result(
    *,
    severity: ReviewSeverity = ReviewSeverity.LOW,
    confidence: float = 0.8,
    findings_count: int = 1,
) -> CodeReviewResult:
    findings = [
        ReviewFinding(
            category=ReviewCategory.READABILITY,
            severity=severity,
            problem="Problem",
            suggestion="Suggestion",
            confidence=confidence,
        )
        for _ in range(findings_count)
    ]

    return CodeReviewResult(
        summary="Summary",
        overall_score=80,
        findings=findings,
    )


def test_validate_review_result_returns_valid_result() -> None:
    result = create_result()

    assert validate_review_result(result) == result


def test_validate_review_result_rejects_too_many_findings() -> None:
    result = create_result(findings_count=21)

    with pytest.raises(ReviewGuardrailError):
        validate_review_result(result)


def test_validate_review_result_rejects_low_confidence_critical_finding() -> None:
    result = create_result(
        severity=ReviewSeverity.CRITICAL,
        confidence=0.5,
    )

    with pytest.raises(ReviewGuardrailError):
        validate_review_result(result)


def test_validate_review_result_rejects_low_confidence_high_finding() -> None:
    result = create_result(
        severity=ReviewSeverity.HIGH,
        confidence=0.5,
    )

    with pytest.raises(ReviewGuardrailError):
        validate_review_result(result)
