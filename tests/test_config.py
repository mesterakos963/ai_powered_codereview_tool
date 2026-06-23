from app.core import Settings


def test_settings_use_default_values() -> None:
    settings = Settings(_env_file=None)

    assert settings.app_name == "AI Code Review Assistant"
    assert settings.app_version == "0.1.0"
    assert settings.openai_api_key == ""
    assert settings.openai_model == "gpt-4.1-mini"
    assert settings.has_openai_api_key is False


def test_settings_read_environment_values(monkeypatch) -> None:
    monkeypatch.setenv("APP_NAME", "Custom Review API")
    monkeypatch.setenv("APP_VERSION", "1.2.3")
    monkeypatch.setenv("OPENAI_API_KEY", "test-api-key")
    monkeypatch.setenv("OPENAI_MODEL", "test-model")

    settings = Settings(_env_file=None)

    assert settings.app_name == "Custom Review API"
    assert settings.app_version == "1.2.3"
    assert settings.openai_api_key == "test-api-key"
    assert settings.openai_model == "test-model"
    assert settings.has_openai_api_key is True
