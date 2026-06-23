from app.knowledge import KnowledgeDocument
from app.models import CodeReviewRequest
from app.prompts.code_review import CODE_REVIEW_INSTRUCTIONS, build_code_review_input


def test_code_review_instructions_define_assistant_role() -> None:
    assert "Android and Kotlin code review assistant" in CODE_REVIEW_INSTRUCTIONS
    assert "structured findings" in CODE_REVIEW_INSTRUCTIONS


def test_code_review_instructions_include_safety_rules() -> None:
    assert "Do not invent APIs" in CODE_REVIEW_INSTRUCTIONS
    assert "Do not claim something is a bug" in CODE_REVIEW_INSTRUCTIONS
    assert "lower confidence" in CODE_REVIEW_INSTRUCTIONS
    assert "critical issues from style suggestions" in CODE_REVIEW_INSTRUCTIONS
    assert "without repeating their values" in CODE_REVIEW_INSTRUCTIONS
    assert "submitted code context" in CODE_REVIEW_INSTRUCTIONS


def test_build_code_review_input_includes_submitted_code() -> None:
    request = CodeReviewRequest(code="fun Greeting() {}")

    prompt_input = build_code_review_input(request)

    assert "Review this Kotlin or Android code:" in prompt_input
    assert "fun Greeting() {}" in prompt_input
    assert "Additional context:" not in prompt_input


def test_build_code_review_input_includes_optional_context() -> None:
    request = CodeReviewRequest(
        code="fun Greeting() {}",
        context="Simple Compose function",
    )

    prompt_input = build_code_review_input(request)

    assert "fun Greeting() {}" in prompt_input
    assert "Additional context:" in prompt_input
    assert "Simple Compose function" in prompt_input


def test_build_code_review_input_includes_knowledge_context() -> None:
    request = CodeReviewRequest(code="fun Greeting() {}")
    knowledge_context = [
        KnowledgeDocument(
            source="knowledge_base/jetpack_compose.md",
            title="State and recomposition",
            content="Use remember for local UI state.",
        )
    ]

    prompt_input = build_code_review_input(
        request,
        knowledge_context=knowledge_context,
    )

    assert "Relevant Android and Kotlin best practices:" in prompt_input
    assert "knowledge_base/jetpack_compose.md" in prompt_input
    assert "State and recomposition" in prompt_input
    assert "Use remember for local UI state." in prompt_input
