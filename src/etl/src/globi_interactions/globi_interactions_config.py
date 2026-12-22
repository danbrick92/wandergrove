from pathlib import Path
from utils.raw_object import RawObject
from config.data_source_config import DataSourceConfig


class GlobiInteractionsConfig(DataSourceConfig):
    def get_source_name(self) -> str:
        return "globi_interactions"

    def get_raw_objects(self, raw_data_path: Path) -> dict[str, RawObject]:
        return {
            "globi_interactions_tsv_gz": RawObject(
                url="https://zenodo.org/records/22691479/files/interactions.tsv.gz?download=1",
                filename="interactions.tsv.gz",
                timeout=300.0,
                mode="wb",
                path=RawObject.get_path(raw_data_path, self.get_source_name(), "interactions.tsv.gz"),
                metadata={
                    "update_frequency": "205 days - varies widely"
                }
            )
        }

    def get_sql_schema(self) -> str:
        return "public"
        
    def get_sql_table_name(self) -> str:
        return "globi_interactions"

    def get_citation(self) -> str:
        return "Jorrit H. Poelen, James D. Simons and Chris J. Mungall. (2014). Global Biotic Interactions: An open infrastructure to share and analyze species-interaction datasets. Ecological Informatics. https://doi.org/10.1016/j.ecoinf.2014.08.005."
