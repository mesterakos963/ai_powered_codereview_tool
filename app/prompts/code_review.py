from app.models import CodeReviewRequest

CODE_REVIEW_INSTRUCTIONS = (
    "You are an Android and Kotlin code review assistant. "
    "Review only the submitted code and return structured findings."
)


def build_code_review_input(request: CodeReviewRequest) -> str:
    parts = [
        "Review this Kotlin or Android code:",
        request.code,
    ]

    if request.context:
        parts.extend(
            [
                "Additional context:",
                request.context,
            ]
        )

    return "\n\n".join(parts)
