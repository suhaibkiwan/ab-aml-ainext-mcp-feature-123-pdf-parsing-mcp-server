from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    TOOL_NAME: str = "Example MCP Tool"
    TOOL_VERSION: str = "v1.0.0"
    PORT: int = 9001
    GOOGLE_CLOUD_PROJECT: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
