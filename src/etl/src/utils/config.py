import logging
from pathlib import Path
from pydantic import SecretStr, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

from hnp.hnp_config import HNPConfig
from sinas.sinas_config import SinasConfig
from globi_interactions.globi_interactions_config import GlobiInteractionsConfig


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


class Config(BaseSettings):
    datetime_fmt: str = "%Y%m%dT%H%M%S"
    logging_level: int = logging.INFO
    data_path: Path = Path("/", "Users", "danielbrickner", "data")
    raw_data_path: Path = data_path.joinpath("raw")
    db: DatabaseConfig = DatabaseConfig()
    hnp: HNPConfig = HNPConfig()
    sinas: SinasConfig = SinasConfig()
    globi_interactions: GlobiInteractionsConfig = GlobiInteractionsConfig()
    
    force_run: bool = False  # run even if local file exists

    # model_config = SettingsConfigDict(
    #     env_prefix="MYAPP_", # Looks for MYAPP_DEBUG in shell
    #     env_file=".env",
    #     extra="ignore"       # Don't crash if extra env vars exist
    # )
    # debug: bool = False
    # api_key: str = Field(..., alias="SECRET_KEY") # Map different names
