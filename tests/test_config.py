from linkedin_ai_agent.core.config import Settings


def test_settings(monkeypatch):
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("DEEPSEEK_API_KEY", "test-deepseek-key")

    settings = Settings(_env_file=None)

    assert settings.app_name == "LinkedIn AI Agent"
    assert settings.app_env == "development"
    assert settings.deepseek_api_key == "test-deepseek-key"
