import pytest
from pydantic import ValidationError

from app.models import (
    CodeReviewRequest,
    CodeReviewResult,
    ReviewCategory,
    ReviewFinding,
    ReviewSeverity,
)


def test_code_review_request_accepts_code_without_context() -> None:
    request = CodeReviewRequest(code="fun Greeting() {}")

    assert request.code == "fun Greeting() {}"
    assert request.context is None


def test_code_review_request_rejects_empty_code() -> None:
    with pytest.raises(ValidationError):
        CodeReviewRequest(code="")


def test_review_finding_accepts_valid_values() -> None:
    finding = ReviewFinding(
        category=ReviewCategory.COMPOSE,
        severity=ReviewSeverity.MEDIUM,
        line_reference="Line 12",
        problem="State is recreated during recomposition.",
        suggestion="Use remember for local UI state.",
        example_fix="val state = remember { mutableStateOf(false) }",
        confidence=0.85,
    )

    assert finding.category == ReviewCategory.COMPOSE
    assert finding.severity == ReviewSeverity.MEDIUM
    assert finding.confidence == 0.85


def test_review_finding_rejects_invalid_category() -> None:
    with pytest.raises(ValidationError):
        ReviewFinding(
            category="invalid",
            severity=ReviewSeverity.LOW,
            problem="Problem",
            suggestion="Suggestion",
            confidence=0.5,
        )


def test_review_finding_rejects_confidence_outside_valid_range() -> None:
    with pytest.raises(ValidationError):
        ReviewFinding(
            category=ReviewCategory.KOTLIN,
            severity=ReviewSeverity.HIGH,
            problem="Problem",
            suggestion="Suggestion",
            confidence=1.1,
        )


def test_code_review_result_rejects_score_outside_valid_range() -> None:
    with pytest.raises(ValidationError):
        CodeReviewResult(
            summary="Summary",
            overall_score=101,
            findings=[],
        )


def test_code_review_result_accepts_findings() -> None:
    finding = ReviewFinding(
        category=ReviewCategory.READABILITY,
        severity=ReviewSeverity.LOW,
        problem="Name is unclear.",
        suggestion="Use a more descriptive name.",
        confidence=0.7,
    )

    result = CodeReviewResult(
        summary="The code is mostly clean.",
        overall_score=82,
        findings=[finding],
    )

    assert result.findings == [finding]
    assert result.overall_score == 82
