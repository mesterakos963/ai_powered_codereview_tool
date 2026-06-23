from typing import Any

from openai import OpenAI

from app.core import Settings, get_settings
from app.models import CodeReviewRequest, CodeReviewResult


class MissingOpenAIAPIKeyError(RuntimeError):
    """Raised when an OpenAI client is requested without an API key."""


class OpenAIReviewError(RuntimeError):
    """Raised when OpenAI does not return a valid structured review."""


class OpenAIReviewClient:
    def __init__(self, settings: Settings | None = None, client: Any | None = None):
        self.settings = settings or get_settings()
        self._client = client

    @property
    def model(self) -> str:
        return self.settings.openai_model

    @property
    def client(self) -> Any:
        if self._client is None:
            if not self.settings.has_openai_api_key:
                raise MissingOpenAIAPIKeyError(
                    "OPENAI_API_KEY must be set before creating an OpenAI client."
                )

            self._client = OpenAI(api_key=self.settings.openai_api_key)

        return self._client

    def generate_review(self, request: CodeReviewRequest) -> CodeReviewResult:
        response = self.client.responses.parse(
            model=self.model,
            instructions=(
                "You are an Android and Kotlin code review assistant. "
                "Review only the submitted code and return structured findings."
            ),
            input=self._build_review_input(request),
            text_format=CodeReviewResult,
            temperature=0.2,
        )

        if response.output_parsed is None:
            raise OpenAIReviewError("OpenAI did not return a structured review result.")

        return response.output_parsed

    def _build_review_input(self, request: CodeReviewRequest) -> str:
        parts = ["Review this Kotlin or Android code:", request.code]

        if request.context:
            parts.extend(["Additional context:", request.context])

        return "\n\n".join(parts)
