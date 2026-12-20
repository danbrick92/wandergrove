from downloaders.simple_download_in_memory_handler import SimpleDownloadInMemoryHandler
from globi_interactions.globi_interactions_models import GlobiInteractionsDownloadedFiles
from utils.base_handler import BaseHandler


class GlobiDownloadHandler(BaseHandler):
    async def run_handler(self) -> GlobiInteractionsDownloadedFiles:
        downloader = SimpleDownloadInMemoryHandler(self.context)
        files = await downloader.download(
            raw_objects=self.config.globi_interactions.raw_objects, source_name=self.config.globi_interactions.source_name
        )
        return GlobiInteractionsDownloadedFiles(globi_interactions_tsv_gz=files["globi_interactions_tsv_gz"])
