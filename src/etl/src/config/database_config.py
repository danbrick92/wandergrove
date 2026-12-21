from pathlib import Path
from pydantic import SecretStr, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


ENV_FILE = Path(__file__).parents[4].joinpath(".env")


class DatabaseConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        env_prefix="DB_",
        extra="ignore",
    )

    user: str = ""
    password: SecretStr = SecretStr("")
    host: str = "localhost"
    port: int = 5432
    database: str = "wandergrove"
    
    pool_size: int = 20

    @computed_field
    def url(self) -> str:
        return (
            f"postgresql://{self.user}:{self.password.get_secret_value()}"
            f"@{self.host}:{self.port}/{self.database}"
        )
