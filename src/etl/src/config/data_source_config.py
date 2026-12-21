from abc import ABC, abstractmethod
from pathlib import Path
from utils.raw_object import RawObject


class DataSourceConfig(ABC):
    def __init__(self, raw_data_path: Path) -> None:
        self.source_name = self.get_source_name()
        self.raw_objects = self.get_raw_objects(raw_data_path)

        self.sql_schema = self.get_sql_schema()
        self.sql_table_name = self.get_sql_table_name()
        self.sql_path = self.get_sql_path()
        
        self.citation = self.get_citation()
    
    @abstractmethod
    def get_source_name(self) -> str:
        ...

    @abstractmethod
    def get_raw_objects(self, raw_data_path: Path) -> dict[str, RawObject]:
        ...

    @abstractmethod
    def get_sql_schema(self) -> str:
        ...

    @abstractmethod
    def get_sql_table_name(self) -> str:
        ...

    @abstractmethod
    def get_citation(self) -> str:
        ...

    def get_sql_path(self) -> str:
        return f"{self.sql_schema}.{self.sql_table_name}"
