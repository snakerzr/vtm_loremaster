from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    TELEGRAM_BOT_TOKEN: SecretStr

    # OpenAI-compatible API (default: OpenRouter)
    OPENAI_API_KEY: SecretStr
    LLM_BASE_URL: str = "https://openrouter.ai/api/v1"
    LLM_MODEL: str = "google/gemini-3.1-flash-lite-preview"
    LLM_TEMPERATURE: float = 0.0

    LANGFUSE_PUBLIC_KEY: SecretStr
    LANGFUSE_SECRET_KEY: SecretStr
    LANGFUSE_BASE_URL: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


config = Config()
