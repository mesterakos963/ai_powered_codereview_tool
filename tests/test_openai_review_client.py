import pytest

from app.core import Settings
from app.knowledge import KnowledgeDocument
from app.models import CodeReviewRequest, CodeReviewResult
from app.services.openai_review_client import (
    MissingOpenAIAPIKeyError,
    OpenAIReviewClient,
    OpenAIReviewError,
)


class FakeOpenAI:
    def __init__(self, api_key: str):
        self.api_key = api_key


class FakeParsedResponse:
    def __init__(self, output_parsed):
        self.output_parsed = output_parsed


class FakeResponses:
    def __init__(self, output_parsed):
        self.output_parsed = output_parsed
        self.parse_kwargs = None

    def parse(self, **kwargs):
        self.parse_kwargs = kwargs
        return FakeParsedResponse(output_parsed=self.output_parsed)


class FakeSDKClient:
    def __init__(self, output_parsed):
        self.responses = FakeResponses(output_parsed=output_parsed)


def test_openai_review_client_exposes_configured_model() -> None:
    settings = Settings(openai_model="test-model")
    client = OpenAIReviewClient(settings=settings, client=object())

    assert client.model == "test-model"


def test_openai_review_client_returns_injected_client_without_api_key() -> None:
    injected_client = object()
    settings = Settings(openai_api_key="")
    client = OpenAIReviewClient(settings=settings, client=injected_client)

    assert client.client is injected_client


def test_openai_review_client_rejects_missing_api_key() -> None:
    settings = Settings(openai_api_key="")
    client = OpenAIReviewClient(settings=settings)

    with pytest.raises(MissingOpenAIAPIKeyError):
        _ = client.client


def test_openai_review_client_creates_sdk_client(monkeypatch) -> None:
    import app.services.openai_review_client as openai_review_client

    monkeypatch.setattr(openai_review_client, "OpenAI", FakeOpenAI)
    settings = Settings(openai_api_key="test-api-key")
    client = OpenAIReviewClient(settings=settings)

    sdk_client = client.client

    assert isinstance(sdk_client, FakeOpenAI)
    assert sdk_client.api_key == "test-api-key"


def test_openai_review_client_generates_structured_review() -> None:
    expected_result = CodeReviewResult(
        summary="Looks good overall.",
        overall_score=90,
        findings=[],
    )
    sdk_client = FakeSDKClient(output_parsed=expected_result)
    settings = Settings(openai_model="test-model")
    client = OpenAIReviewClient(settings=settings, client=sdk_client)
    request = CodeReviewRequest(
        code="fun Greeting() {}",
        context="Simple Compose function",
    )

    result = client.generate_review(request)

    assert result == expected_result
    assert sdk_client.responses.parse_kwargs["model"] == "test-model"
    assert sdk_client.responses.parse_kwargs["text_format"] is CodeReviewResult
    assert "fun Greeting() {}" in sdk_client.responses.parse_kwargs["input"]
    assert "Simple Compose function" in sdk_client.responses.parse_kwargs["input"]


def test_openai_review_client_includes_knowledge_context() -> None:
    expected_result = CodeReviewResult(
        summary="Looks good overall.",
        overall_score=90,
        findings=[],
    )
    sdk_client = FakeSDKClient(output_parsed=expected_result)
    client = OpenAIReviewClient(settings=Settings(), client=sdk_client)
    request = CodeReviewRequest(code="fun Greeting() {}")
    knowledge_context = [
        KnowledgeDocument(
            source="knowledge_base/jetpack_compose.md",
            title="State and recomposition",
            content="Use remember for local UI state.",
        )
    ]

    client.generate_review(request, knowledge_context=knowledge_context)

    assert "Relevant Android and Kotlin best practices:" in (
        sdk_client.responses.parse_kwargs["input"]
    )
    assert "Use remember for local UI state." in (
        sdk_client.responses.parse_kwargs["input"]
    )


def test_openai_review_client_raises_when_structured_output_is_missing() -> None:
    sdk_client = FakeSDKClient(output_parsed=None)
    client = OpenAIReviewClient(settings=Settings(), client=sdk_client)
    request = CodeReviewRequest(code="fun Greeting() {}")

    with pytest.raises(OpenAIReviewError):
        client.generate_review(request)
