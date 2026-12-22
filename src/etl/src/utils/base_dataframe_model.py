from pydantic import ConfigDict
from patito import Model  # type: ignore
import polars as pl
from utils.ddl_generator import model_to_ddl
from config.data_source_config import DataSourceConfig


class BaseDataframeModel(Model):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    @classmethod
    def generate_sql_create_table(cls, config: DataSourceConfig) -> str:
        return model_to_ddl(cls, config.sql_table_name)

    @staticmethod
    def post_validate(df: pl.DataFrame) -> None:
        raise NotImplementedError("Add post validations to this...")
