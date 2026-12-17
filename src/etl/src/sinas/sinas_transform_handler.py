from utils.base_handler import BaseHandler
from sinas.sinas_models import SinasModel
import polars as pl
from sinas.sinas_models import SinasDownloadedFiles, SinasTransformedFiles


class SinasTransformHandler(BaseHandler):
    async def run_handler(self, params: SinasDownloadedFiles) -> SinasTransformedFiles:
        df = self._load_df(params.sinas_main_csv)
        self._validate(df)
        return SinasTransformedFiles(sinas_main_csv=df)

    def _load_df(self, sinas_main_csv: bytes) -> pl.DataFrame:
        return pl.read_csv(sinas_main_csv, separator=" ")

    def _validate(self, sinas_main_df: pl.DataFrame) -> None:
        SinasModel.validate(sinas_main_df)
        SinasModel.post_validate(sinas_main_df)
