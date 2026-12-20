from utils.base_handler import BaseHandler
from globi_interactions.globi_interactions_models import GlobiInteractionsModel
import polars as pl
from globi_interactions.globi_interactions_models import GlobiInteractionsDownloadedFiles, GlobiInteractionsTransformedFiles


class GlobiInteractionsTransformHandler(BaseHandler):
    async def run_handler(self, params: GlobiInteractionsDownloadedFiles) -> GlobiInteractionsTransformedFiles:
        df = self._load_df(params.globi_interactions_tsv_gz)
        self._validate(df)
        return GlobiInteractionsTransformedFiles(globi_interactions_tsv_gz=df)

    def _load_df(self, globi_interactions_tsv_gz: bytes) -> pl.DataFrame:
        return pl.read_csv(globi_interactions_tsv_gz, separator=" ")

    def _validate(self, globi_interactions_tsv_gz: pl.DataFrame) -> None:
        GlobiInteractionsModel.validate(globi_interactions_tsv_gz)
        GlobiInteractionsModel.post_validate(globi_interactions_tsv_gz)
