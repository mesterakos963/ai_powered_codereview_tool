from app.models import CodeReviewResult, ReviewSeverity

MAX_FINDINGS = 20
MIN_CRITICAL_CONFIDENCE = 0.75
MIN_HIGH_CONFIDENCE = 0.6


class ReviewGuardrailError(RuntimeError):
    """Raised when a generated review result violates response guardrails."""


def validate_review_result(result: CodeReviewResult) -> CodeReviewResult:
    if len(result.findings) > MAX_FINDINGS:
        raise ReviewGuardrailError("Review result contains too many findings.")

    for finding in result.findings:
        if (
            finding.severity == ReviewSeverity.CRITICAL
            and finding.confidence < MIN_CRITICAL_CONFIDENCE
        ):
            raise ReviewGuardrailError(
                "Critical findings must have high confidence."
            )

        if (
            finding.severity == ReviewSeverity.HIGH
            and finding.confidence < MIN_HIGH_CONFIDENCE
        ):
            raise ReviewGuardrailError("High severity findings need confidence >= 0.6.")

    return result
