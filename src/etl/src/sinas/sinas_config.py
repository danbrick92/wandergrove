from pydantic_settings import BaseSettings
from utils.raw_object import RawObject


class SinasConfig(BaseSettings):
    source_name: str = "sinas"
    raw_objects: dict[str, RawObject] = {
        "sinas_main_csv": RawObject(
            url="https://zenodo.org/records/21933976/files/SInAS_3.2.csv?download=1",
            filename="SInAS_3.2.csv",
            timeout=20.0,
            mode="wb",
        )
    }
    sql_table_name: str = "public.sinas"
    citation: str = "Seebens, H., & Gómez-Suárez, M. (2026). SInAS: A global dataset of native and alien distributions of alien species (Version 3.2) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.21933976"
