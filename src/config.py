from typing import Literal

from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    TELEGRAM_BOT_TOKEN: SecretStr

    OPENROUTER_API_KEY: SecretStr

    LANGFUSE_PUBLIC_KEY: SecretStr
    LANGFUSE_SECRET_KEY: SecretStr
    LANGFUSE_BASE_URL: str

    LLM_PROXY_MODE: Literal["ssh", "direct"] = "ssh"

    SSH_HOST: str = ""
    SSH_PORT: int = 22
    SSH_USER: str = ""
    SSH_PRIVATE_KEY_PATH: str = ""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @model_validator(mode="after")
    def validate_ssh_settings(self) -> "Config":
        if self.LLM_PROXY_MODE != "ssh":
            return self

        missing = [
            name
            for name, value in (
                ("SSH_HOST", self.SSH_HOST),
                ("SSH_USER", self.SSH_USER),
                ("SSH_PRIVATE_KEY_PATH", self.SSH_PRIVATE_KEY_PATH),
            )
            if not value
        ]
        if missing:
            raise ValueError(f"LLM_PROXY_MODE=ssh requires: {', '.join(missing)}")
        return self


config = Config()
