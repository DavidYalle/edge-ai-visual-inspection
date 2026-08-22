from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Configuración global del Backend.
    """

    PROJECT_NAME: str = "Sistema Inteligente de Inspección Visual Industrial con Edge AI"
    VERSION: str = "1.0.0"

    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8000

    DATABASE_HOST: str
    DATABASE_PORT: int
    DATABASE_NAME: str
    DATABASE_USER: str
    DATABASE_PASSWORD: str

    # Carpeta donde se guardan las imágenes de cada inspección.
    STORAGE_DIR: str = "storage/images"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True
    )


settings = Settings()
