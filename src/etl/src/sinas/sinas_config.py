from pathlib import Path
from utils.raw_object import RawObject
from config.data_source_config import DataSourceConfig


class SinasConfig(DataSourceConfig):
    def get_source_name(self) -> str:
        return "sinas"

    def get_raw_objects(self, raw_data_path: Path) -> dict[str, RawObject]:
        return {
            "sinas_main_csv": RawObject(
                url="https://zenodo.org/records/21933976/files/SInAS_3.2.csv?download=1",
                filename="SInAS_3.2.csv",
                timeout=20.0,
                mode="wb",
                path=RawObject.get_path(raw_data_path, self.get_source_name(), "SInAS_3.2.csv"),
                metadata={
                    "update_frequency": "102 days - varies widely"
                }
            )
        }

    def get_sql_schema(self) -> str:
        return "public"
        
    def get_sql_table_name(self) -> str:
        return "sinas"

    def get_citation(self) -> str:
        return "Seebens, H., & Gómez-Suárez, M. (2026). SInAS: A global dataset of native and alien distributions of alien species (Version 3.2) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.21933976"
