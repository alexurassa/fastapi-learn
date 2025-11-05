from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, EmailStr


class Settings(BaseSettings):
    app_name: str = "UChat"
    items_per_page: int | None = Field(default=50, ge=0, le=100)
    admin_email: EmailStr

    model_config = SettingsConfigDict(env_file=".env")

