from downloaders.stream_download_and_write_handler import StreamDownloadAndWriteHandler
from sinas.sinas_models import SinasDownloadedFiles
from utils.base_handler import BaseHandler


class SinasDownloadHandler(BaseHandler):
    async def run_handler(self) -> SinasDownloadedFiles:
        downloader = StreamDownloadAndWriteHandler(self.context)
        files = await downloader.download(
            raw_objects=self.config.sinas.raw_objects, source_name=self.config.sinas.source_name
        )
        return SinasDownloadedFiles(sinas_main_csv=files["sinas_main_csv"])
