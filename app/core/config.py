from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore")

    database_url: str = Field(...)
    secret_key: str = Field(...)
    access_token_expire_minutes: int = Field(5)
    algorithm: str = Field(default="HS256")


settings = Settings()
