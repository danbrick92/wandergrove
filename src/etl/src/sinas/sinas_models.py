from typing import Literal
from pathlib import Path
from pydantic import BaseModel, ConfigDict
from patito import Model, Field    # type: ignore
import polars as pl
from validations.polars import validate_no_blank_strings
from utils.ddl_generator import model_to_ddl
from sinas.sinas_config import SinasConfig
from config.config import Config


class SinasDownloadedFiles(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    sinas_main_csv: bytes | Path


class SinasTransformedFiles(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    sinas_main_csv: pl.DataFrame


class SinasModel(Model):
    location: str
    locationID: int = Field(alias="location_id")
    taxon: str
    taxonID: int = Field(alias="taxon_id")
    eventDate: str = Field(alias="event_date")
    habitat: str
    occurrenceStatus: Literal["", "present", "absent", "absent; present"] = Field(alias="occurrence_status")
    establishmentMeans: Literal[
        "introduced", "uncertain", "vagrant", "native", "uncertain; introduced", "introduced; uncertain"
    ] = Field(alias="establishment_means")
    degreeOfEstablishment: str = Field(alias="degree_of_establishment")
    pathway: str
    datasetName: str = Field(alias="dataset_name")
    bibliographicCitation: str = Field(alias="bibliographic_citation")

    @staticmethod
    def generate_sql_create_table(config: SinasConfig) -> str:
        return model_to_ddl(SinasModel, config.sql_table_name)

    ###################################################################################################
    # Validations
    ###################################################################################################
    @staticmethod
    def post_validate(df: pl.DataFrame) -> None:
        validate_no_blank_strings(df, "location")

        # TODO: Add more validations


if __name__ == "__main__":
    config = Config()
    sql = SinasModel.generate_sql_create_table(config.sinas)
    path = Path(__file__).parents[0].joinpath("sinas.sql")
    with open(path, 'w', encoding='utf-8') as file:
        file.write(sql)
        print(f"Wrote {path}")
