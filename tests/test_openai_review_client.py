import pytest

from app.core import Settings
from app.services.openai_review_client import (
    MissingOpenAIAPIKeyError,
    OpenAIReviewClient,
)


class FakeOpenAI:
    def __init__(self, api_key: str):
        self.api_key = api_key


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
