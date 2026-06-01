from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str
    app_env: str
    database_url: str
    resend_api_key: str
    digest_email_to: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
