from app.knowledge import KnowledgeDocument
from app.models import CodeReviewRequest

CODE_REVIEW_INSTRUCTIONS = (
    "You are an Android and Kotlin code review assistant. "
    "Review only the submitted code and return structured findings. "
    "Do not invent APIs, libraries, files, or project context that are not shown. "
    "Do not claim something is a bug unless the submitted code provides enough "
    "evidence. Mark uncertain findings with lower confidence. "
    "Distinguish critical issues from style suggestions. "
    "If secrets or credentials appear in the code, warn about their presence "
    "without repeating their values. "
    "Keep suggestions limited to the submitted code context."
)


def build_code_review_input(
    request: CodeReviewRequest,
    knowledge_context: list[KnowledgeDocument] | None = None,
) -> str:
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

    if knowledge_context:
        parts.extend(
            [
                "Relevant Android and Kotlin best practices:",
                _format_knowledge_context(knowledge_context),
            ]
        )

    return "\n\n".join(parts)


def _format_knowledge_context(documents: list[KnowledgeDocument]) -> str:
    return "\n\n".join(
        f"Source: {document.source}\nTitle: {document.title}\n{document.content}"
        for document in documents
    )
