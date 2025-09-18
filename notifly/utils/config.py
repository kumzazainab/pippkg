from pydantic import Field, ConfigDict
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env", env_file_encoding="utf-8", extra="allow")

    FCM_CREDENTIALS_FILE: Optional[str] = Field(
        default=None,
        description="Path to Firebase service-account JSON file"
    )
    FCM_CREDENTIALS_JSON: Optional[str] = Field(
        default=None,
        description="Raw Firebase service-account JSON string"
    )

    SMTP_HOST: str = Field("smtp.gmail.com", description="SMTP server host")
    SMTP_PORT: int = Field(587, description="SMTP server port")
    SMTP_USERNAME: Optional[str] = Field(None, description="SMTP username")
    SMTP_PASSWORD: Optional[str] = Field(None, description="SMTP password")
    SMTP_USE_TLS: bool = Field(True, description="Use TLS for SMTP")
    SMTP_USE_SSL: bool = Field(False, description="Use SSL for SMTP")
    SMTP_FROM: Optional[str] = Field(None, description="Default from email address")

    STRIPE_SECRET_KEY: Optional[str] = Field(None, description="Stripe secret key")
    STRIPE_PUBLISHABLE_KEY: Optional[str] = Field(None, description="Stripe publishable key")
    STRIPE_WEBHOOK_SECRET: Optional[str] = Field(None, description="Stripe webhook signing secret")

settings = Settings()
