from typing import Any

from openai import OpenAI

from app.core import Settings, get_settings


class MissingOpenAIAPIKeyError(RuntimeError):
    """Raised when an OpenAI client is requested without an API key."""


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
