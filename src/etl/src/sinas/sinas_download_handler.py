from downloaders.simple_download_in_memory_handler import SimpleDownloadInMemoryHandler
from sinas.sinas_models import SinasDownloadedFiles
from utils.base_handler import BaseHandler


class SinasDownloadHandler(BaseHandler):
    async def run_handler(self) -> SinasDownloadedFiles:
        downloader = SimpleDownloadInMemoryHandler(self.context)
        files = await downloader.download(
            raw_objects=self.config.sinas.raw_objects, source_name=self.config.sinas.source_name
        )
        return SinasDownloadedFiles(sinas_main_csv=files["sinas_main_csv"])
