from pydantic_settings import BaseSettings
from utils.raw_object import RawObject


class GlobiInteractionsConfig(BaseSettings):
    source_name: str = "globi_interactions"
    raw_objects: dict[str, RawObject] = {
        "globi_interactions_tsv_gz": RawObject(
            url="https://zenodo.org/record/22691479/files/interactions.tsv.gz",
            filename="interactions.tsv.gz",
            timeout=300.0,
            mode="wb",
        )
    }
    sql_table_name: str = "public.globi_interactions"
    citation: str = "Jorrit H. Poelen, James D. Simons and Chris J. Mungall. (2014). Global Biotic Interactions: An open infrastructure to share and analyze species-interaction datasets. Ecological Informatics. https://doi.org/10.1016/j.ecoinf.2014.08.005."
