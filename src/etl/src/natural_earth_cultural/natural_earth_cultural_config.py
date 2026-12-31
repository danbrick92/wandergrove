from pathlib import Path

from config.data_source_config import DataSourceConfig
from utils.raw_object import RawObject


class NaturalEarthCulturalConfig(DataSourceConfig):
    def get_source_name(self) -> str:
        return "natural_earth_cultural"

    def get_raw_objects(self, raw_data_path: Path) -> dict[str, RawObject]:
        return {
            "10m_cultural_zip": RawObject(
                url="https://www.naturalearthdata.com/http//www.naturalearthdata.com/download/10m/cultural/10m_cultural.zip",
                filename="10m_cultural.zip",
                timeout=300.0,
                mode="wb",
                path=RawObject.get_path(raw_data_path, self.get_source_name(), "10m_cultural.zip"),
                metadata={"update_frequency": "?"},
            )
        }

    def get_sql_schema(self) -> str:
        return "natural_earth_cultural"

    def get_sql_table_name(self) -> str:
        return ""

    def get_citation(self) -> str:
        return "Made with Natural Earth. Free vector and raster map data @ naturalearthdata.com."
