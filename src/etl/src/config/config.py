import logging
from pathlib import Path
from pydantic_settings import BaseSettings

# from hnp.hnp_config import HNPConfig
from config.database_config import DatabaseConfig
from sinas.sinas_config import SinasConfig
from globi_interactions.globi_interactions_config import GlobiInteractionsConfig
from natural_earth_cultural.natural_earth_cultural_config import NaturalEarthCulturalConfig
from natural_earth_physical.natural_earth_physical_config import NaturalEarthPhysicalConfig

class Config(BaseSettings):
    datetime_fmt: str = "%Y%m%dT%H%M%S"
    logging_level: int = logging.INFO
    data_path: Path = Path("/", "Users", "danielbrickner", "data")
    raw_data_path: Path = data_path.joinpath("raw")
    db: DatabaseConfig = DatabaseConfig()
    # hnp: HNPConfig = HNPConfig()
    sinas: SinasConfig = SinasConfig(raw_data_path)
    globi_interactions: GlobiInteractionsConfig = GlobiInteractionsConfig(raw_data_path)
    natural_earth_cultural: NaturalEarthCulturalConfig = NaturalEarthCulturalConfig(raw_data_path)
    natural_earth_physical: NaturalEarthPhysicalConfig = NaturalEarthPhysicalConfig(raw_data_path)

    force_run: bool = False  # run even if local file exists
